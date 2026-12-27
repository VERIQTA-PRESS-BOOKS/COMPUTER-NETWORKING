import ipaddress
import math

def ipv4_subnet(address):
    """Return IPv4 subnet properties."""
    net = ipaddress.IPv4Network(address, strict=False)

    if net.prefixlen == 0:
        hosts = None
    elif net.prefixlen >= 31:
        hosts = net.num_addresses
    else:
        hosts = net.num_addresses - 2

    return {
        "network": str(net),
        "netmask": str(net.netmask),
        "wildcard": str(net.hostmask),
        "total_addresses": net.num_addresses,
        "conventional_hosts": hosts,
    }

def required_ipv4_prefix(hosts):
    """Size a conventional IPv4 broadcast subnet."""
    if not isinstance(hosts, int) or not 1 <= hosts <= 2**31 - 2:
        raise ValueError("Invalid host requirement")

    host_bits = max(2, (hosts + 1).bit_length())
    return 32 - host_bits

def child_prefix_count(parent, child, bits=32):
    if not 0 <= parent <= child <= bits:
        raise ValueError("Invalid prefix lengths")

    return 2 ** (child - parent)

def transfer_seconds(data_bytes, rate_bps):
    if data_bytes < 0 or rate_bps <= 0:
        raise ValueError("Invalid data size or rate")

    return data_bytes * 8 / rate_bps

def bandwidth_delay_product(rate_bps, rtt_ms):
    if rate_bps <= 0 or rtt_ms < 0:
        raise ValueError("Invalid bandwidth or RTT")

    return rate_bps * (rtt_ms / 1000) / 8

def window_throughput(window_bytes, rtt_ms):
    if window_bytes < 0 or rtt_ms <= 0:
        raise ValueError("Invalid window or RTT")

    return window_bytes * 8 / (rtt_ms / 1000)

def link_utilization(traffic_bps, capacity_bps):
    if traffic_bps < 0 or capacity_bps <= 0:
        raise ValueError("Invalid traffic or capacity")

    return traffic_bps / capacity_bps * 100

def packet_loss(sent, received):
    if sent <= 0 or not 0 <= received <= sent:
        raise ValueError("Invalid packet counts")

    return (sent - received) / sent * 100

def required_capacity(demand, target_utilization):
    if demand < 0 or not 0 < target_utilization <= 1:
        raise ValueError("Invalid capacity parameters")

    return demand / target_utilization

def required_instances(
    demand,
    instance_capacity,
    target_utilization=0.75,
    failure_reserve=1,
):
    if instance_capacity <= 0:
        raise ValueError("Capacity must be positive")

    if not isinstance(failure_reserve, int) or failure_reserve < 0:
        raise ValueError("Invalid failure reserve")

    capacity = required_capacity(
        demand,
        target_utilization,
    )

    return (
        math.ceil(capacity / instance_capacity)
        + failure_reserve
    )

def average_concurrency(request_rate, duration_ms):
    if request_rate < 0 or duration_ms < 0:
        raise ValueError("Invalid concurrency parameters")

    return request_rate * duration_ms / 1000

def downtime_allowance(availability, days):
    if not 0 <= availability <= 1 or days < 0:
        raise ValueError("Invalid availability or period")

    return days * 86400 * (1 - availability)

def daily_log_volume(events_per_second, event_bytes):
    if events_per_second < 0 or event_bytes < 0:
        raise ValueError("Invalid event parameters")

    return events_per_second * event_bytes * 86400

def full_mesh_links(nodes):
    if not isinstance(nodes, int) or nodes < 0:
        raise ValueError("Invalid node count")

    return nodes * (nodes - 1) // 2

def nearest_rank_percentile(values, percentile):
    if not values or not 0 < percentile <= 100:
        raise ValueError("Invalid percentile input")

    ordered = sorted(values)
    rank = math.ceil(percentile / 100 * len(ordered))

    return ordered[rank - 1]

if __name__ == "__main__":
    print("IPv4:", ipv4_subnet("192.168.10.75/26"))
    print("500 hosts:", required_ipv4_prefix(500))

    print(
        "IPv6 /64 networks:",
        child_prefix_count(48, 64, bits=128),
    )

    print(
        "BDP (bytes):",
        bandwidth_delay_product(1e9, 80),
    )

    print(
        "Required instances:",
        required_instances(12000, 3000),
    )

    print(
        "Concurrency:",
        average_concurrency(2000, 250),
    )

    print(
        "Daily logs (GB):",
        daily_log_volume(10000, 480) / 1e9,
    )

    print("Full-mesh links:", full_mesh_links(10))
