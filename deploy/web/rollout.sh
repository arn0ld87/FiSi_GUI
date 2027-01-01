#!/usr/bin/env bash
# Installed separately on the host. A merge must not replace the running updater.
set -euo pipefail
cd "$HOME/fisi-web"
exec 9>.rollout.lock
flock -n 9 || exit 0
export GIT_TERMINAL_PROMPT=0
repo=arn0ld87/FiSi_GUI
git -C src fetch --quiet origin refs/heads/main
target=$(git -C src rev-parse FETCH_HEAD)
tag=${target:0:12}
previous=$(docker inspect --format '{{.Config.Image}}' fisi-web)
[[ "$previous" != "fisi-web:$tag" ]] || exit 0
if [[ -f .failed-rollout && $(<.failed-rollout) == "$target" ]]; then
  echo "Deployment blocked after failed health check: $tag" >&2
  exit 1
fi
[[ "$previous" =~ ^fisi-web:[0-9a-f]{12}$ ]] || { echo "Unexpected image: $previous" >&2; exit 1; }
[[ $(git -C src branch --show-current) == main && -z $(git -C src status --porcelain) ]] ||
  { echo "Expected a clean checkout of main" >&2; exit 1; }

# Only the repository's own push CI counts, never a PR run or a different SHA.
api="https://api.github.com/repos/$repo/actions/workflows/ci.yml/runs"
status=$(curl -fsS --max-time 30 "$api?branch=main&event=push&head_sha=$target&per_page=1" |
  jq -r --arg sha "$target" '.workflow_runs[0] | select(.head_sha == $sha and .head_branch == "main" and .event == "push") | .conclusion // .status')
if [[ "$status" != success ]]; then
  echo "Waiting for CI on $tag (${status:-no run})"
  exit 0
fi

git -C src merge --ff-only "$target"
[[ $(git -C src rev-parse HEAD) == "$target" ]] || exit 1
export DEPLOY_SHA="$tag"
docker compose build fisi-web
# A newer merge may have arrived during the build.
git -C src fetch --quiet origin refs/heads/main
[[ $(git -C src rev-parse FETCH_HEAD) == "$target" ]] || { echo "Superseded: $tag"; exit 0; }

start() {
  DEPLOY_SHA="$1" docker compose up -d --no-build --wait --wait-timeout 120 fisi-web
}
verify() {
  local asset expected actual
  for asset in index.html style.css app.js; do
    expected=$(docker exec fisi-web sha256sum "/usr/share/nginx/html/$asset" | cut -d' ' -f1) || return 1
    actual=$(curl -fsS --max-time 30 "https://fisi.alex-schneider.dev/$asset" | sha256sum | cut -d' ' -f1) || return 1
    [[ "$actual" == "$expected" ]] || return 1
  done
}
if start "$tag"; then
  for delay in 0 5 15; do
    sleep "$delay"
    if verify; then echo "Live: $tag"; exit 0; fi
  done
fi
echo "Deployment failed, restoring $previous" >&2
start "${previous#fisi-web:}"
echo "$target" > .failed-rollout
exit 1
