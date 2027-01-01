#!/bin/bash
# Install the sibling packages of this fork from Git, e.g.
#
#     GIT_OWNER=... GIT_REF=... .github/install_siblings.sh rendercanvasdawn pygfxdawn
#
# A sibling is taken from its branch GIT_REF if it has one, so that a change
# that spans the packages can be tested together, and otherwise from main.
set -euo pipefail

specs=()
for repo in "$@"; do
    url="https://github.com/$GIT_OWNER/$repo"
    ref=main
    if git ls-remote --exit-code --heads "$url" "refs/heads/$GIT_REF" > /dev/null; then
        ref="$GIT_REF"
    fi
    echo "$repo from $url at $ref"
    specs+=("$repo @ git+$url@$ref")
done
pip install "${specs[@]}"
