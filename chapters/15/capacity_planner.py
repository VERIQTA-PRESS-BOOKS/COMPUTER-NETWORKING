import math

def calculate_capacity(
    requests_per_second,
    response_bytes,
    latency_ms,
    overhead_percent,
    network_utilization,
    compute_utilization,
    instance_capacity,
    failure_reserve,
):
    numeric_values = (
        requests_per_second,
        response_bytes,
        latency_ms,
        overhead_percent,
        network_utilization,
        compute_utilization,
        instance_capacity,
    )

    if not all(math.isfinite(v) for v in numeric_values):
        raise ValueError("Inputs must be finite")

    if requests_per_second <= 0:
        raise ValueError("Request rate must be positive")

    if response_bytes <= 0:
        raise ValueError("Response size must be positive")

    if latency_ms < 0 or overhead_percent < 0:
        raise ValueError("Invalid latency or overhead")

    if not 0 < network_utilization <= 1:
        raise ValueError("Invalid network utilization")

    if not 0 < compute_utilization <= 1:
        raise ValueError("Invalid compute utilization")

    if instance_capacity <= 0:
        raise ValueError("Invalid instance capacity")

    if type(failure_reserve) is not int or failure_reserve < 0:
        raise ValueError("Failure reserve must be a nonnegative integer")

    payload_bps = (
        requests_per_second * response_bytes * 8
    )

    estimated_bps = (
        payload_bps * (1 + overhead_percent / 100)
    )

    required_network_bps = (
        estimated_bps / network_utilization
    )

    effective_instance_capacity = (
        instance_capacity * compute_utilization
    )

    required_instances = math.ceil(
        requests_per_second / effective_instance_capacity
    )

    total_instances = required_instances + failure_reserve

    surviving_capacity = (
        total_instances - failure_reserve
    ) * instance_capacity

    degraded_utilization = (
        requests_per_second / surviving_capacity * 100
    )

    return {
        "payload_gbps": payload_bps / 1e9,
        "estimated_gbps": estimated_bps / 1e9,
        "required_network_gbps": required_network_bps / 1e9,
        "in_flight_requests": (
            requests_per_second * latency_ms / 1000
        ),
        "required_instances": required_instances,
        "failure_reserve": failure_reserve,
        "total_instances": total_instances,
        "degraded_utilization_percent": degraded_utilization,
    }

if __name__ == "__main__":
    result = calculate_capacity(
        requests_per_second=5000,
        response_bytes=25000,
        latency_ms=200,
        overhead_percent=20,
        network_utilization=0.60,
        compute_utilization=0.70,
        instance_capacity=2000,
        failure_reserve=1,
    )

    for key, value in result.items():
        if isinstance(value, int):
            print(f"{key:32} {value}")
        else:
            print(f"{key:32} {value:.2f}")
