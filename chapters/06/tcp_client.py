import socket
import sys

from tcp_server import recv_message, send_message

HOST = "127.0.0.1"
PORT = 9000


def main():
    message = b"Hello from the networking laboratory"

    try:
        with socket.create_connection(
            (HOST, PORT),
            timeout=5
        ) as client:

            client.settimeout(5)

            print("Local endpoint:", client.getsockname())
            print("Remote endpoint:", client.getpeername())

            send_message(client, message)

            response = recv_message(client)

            print("Response:", response.decode("utf-8"))

    except (OSError, EOFError, ValueError) as exc:
        print(f"Communication failed: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
