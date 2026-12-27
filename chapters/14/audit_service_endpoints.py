import argparse
import json
import subprocess
import sys
from collections import defaultdict


def kubectl_json(resource, namespace):
    command = [
        "kubectl",
        "get",
        resource,
        "-n",
        namespace,
        "-o",
        "json",
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )

    return json.loads(result.stdout)


def collect_ready_endpoints(slices):
    ready = defaultdict(set)

    for item in slices.get("items", []):
        labels = item["metadata"].get(
            "labels", {}
        )

        service = labels.get(
            "kubernetes.io/service-name"
        )

        if not service:
            continue

        for endpoint in item.get(
            "endpoints", []
        ):
            conditions = endpoint.get(
                "conditions", {}
            )

            if conditions.get(
                "ready", True
            ) is False:
                continue

            if conditions.get(
                "terminating", False
            ):
                continue

            for address in endpoint.get(
                "addresses", []
            ):
                ready[service].add(address)

    return ready


def audit(namespace):
    services = kubectl_json(
        "services", namespace
    )

    slices = kubectl_json(
        "endpointslices", namespace
    )

    ready = collect_ready_endpoints(slices)
    warnings = 0

    for service in services.get(
        "items", []
    ):
        name = service["metadata"]["name"]
        spec = service.get("spec", {})

        if spec.get("type") == "ExternalName":
            print(
                f"SKIP {name}: ExternalName"
            )
            continue

        if not spec.get("selector"):
            print(
                f"SKIP {name}: no selector"
            )
            continue

        count = len(ready.get(name, set()))

        if count == 0:
            warnings += 1
            print(
                f"WARN {namespace}/{name}: "
                "no ready endpoint addresses"
            )
        else:
            print(
                f"INFO {namespace}/{name}: "
                f"ready_addresses={count}"
            )

    return 1 if warnings else 0


def main():
    parser = argparse.ArgumentParser(
        description="Audit Service endpoints"
    )

    parser.add_argument(
        "-n",
        "--namespace",
        default="default",
    )

    args = parser.parse_args()

    try:
        return audit(args.namespace)

    except subprocess.CalledProcessError as exc:
        print(
            f"ERROR: {exc.stderr.strip()}",
            file=sys.stderr,
        )

    except (
        OSError,
        subprocess.TimeoutExpired,
        json.JSONDecodeError,
    ) as exc:
        print(
            f"ERROR: {exc}",
            file=sys.stderr,
        )

    return 2


if __name__ == "__main__":
    sys.exit(main())
