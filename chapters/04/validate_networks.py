from ipaddress import ip_network
from itertools import combinations

networks = [
    ip_network("10.0.0.0/24"),
    ip_network("10.0.0.128/25"),
    ip_network("10.0.1.0/24")
]

for a, b in combinations(networks, 2):
    if a.version == b.version and a.overlaps(b):
        print(f"OVERLAP: {a} and {b}")
