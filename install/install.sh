#!/usr/bin/env bash
# BA Copilot Pro v2.2 — Cross-Agent Installer (macOS / Linux)
# Supports: agents (standard), claude, codex, cursor, copilot, gemini, opencode, detect, all
# Also supports project-level installation via --project <path>

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

TARGET="agents"
PROJECT_DIR=""
MODE="copy"
ONLY_SKILL=""
UNINSTALL=0

usage() {
  cat <<'EOF'
BA Copilot Pro v2.2 — Cross-Agent Skill Installer (macOS / Linux)

Usage:
  ./install/install.sh [options]

Options:
  --target <name>   Target runtime directory (default: agents):
                      agents    ~/.agents/skills/ (Cross-agent standard: Codex, Cursor, Copilot, OpenCode, Gemini)
                      claude    ~/.claude/skills/ (Claude Code)
                      codex     ~/.codex/skills/ (OpenAI Codex)
                      cursor    ~/.cursor/skills/ (Cursor)
                      copilot   ~/.copilot/skills/ (GitHub Copilot CLI)
                      gemini    ~/.gemini/config/skills/ (Antigravity / Gemini CLI)
                      opencode  ~/.config/opencode/skills/ (OpenCode)
                      detect    Auto-detect installed agent folders + ~/.agents/skills/
                      all       Install to all global targets listed above
  --project <dir>   Install at project level (e.g. <dir>/.agents/skills/ or agent-specific project path)
  --only <skill>    Install only one skill: ba-copilot-pro | ba-career-coach (default: both)
  --link            Use symlinks instead of copying (keeps skills auto-updated with git pull)
  --uninstall       Remove installed BA Copilot Pro skill(s) from the target(s)
  -h, --help        Show this help message

Examples:
  ./install/install.sh
  ./install/install.sh --target detect --link
  ./install/install.sh --target claude
  ./install/install.sh --project /path/to/my-repo
EOF
}

require_value() {
  if [[ $# -lt 2 || -z "${2:-}" || "${2:-}" == -* ]]; then
    echo "Error: option '$1' requires a value." >&2
    usage >&2
    exit 2
  fi
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      require_value "$@"
      TARGET="$2"
      shift 2
      ;;
    --project)
      require_value "$@"
      PROJECT_DIR="$2"
      shift 2
      ;;
    --only)
      require_value "$@"
      ONLY_SKILL="$2"
      shift 2
      ;;
    --link)
      MODE="link"
      shift
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

SKILLS=("ba-copilot-pro" "ba-career-coach")
if [[ -n "${ONLY_SKILL}" ]]; then
  if [[ "${ONLY_SKILL}" != "ba-copilot-pro" && "${ONLY_SKILL}" != "ba-career-coach" ]]; then
    echo "Error: --only must be 'ba-copilot-pro' or 'ba-career-coach'" >&2
    exit 2
  fi
  SKILLS=("${ONLY_SKILL}")
fi

DEST_DIRS=()

if [[ -n "${PROJECT_DIR}" ]]; then
  case "${TARGET}" in
    agents|codex|opencode|gemini|detect) DEST_DIRS+=("${PROJECT_DIR}/.agents/skills") ;;
    claude)                              DEST_DIRS+=("${PROJECT_DIR}/.claude/skills") ;;
    cursor)                              DEST_DIRS+=("${PROJECT_DIR}/.cursor/skills") ;;
    copilot)                             DEST_DIRS+=("${PROJECT_DIR}/.github/skills") ;;
    all)
      DEST_DIRS+=(
        "${PROJECT_DIR}/.agents/skills"
        "${PROJECT_DIR}/.claude/skills"
        "${PROJECT_DIR}/.cursor/skills"
        "${PROJECT_DIR}/.github/skills"
      )
      ;;
    *)
      echo "Error: Unknown target '${TARGET}'" >&2
      exit 2
      ;;
  esac
else
  case "${TARGET}" in
    agents)   DEST_DIRS+=("${HOME}/.agents/skills") ;;
    claude)   DEST_DIRS+=("${HOME}/.claude/skills") ;;
    codex)    DEST_DIRS+=("${HOME}/.codex/skills") ;;
    cursor)   DEST_DIRS+=("${HOME}/.cursor/skills") ;;
    copilot)  DEST_DIRS+=("${HOME}/.copilot/skills") ;;
    gemini)   DEST_DIRS+=("${HOME}/.gemini/config/skills") ;;
    opencode) DEST_DIRS+=("${HOME}/.config/opencode/skills") ;;
    detect)
      DEST_DIRS+=("${HOME}/.agents/skills")
      [[ -d "${HOME}/.claude" ]]          && DEST_DIRS+=("${HOME}/.claude/skills")
      [[ -d "${HOME}/.codex" ]]           && DEST_DIRS+=("${HOME}/.codex/skills")
      [[ -d "${HOME}/.cursor" ]]          && DEST_DIRS+=("${HOME}/.cursor/skills")
      [[ -d "${HOME}/.copilot" ]]         && DEST_DIRS+=("${HOME}/.copilot/skills")
      [[ -d "${HOME}/.gemini" ]]          && DEST_DIRS+=("${HOME}/.gemini/config/skills")
      [[ -d "${HOME}/.config/opencode" ]] && DEST_DIRS+=("${HOME}/.config/opencode/skills")
      ;;
    all)
      DEST_DIRS+=(
        "${HOME}/.agents/skills"
        "${HOME}/.claude/skills"
        "${HOME}/.codex/skills"
        "${HOME}/.cursor/skills"
        "${HOME}/.copilot/skills"
        "${HOME}/.gemini/config/skills"
        "${HOME}/.config/opencode/skills"
      )
      ;;
    *)
      echo "Error: Unknown target '${TARGET}'" >&2
      exit 2
      ;;
  esac
fi

for dest_root in "${DEST_DIRS[@]}"; do
  if [[ "${UNINSTALL}" -eq 1 ]]; then
    for skill in "${SKILLS[@]}"; do
      dst="${dest_root}/${skill}"
      if [[ -e "${dst}" || -L "${dst}" ]]; then
        rm -rf "${dst}"
        echo "[REMOVED] ${dst}"
      else
        echo "[SKIP]    ${dst} (not found)"
      fi
    done
    continue
  fi

  mkdir -p "${dest_root}"
  for skill in "${SKILLS[@]}"; do
    src="${SKILLS_SRC}/${skill}"
    dst="${dest_root}/${skill}"
    if [[ ! -d "${src}" ]]; then
      echo "Error: Missing source directory ${src}" >&2
      exit 1
    fi
    rm -rf "${dst}"
    if [[ "${MODE}" == "link" ]]; then
      ln -s "${src}" "${dst}"
      echo "[LINKED]  ${dst} -> ${src}"
    else
      cp -R "${src}" "${dst}"
      # Strip any local Python bytecode caches
      find "${dst}" -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
      find "${dst}" -type f -name "*.pyc" -delete 2>/dev/null || true
      echo "[COPIED]  ${dst}"
    fi
  done
done

echo ""
if [[ "${UNINSTALL}" -eq 1 ]]; then
  echo "Done. Selected BA Copilot Pro skill(s) uninstalled."
else
  echo "Done! Installed skill(s): ${SKILLS[*]}"
  echo "Restart or open a new session in your AI agent to pick up the updated skills."
fi
