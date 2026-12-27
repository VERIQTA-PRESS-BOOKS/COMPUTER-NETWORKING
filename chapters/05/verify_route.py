import ipaddress
import json
import subprocess
import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: verify_route.py DESTINATION INTERFACE")
        return 1

    try:
        destination = str(ipaddress.ip_address(sys.argv[1]))
    except ValueError:
        print("ERROR: Invalid destination address.")
        return 1

    expected_interface = sys.argv[2]

    try:
        result = subprocess.run(
            ["ip", "-j", "route", "get", destination],
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )

        routes = json.loads(result.stdout)

        if not routes:
            print("ERROR: No routing decision returned.")
            return 2

        route = routes[0]

    except (
        subprocess.SubprocessError,
        OSError,
        json.JSONDecodeError,
    ) as exc:
        print(f"ERROR: Route lookup failed: {exc}")
        return 2

    actual_interface = route.get("dev")
    gateway = route.get("gateway", "direct")

    print(f"Destination: {destination}")
    print(f"Interface: {actual_interface}")
    print(f"Next hop: {gateway}")

    if actual_interface != expected_interface:
        print("FAIL: Unexpected outgoing interface.")
        return 3

    print("PASS: Expected outgoing interface selected.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
