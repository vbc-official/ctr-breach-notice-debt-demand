#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="122"
SKILL_SLUG="ctr-breach-notice-debt-demand"
REPO_URL="https://github.com/vbc-official/ctr-breach-notice-debt-demand.git"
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
  printf '  - %s: %s\n' "Thông tin Hai Bên & Hợp đồng" "Tên pháp nhân, số hợp đồng, số hóa đơn quá hạn, ngày đến hạn thanh toán."
  printf '  - %s: %s\n' "Số tiền nợ & Lãi chậm trả" "Nợ gốc quá hạn, số ngày quá hạn, lãi suất chậm trả theo hợp đồng (hoặc theo LTM/BLDS)."
  printf '  - %s: %s\n' "Cấp độ văn bản cần soạn" "Cấp độ 1 (Nhắc nợ nhẹ nhàng), Cấp độ 2 (Cảnh báo chế tài), hay Cấp độ 3 (Thông báo cuối cùng trước khởi kiện)."
  printf '  - %s: %s\n' "Biện pháp chế tài áp dụng" "Tạm ngừng giao hàng/khóa tài khoản SaaS, tính lãi phạt, yêu cầu ký lịch trả nợ, hoặc chấm dứt hợp đồng."
  printf '  - %s: %s\n' "Thời hạn chót (Deadline)" "Số ngày hoặc ngày cụ thể buộc đối tác phải thanh toán/khắc phục."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ 03 Công văn thu hồi công nợ quá hạn (Cấp độ 1, 2, 3) chuẩn thể thức NĐ 30/2020/NĐ-CP."
  printf '%s\n' "2. [ ] Bảng kê chi tiết hóa đơn quá hạn và công thức tạm tính lãi chậm trả."
  printf '%s\n' "3. [ ] Viện dẫn chính xác điều khoản hợp đồng và căn cứ Luật Thương mại 2005 / BLDS 2015."
  printf '%s\n' "4. [ ] Hướng dẫn tống đạt qua chuyển phát nhanh có báo phát + email để làm chứng cứ khởi kiện."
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
