#!/usr/bin/env python3
"""Display Linux network interface information."""

import json
import subprocess
import sys

def main():
    try:
        result = subprocess.run(
            ["ip", "-j", "link"],
            capture_output=True,
            text=True,
            check=True
        )
        interfaces = json.loads(result.stdout)

    except (OSError, ValueError,
            subprocess.CalledProcessError) as exc:
        print(f"Inspection failed: {exc}",
              file=sys.stderr)
        return 1

    for iface in interfaces:
        name = iface.get("ifname", "unknown")
        mac = iface.get("address", "N/A")
        state = iface.get("operstate", "N/A")
        mtu = iface.get("mtu", "N/A")

        print(f"{name}: {state}")
        print(f"  MAC: {mac}")
        print(f"  MTU: {mtu}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
