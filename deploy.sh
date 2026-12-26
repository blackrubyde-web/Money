#!/usr/bin/env bash
# Deploy ./site to Cloudflare Pages project "physikgames" via direct multipart upload.
# Needs Cloudflare API auth (CF_API_TOKEN env, or an auth-injecting proxy).
set -euo pipefail
ACCOUNT=${CF_ACCOUNT_ID:-cb9e816b97cf31744aa916faaf2f7614}
cd "$(dirname "$0")/site"
args=(); manifest="{"
while IFS= read -r f; do
  p="/${f#./}"; h=$(md5sum "$f" | cut -d' ' -f1)
  manifest+="\"$p\":\"$h\","; args+=(-F "$h=@$f")
done < <(find . -type f)
manifest="${manifest%,}}"
auth=(); [ -n "${CF_API_TOKEN:-}" ] && auth=(-H "Authorization: Bearer $CF_API_TOKEN")
curl -s "${auth[@]}" -X POST "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/pages/projects/physikgames/deployments" \
  --form-string "manifest=$manifest" "${args[@]}" | grep -o '"url": *"[^"]*"' | head -1
