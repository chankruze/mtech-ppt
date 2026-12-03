#!/usr/bin/env bash
# Joins the chapter files in report/ into one Report.md (for Obsidian's "Export to PDF").
# Images are Obsidian embeds (![[file.png]]) and resolve from anywhere in the vault.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
out="${root}/Report.md"
{
  for f in "${root}"/report/[0-9][0-9]-*.md; do
    cat "$f"
    printf '\n\n'
  done
} > "${out}"
echo "wrote ${out} ($(wc -w < "${out}" | tr -d ' ') words)"
