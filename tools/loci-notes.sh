#!/bin/sh
# Print only the footnotes of a chapter (1825 Latin apparatus and Sumner's notes): tools/loci-notes.sh 1-26
cd "$(dirname "$0")/.." || exit 1
for c in "$@"; do for f in chunks/ddc-$c.md chunks/ddc-$c-?.md; do
 [ -f "$f" ] && { echo "=== NOTES $f"; grep -E '^\[\^[a-z0-9]+\]:' "$f"; }
done; done
