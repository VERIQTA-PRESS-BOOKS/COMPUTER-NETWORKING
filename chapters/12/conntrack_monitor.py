#!/usr/bin/env python3

import json
import sys
from pathlib import Path

BASE = Path("/proc/sys/net/netfilter")


def read_counter(name):
    return int((BASE / name).read_text().strip())


def main():
    try:
        current = read_counter("nf_conntrack_count")
        maximum = read_counter("nf_conntrack_max")

        if maximum <= 0:
            raise ValueError("Invalid connection table capacity")

        utilization = current / maximum * 100

        if utilization >= 90:
            status = "CRITICAL"
        elif utilization >= 75:
            status = "WARNING"
        else:
            status = "OK"

        result = {
            "current_entries": current,
            "maximum_entries": maximum,
            "utilization_percent": round(utilization, 2),
            "status": status
        }

        print(json.dumps(result, indent=2))

        return {
            "OK": 0,
            "WARNING": 1,
            "CRITICAL": 2
        }[status]

    except (OSError, ValueError) as error:
        print(
            json.dumps({
                "status": "UNKNOWN",
                "error": str(error)
            }),
            file=sys.stderr
        )
        return 3


if __name__ == "__main__":
    sys.exit(main())
