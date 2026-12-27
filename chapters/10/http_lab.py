
import json
import time
import uuid

from http.server import (
    BaseHTTPRequestHandler,
    ThreadingHTTPServer,
)
from urllib.parse import urlsplit

HOST = "127.0.0.1"
PORT = 8080
ALLOWED_ORIGIN = "http://127.0.0.1:8000"
ETAG = '"catalog-v1"'
MAX_BODY = 65536


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def cors_headers(self):
        origin = self.headers.get("Origin")

        if origin == ALLOWED_ORIGIN:
            self.send_header(
                "Access-Control-Allow-Origin",
                ALLOWED_ORIGIN,
            )

        self.send_header("Vary", "Origin")

    def reply(self, status, payload=None, headers=None):
        body = (
            json.dumps(payload).encode("utf-8")
            if payload is not None
            else b""
        )

        self.send_response(status)
        self.cors_headers()

        self.send_header(
            "X-Request-ID", str(uuid.uuid4())
        )

        if status not in (204, 304):
            self.send_header(
                "Content-Length", str(len(body))
            )

        if payload is not None:
            self.send_header(
                "Content-Type", "application/json"
            )

        for key, value in (headers or {}).items():
            self.send_header(key, value)

        self.end_headers()

        if body and self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/health":
            self.reply(200, {"status": "healthy"})

        elif path == "/catalog":
            headers = {
                "ETag": ETAG,
                "Cache-Control": "no-cache",
            }

            if self.headers.get("If-None-Match") == ETAG:
                self.reply(304, headers=headers)
            else:
                self.reply(
                    200,
                    {"products": ["Router", "Switch"]},
                    headers,
                )

        elif path == "/slow":
            time.sleep(3)
            self.reply(200, {"status": "completed"})

        elif path == "/unavailable":
            self.reply(
                503,
                {"error": "Service unavailable"},
                {"Retry-After": "5"},
            )

        elif path == "/protected":
            self.reply(
                401,
                {"error": "Authentication required"},
                {
                    "WWW-Authenticate":
                        'Bearer realm="lab"'
                },
            )

        else:
            self.reply(404, {"error": "Not found"})

    def do_HEAD(self):
        self.do_GET()

    def do_OPTIONS(self):
        self.reply(
            204,
            headers={
                "Access-Control-Allow-Methods":
                    "GET, POST, OPTIONS",
                "Access-Control-Allow-Headers":
                    "Content-Type, Authorization",
                "Access-Control-Max-Age": "600",
            },
        )

    def do_POST(self):
        if urlsplit(self.path).path != "/orders":
            self.close_connection = True
            self.reply(
                404,
                {"error": "Not found"},
                {"Connection": "close"},
            )
            return

        if self.headers.get("Transfer-Encoding"):
            self.close_connection = True
            self.reply(
                400,
                {"error": "Unsupported request framing"},
                {"Connection": "close"},
            )
            return

        try:
            length = int(
                self.headers.get("Content-Length", "")
            )
        except ValueError:
            self.close_connection = True
            self.reply(
                411,
                {"error": "Valid length required"},
                {"Connection": "close"},
            )
            return

        if length < 0 or length > MAX_BODY:
            self.close_connection = True
            self.reply(
                413,
                {"error": "Invalid or excessive body size"},
                {"Connection": "close"},
            )
            return

        body = self.rfile.read(length)

        if (
            self.headers.get_content_type()
            != "application/json"
        ):
            self.reply(
                415,
                {"error": "JSON content required"},
            )
            return

        try:
            order = json.loads(body)
        except (ValueError, UnicodeError):
            self.reply(400, {"error": "Invalid JSON"})
            return

        if not isinstance(order, dict) or not order.get("item"):
            self.reply(422, {"error": "Item is required"})
            return

        order_id = str(uuid.uuid4())

        self.reply(
            201,
            {
                "order_id": order_id,
                "item": order["item"],
            },
            {"Location": f"/orders/{order_id}"},
        )


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        (HOST, PORT), Handler
    )

    print(f"Lab API: http://{HOST}:{PORT}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
