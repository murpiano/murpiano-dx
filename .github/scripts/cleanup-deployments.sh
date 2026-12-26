#!/usr/bin/env bash
set -euo pipefail
repo="${GITHUB_REPOSITORY:?}"
sha="${GITHUB_SHA:?}"
records=$(gh api "repos/$repo/deployments" -X GET -f environment=github-pages --paginate --slurp)
current=$(python3 -c 'import json,sys; items=[x for page in json.load(sys.stdin) for x in page if x["sha"]==sys.argv[1]]; print(max((x["id"] for x in items), default=""))' "$sha" <<< "$records")
[ -n "$current" ] || { echo 'No deployment found for the published revision.' >&2; exit 1; }
state=$(gh api "repos/$repo/deployments/$current/statuses" --jq '.[0].state')
[ "$state" = success ] || { echo 'Current deployment is not successful; retaining all records.' >&2; exit 1; }
while read -r id; do
  [ "$id" = "$current" ] && continue
  gh api "repos/$repo/deployments/$id/statuses" -X POST -f state=inactive > /dev/null
  gh api "repos/$repo/deployments/$id" -X DELETE
done < <(python3 -c 'import json,sys; print("\n".join(str(x["id"]) for page in json.load(sys.stdin) for x in page))' <<< "$records")
