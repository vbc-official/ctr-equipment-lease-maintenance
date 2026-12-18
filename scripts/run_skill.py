#!/usr/bin/env python3
"""Python runner and input validator for ctr-equipment-lease-maintenance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "116",
  "slug": "ctr-equipment-lease-maintenance",
  "title": "Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ",
  "description": "Soạn thảo Hợp đồng cho thuê máy móc, thiết bị công nghiệp, xe cơ giới hoặc thiết bị văn phòng (máy photocopy, IT) kèm điều khoản đặt cọc, vận hành an toàn, bảo trì định kỳ (PM), xử lý hư hỏng và thu hồi thiết bị.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Bên Cho Thuê & Bên Thuê",
      "detail": "Thông tin pháp nhân, địa chỉ đặt thiết bị sử dụng."
    },
    {
      "field": "Danh mục thiết bị & Giá trị",
      "detail": "Tên máy, model, số serial, năm sản xuất, tình trạng hoạt động, giá trị tài sản quy đổi để tính bồi thường."
    },
    {
      "field": "Giá thuê, Đặt cọc & Định mức",
      "detail": "Đơn giá thuê tháng/ngày, tiền đặt cọc, định mức giờ máy/bản in (nếu có) và phí vượt định mức."
    },
    {
      "field": "Dịch vụ Bảo trì & Sửa chữa",
      "detail": "Lịch bảo trì định kỳ (hàng tháng/quý), thời gian phản hồi khi máy hỏng (SLA), chi phí vật tư tiêu hao."
    },
    {
      "field": "Bảo hiểm & An toàn vận hành",
      "detail": "Trách nhiệm mua bảo hiểm thiết bị, chứng chỉ thợ vận hành, quyền kiểm tra và thu hồi thiết bị."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định danh mục, số Serial và Biên bản bàn giao kỹ thuật",
      "actions": [
        "Lập bảng kê chi tiết từng thiết bị với số serial/số khung, phụ kiện đi kèm và giá trị thay thế tại thời điểm bàn giao.",
        "Ký Biên bản bàn giao và chạy thử nghiệm (Test-run) tại địa điểm của Bên Thuê, ghi nhận chỉ số giờ hoạt động ban đầu."
      ]
    },
    {
      "stepTitle": "Quy định Giá thuê, Đặt cọc và Điều kiện sử dụng",
      "actions": [
        "Ghi rõ đơn giá thuê, phí vận chuyển lắp đặt hai chiều và tiền đặt cọc bảo đảm.",
        "Cấm Bên Thuê tự ý di dời thiết bị sang địa điểm khác, cho thuê lại, cầm cố hoặc tháo gỡ tem nhãn sở hữu của Bên Cho Thuê."
      ]
    },
    {
      "stepTitle": "Thiết kế chế độ Bảo trì định kỳ (PM) và Sửa chữa sự cố (CM)",
      "actions": [
        "Bên Cho Thuê chịu trách nhiệm bảo trì định kỳ và sửa chữa các hư hỏng do hao mòn tự nhiên hoặc lỗi kỹ thuật trong thời gian cam kết (ví dụ: có mặt trong 24 giờ).",
        "Nếu máy ngừng hoạt động quá 48-72 giờ do lỗi của Bên Cho Thuê mà không có máy thay thế, Bên Thuê được giảm trừ tiền thuê tương ứng số ngày ngừng máy."
      ]
    },
    {
      "stepTitle": "Phân định Trách nhiệm hư hỏng do lỗi vận hành và Mất mát",
      "actions": [
        "Bên Thuê chịu toàn bộ chi phí sửa chữa nếu hư hỏng do vận hành sai hướng dẫn, dùng sai nhiên liệu/nguồn điện, quá tải hoặc tự ý sửa chữa.",
        "Nếu thiết bị mất trộm hoặc hư hỏng không thể phục hồi do lỗi Bên Thuê, Bên Thuê phải bồi thường theo Giá trị thay thế đã thống nhất (hoặc giá trị còn lại)."
      ]
    },
    {
      "stepTitle": "Quy định quyền Kiểm tra định kỳ và Thu hồi thiết bị khi vi phạm",
      "actions": [
        "Cho phép kỹ thuật viên Bên Cho Thuê kiểm tra hiện trạng máy định kỳ hàng tháng.",
        "Quy định quyền đơn phương chấm dứt và vào địa điểm của Bên Thuê để thu hồi ngay thiết bị nếu Bên Thuê chậm thanh toán quá 15-30 ngày hoặc có dấu hiệu tẩu tán tài sản."
      ]
    }
  ],
  "rules": [
    "Công thức giảm trừ tiền thuê khi máy hỏng do lỗi Bên Cho Thuê: Tiền giảm trừ = (Giá thuê tháng / Số ngày trong tháng) x Số ngày ngừng máy vượt ngưỡng SLA.",
    "Giá trị bồi thường mất mát = Giá trị tài sản ban đầu - Khấu hao theo thời gian sử dụng (hoặc giá thị trường tương đương, tối thiểu 70%-80% giá trị thỏa thuận).",
    "Thiết bị có yêu cầu nghiêm ngặt về ATLĐ (cẩu tháp, xe nâng, nồi hơi): Bên Cho Thuê phải bàn giao kèm Giấy chứng nhận kiểm định kỹ thuật còn hiệu lực."
  ],
  "pitfalls": [
    "Không ghi số Serial và Giá trị tài sản quy đổi trong hợp đồng, khiến khi mất máy hoặc hư hỏng nặng không có cơ sở tính tiền bồi thường.",
    "Không cấm di dời địa điểm đặt máy, dẫn đến Bên Thuê mang máy đi công trình khác hoặc cầm cố cho bên thứ ba.",
    "Thiếu quy định giảm trừ tiền thuê khi máy hỏng kéo dài hoặc thiếu cơ chế thu hồi máy nhanh khi Bên Thuê nợ tiền thuê."
  ],
  "checklist": [
    "Hợp đồng cho thuê máy móc thiết bị kèm điều khoản bảo trì định kỳ.",
    "Phụ lục Danh mục thiết bị (Serial, hiện trạng, giá trị quy đổi) và Biên bản bàn giao.",
    "Bảng phân định chi phí bảo trì tự nhiên vs lỗi vận hành và SLA khắc phục sự cố.",
    "Điều khoản bảo vệ quyền sở hữu và quyền thu hồi thiết bị khi vi phạm thanh toán."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
