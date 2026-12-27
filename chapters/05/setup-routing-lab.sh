#!/usr/bin/env bash

set -Eeuo pipefail

if [[ $EUID -ne 0 ]]; then
    echo "Run this script with sudo." >&2
    exit 1
fi

namespaces=(ch05-h1 ch05-r1 ch05-r2 ch05-h2)

# Refuse to overwrite existing namespaces.
for ns in "${namespaces[@]}"; do
    if ip netns list | awk '{print $1}' | grep -Fxq "$ns"; then
        echo "Namespace already exists: $ns" >&2
        exit 1
    fi
done

created=()

cleanup_on_error() {
    for ns in "${created[@]}"; do
        ip netns del "$ns" 2>/dev/null || true
    done
}

trap cleanup_on_error ERR

# Create isolated network stacks.
for ns in "${namespaces[@]}"; do
    ip netns add "$ns"
    created+=("$ns")
    ip -n "$ns" link set lo up
done

# Create virtual links directly in namespaces.
ip link add h1eth netns ch05-h1 type veth \
    peer name r1lan netns ch05-r1

ip link add r1wan netns ch05-r1 type veth \
    peer name r2wan netns ch05-r2

ip link add r2lan netns ch05-r2 type veth \
    peer name h2eth netns ch05-h2

configure_interface() {
    local ns="$1"
    local iface="$2"
    local address="$3"

    ip -n "$ns" addr add "$address" dev "$iface"
    ip -n "$ns" link set "$iface" up
}

configure_interface ch05-h1 h1eth 192.168.10.10/24
configure_interface ch05-r1 r1lan 192.168.10.1/24
configure_interface ch05-r1 r1wan 10.0.12.1/30
configure_interface ch05-r2 r2wan 10.0.12.2/30
configure_interface ch05-r2 r2lan 192.168.20.1/24
configure_interface ch05-h2 h2eth 192.168.20.10/24

# Enable forwarding only inside router namespaces.
for ns in ch05-r1 ch05-r2; do
    ip netns exec "$ns" \
        sysctl -qw net.ipv4.ip_forward=1
done

# Configure host default routes.
ip -n ch05-h1 route add default via 192.168.10.1
ip -n ch05-h2 route add default via 192.168.20.1

# Configure remote-network routes.
ip -n ch05-r1 route add 192.168.20.0/24 \
    via 10.0.12.2

ip -n ch05-r2 route add 192.168.10.0/24 \
    via 10.0.12.1

# Verify end-to-end connectivity.
ip netns exec ch05-h1 ping -c 3 192.168.20.10

trap - ERR

echo "Routing laboratory created successfully."
