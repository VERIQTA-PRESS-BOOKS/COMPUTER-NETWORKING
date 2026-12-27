import argparse
import json
import sys

from pathlib import Path

def compare(desired, observed, path=""):
    differences = []

    if isinstance(desired, dict):
        if not isinstance(observed, dict):
            return [{
                "path": path or "/",
                "expected": desired,
                "observed": observed,
            }]

        for key, expected in desired.items():
            child = f"{path}/{key}"

            if key not in observed:
                differences.append({
                    "path": child,
                    "expected": expected,
                    "status": "missing",
                })
            else:
                differences.extend(
                    compare(
                        expected,
                        observed[key],
                        child,
                    )
                )

    elif (
        type(desired) is not type(observed)
        or desired != observed
    ):
        differences.append({
            "path": path or "/",
            "expected": desired,
            "observed": observed,
        })

    return differences

def load_json(filename):
    return json.loads(
        Path(filename).read_text(encoding="utf-8")
    )

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("desired")
    parser.add_argument("observed")

    args = parser.parse_args()

    try:
        desired = load_json(args.desired)
        observed = load_json(args.observed)

        if not isinstance(desired, dict):
            raise ValueError("Desired state must be an object")

        if not isinstance(observed, dict):
            raise ValueError("Observed state must be an object")

        differences = compare(desired, observed)

    except (OSError, ValueError) as exc:
        parser.exit(2, f"Comparison failed: {exc}\n")

    if not differences:
        print("No managed-field drift detected")
        return 0

    print(
        json.dumps(
            {
                "status": "drift_detected",
                "differences": differences,
            },
            indent=2,
        )
    )

    return 1

if __name__ == "__main__":
    sys.exit(main())
