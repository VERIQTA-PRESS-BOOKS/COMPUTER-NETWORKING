import socket
import sys

HOST = "127.0.0.1"
PORT = 9001


def main():
    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        ) as client:

            client.settimeout(3)

            client.connect((HOST, PORT))

            client.send(b"Hello over UDP")

            response = client.recv(65535)

            print("Local endpoint:", client.getsockname())
            print("Response:", response.decode("utf-8"))

    except socket.timeout:
        print("No UDP response before deadline.")
        return 1

    except OSError as exc:
        print(f"UDP communication error: {exc}")
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
