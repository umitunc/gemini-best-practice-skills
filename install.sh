#!/usr/bin/env bash
# One-step POSIX/Bash installer for the gemini-best-practice-skills Google Antigravity plugin.
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh | bash -s -- --with-global-constitution
#   ./install.sh [--dry-run] [--with-global-constitution] [--uninstall] [--gemini-home <dir>]

set -euo pipefail

PLUGIN_NAME="gemini-best-practice-skills"
REPO_URL="${GBPS_REPO_URL:-https://github.com/umitunc/gemini-best-practice-skills.git}"
TARBALL_URL="${GBPS_TARBALL_URL:-https://codeload.github.com/umitunc/gemini-best-practice-skills/tar.gz/refs/heads/main}"
GEMINI_HOME="${GEMINI_HOME:-$HOME/.gemini}"

WITH_GLOBAL=0
DRY_RUN=0
UNINSTALL=0

while [ "$#" -gt 0 ]; do
  case "$1" in
    --with-global-constitution)
      WITH_GLOBAL=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    --gemini-home)
      GEMINI_HOME="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: install.sh [--dry-run] [--with-global-constitution] [--uninstall] [--gemini-home <dir>]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 2
      ;;
  esac
done

TMP_DIR=""
cleanup() {
  if [ -n "$TMP_DIR" ] && [ -d "$TMP_DIR" ]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

if [ "$UNINSTALL" -eq 1 ]; then
  TARGET_DIR="$GEMINI_HOME/config/plugins/$PLUGIN_NAME"
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[DRY-RUN] Would remove $TARGET_DIR"
    exit 0
  fi
  if [ -d "$TARGET_DIR" ]; then
    rm -rf "$TARGET_DIR"
    echo "Removed $PLUGIN_NAME from $TARGET_DIR"
  else
    echo "$PLUGIN_NAME is not installed at $TARGET_DIR"
  fi
  exit 0
fi

SCRIPT_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

SOURCE_ROOT=""
if [ -n "$SCRIPT_DIR" ] && [ -f "$SCRIPT_DIR/plugin.json" ]; then
  SOURCE_ROOT="$SCRIPT_DIR"
else
  TMP_DIR="$(mktemp -d 2>/dev/null || mktemp -d -t gbps)"
  if command -v git >/dev/null 2>&1; then
    echo "Fetching $PLUGIN_NAME via git..."
    git clone --depth 1 --quiet "$REPO_URL" "$TMP_DIR/repo"
    SOURCE_ROOT="$TMP_DIR/repo"
  else
    echo "Fetching $PLUGIN_NAME tarball..."
    curl -fsSL "$TARBALL_URL" | tar -xzf - -C "$TMP_DIR"
    SOURCE_ROOT="$(find "$TMP_DIR" -maxdepth 2 -name plugin.json -exec dirname {} \; | head -n 1)"
  fi
fi

if [ -z "$SOURCE_ROOT" ] || [ ! -f "$SOURCE_ROOT/plugin.json" ]; then
  echo "Error: failed to locate plugin.json in source bundle." >&2
  exit 1
fi

PY_BIN=""
if command -v python3 >/dev/null 2>&1; then
  PY_BIN="python3"
elif command -v python >/dev/null 2>&1; then
  PY_BIN="python"
fi

if [ -n "$PY_BIN" ]; then
  PY_ARGS=("$SOURCE_ROOT/scripts/install_plugin.py" "--source" "$SOURCE_ROOT" "--gemini-home" "$GEMINI_HOME")
  if [ "$WITH_GLOBAL" -eq 1 ]; then PY_ARGS+=("--with-global-constitution"); fi
  if [ "$DRY_RUN" -eq 1 ]; then PY_ARGS+=("--dry-run"); fi
  "$PY_BIN" "${PY_ARGS[@]}"
else
  TARGET_DIR="$GEMINI_HOME/config/plugins/$PLUGIN_NAME"
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[DRY-RUN] Would install $PLUGIN_NAME -> $TARGET_DIR"
    exit 0
  fi
  mkdir -p "$GEMINI_HOME/config/plugins"
  rm -rf "$TARGET_DIR"
  mkdir -p "$TARGET_DIR"
  for item in plugin.json hooks.json LICENSE README.md CONSTITUTION.md PLAYBOOK.md SECURITY.md CHANGELOG.md assets rules skills scripts templates workflows; do
    if [ -e "$SOURCE_ROOT/$item" ]; then
      cp -R "$SOURCE_ROOT/$item" "$TARGET_DIR/$item"
    fi
  done
  echo "Installed $PLUGIN_NAME -> $TARGET_DIR"
  echo "Manage in Antigravity: customization://$PLUGIN_NAME"
fi
