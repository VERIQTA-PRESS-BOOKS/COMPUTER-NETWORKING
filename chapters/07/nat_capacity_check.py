import argparse
import json
import sys

from datetime import datetime, timezone
from pathlib import Path


BASE = Path("/proc/sys/net/netfilter")


def read_counter(name):
    return int(
        (BASE / name).read_text().strip()
    )


def main():
    parser = argparse.ArgumentParser(
        description="Monitor conntrack capacity"
    )

    parser.add_argument(
        "--warning",
        type=float,
        default=80.0
    )

    parser.add_argument(
        "--critical",
        type=float,
        default=95.0
    )

    args = parser.parse_args()

    if not 0 < args.warning < args.critical <= 100:
        parser.error(
            "Require 0 < warning < critical <= 100"
        )

    result = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "component": "linux_conntrack",
    }

    try:
        current = read_counter(
            "nf_conntrack_count"
        )

        maximum = read_counter(
            "nf_conntrack_max"
        )

        if maximum <= 0:
            raise ValueError(
                "Invalid maximum capacity"
            )

        utilization = current / maximum * 100

        result.update({
            "active_entries": current,
            "maximum_entries": maximum,
            "remaining_entries": max(
                0, maximum - current
            ),
            "utilization_percent": round(
                utilization, 2
            ),
        })

        if utilization >= args.critical:
            result["status"] = "CRITICAL"
            exit_code = 2

        elif utilization >= args.warning:
            result["status"] = "WARNING"
            exit_code = 1

        else:
            result["status"] = "OK"
            exit_code = 0

    except (OSError, ValueError) as exc:
        result["status"] = "UNKNOWN"
        result["error"] = str(exc)
        exit_code = 3

    print(json.dumps(result))

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
