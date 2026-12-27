
import argparse
import time

from collections import Counter
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


parser = argparse.ArgumentParser()

parser.add_argument(
    "--url",
    default="http://127.0.0.1:8080/",
)

parser.add_argument(
    "--requests",
    type=int,
    default=100,
)

args = parser.parse_args()

if not 1 <= args.requests <= 1000:
    parser.error(
        "--requests must be between 1 and 1000"
    )

distribution = Counter()
errors = Counter()

started = time.perf_counter()

for _ in range(args.requests):

    try:

        with urlopen(
            args.url,
            timeout=5,
        ) as response:

            backend = response.headers.get(
                "X-Backend",
                "unknown",
            )

            response.read()

            distribution[backend] += 1

    except HTTPError as error:

        errors[f"HTTP {error.code}"] += 1

    except (URLError, TimeoutError, OSError):

        errors["communication_failure"] += 1


elapsed = time.perf_counter() - started

successful = sum(distribution.values())

print(f"Total attempts: {args.requests}")
print(f"Successful: {successful}")
print(f"Failed: {sum(errors.values())}")
print(f"Duration: {elapsed:.2f}s")

print("\nBackend distribution:")

for backend, count in sorted(
    distribution.items()
):

    percentage = (
        count / successful * 100
        if successful
        else 0
    )

    print(
        f"{backend}: {count} "
        f"({percentage:.2f}%)"
    )

if errors:

    print("\nErrors:")

    for error, count in errors.items():

        print(f"{error}: {count}")
