#!/usr/bin/env bash

set -u

FAILED=0

for PORT in 9001 9002 9003; do

    URL="http://127.0.0.1:${PORT}/health"

    if STATUS=$(curl \
        --silent \
        --show-error \
        --output /dev/null \
        --connect-timeout 2 \
        --max-time 3 \
        --write-out '%{http_code}' \
        "$URL"); then

        if [[ "$STATUS" == "200" ]]; then

            printf 'UP port=%s status=%s\n' \
                "$PORT" "$STATUS"

        else

            printf 'DOWN port=%s status=%s\n' \
                "$PORT" "$STATUS"

            FAILED=1

        fi

    else

        printf 'DOWN port=%s transport_error\n' \
            "$PORT"

        FAILED=1

    fi

done

exit "$FAILED"
