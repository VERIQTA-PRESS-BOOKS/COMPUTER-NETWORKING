import argparse
import math
import statistics
import time

from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen

URL = "http://127.0.0.1:8000/"

def request():
    started = time.perf_counter()

    try:
        with urlopen(URL, timeout=3) as response:
            response.read()

            if response.status != 200:
                return None

        return (time.perf_counter() - started) * 1000

    except (OSError, ValueError):
        return None

def percentile(values, p):
    ordered = sorted(values)
    rank = math.ceil(len(ordered) * p / 100)
    return ordered[rank - 1]

def run_test(total_requests, workers):
    started = time.perf_counter()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(
            pool.map(
                lambda _: request(),
                range(total_requests),
            )
        )

    elapsed = time.perf_counter() - started

    successful = [
        value for value in results
        if value is not None
    ]

    failed = total_requests - len(successful)

    print(f"Requests: {total_requests}")
    print(f"Workers: {workers}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {failed}")
    print(f"Duration: {elapsed:.2f} s")
    print(f"Successful RPS: {len(successful) / elapsed:.2f}")
    print(f"Error rate: {failed / total_requests * 100:.2f}%")

    if successful:
        print(f"Mean: {statistics.mean(successful):.2f} ms")
        print(f"p50: {percentile(successful, 50):.2f} ms")
        print(f"p95: {percentile(successful, 95):.2f} ms")
        print(f"p99: {percentile(successful, 99):.2f} ms")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--requests", type=int, default=100
    )

    parser.add_argument(
        "--workers", type=int, default=5
    )

    args = parser.parse_args()

    if not 1 <= args.requests <= 10000:
        parser.error("Requests must be between 1 and 10000")

    if not 1 <= args.workers <= 50:
        parser.error("Workers must be between 1 and 50")

    run_test(args.requests, args.workers)
