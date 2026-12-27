import socket

HOST = "127.0.0.1"
PORT = 9001


def main():
    with socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    ) as server:

        server.bind((HOST, PORT))

        print(f"UDP server listening on {HOST}:{PORT}")

        while True:
            data, address = server.recvfrom(65535)

            print(
                f"Received {len(data)} bytes "
                f"from {address}"
            )

            server.sendto(data, address)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nUDP server stopped.")
