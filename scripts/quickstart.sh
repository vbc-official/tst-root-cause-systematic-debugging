#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="101"
SKILL_SLUG="tst-root-cause-systematic-debugging"
REPO_URL="https://github.com/vbc-official/tst-root-cause-systematic-debugging.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Failure Symptom" "Exact error message, stack trace, HTTP status, or incorrect output observed."
  printf '  - %s: %s\n' "Reproduction Context" "Environment, commit SHA, OS/runtime versions, feature flags, and input payload."
  printf '  - %s: %s\n' "Recent Changes" "Recent commits, dependency updates, config changes, or schema migrations near the failure window."
  printf '  - %s: %s\n' "Logs and Traces" "Relevant structured logs, distributed trace IDs, or core dumps from the failing run."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Documented root-cause statement linking symptom to the exact faulty assumption or invariant."
  printf '%s\n' "2. [ ] Minimal deterministic regression test that fails before the fix and passes after."
  printf '%s\n' "3. [ ] Clean diff containing only the targeted fix without leftover debug logging."
  printf '%s\n' "4. [ ] Full relevant test suite passing after the final edit."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
