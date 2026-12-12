#!/usr/bin/env bash
# Record the three example documents from their briefs (tools/briefs/), one commit per action.
#
#   tools/record.sh                          real model calls (about 16); only in /private/tmp/dkl/example-site
#   tools/record.sh --fake tools/fake-answers.json
#                                            the fake backend: a JSON list of canned answers, in call order;
#                                            only in a folder under $TMPDIR (else /tmp)
#
# Run it in a fresh clone of this repo with `dockitchen` (0.0.9 or later) on PATH. It stops before a step that would
# take the model calls past MAX_CALLS, and after any step that did.
set -euo pipefail

MAX_CALLS=25
FAKE=""
if [ "${1:-}" = "--fake" ]; then
  [ -n "${2:-}" ] && [ -f "$2" ] || { echo "usage: tools/record.sh [--fake <responses.json>]" >&2; exit 2; }
  FAKE="$(cd "$(dirname "$2")" && pwd -P)/$(basename "$2")"
elif [ -n "${1:-}" ]; then
  echo "usage: tools/record.sh [--fake <responses.json>]" >&2; exit 2
fi

# Where it may run: the recording folder, or (with --fake) a throwaway folder under $TMPDIR (else /tmp).
HERE="$(pwd -P)"
TMP="$(cd "${TMPDIR:-/tmp}" 2>/dev/null && pwd -P || true)"
if [ "$HERE" = "/private/tmp/dkl/example-site" ]; then
  :
elif [ -n "$FAKE" ] && [ -n "$TMP" ] && case "$HERE/" in "$TMP"/?*) true;; *) false;; esac; then
  :
else
  echo "refused: run this in /private/tmp/dkl/example-site, or with --fake in a folder under \$TMPDIR or /tmp (here: $HERE)" >&2
  exit 2
fi
[ -f dockitchen.workspace.yaml ] && [ -d .git ] || { echo "refused: $HERE is not the example-site repo" >&2; exit 2; }

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/config"
# An empty user config: the workspace is this folder, and nothing in ~/.config/dockitchen (a local pack override,
# another current workspace) can change what is recorded.
export XDG_CONFIG_HOME="$WORK/config"
export DOCKITCHEN_USER=labs DOCKITCHEN_WORKSPACE="$HERE"
unset DOCKITCHEN_REQUESTED_BY        # no "Requested-by" lines and no "(for <name>)" in step files
git config user.name "DocKitchen Labs"
git config user.email "labs@example.com"
echo "using $(dockitchen --version)"
if [ -n "$FAKE" ]; then
  export WRITER_BACKEND=fake WRITER_FAKE_RESPONSES="$WORK/answers.json"
  # A guard: with --fake no command may reach a real model, so `claude` on PATH only refuses.
  mkdir -p "$WORK/bin"
  printf '#!/bin/sh\necho "record.sh --fake: a command tried to call claude" >&2\nexit 97\n' > "$WORK/bin/claude"
  chmod +x "$WORK/bin/claude"
  export PATH="$WORK/bin:$PATH"
else
  unset WRITER_BACKEND WRITER_FAKE_RESPONSES
fi

# Model calls so far: the `call N:` lines of every run's call.md, plus one per meta-review prompt.
count_calls() {
  local n=0 f
  for f in docs/*/build/*/runs/*/call.md; do
    [ -f "$f" ] && n=$(( n + $(grep -c '^call [0-9]*:' "$f" || true) ))
  done
  for f in docs/*/meta/*.prompt.md; do
    [ -f "$f" ] && n=$(( n + 1 ))
  done
  echo "$n"
}
CALLS=$(count_calls)

# Before a step that makes $1 model calls: stop if it would pass MAX_CALLS; with --fake, hand it the next answers.
need() {
  if [ $(( CALLS + $1 )) -gt "$MAX_CALLS" ]; then
    echo "stopped: $CALLS model calls so far, the next step makes $1, the limit is $MAX_CALLS" >&2; exit 1
  fi
  if [ -n "$FAKE" ]; then
    python3 -c 'import json, sys; json.dump(json.load(open(sys.argv[1]))[int(sys.argv[2]):], open(sys.argv[3], "w"))' \
      "$FAKE" "$CALLS" "$WRITER_FAKE_RESPONSES"
  fi
}
# After it: count again, print the step's calls, stop past MAX_CALLS.
done_calls() {
  local now; now=$(count_calls)
  echo "== $1: $(( now - CALLS )) model calls ($now in all)"
  CALLS=$now
  [ "$CALLS" -le "$MAX_CALLS" ] || { echo "stopped: $CALLS model calls, past the limit of $MAX_CALLS" >&2; exit 1; }
}

# recipe/steps/<id>-<slug>.md -> <id>; empty when $1 is not a step file
step_id() { case "$1" in *.md) basename "$1" .md | sed -nE 's/^(s[0-9]+-[a-z0-9]+)-.*$/\1/p';; esac; }
steps_of() { grep -l "^action: $2\$" docs/"$1"/recipe/steps/*.md 2>/dev/null | sort || true; }   # $1 doc, $2 action
newest() { steps_of "$1" "$2" | tail -n 1; }
count() { steps_of "$1" "$2" | grep -c . || true; }
add() { dockitchen add "$@" | tail -n 1; }
must() { [ -n "$1" ] || { echo "record.sh: no step id for $2" >&2; exit 1; }; }
commit() { local msg="$1"; shift; dockitchen commit -m "$msg" "$@"; }
brief() {   # $1 doc, $2 template
  [ ! -e "docs/$1" ] || { echo "refused: docs/$1 exists; record into a fresh clone" >&2; exit 2; }
  dockitchen new "$1" --template "$2" --inputs-file "tools/briefs/$1.yaml"
  commit "Brief: $1" "docs/$1"
}
REVIEWERS=business-reader,technical-reader,editor

# 1. answer-what-larder-checks: two review rounds, then published to the example site.
D=answer-what-larder-checks
brief "$D" answer-page
out=$(add "$D" draft --body "Draft it."); draft=$(step_id "$out"); must "$draft" "$D draft"
need 6
dockitchen run "$D" "$draft"                      # the draft, review round 1, the meta-review and its apply step
done_calls "$D draft and round 1"
commit "Draft and review round 1: $D" "docs/$D"
[ "$(count "$D" apply-review)" = 1 ] || {
  echo "record.sh: the round 1 meta-review picked no points, so there is no apply step to review; stopping" >&2; exit 1; }
out=$(newest "$D" apply-review); apply=$(step_id "$out"); must "$apply" "$D round 1 apply step"
out=$(add "$D" review --after "$apply" --reviewers "$REVIEWERS"); review=$(step_id "$out"); must "$review" "$D round 2"
need 5
dockitchen run "$D" "$review"                     # round 2: three reviewers, the meta-review, its apply step
done_calls "$D round 2"
[ "$(count "$D" apply-review)" = 2 ] || {
  echo "record.sh: the round 2 meta-review picked no points, so there is no apply step to publish; stopping" >&2; exit 1; }
commit "Review round 2: $D" "docs/$D"
out=$(add "$D" publish --publisher site_page \
  --set section=answers --set slug=what-does-larder-check --set date=2026-12-12)
pub=$(step_id "$out"); must "$pub" "$D publish"
dockitchen publish "$D" "$pub"
commit "Publish: $D to the example site (answers/what-does-larder-check)" "docs/$D" site/answers/what-does-larder-check.md

# 2. release-notes-larder-1-4: one review round and a meta-review; its points stay open to pick.
D=release-notes-larder-1-4
brief "$D" release-notes
out=$(add "$D" draft --body "Draft it."); draft=$(step_id "$out"); must "$draft" "$D draft"
need 4
dockitchen run "$D" "$draft"                      # the draft and review round 1; meta is off for this template
done_calls "$D draft and round 1"
commit "Draft and review round 1: $D" "docs/$D"
out=$(newest "$D" review); review=$(step_id "$out"); must "$review" "$D round 1 review"
need 1
dockitchen meta-review "$D" "$review"             # the picks are written to meta/, not applied
done_calls "$D meta-review"
commit "Meta-review of round 1: $D (points open)" "docs/$D"

# 3. answer-run-larder-in-ci: the brief only, ready to draft.
brief answer-run-larder-in-ci answer-page

echo "recorded 3 documents with $CALLS model calls"
