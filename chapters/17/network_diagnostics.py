import argparse
import json
import socket
import subprocess

from datetime import datetime, timezone
from pathlib import Path

COMMANDS = {
    "interfaces": ["ip", "-j", "addr", "show"],
    "routes": ["ip", "-j", "route", "show"],
    "ipv6_routes": ["ip", "-j", "-6", "route", "show"],
    "neighbors": ["ip", "-j", "neigh", "show"],
    "link_statistics": ["ip", "-j", "-s", "link", "show"],
    "socket_summary": ["ss", "-s"],
    "listeners": ["ss", "-lntu"],
}

def collect_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )

        return {
            "command": command,
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }

    except subprocess.TimeoutExpired:
        return {
            "command": command,
            "error": "command_timeout",
        }

    except OSError as exc:
        return {
            "command": command,
            "error": str(exc),
        }

def collect_report():
    report = {
        "hostname": socket.gethostname(),
        "timestamp_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "diagnostics": {},
    }

    for name, command in COMMANDS.items():
        report["diagnostics"][name] = (
            collect_command(command)
        )

    return report

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--output",
        default="network-report.json",
    )

    args = parser.parse_args()
    report = collect_report()

    try:
        with Path(args.output).open(
            "x", encoding="utf-8"
        ) as destination:
            json.dump(
                report,
                destination,
                indent=2,
            )

    except OSError as exc:
        parser.exit(
            1,
            f"Cannot write report: {exc}\n",
        )

    print(f"Report saved to {args.output}")

    failures = [
        name
        for name, result
        in report["diagnostics"].items()
        if "error" in result
        or result.get("return_code") != 0
    ]

    if failures:
        print(
            "Collection failures:",
            ", ".join(failures),
        )
        return 2

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
