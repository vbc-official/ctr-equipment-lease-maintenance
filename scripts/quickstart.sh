#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="116"
SKILL_SLUG="ctr-equipment-lease-maintenance"
REPO_URL="https://github.com/vbc-official/ctr-equipment-lease-maintenance.git"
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
  printf '  - %s: %s\n' "Bên Cho Thuê & Bên Thuê" "Thông tin pháp nhân, địa chỉ đặt thiết bị sử dụng."
  printf '  - %s: %s\n' "Danh mục thiết bị & Giá trị" "Tên máy, model, số serial, năm sản xuất, tình trạng hoạt động, giá trị tài sản quy đổi để tính bồi thường."
  printf '  - %s: %s\n' "Giá thuê, Đặt cọc & Định mức" "Đơn giá thuê tháng/ngày, tiền đặt cọc, định mức giờ máy/bản in (nếu có) và phí vượt định mức."
  printf '  - %s: %s\n' "Dịch vụ Bảo trì & Sửa chữa" "Lịch bảo trì định kỳ (hàng tháng/quý), thời gian phản hồi khi máy hỏng (SLA), chi phí vật tư tiêu hao."
  printf '  - %s: %s\n' "Bảo hiểm & An toàn vận hành" "Trách nhiệm mua bảo hiểm thiết bị, chứng chỉ thợ vận hành, quyền kiểm tra và thu hồi thiết bị."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng cho thuê máy móc thiết bị kèm điều khoản bảo trì định kỳ."
  printf '%s\n' "2. [ ] Phụ lục Danh mục thiết bị (Serial, hiện trạng, giá trị quy đổi) và Biên bản bàn giao."
  printf '%s\n' "3. [ ] Bảng phân định chi phí bảo trì tự nhiên vs lỗi vận hành và SLA khắc phục sự cố."
  printf '%s\n' "4. [ ] Điều khoản bảo vệ quyền sở hữu và quyền thu hồi thiết bị khi vi phạm thanh toán."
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
