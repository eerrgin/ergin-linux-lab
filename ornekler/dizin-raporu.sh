#!/usr/bin/env bash
# © 2026 Ergin Kaplan — MIT licensed; see ../LICENSE.
# Read-only inventory of one directory. No recursive traversal or file changes.
set -Eeuo pipefail

usage() {
  printf 'Usage: %s DIRECTORY\n' "$0" >&2
}

if [[ $# -gt 1 ]]; then
  usage
  exit 64
fi

target=${1:-.}
if [[ ! -d "$target" ]]; then
  printf 'Not a directory: %s\n' "$target" >&2
  exit 66
fi

files=0
directories=0
other=0

while IFS= read -r -d '' entry; do
  if [[ -d "$entry" ]]; then
    ((directories += 1))
  elif [[ -f "$entry" ]]; then
    ((files += 1))
  else
    ((other += 1))
  fi
done < <(find "$target" -mindepth 1 -maxdepth 1 -print0)

printf 'Directory: %s\n' "$target"
printf 'Files: %d\nDirectories: %d\nOther entries: %d\n' "$files" "$directories" "$other"
