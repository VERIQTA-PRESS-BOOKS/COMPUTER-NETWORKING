import argparse
import ipaddress
import json
import socket
import sys
import time

from datetime import datetime, timezone


def main():
    parser = argparse.ArgumentParser(
        description="Check TCP connection establishment"
    )

    parser.add_argument("address")
    parser.add_argument("port", type=int)
    parser.add_argument(
        "--timeout",
        type=float,
        default=3.0
    )

    args = parser.parse_args()

    try:
        address = str(ipaddress.ip_address(args.address))
    except ValueError:
        parser.error("Provide a valid numeric IP address")

    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535")

    if not 0 < args.timeout <= 60:
        parser.error("Timeout must be greater than 0 and at most 60")

    result = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "destination": address,
        "port": args.port,
        "protocol": "TCP",
    }

    started = time.monotonic()

    try:
        with socket.create_connection(
            (address, args.port),
            timeout=args.timeout
        ) as connection:

            result["status"] = "success"
            result["local_endpoint"] = (
                connection.getsockname()
            )

    except OSError as exc:
        result["status"] = "failure"
        result["error"] = str(exc)
        result["errno"] = exc.errno

    result["elapsed_ms"] = round(
        (time.monotonic() - started) * 1000,
        2
    )

    print(json.dumps(result))

    return 0 if result["status"] == "success" else 1


if __name__ == "__main__":
    sys.exit(main())
