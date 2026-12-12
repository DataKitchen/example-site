#!/usr/bin/env bash
# Copy the pack (org/dockitchen-labs/) to the example-org repo next to this one, commit it there and print the new
# commit. Then pin it in the second workspace: cd team-workspace && dockitchen org update --rev <sha>.
# Usage: tools/sync_example_org.sh [commit message]
set -euo pipefail
cd "$(dirname "$0")/.."
dest=../example-org
msg=${1:-"Sync the pack from example-site"}
[ -d "$dest/.git" ] || { echo "no git repo at $dest; clone DataKitchen/example-org there first" >&2; exit 1; }
origin=$(git -C "$dest" remote get-url origin 2>/dev/null || true)
case "$origin" in
  *DataKitchen/example-org.git|*/example-org) ;;
  *) echo "$dest's origin is '${origin:-none}', not DataKitchen/example-org; clone DataKitchen/example-org there first" >&2
     exit 1 ;;
esac
if [ -n "$(git -C "$dest" status --porcelain)" ]; then
  echo "$dest has uncommitted changes; commit or discard them there first (git -C $dest status)" >&2
  exit 1
fi
rsync -a --delete --exclude .git --exclude LICENSE --exclude .leaks-allow --exclude .github --exclude __pycache__ \
  --exclude .venv --exclude .pytest_cache --exclude uv.lock org/dockitchen-labs/ "$dest/"
cd "$dest"
git add -A
if git diff --cached --quiet; then
  echo "example-org already matches org/dockitchen-labs" >&2
else
  git -c user.name="DocKitchen Labs" -c user.email=labs@example.com commit -q -m "$msg"
fi
git rev-parse HEAD
