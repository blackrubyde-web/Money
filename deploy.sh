#!/usr/bin/env bash
# Deploy a folder to a Cloudflare Pages project via direct multipart upload.
# Usage: ./deploy.sh [folder] [project]   (default: site physikgames)
# Glimm: ./deploy.sh livestream glimm-live
# Needs Cloudflare API auth (CF_API_TOKEN env, or an auth-injecting proxy).
set -euo pipefail
ACCOUNT=${CF_ACCOUNT_ID:-cb9e816b97cf31744aa916faaf2f7614}
DIR=${1:-site}; PROJECT=${2:-physikgames}
cd "$(dirname "$0")/$DIR"
args=(); manifest="{"
while IFS= read -r f; do
  p="/${f#./}"; h=$(md5sum "$f" | cut -d' ' -f1)
  manifest+="\"$p\":\"$h\","; args+=(-F "$h=@$f")
done < <(find . -type f)
manifest="${manifest%,}}"
auth=(); [ -n "${CF_API_TOKEN:-}" ] && auth=(-H "Authorization: Bearer $CF_API_TOKEN")
curl -s "${auth[@]}" -X POST "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/pages/projects/$PROJECT/deployments" \
  --form-string "manifest=$manifest" "${args[@]}" | grep -o '"url": *"[^"]*"' | head -1
