# Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-fda-ce-ul-export-standards` | **Giấy phép:** MIT

Hướng dẫn lộ trình đăng ký mã số FDA, lập hồ sơ kỹ thuật CE Marking (EU) và chứng nhận an toàn điện UL/FCC (Mỹ) để sản phẩm xuất khẩu thông quan thuận lợi và lưu hành hợp pháp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi xuất khẩu thực phẩm, đồ uống, mỹ phẩm, thiết bị y tế sang thị trường Hoa Kỳ (bắt buộc FDA).
- Khi xuất khẩu máy móc, thiết bị điện, đồ chơi, vật liệu xây dựng sang thị trường Châu Âu (bắt buộc CE Marking).
- Khi khách hàng Mỹ/Amazon yêu cầu chứng nhận an toàn điện UL/ETL hoặc chứng nhận phát sóng FCC.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-fda-ce-ul-export-standards` để thực hiện: Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Đạo luật Hiện đại hóa An toàn Thực phẩm Hoa Kỳ (FSMA) và quy định của Cục Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA - 21 CFR).
- Chỉ thị và Quy định hài hòa của Liên minh Châu Âu về dấu hợp chuẩn CE (Low Voltage, EMC, Machinery, RoHS, REACH, Toy Safety).
- Tiêu chuẩn an toàn Underwriters Laboratories (UL) và Ủy ban Truyền thông Liên bang Hoa Kỳ (FCC).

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
| **Nhóm sản phẩm xuất khẩu** | Thực phẩm, mỹ phẩm, thiết bị y tế, thiết bị điện/điện tử, hay máy móc công nghiệp. |
| **Thành phần & Thông số kỹ thuật** | Bảng thành phần (Ingredients), sơ đồ mạch điện, vật liệu tiếp xúc, điện áp sử dụng. |
| **Thị trường mục tiêu** | Hoa Kỳ (FDA/FCC/UL) hay Liên minh Châu Âu (CE/RoHS/REACH). |
| **Kênh phân phối & Nhãn mác dự kiến** | Bán B2B truyền thống hay bán lẻ/Amazon (để xác định yêu cầu nhãn cảnh báo và đại diện tại nước sở tại). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nhóm sản phẩm xuất khẩu": "<Thực phẩm, mỹ phẩm, thiết bị y tế, thiết bị điện>",
  "Thành phần & Thông số kỹ thuật": "<Bảng thành phần (Ingredients), sơ đồ mạch điện, >",
  "Thị trường mục tiêu": "<Hoa Kỳ (FDA/FCC/UL) hay Liên minh Châu Âu (CE/Ro>",
  "Kênh phân phối & Nhãn mác dự kiến": "<Bán B2B truyền thống hay bán lẻ/Amazon (để xác đ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định đúng bộ tiêu chuẩn bắt buộc theo thị trường
  - Mỹ: Thực phẩm/Mỹ phẩm/Thiết bị y tế -> FDA; Thiết bị điện tử không dây/có mạch số -> FCC; An toàn điện (thường do nhà bán lẻ/Amazon yêu cầu) -> UL/ETL.
  - EU: Xác định các Chỉ thị (Directives) áp dụng cho sản phẩm (ví dụ: LVD, EMC, RoHS, RED, Machinery) để gắn dấu CE.

### Bước 2: Thực hiện quy trình đăng ký FDA (nếu xuất thực phẩm/mỹ phẩm sang Mỹ)
  - Đăng ký mã số cơ sở sản xuất (Food Facility Registration - FFR) và chỉ định Đại diện tại Mỹ (US Agent).
  - Đăng ký FCE/SID (nếu là thực phẩm đóng hộp axit thấp), rà soát nhãn sản phẩm chuẩn FDA (Nutrition Facts, Allergens), và khai báo Prior Notice trước mỗi chuyến hàng đến Mỹ.

### Bước 3: Thực hiện quy trình chứng nhận CE Marking (nếu xuất sang EU)
  - Gửi mẫu đi thử nghiệm (Testing) tại phòng thí nghiệm đạt chuẩn ISO/IEC 17025 (hoặc Tổ chức đánh giá sự phù hợp Notified Body nếu thuộc nhóm rủi ro cao).
  - Lập Hồ sơ kỹ thuật (Technical File) và ký Tuyên bố hợp chuẩn (Declaration of Conformity - DoC) cùng gắn dấu CE đúng tỷ lệ.

### Bước 4: Chuẩn bị chứng nhận UL / FCC (nếu là thiết bị điện/điện tử sang Mỹ)
  - Phân biệt chứng nhận UL (cho sản phẩm hoàn chỉnh) và UL Recognized (cho linh kiện); thực hiện kiểm tra nhà máy định kỳ (Follow-up Service) nếu dùng dấu UL.
  - Thực hiện đo kiểm phát xạ điện từ theo FCC Part 15 (SDOC hoặc Certification).

### Bước 5: Hoàn thiện nhãn bao bì và duy trì tuân thủ định kỳ
  - Rà soát nội dung nhãn sản phẩm, hướng dẫn sử dụng, ký hiệu cảnh báo và thông tin US Agent / EU Authorized Representative trước khi in ấn.
  - Gia hạn đăng ký FDA định kỳ (tháng 10-12 các năm chẵn) và cập nhật Technical File khi có thay đổi thiết kế hoặc nhà cung cấp linh kiện.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- FDA KHÔNG cấp 'Giấy chứng nhận FDA' chính thức cho cơ sở thực phẩm/mỹ phẩm thông thường; việc đăng ký FFR chỉ cấp mã số quản lý (doanh nghiệp cảnh giác với các đơn vị quảng cáo bán 'Chứng nhận FDA giả').
- Với mỗi lô hàng thực phẩm xuất sang Mỹ, BẮT BUỘC phải khai báo Prior Notice với FDA trước khi hàng đến cảng Mỹ (tối thiểu 2-8 giờ tùy phương thức vận tải).
- Dấu CE tự công bố (DoC) đòi hỏi doanh nghiệp phải có Hồ sơ kỹ thuật (Technical File) lưu giữ tại EU (thông qua Authorized Representative) tối thiểu 10 năm.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Mua các tờ 'Chứng nhận FDA' trôi nổi giá rẻ không có US Agent hợp lệ và không khai Prior Notice khi xuất hàng, dẫn đến hàng bị CBP/FDA giữ tại cảng Mỹ và tiêu hủy.
- [!] Tự ý in logo CE (hoặc nhầm lẫn với logo 'China Export') lên sản phẩm mà không có Test Report và Declaration of Conformity.
- [!] Sai định dạng bảng thành phần dinh dưỡng (Nutrition Facts) hoặc thiếu cảnh báo dị ứng trên bao bì thực phẩm xuất Mỹ.

### Checklist đầu ra bắt buộc
- [ ] Ma trận tiêu chuẩn kỹ thuật bắt buộc theo sản phẩm và thị trường (Mỹ vs EU).
- [ ] Lộ trình đăng ký FDA, US Agent và quy trình khai Prior Notice cho từng lô hàng.
- [ ] Danh mục tài liệu cần có trong Hồ sơ kỹ thuật (Technical File) và mẫu Declaration of Conformity (CE).
- [ ] Checklist kiểm tra nhãn bao bì xuất khẩu đạt chuẩn FDA/EU.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-fda-ce-ul-export-standards.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-fda-ce-ul-export-standards` (Windows) hoặc `~/.gemini/config/plugins/xnk-fda-ce-ul-export-standards` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-fda-ce-ul-export-standards/` vào `.agents/skills/xnk-fda-ce-ul-export-standards` hoặc `.claude/skills/xnk-fda-ce-ul-export-standards`.

### Cấu trúc tệp trong Repository
```text
xnk-fda-ce-ul-export-standards/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-fda-ce-ul-export-standards/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
