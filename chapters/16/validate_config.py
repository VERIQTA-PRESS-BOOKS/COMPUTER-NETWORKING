import json
import sys

from pathlib import Path

def validate(config):
    if not isinstance(config, dict):
        raise ValueError("Expected configuration object")

    device = config.get("device")

    if not isinstance(device, str) or not device.strip():
        raise ValueError("Missing device name")

    interfaces = config.get("interfaces")

    if not isinstance(interfaces, list):
        raise ValueError("Expected interface list")

    names = set()

    for interface in interfaces:
        if not isinstance(interface, dict):
            raise ValueError("Invalid interface object")

        name = interface.get("name")
        mtu = interface.get("mtu")
        enabled = interface.get("enabled")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid interface name")

        if name in names:
            raise ValueError(
                f"Duplicate interface: {name}"
            )

        names.add(name)

        if type(mtu) is not int or not 1500 <= mtu <= 9216:
            raise ValueError(
                f"{name}: MTU violates laboratory policy"
            )

        if type(enabled) is not bool:
            raise ValueError(
                f"{name}: enabled must be boolean"
            )

    print("Configuration validation passed")

if __name__ == "__main__":
    try:
        configuration = json.loads(
            Path("network.json").read_text(
                encoding="utf-8"
            )
        )

        validate(configuration)

    except (OSError, ValueError) as exc:
        print(
            f"Validation failed: {exc}",
            file=sys.stderr,
        )

        sys.exit(1)
