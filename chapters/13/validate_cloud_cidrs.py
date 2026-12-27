import argparse
import ipaddress
import itertools
import json
import sys


def load_networks(filename):
    with open(filename, encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError(
            "Expected a mapping of network names to CIDRs"
        )

    return {
        name: ipaddress.ip_network(cidr, strict=True)
        for name, cidr in data.items()
    }


def find_overlaps(networks):
    conflicts = []

    for (name_a, net_a), (name_b, net_b) in (
        itertools.combinations(networks.items(), 2)
    ):
        if net_a.version != net_b.version:
            continue

        if net_a.overlaps(net_b):
            conflicts.append(
                (name_a, net_a, name_b, net_b)
            )

    return conflicts


def main():
    parser = argparse.ArgumentParser(
        description="Validate cloud network allocations"
    )
    parser.add_argument("filename")
    args = parser.parse_args()

    try:
        networks = load_networks(args.filename)
        conflicts = find_overlaps(networks)
    except (OSError, ValueError, TypeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    for name, network in networks.items():
        print(f"NETWORK {name}: {network}")

    if conflicts:
        for name_a, net_a, name_b, net_b in conflicts:
            print(
                f"CONFLICT: {name_a} ({net_a}) "
                f"overlaps {name_b} ({net_b})"
            )
        return 1

    print("PASS: No overlapping allocations")
    return 0


if __name__ == "__main__":
    sys.exit(main())
