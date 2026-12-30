#!/usr/bin/env bash
set -euo pipefail

SRC="$HOME/projets"
DEST="$HOME/sauvegardes"
STAMP="$(date +%Y-%d-%H%M)"

mkdir -p "$DEST"
tar -czf "$DEST/projets_$STAMP.tar.gz" -C "$SRC" .

ls -1t "$DEST"/projets_*.tar.gz | tail -n +6 | xargs -r rm --

echo "sauvegarde terminée: projets_$STAMP.tar.gz"

