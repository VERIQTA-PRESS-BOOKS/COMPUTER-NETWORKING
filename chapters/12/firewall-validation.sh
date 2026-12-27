#!/usr/bin/env bash

set -euo pipefail

CONFIG="${1:-}"

if [[ -z "$CONFIG" || ! -f "$CONFIG" ]]; then
    echo "Usage: $0 <nftables-config>" >&2
    exit 1
fi

if ! command -v nft >/dev/null 2>&1; then
    echo "Error: nftables is not installed." >&2
    exit 1
fi

echo "Validating configuration: $CONFIG"

if sudo nft -c -f "$CONFIG"; then
    echo "PASS: Configuration validation succeeded."
else
    echo "FAIL: Configuration validation failed." >&2
    exit 1
fi

echo "No firewall changes were applied."
