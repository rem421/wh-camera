#!/usr/bin/env bash
# Install/sync wh-camera skill files (without heavy showcase assets) to Antigravity global skills
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${HOME}/.gemini/config/skills/wh-camera"

mkdir -p "${TARGET_DIR}/references"
cp "${REPO_DIR}/SKILL.md" "${TARGET_DIR}/SKILL.md"
cp "${REPO_DIR}/references/"*.md "${TARGET_DIR}/references/"

echo "[OK] Installed wh-camera skill to ${TARGET_DIR}"
if [[ -x "${HOME}/dotfiles/sync.sh" ]]; then
  echo "[INFO] Tip: run '~/dotfiles/sync.sh --only antigravity' to sync into your dotfiles repo."
fi
