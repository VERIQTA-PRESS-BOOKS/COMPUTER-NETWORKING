import math
import statistics


def percentile_nearest_rank(values, percentile):
    if not values:
        raise ValueError("No measurements supplied")

    if not 0 < percentile <= 100:
        raise ValueError("Invalid percentile")

    ordered = sorted(values)

    rank = math.ceil(
        percentile / 100 * len(ordered)
    )

    return ordered[rank - 1]


# Synthetic measurements in milliseconds.
# These are not captured production results.
latencies = (
    [40] * 50
    + [75] * 40
    + [120] * 5
    + [600] * 4
    + [1800]
)

print(f"Samples: {len(latencies)}")
print(f"Mean: {statistics.mean(latencies):.2f} ms")

for p in (50, 90, 95, 99, 99.9):
    result = percentile_nearest_rank(latencies, p)
    print(f"p{p}: {result} ms")
