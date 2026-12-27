from dataclasses import dataclass
from ipaddress import ip_address, ip_network
import sys

@dataclass(frozen=True)
class Route:
    prefix: str
    next_hop: str
    metric: int

ROUTES = [
    Route("0.0.0.0/0", "192.168.10.1", 10),
    Route("10.0.0.0/8", "192.168.10.2", 20),
    Route("10.20.0.0/16", "192.168.10.3", 50),
    Route("10.20.5.0/24", "192.168.10.4", 100),
    Route("10.20.5.40/32", "192.168.10.5", 200),
]

def lookup(destination, routes):
    address = ip_address(destination)
    matches = []

    for route in routes:
        network = ip_network(route.prefix)

        if address.version != network.version:
            continue

        if address in network:
            matches.append((network.prefixlen, route))

    if not matches:
        return None

    matches.sort(
        key=lambda item: (-item[0], item[1].metric)
    )

    return matches[0][1]

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 route_lookup.py IP_ADDRESS")
        return 1

    try:
        destination = sys.argv[1]
        selected = lookup(destination, ROUTES)

    except ValueError as exc:
        print(f"Invalid address or prefix: {exc}")
        return 1

    if selected is None:
        print("No matching route.")
        return 2

    print(f"Destination: {destination}")
    print(f"Matched prefix: {selected.prefix}")
    print(f"Next hop: {selected.next_hop}")
    print(f"Metric: {selected.metric}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
