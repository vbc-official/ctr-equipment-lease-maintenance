import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
