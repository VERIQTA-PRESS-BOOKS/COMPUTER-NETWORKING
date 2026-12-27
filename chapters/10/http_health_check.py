
import sys
import time
import socket
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

url = (
    sys.argv[1]
    if len(sys.argv) > 1
    else "http://127.0.0.1:8080/health"
)

started = time.perf_counter()

try:
    with urlopen(url, timeout=5) as response:
        status = response.status
        response.read()

    elapsed = (
        time.perf_counter() - started
    ) * 1000

    print(
        f"status={status} "
        f"duration_ms={elapsed:.2f}"
    )

    sys.exit(0 if 200 <= status < 300 else 1)

except HTTPError as error:
    elapsed = (
        time.perf_counter() - started
    ) * 1000

    print(
        f"http_error={error.code} "
        f"duration_ms={elapsed:.2f}"
    )

    sys.exit(1)

except (URLError, TimeoutError, socket.timeout) as error:
    print(f"communication_error={error}")
    sys.exit(2)
