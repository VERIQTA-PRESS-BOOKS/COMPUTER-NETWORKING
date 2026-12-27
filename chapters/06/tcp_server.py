import socket
import struct

HOST = "127.0.0.1"
PORT = 9000
MAX_MESSAGE = 65536


def recv_exact(sock, size):
    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise EOFError("Connection closed prematurely")

        data.extend(chunk)

    return bytes(data)


def recv_message(sock):
    header = recv_exact(sock, 4)
    length = struct.unpack("!I", header)[0]

    if length > MAX_MESSAGE:
        raise ValueError("Message exceeds size limit")

    return recv_exact(sock, length)


def send_message(sock, message):
    if len(message) > MAX_MESSAGE:
        raise ValueError("Message exceeds size limit")

    header = struct.pack("!I", len(message))
    sock.sendall(header + message)


def main():
    with socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    ) as server:

        server.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        server.bind((HOST, PORT))
        server.listen(16)

        print(f"Listening on {HOST}:{PORT}")

        while True:
            connection, address = server.accept()

            with connection:
                connection.settimeout(5)

                print(f"Connected: {address}")

                try:
                    message = recv_message(connection)

                    print(
                        "Received:",
                        message.decode(
                            "utf-8",
                            errors="replace"
                        )
                    )

                    send_message(
                        connection,
                        b"ACK: " + message if len(message) <= 65531 else b"ACK"
                    )

                except (
                    OSError,
                    EOFError,
                    ValueError
                ) as exc:
                    print(f"Connection error: {exc}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nServer stopped.")
