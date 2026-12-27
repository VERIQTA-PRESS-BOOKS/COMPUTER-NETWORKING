#!/usr/bin/env bash

set -u

URL="${1:-http://127.0.0.1:8080/health}"

if STATUS=$(curl \
    --silent \
    --show-error \
    --output /dev/null \
    --connect-timeout 2 \
    --max-time 5 \
    --write-out '%{http_code}' \
    "$URL"); then

    case "$STATUS" in
        2??)
            printf 'HEALTHY status=%s\n' "$STATUS"
            exit 0
            ;;
        *)
            printf 'UNHEALTHY status=%s\n' "$STATUS"
            exit 1
            ;;
    esac

else
    printf 'FAILED transport_error\n' >&2
    exit 2
fi
