#!/usr/bin/env bash
set -euo pipefail

if (( EUID != 0 )); then
    printf 'Run this helper with sudo on the lab VM.\n' >&2
    exit 1
fi

chapter_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
zone_dir=$(mktemp -d /var/cache/bind/book-dns.XXXXXX)
config="/etc/bind/${zone_dir##*/}.conf"
pid=
cleanup() {
    if [[ -n "$pid" ]]; then
        kill "$pid" 2>/dev/null || true
        wait "$pid" 2>/dev/null || true
    fi
    rm -f -- "$config"
    rm -rf -- "$zone_dir"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

install -m 0644 "$chapter_dir/db.lab.test" "$zone_dir/db.lab.test"
sed "s|directory \"\.\";|directory \"$zone_dir\";|" "$chapter_dir/named.conf" > "$config"
chmod 0644 "$config"
chown bind:bind "$zone_dir"
named-checkconf "$config"
named-checkzone lab.test "$zone_dir/db.lab.test"

named -g -u bind -c "$config" &
pid=$!
wait "$pid"
