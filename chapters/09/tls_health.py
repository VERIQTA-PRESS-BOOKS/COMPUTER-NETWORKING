import argparse
import socket
import ssl
import sys
from datetime import datetime, timezone


def inspect_tls(host, port, cafile, timeout):
    context = ssl.create_default_context()

    context.minimum_version = (
        ssl.TLSVersion.TLSv1_2
    )

    if cafile:
        context.load_verify_locations(
            cafile=cafile
        )

    with socket.create_connection(
        (host, port),
        timeout=timeout
    ) as connection:

        with context.wrap_socket(
            connection,
            server_hostname=host
        ) as secure_socket:

            certificate = secure_socket.getpeercert()

            expires_at = datetime.fromtimestamp(
                ssl.cert_time_to_seconds(
                    certificate["notAfter"]
                ),
                tz=timezone.utc
            )

            now = datetime.now(timezone.utc)
            remaining = expires_at - now

            return {
                "host": host,
                "port": port,
                "version": secure_socket.version(),
                "cipher": secure_socket.cipher()[0],
                "expires_at": expires_at.isoformat(),
                "remaining_days": (
                    remaining.total_seconds() / 86400
                )
            }


def main():
    parser = argparse.ArgumentParser(
        description="Verify TLS certificate health"
    )

    parser.add_argument("host")
    parser.add_argument(
        "--port", type=int, default=443
    )
    parser.add_argument("--cafile")
    parser.add_argument(
        "--warning-days", type=float, default=14
    )
    parser.add_argument(
        "--timeout", type=float, default=5
    )

    args = parser.parse_args()

    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535")

    if args.timeout <= 0 or args.warning_days < 0:
        parser.error("Invalid timeout or warning threshold")

    try:
        result = inspect_tls(
            args.host,
            args.port,
            args.cafile,
            args.timeout
        )

        for key, value in result.items():
            if key == "remaining_days":
                print(f"{key}={value:.2f}")
            else:
                print(f"{key}={value}")

        if result["remaining_days"] <= args.warning_days:
            print("status=WARNING certificate_expiring")
            return 1

        print("status=OK")
        return 0

    except ssl.SSLCertVerificationError as exc:
        print(
            f"status=CRITICAL "
            f"reason=certificate_verification_failed "
            f"detail={exc}"
        )

    except ssl.SSLError as exc:
        print(
            f"status=CRITICAL "
            f"reason=tls_error detail={exc}"
        )

    except OSError as exc:
        print(
            f"status=CRITICAL "
            f"reason=connection_error detail={exc}"
        )

    return 2


if __name__ == "__main__":
    sys.exit(main())
