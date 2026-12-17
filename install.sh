#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${NVYLO_REPO_URL:-https://github.com/akilaisadev/nvylo-claude-skills.git}"
INSTALL_DIR="${NVYLO_INSTALL_DIR:-$HOME/.nvylo-claude-skills}"
TARGET="claude"
MODE="${NVYLO_MODE:-symlink}"
EXTRA_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help)
      cat <<'EOF'
NVYLO Skills Installer

Usage:
  ./install.sh [--target claude|antigravity|codex|project] [--project-dir PATH] [--mode symlink|copy] [--skill NAME]

Examples:
  curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-claude-skills/main/install.sh | bash
  curl -fsSL https://raw.githubusercontent.com/akilaisadev/nvylo-claude-skills/main/install.sh | bash -s -- --target antigravity
  ./install.sh --target project --project-dir /path/to/repo --mode copy
EOF
      exit 0
      ;;
    --target)
      TARGET="${2:?--target requires a value}"
      shift 2
      ;;
    --mode)
      MODE="${2:?--mode requires a value}"
      shift 2
      ;;
    claude|antigravity|codex|project)
      TARGET="$1"
      shift
      ;;
    *)
      EXTRA_ARGS+=("$1")
      shift
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || pwd)"

if [[ -f "$SCRIPT_DIR/scripts/nvylo_install.py" && -d "$SCRIPT_DIR/skills" ]]; then
  SRC_DIR="$SCRIPT_DIR"
else
  if ! command -v git >/dev/null 2>&1; then
    echo "Error: git is required to install NVYLO skills." >&2
    exit 1
  fi
  if [[ -d "$INSTALL_DIR/.git" ]]; then
    echo "Updating NVYLO skills in $INSTALL_DIR..."
    git -C "$INSTALL_DIR" pull --ff-only
  else
    echo "Cloning NVYLO skills into $INSTALL_DIR..."
    git clone --depth 1 "$REPO_URL" "$INSTALL_DIR"
  fi
  SRC_DIR="$INSTALL_DIR"
fi

python3 "$SRC_DIR/scripts/nvylo_install.py" --target "$TARGET" --mode "$MODE" --force ${EXTRA_ARGS[@]+"${EXTRA_ARGS[@]}"}
