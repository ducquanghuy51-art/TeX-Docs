# Bộ Tài liệu Hướng dẫn Sử dụng `fastset` (`v3.0.0`)

Chào mừng bạn đến với bộ **Manual Người dùng Toàn diện** của gói LaTeX **`fastset` (`v3.0.0`)** — giải pháp tính toán chính xác, trình bày lời giải tự luận chuẩn SGK, động cơ khảo thí THPT 2025+ và vẽ đồ họa TikZ cho Toán phổ thông & Toán rời rạc.

---

## 1. Bản đồ 8 Tập Manual Chuyên đề

| Tập | Tệp tài liệu | Nội dung trọng tâm | Số lệnh phủ |
| :---: | :--- | :--- | :---: |
| **Tập 1** | [`manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md`](./manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) | Cài đặt, 3 mẫu Preamble đa engine, Bài thực hành 60 giây & 6 Quy tắc vàng | *(Nền tảng)* |
| **Tập 2** | [`manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md`](./manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md) | Tập con $\mathbb{R}$, Giải BPT, Bài toán tham số $m$ & Bộ ba Truy xuất | **9** |
| **Tập 3** | [`manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md`](./manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md) | Tập hữu hạn, Tập lũy thừa $2^{50}$, $A \subseteq X \subseteq B$, Đề-các & Biểu đồ Ven | **6** |
| **Tập 4** | [`manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md`](./manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md) | Logic mệnh đề, Tương đương/Suy diễn, ĐK Cần–Đủ, Lượng từ & Karnaugh | **6** |
| **Tập 5** | [`manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md`](./manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md) | Lời giải tự luận chuẩn SGK, Bảng chân trị & Đề thi THPT 2025+ | **9** |
| **Tập 6** | [`manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md`](./manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md) | Theme Engine 3 tầng, Trục số thực, So sánh nhiều trục & Tháp tập số | **5** |
| **Tập 7** | [`manual-07_2026-11-22_do-hoa-tikz-ven-hasse-de-cac-karnaugh-va-toa-do.md`](./manual-07_2026-11-22_do-hoa-tikz-ven-hasse-de-cac-karnaugh-va-toa-do.md) | Vẽ Ven tô miền, Biểu đồ Hasse, Lưới Đề-các, Bìa Karnaugh & Tọa độ | **5** |
| **Tập 8** | [`manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md`](./manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md) | Từ điển 20 mã lỗi `l3msg`, Bẫy phổ biến, Sổ tay 16 Payload & 4 Kịch bản | *(Tổng hợp)* |

---

## 2. Lộ trình Đọc Nhanh Theo Vai trò

| Vai trò Người dùng | Lộ trình Đọc Đề xuất |
| :--- | :--- |
| **Giáo viên Toán 10 (Khoảng thực, Tham số $m$ & Biểu đồ Ven)** | `manual-01` $\to$ `manual-02` $\to$ `manual-03` $\to$ `manual-05` $\to$ `manual-06` |
| **Giáo viên Dạy Chương I — Mệnh đề, ĐK Cần–Đủ & Lượng từ** | `manual-01` $\to$ `manual-04` $\to$ `manual-05` (Bảng chân trị & Giải thích) $\to$ `manual-07` |
| **Giáo viên Soạn Đề thi THPT 2025+ (Phần II & Phần III)** | `manual-01` $\to$ `manual-02` (mục Truy xuất) $\to$ `manual-05` (mục Khảo thí) $\to$ [`manual-08`](./manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md) |
| **Giảng viên Toán Rời rạc / Bồi dưỡng HSG & Slide Beamer** | `manual-01` $\to$ `manual-03` $\to$ `manual-04` (Karnaugh) $\to$ `manual-06` & `manual-07` |

---

## 3. Chỉ mục Tra cứu 40 Lệnh Công khai (`fastset v3.0.0`)

| Lệnh | Tập Manual | Nhóm chức năng |
| :--- | :---: | :--- |
| `\SetReal`, `\SetEval`, `\SetRelation` | [`manual-02`](./manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md) | Khoảng thực & Quan hệ tập hợp |
| `\SetFromIneq` | [`manual-02`](./manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md) | Giải bất phương trình sang khoảng |
| `\SetParamInterval`, `\SetParamCondition` | [`manual-02`](./manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md) | Bài toán khoảng chứa tham số $m$ |
| `\SetVal`, `\SetPrint`, `\SetGet` | [`manual-02`](./manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md) | Bộ ba truy xuất dữ liệu & in ấn |
| `\SetFinite`, `\SetPowerSet`, `\SetBetween`, `\SetCartesian` | [`manual-03`](./manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md) | Tập hữu hạn, Lũy thừa & Đề-các |
| `\SetVenn`, `\SetVennCount` | [`manual-03`](./manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md) | Biểu đồ Ven & Đếm/Cực trị Fréchet |
| `\LogicExpr`, `\LogicEquiv`, `\LogicTransform` | [`manual-04`](./manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md) | Logic mệnh đề & Biến đổi AST |
| `\LogicCondition`, `\LogicQuantifier`, `\LogicKarnaugh` | [`manual-04`](./manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md) | ĐK Cần–Đủ, Lượng từ & Karnaugh |
| `\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween` | [`manual-05`](./manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md) | Trình bày lời giải tự luận chuẩn SGK |
| `\LogicPrintTruthTable`, `\LogicExplain` | [`manual-05`](./manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md) | Bảng chân trị & Giải thích logic |
| `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer` | [`manual-05`](./manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md) | Động cơ khảo thí THPT 2025+ |
| `\SetTikzThemeDefine`, `\SetTikzThemeUse` | [`manual-06`](./manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md) | Theme Engine TikZ 3 tầng |
| `\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzNumberHierarchy` | [`manual-06`](./manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md) | Đồ họa trục số & Tháp tập số |
| `\SetTikzVenn`, `\SetTikzHasse`, `\SetTikzCartesian`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords` | [`manual-07`](./manual-07_2026-11-22_do-hoa-tikz-ven-hasse-de-cac-karnaugh-va-toa-do.md) | Đồ họa Ven, Hasse, Đề-các, Karnaugh & Tọa độ |

> Tài liệu tham chiếu kỹ thuật cấp thấp (`expl3` & Payload đầy đủ): xem [`api/fastset-user-api.md`](../api/fastset-user-api.md).
