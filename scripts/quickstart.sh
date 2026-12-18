#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="271"
SKILL_SLUG="xnk-fda-ce-ul-export-standards"
REPO_URL="https://github.com/vbc-official/xnk-fda-ce-ul-export-standards.git"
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
  printf '  - %s: %s\n' "Nhóm sản phẩm xuất khẩu" "Thực phẩm, mỹ phẩm, thiết bị y tế, thiết bị điện/điện tử, hay máy móc công nghiệp."
  printf '  - %s: %s\n' "Thành phần & Thông số kỹ thuật" "Bảng thành phần (Ingredients), sơ đồ mạch điện, vật liệu tiếp xúc, điện áp sử dụng."
  printf '  - %s: %s\n' "Thị trường mục tiêu" "Hoa Kỳ (FDA/FCC/UL) hay Liên minh Châu Âu (CE/RoHS/REACH)."
  printf '  - %s: %s\n' "Kênh phân phối & Nhãn mác dự kiến" "Bán B2B truyền thống hay bán lẻ/Amazon (để xác định yêu cầu nhãn cảnh báo và đại diện tại nước sở tại)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ma trận tiêu chuẩn kỹ thuật bắt buộc theo sản phẩm và thị trường (Mỹ vs EU)."
  printf '%s\n' "2. [ ] Lộ trình đăng ký FDA, US Agent và quy trình khai Prior Notice cho từng lô hàng."
  printf '%s\n' "3. [ ] Danh mục tài liệu cần có trong Hồ sơ kỹ thuật (Technical File) và mẫu Declaration of Conformity (CE)."
  printf '%s\n' "4. [ ] Checklist kiểm tra nhãn bao bì xuất khẩu đạt chuẩn FDA/EU."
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
