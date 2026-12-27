#!/usr/bin/env bash

set -u

url="${1:-http://127.0.0.1:8000/}"
samples=60
interval=5

printf '%s\n' \
  'timestamp,http_code,dns_s,tcp_s,tls_s,ttfb_s,total_s,curl_exit'

for ((i=1; i<=samples; i++)); do
    timestamp="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

    result="$(
        curl --silent \
             --show-error \
             --output /dev/null \
             --connect-timeout 3 \
             --max-time 10 \
             --write-out \
             '%{http_code},%{time_namelookup},%{time_connect},%{time_appconnect},%{time_starttransfer},%{time_total}' \
             "$url"
    )"

    status=$?

    printf '%s,%s,%s\n' \
        "$timestamp" "$result" "$status"

    if (( i < samples )); then
        sleep "$interval"
    fi
done
