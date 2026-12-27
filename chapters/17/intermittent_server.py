from http.server import (
    BaseHTTPRequestHandler,
    HTTPServer,
)

class Handler(BaseHTTPRequestHandler):
    requests_seen = 0

    def do_GET(self):
        Handler.requests_seen += 1

        if Handler.requests_seen % 4 == 0:
            status = 503
            body = b"Simulated unavailable service\n"
        else:
            status = 200
            body = b"Service available\n"

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "text/plain",
        )

        self.send_header(
            "Content-Length",
            str(len(body)),
        )

        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    server = HTTPServer(
        ("127.0.0.1", 8000),
        Handler,
    )

    print("Laboratory server on 127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
