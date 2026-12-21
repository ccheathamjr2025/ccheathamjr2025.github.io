#!/usr/bin/env bash
# CJCC WORLD - step 1 consolidation (copy-newer, never move/delete). Portable:
# uses only find/cp, no rsync. Copies files from secondary sources into the
# official folder when the source is NEWER or the file is missing, and logs
# every copied file to 00_SYSTEM/path-map.md.
#
# Usage:
#   CJCC_OFFICIAL="/path/to/CJCC WORLD" ./consolidate.sh \
#       "/path/to/OneDrive/CJCC_WORLD" "/path/to/cursor-projects/cjcc-world-pm"
#   DRY=1 ... ./consolidate.sh ...   # preview, copies nothing
set -euo pipefail

OFFICIAL="${CJCC_OFFICIAL:?set CJCC_OFFICIAL to the official folder path}"
DRY="${DRY:-0}"
PATHMAP="$OFFICIAL/00_SYSTEM/path-map.md"
STAMP="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

[ -d "$OFFICIAL" ] || { echo "official folder not found: $OFFICIAL" >&2; exit 1; }
mkdir -p "$OFFICIAL/00_SYSTEM"
[ -f "$PATHMAP" ] || printf '# path-map.md\n' > "$PATHMAP"
[ "$DRY" = 1 ] && DRYLBL=" (DRY RUN)" || DRYLBL=""

is_excluded() {  # $1 = path relative to source
  case "/$1" in
    */node_modules/*|*/.venv/*|*/__pycache__/*|*/.git/*) return 0;;
  esac
  case "$1" in *.pyc|*/.DS_Store|.DS_Store) return 0;; esac
  return 1
}

{ echo ""; echo "## Consolidation run $STAMP$DRYLBL"; } >> "$PATHMAP"
total=0
for SRC in "$@"; do
  if [ ! -d "$SRC" ]; then
    echo "- SKIP (source not found): \`$SRC\`" >> "$PATHMAP"; echo "skip (missing): $SRC"; continue
  fi
  echo "### from \`$SRC\`" >> "$PATHMAP"
  n_src=0
  while IFS= read -r -d '' f; do
    rel="${f#"$SRC"/}"
    is_excluded "$rel" && continue
    dest="$OFFICIAL/$rel"
    if [ -e "$dest" ] && [ ! "$f" -nt "$dest" ]; then continue; fi   # dest exists and is >= newer
    if [ "$DRY" = 1 ]; then
      echo "| $STAMP | \`$rel\` | \`$SRC\` -> \`$OFFICIAL\` | would-copy |" >> "$PATHMAP"
    else
      mkdir -p "$(dirname "$dest")"; cp -p "$f" "$dest"
      echo "| $STAMP | \`$rel\` | \`$SRC\` -> \`$OFFICIAL\` | copy-newer |" >> "$PATHMAP"
    fi
    total=$((total+1)); n_src=$((n_src+1))
  done < <(find "$SRC" -type f -print0)
  [ "$n_src" = 0 ] && echo "- (nothing newer)" >> "$PATHMAP"
done

echo "" >> "$PATHMAP"
echo "copied $total file(s)$DRYLBL; logged to $PATHMAP"
