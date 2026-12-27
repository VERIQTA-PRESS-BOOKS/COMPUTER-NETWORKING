import argparse
import json
import math
import time

from pathlib import Path

NETWORK_PATH = Path("/sys/class/net")

def read_counters(interface):
    if interface not in {
        item.name for item in NETWORK_PATH.iterdir()
    }:
        raise ValueError("Unknown network interface")

    base = NETWORK_PATH / interface / "statistics"

    return {
        name: int((base / name).read_text().strip())
        for name in (
            "rx_bytes",
            "tx_bytes",
            "rx_errors",
            "tx_errors",
            "rx_dropped",
            "tx_dropped",
        )
    }

def calculate_rates(before, after, elapsed):
    if elapsed <= 0:
        raise ValueError("Invalid sampling duration")

    differences = {
        name: after[name] - before[name]
        for name in before
    }

    if any(value < 0 for value in differences.values()):
        raise RuntimeError(
            "Counter reset or rollover detected"
        )

    return {
        "rx_mbps": differences["rx_bytes"] * 8
        / elapsed / 1_000_000,

        "tx_mbps": differences["tx_bytes"] * 8
        / elapsed / 1_000_000,

        "rx_errors_per_second":
            differences["rx_errors"] / elapsed,

        "tx_errors_per_second":
            differences["tx_errors"] / elapsed,

        "rx_drops_per_second":
            differences["rx_dropped"] / elapsed,

        "tx_drops_per_second":
            differences["tx_dropped"] / elapsed,
    }

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("interface")

    parser.add_argument(
        "--interval",
        type=float,
        default=5,
    )

    args = parser.parse_args()

    if (
        not math.isfinite(args.interval)
        or not 0 < args.interval <= 300
    ):
        parser.error(
            "Interval must be greater than 0 "
            "and no more than 300 seconds"
        )

    try:
        before = read_counters(args.interface)
        started = time.monotonic()

        time.sleep(args.interval)

        after = read_counters(args.interface)
        elapsed = time.monotonic() - started

        rates = calculate_rates(
            before, after, elapsed
        )

        result = {
            "interface": args.interface,
            "sample_seconds": round(elapsed, 3),
            **{
                key: round(value, 3)
                for key, value in rates.items()
            },
        }

        print(json.dumps(result, indent=2))

    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Monitoring failed: {exc}\n")

if __name__ == "__main__":
    main()
