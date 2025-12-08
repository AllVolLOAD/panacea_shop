#!/usr/bin/env bash
set -euo pipefail

branch="${1:-front}"
output="${2:-${branch}.bundle}"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "This script must be run inside a git repository." >&2
  exit 1
fi

if ! git show-ref --verify --quiet "refs/heads/${branch}"; then
  echo "Branch '${branch}' does not exist locally. Provide an existing branch." >&2
  exit 1
fi

echo "Creating bundle for branch '${branch}' -> ${output}" >&2
git fetch --all --prune
# Bundle everything reachable from the branch (all commits + tags reachable from it).
git bundle create "${output}" "${branch}"

echo "Bundle created: ${output}" >&2
echo "To import elsewhere:" >&2
echo "  git clone <repo-url>" >&2
echo "  git bundle unbundle ${output}" >&2
echo "  git checkout ${branch}" >&2
