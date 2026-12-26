#!/usr/bin/env bash
set -euo pipefail
repo="${GITHUB_REPOSITORY:?}"
sha="${GITHUB_SHA:?}"
records=$(gh api "repos/$repo/deployments" -X GET -f environment=github-pages --paginate --slurp)
current=$(jq -r --arg sha "$sha" '[.[][] | select(.sha == $sha)] | max_by(.id) | .id // empty' <<< "$records")
[ -n "$current" ] || { echo 'No deployment found for the published revision.' >&2; exit 1; }
state=$(gh api "repos/$repo/deployments/$current/statuses" --jq '.[0].state')
[ "$state" = success ] || { echo 'Current deployment is not successful; retaining all records.' >&2; exit 1; }
while read -r id; do
  [ "$id" = "$current" ] && continue
  gh api "repos/$repo/deployments/$id/statuses" -X POST -f state=inactive > /dev/null
  gh api "repos/$repo/deployments/$id" -X DELETE
 done < <(jq -r '.[][] | .id' <<< "$records")
