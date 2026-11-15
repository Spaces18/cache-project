#!/bin/bash
set -euo pipefail


BACKEND_UID=$(id -u backend-api)


if nft list table inet cache_lab >/dev/null 2>&1; then
    nft delete table inet cache_lab
fi

nft -f - <<EOF
table inet cache_lab {

    chain input {
        type filter hook input priority 0; policy accept;
        ip saddr 10.211.55.32 tcp dport 8080 accept
        tcp dport 8080 drop
        iifname != "lo" tcp dport 5432 drop
    }
    chain output {
        type filter hook output priority 0; policy accept;
        meta skuid $BACKEND_UID ct direction reply ct state established accept
        meta skuid $BACKEND_UID ip daddr 127.0.0.1 tcp dport 5432 accept
        meta skuid $BACKEND_UID drop
    }
}
EOF