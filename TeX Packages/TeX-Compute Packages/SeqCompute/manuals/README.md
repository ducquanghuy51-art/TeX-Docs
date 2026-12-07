# Bộ Tài liệu Hướng dẫn Sử dụng `fastseq` (`v3.0.0`)

Chào mừng bạn đến với bộ tài liệu hướng dẫn sử dụng chính thức dành cho người dùng cuối của gói LaTeX **`fastseq` (`v3.0.0`)** — bộ công cụ tính toán chính xác dãy số, cấp số, giới hạn, quy nạp, toán tài chính Chuyên đề 12.3, khảo thí THPT 2025+ và vẽ đồ họa TikZ chuẩn SGK Việt Nam.

* **Đặc điểm nổi bật:** Chạy hoàn toàn bằng TeX thuần, không cần `--shell-escape`, không cần cài Lua bên ngoài, tính số nguyên lớn ($2^{64}-1$, $50!$) không tràn số và tự động vẽ biểu đồ sắc nét.
* **Engine hỗ trợ:** `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`.

---

## 1. Bản đồ 8 Tập Manual

| Tập | Tệp tài liệu | Nội dung chính | Số lệnh phủ |
| :---: | :--- | :--- | :---: |
| **Tập 1** | [manual-01 — Khởi động nhanh & Quy tắc sử dụng](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) | Cài đặt, 3 mẫu Preamble, bài thực hành 60 giây & 6 Quy tắc vàng | Nền tảng |
| **Tập 2** | [manual-02 — Cấp số, Tổng & Truy xuất dữ liệu](manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md) | CSC, CSN, kiểm định/tìm $m$, số tuần hoàn, tìm chỉ số, tính tổng & bộ 3 truy xuất | **9** |
| **Tập 3** | [manual-03 — Dãy số, Truy hồi, Sai phân, Giới hạn & Quy nạp](manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md) | Công thức tổng quát, truy hồi, bảng sai phân, biến đổi dãy, giới hạn 6 dạng & quy nạp 10.1 | **6** |
| **Tập 4** | [manual-04 — Toán Tài chính Chuyên đề 12.3](manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md) | Lãi đơn, lãi kép & lạm phát, gửi góp, vay trả góp EMI/gốc đều, quỹ rút tiền & so sánh | **6** |
| **Tập 5** | [manual-05 — Bảng biểu, Lời giải SGK & Khảo thí THPT 2025+](manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) | Bảng số hạng, lời giải tự luận SGK, lịch trả nợ, bộ 4 ý Đúng/Sai & trả lời ngắn 4 ô | **9** |
| **Tập 6** | [manual-06 — Đồ họa TikZ: Theme & Trực quan hóa Dãy số](manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md) | Theme 3 tầng (5 Preset, 16 màu, `sketch`), đồ thị $(n,u_n)$, Cobweb, tổng riêng phần & CSN hình học | **6** |
| **Tập 7** | [manual-07 — Đồ họa TikZ Tài chính & Tích hợp Nâng cao](manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md) | Dòng tiền, cột chồng Gốc+Lãi (`exam-bw`), so sánh phương án, xuất tọa độ & Smart Context | **4** |
| **Tập 8** | [manual-08 — Xử lý Lỗi, Bẫy Thường gặp & Tra cứu Nhanh](manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md) | Từ điển 20 thông báo lỗi, Checklist 10 bẫy phổ biến, Sổ tay 19 loại đối tượng & 4 Kịch bản tổng hợp | Tổng hợp |

---

## 2. Lộ trình Đọc Nhanh Theo Vai trò

| Vai trò Người dùng | Lộ trình Đề xuất |
| :--- | :--- |
| **Giáo viên Toán 11 (Cấp số, Dãy số & Giới hạn)** | `manual-01` $\to$ `manual-02` $\to$ `manual-03` $\to$ `manual-05` $\to$ `manual-06` |
| **Giáo viên Chuyên đề 10.1 (Quy nạp) & 12.3 (Tài chính)** | `manual-01` $\to$ `manual-03` (Quy nạp) $\to$ `manual-04` $\to$ `manual-05` $\to$ `manual-07` |
| **Giáo viên Soạn Đề thi THPT 2025+ (Phần II & III)** | `manual-01` $\to$ `manual-02` (Truy xuất) $\to$ `manual-05` (Khảo thí) $\to$ `manual-08` |
| **Tác giả Slide Beamer & Sách Chuyên khảo** | `manual-01` $\to$ `manual-06` (Theme 3 tầng, `step=beamer`, `sketch`) $\to$ `manual-07` $\to$ `manual-08` |

---

## 3. Chỉ mục Tra nhanh 40 Lệnh Công khai

| Nhóm chuyên môn | Lệnh LaTeX2e | Tập tài liệu |
|---|---|---|
| **Cấp số & Tổng (6 lệnh)** | `\SeqAP`, `\SeqGP`, `\SeqCheck`, `\SeqRepeatDecimal`, `\SeqFindIndex`, `\SeqSum` | [Tập 2](manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md) |
| **Truy xuất dữ liệu (3 lệnh)** | `\SeqVal`, `\SeqPrint`, `\SeqGet` | [Tập 2](manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md) |
| **Dãy số, Giới hạn & Quy nạp (6 lệnh)** | `\SeqFormula`, `\SeqRecurrence`, `\SeqDiff`, `\SeqTransform`, `\SeqLimit`, `\SeqInduction` | [Tập 3](manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md) |
| **Toán Tài chính CĐ 12.3 (6 lệnh)** | `\FinSimple`, `\FinCompound`, `\FinSavings`, `\FinLoan`, `\FinAnnuity`, `\FinCompare` | [Tập 4](manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md) |
| **Bảng biểu & Lời giải SGK (6 lệnh)** | `\SeqPrintTermsTable`, `\SeqExplainProgression`, `\SeqExplainLimit`, `\SeqPrintInduction`, `\FinPrintSchedule`, `\FinExplainPlan` | [Tập 5](manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) |
| **Khảo thí THPT 2025+ (3 lệnh)** | `\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer` | [Tập 5](manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) |
| **Theme & Đồ họa Dãy số (6 lệnh)** | `\SeqTikzSet`, `\SeqTikzDefineStyle`, `\SeqTikzPlot`, `\SeqTikzCobweb`, `\SeqTikzPartialSums`, `\SeqTikzGeometric` | [Tập 6](manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md) |
| **Đồ họa Tài chính & Tọa độ (4 lệnh)** | `\FinTikzCashFlow`, `\FinTikzBreakdown`, `\FinTikzCompare`, `\SeqTikzExportCoords` | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md) |
