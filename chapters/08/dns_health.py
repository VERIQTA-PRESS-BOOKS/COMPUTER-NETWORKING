import argparse
import sys
import time

import dns.exception
import dns.resolver

def main():
    parser = argparse.ArgumentParser(
        description="Check DNS resolution health"
    )
    parser.add_argument("name")
    parser.add_argument("--type", default="A")
    parser.add_argument("--server")
    parser.add_argument("--port", type=int, default=53)
    args = parser.parse_args()

    resolver = dns.resolver.Resolver()

    if args.server:
        resolver.nameservers = [args.server]

    resolver.port = args.port
    resolver.timeout = 2.0
    resolver.lifetime = 5.0

    start = time.monotonic()

    try:
        answer = resolver.resolve(
            args.name,
            args.type,
            search=False
        )

        elapsed = (time.monotonic() - start) * 1000

        print("status=SUCCESS")
        print(f"name={args.name}")
        print(f"type={args.type}")
        print(f"latency_ms={elapsed:.2f}")
        print(f"ttl={answer.rrset.ttl}")

        for record in answer:
            print(f"answer={record.to_text()}")

        return 0

    except dns.resolver.NXDOMAIN:
        print("status=FAILURE reason=NXDOMAIN")

    except dns.resolver.NoAnswer:
        print("status=FAILURE reason=NOANSWER")

    except dns.resolver.NoNameservers:
        print("status=FAILURE reason=NO_USABLE_NAMESERVERS")

    except dns.exception.Timeout:
        print("status=FAILURE reason=TIMEOUT")

    except (dns.exception.DNSException, ValueError) as exc:
        print(f"status=FAILURE reason={exc}")

    return 1


if __name__ == "__main__":
    sys.exit(main())
