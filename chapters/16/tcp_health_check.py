import argparse
import json
import socket
import time

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def check_target(target):
    started = time.monotonic()

    result = {
        "name": target["name"],
        "host": target["host"],
        "port": target["port"],
    }

    try:
        with socket.create_connection(
            (target["host"], target["port"]),
            timeout=2,
        ):
            elapsed = time.monotonic() - started

            result["status"] = "connected"
            result["elapsed_ms"] = round(
                elapsed * 1000, 2
            )

    except socket.gaierror as exc:
        result["status"] = "resolution_error"
        result["detail"] = str(exc)

    except ConnectionRefusedError:
        result["status"] = "connection_refused"

    except TimeoutError:
        result["status"] = "timeout"

    except OSError as exc:
        result["status"] = "connection_error"
        result["detail"] = str(exc)

    return result

def validate_targets(targets):
    if not isinstance(targets, list):
        raise ValueError("Expected a list of targets")

    if not 1 <= len(targets) <= 100:
        raise ValueError("Expected 1 to 100 targets")

    for target in targets:
        if not isinstance(target, dict):
            raise ValueError("Invalid target")

        if not all(
            isinstance(target.get(key), str)
            and target[key].strip()
            for key in ("name", "host")
        ):
            raise ValueError("Invalid target name or host")

        port = target.get("port")

        if type(port) is not int or not 1 <= port <= 65535:
            raise ValueError("Invalid TCP port")

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("targets")

    args = parser.parse_args()

    try:
        targets = json.loads(
            Path(args.targets).read_text(
                encoding="utf-8"
            )
        )

        validate_targets(targets)

    except (OSError, ValueError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")

    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(
            pool.map(check_target, targets)
        )

    print(json.dumps(results, indent=2))

    return int(
        any(
            item["status"] != "connected"
            for item in results
        )
    )

if __name__ == "__main__":
    raise SystemExit(main())
