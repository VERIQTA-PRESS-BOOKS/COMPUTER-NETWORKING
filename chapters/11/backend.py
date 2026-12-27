
import argparse
import json
import time

from datetime import datetime, timezone
from pathlib import Path
from http.server import (
    BaseHTTPRequestHandler,
    ThreadingHTTPServer,
)
from urllib.parse import urlsplit


parser = argparse.ArgumentParser()

parser.add_argument("--name", required=True)
parser.add_argument("--port", type=int, required=True)

args = parser.parse_args()

SERVER_NAME = args.name
PORT = args.port

UNHEALTHY_FILE = Path(
    f"unhealthy-{SERVER_NAME}"
)


class Handler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def respond(self, status, payload):

        body = json.dumps(payload).encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json",
        )

        self.send_header(
            "Content-Length",
            str(len(body)),
        )

        self.send_header(
            "X-Backend",
            SERVER_NAME,
        )

        self.end_headers()

        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):

        path = urlsplit(self.path).path

        if path in ("/health", "/ready"):

            healthy = not UNHEALTHY_FILE.exists()

            self.respond(
                200 if healthy else 503,
                {
                    "backend": SERVER_NAME,
                    "healthy": healthy,
                },
            )

            return

        if path == "/slow":
            time.sleep(3)

        if UNHEALTHY_FILE.exists():

            self.respond(
                503,
                {
                    "backend": SERVER_NAME,
                    "error": "Backend unavailable",
                },
            )

            return

        self.respond(
            200,
            {
                "backend": SERVER_NAME,
                "path": path,
                "peer_ip": self.client_address[0],
                "forwarded_for": self.headers.get(
                    "X-Forwarded-For"
                ),
                "forwarded_proto": self.headers.get(
                    "X-Forwarded-Proto"
                ),
                "request_id": self.headers.get(
                    "X-Request-ID"
                ),
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
            },
        )


if __name__ == "__main__":

    server = ThreadingHTTPServer(
        ("127.0.0.1", PORT),
        Handler,
    )

    print(
        f"Backend {SERVER_NAME} "
        f"listening on 127.0.0.1:{PORT}"
    )

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
