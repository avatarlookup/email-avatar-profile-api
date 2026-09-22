#!/usr/bin/env bash
set -euo pipefail
: "${AVATARLOOKUP_API_KEY:?Set AVATARLOOKUP_API_KEY}"
curl -fsS -X POST 'https://avatarlookup.com/api/v1/check' -H "X-API-Key: $AVATARLOOKUP_API_KEY" -H 'Content-Type: application/json' -d '{"service_type":"email_avatar_profile","identifier":"alex.kim@gmail.com"}'
