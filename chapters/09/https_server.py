import argparse
import ssl
from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        body = b"Secure networking laboratory\n"

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "text/plain; charset=utf-8"
        )
        self.send_header(
            "Content-Length",
            str(len(body))
        )
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mtls",
        action="store_true"
    )
    args = parser.parse_args()

    context = ssl.SSLContext(
        ssl.PROTOCOL_TLS_SERVER
    )

    context.minimum_version = (
        ssl.TLSVersion.TLSv1_2
    )

    context.load_cert_chain(
        certfile="server.crt",
        keyfile="server.key"
    )

    if args.mtls:
        context.load_verify_locations(
            cafile="lab-ca.crt"
        )
        context.verify_mode = ssl.CERT_REQUIRED

    server = ThreadingHTTPServer(
        ("127.0.0.1", 8443),
        Handler
    )

    server.socket = context.wrap_socket(
        server.socket,
        server_side=True
    )

    print("HTTPS listening on 127.0.0.1:8443")
    print(f"Mutual TLS enabled: {args.mtls}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
