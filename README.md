# Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-equipment-lease-maintenance` | **Giấy phép:** MIT

Soạn thảo Hợp đồng cho thuê máy móc, thiết bị công nghiệp, xe cơ giới hoặc thiết bị văn phòng (máy photocopy, IT) kèm điều khoản đặt cọc, vận hành an toàn, bảo trì định kỳ (PM), xử lý hư hỏng và thu hồi thiết bị.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp cho thuê máy móc xây dựng, xe nâng, máy phát điện, dây chuyền sản xuất hoặc thiết bị văn phòng dài hạn.
- Bên thuê cần thuê thiết bị kèm cam kết bảo trì định kỳ và thay thế thiết bị dự phòng khi có sự cố.
- Cần phân định rõ trách nhiệm hư hỏng do hao mòn tự nhiên vs lỗi vận hành sai quy cách của Bên thuê.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-equipment-lease-maintenance` để thực hiện: Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 91/2015/QH13 (Điều 472-482: Hợp đồng thuê tài sản).
- Luật Thương mại 36/2005/QH11 (cho thuê hàng hóa, chuyển giao rủi ro và bảo hành/bảo trì).
- Quy định về an toàn lao động và kiểm định kỹ thuật thiết bị (đối với thiết bị có yêu cầu nghiêm ngặt về an toàn lao động).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bên Cho Thuê & Bên Thuê** | Thông tin pháp nhân, địa chỉ đặt thiết bị sử dụng. |
| **Danh mục thiết bị & Giá trị** | Tên máy, model, số serial, năm sản xuất, tình trạng hoạt động, giá trị tài sản quy đổi để tính bồi thường. |
| **Giá thuê, Đặt cọc & Định mức** | Đơn giá thuê tháng/ngày, tiền đặt cọc, định mức giờ máy/bản in (nếu có) và phí vượt định mức. |
| **Dịch vụ Bảo trì & Sửa chữa** | Lịch bảo trì định kỳ (hàng tháng/quý), thời gian phản hồi khi máy hỏng (SLA), chi phí vật tư tiêu hao. |
| **Bảo hiểm & An toàn vận hành** | Trách nhiệm mua bảo hiểm thiết bị, chứng chỉ thợ vận hành, quyền kiểm tra và thu hồi thiết bị. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bên Cho Thuê & Bên Thuê": "<Thông tin pháp nhân, địa chỉ đặt thiết bị sử dụn>",
  "Danh mục thiết bị & Giá trị": "<Tên máy, model, số serial, năm sản xuất, tình tr>",
  "Giá thuê, Đặt cọc & Định mức": "<Đơn giá thuê tháng/ngày, tiền đặt cọc, định mức >",
  "Dịch vụ Bảo trì & Sửa chữa": "<Lịch bảo trì định kỳ (hàng tháng/quý), thời gian>",
  "Bảo hiểm & An toàn vận hành": "<Trách nhiệm mua bảo hiểm thiết bị, chứng chỉ thợ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định danh mục, số Serial và Biên bản bàn giao kỹ thuật
  - Lập bảng kê chi tiết từng thiết bị với số serial/số khung, phụ kiện đi kèm và giá trị thay thế tại thời điểm bàn giao.
  - Ký Biên bản bàn giao và chạy thử nghiệm (Test-run) tại địa điểm của Bên Thuê, ghi nhận chỉ số giờ hoạt động ban đầu.

### Bước 2: Quy định Giá thuê, Đặt cọc và Điều kiện sử dụng
  - Ghi rõ đơn giá thuê, phí vận chuyển lắp đặt hai chiều và tiền đặt cọc bảo đảm.
  - Cấm Bên Thuê tự ý di dời thiết bị sang địa điểm khác, cho thuê lại, cầm cố hoặc tháo gỡ tem nhãn sở hữu của Bên Cho Thuê.

### Bước 3: Thiết kế chế độ Bảo trì định kỳ (PM) và Sửa chữa sự cố (CM)
  - Bên Cho Thuê chịu trách nhiệm bảo trì định kỳ và sửa chữa các hư hỏng do hao mòn tự nhiên hoặc lỗi kỹ thuật trong thời gian cam kết (ví dụ: có mặt trong 24 giờ).
  - Nếu máy ngừng hoạt động quá 48-72 giờ do lỗi của Bên Cho Thuê mà không có máy thay thế, Bên Thuê được giảm trừ tiền thuê tương ứng số ngày ngừng máy.

### Bước 4: Phân định Trách nhiệm hư hỏng do lỗi vận hành và Mất mát
  - Bên Thuê chịu toàn bộ chi phí sửa chữa nếu hư hỏng do vận hành sai hướng dẫn, dùng sai nhiên liệu/nguồn điện, quá tải hoặc tự ý sửa chữa.
  - Nếu thiết bị mất trộm hoặc hư hỏng không thể phục hồi do lỗi Bên Thuê, Bên Thuê phải bồi thường theo Giá trị thay thế đã thống nhất (hoặc giá trị còn lại).

### Bước 5: Quy định quyền Kiểm tra định kỳ và Thu hồi thiết bị khi vi phạm
  - Cho phép kỹ thuật viên Bên Cho Thuê kiểm tra hiện trạng máy định kỳ hàng tháng.
  - Quy định quyền đơn phương chấm dứt và vào địa điểm của Bên Thuê để thu hồi ngay thiết bị nếu Bên Thuê chậm thanh toán quá 15-30 ngày hoặc có dấu hiệu tẩu tán tài sản.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức giảm trừ tiền thuê khi máy hỏng do lỗi Bên Cho Thuê: Tiền giảm trừ = (Giá thuê tháng / Số ngày trong tháng) x Số ngày ngừng máy vượt ngưỡng SLA.
- Giá trị bồi thường mất mát = Giá trị tài sản ban đầu - Khấu hao theo thời gian sử dụng (hoặc giá thị trường tương đương, tối thiểu 70%-80% giá trị thỏa thuận).
- Thiết bị có yêu cầu nghiêm ngặt về ATLĐ (cẩu tháp, xe nâng, nồi hơi): Bên Cho Thuê phải bàn giao kèm Giấy chứng nhận kiểm định kỹ thuật còn hiệu lực.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không ghi số Serial và Giá trị tài sản quy đổi trong hợp đồng, khiến khi mất máy hoặc hư hỏng nặng không có cơ sở tính tiền bồi thường.
- [!] Không cấm di dời địa điểm đặt máy, dẫn đến Bên Thuê mang máy đi công trình khác hoặc cầm cố cho bên thứ ba.
- [!] Thiếu quy định giảm trừ tiền thuê khi máy hỏng kéo dài hoặc thiếu cơ chế thu hồi máy nhanh khi Bên Thuê nợ tiền thuê.

### Checklist đầu ra bắt buộc
- [ ] Hợp đồng cho thuê máy móc thiết bị kèm điều khoản bảo trì định kỳ.
- [ ] Phụ lục Danh mục thiết bị (Serial, hiện trạng, giá trị quy đổi) và Biên bản bàn giao.
- [ ] Bảng phân định chi phí bảo trì tự nhiên vs lỗi vận hành và SLA khắc phục sự cố.
- [ ] Điều khoản bảo vệ quyền sở hữu và quyền thu hồi thiết bị khi vi phạm thanh toán.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-equipment-lease-maintenance.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-equipment-lease-maintenance` (Windows) hoặc `~/.gemini/config/plugins/ctr-equipment-lease-maintenance` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-equipment-lease-maintenance/` vào `.agents/skills/ctr-equipment-lease-maintenance` hoặc `.claude/skills/ctr-equipment-lease-maintenance`.

### Cấu trúc tệp trong Repository
```text
ctr-equipment-lease-maintenance/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-equipment-lease-maintenance/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
