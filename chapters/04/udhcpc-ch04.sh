#!/usr/bin/env sh
set -eu

# This hook is only for the book's isolated /24 DHCP lab.
[ "${interface:-}" = ch04-va ] || exit 1

case "$1" in
    bound|renew)
        ip -4 addr replace "${ip:?Missing leased address}/24" dev "$interface"
        ;;
    deconfig)
        ip -4 addr flush dev "$interface"
        ;;
esac
