#!/usr/bin/env python3
# IPv4 and IPv6 subnet inspection

import ipaddress
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: subnet_calculator.py CIDR")
        return 1

    try:
        net = ipaddress.ip_network(
            sys.argv[1], strict=False
        )
    except ValueError as exc:
        print(f"Invalid network: {exc}")
        return 1

    print(f"Network: {net}")
    print(f"IP version: {net.version}")
    print(f"Prefix: /{net.prefixlen}")
    print(f"Addresses: {net.num_addresses:,}")

    if net.version == 4:
        print(f"Mask: {net.netmask}")
        if net.prefixlen <= 30:
            print(f"Broadcast: {net.broadcast_address}")
            print(f"Usable: {net.num_addresses - 2}")
            first = net.network_address + 1
            last = net.broadcast_address - 1
        else:
            first = net.network_address
            last = net.broadcast_address
        print(f"First: {first}")
        print(f"Last: {last}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
