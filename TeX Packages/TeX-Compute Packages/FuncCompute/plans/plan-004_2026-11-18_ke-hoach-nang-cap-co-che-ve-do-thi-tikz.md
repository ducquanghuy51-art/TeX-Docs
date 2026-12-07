# VAI TRÒ & MỤC TIÊU
Bạn là Kiến trúc sư Trưởng Phần mềm (Chief Software Architect) và Quản lý Dự án Kỹ thuật (Technical Project Manager) chuyên về hệ sinh thái LaTeX3 (`expl3`) và TikZ.

Dựa trên toàn bộ nội dung của báo cáo kiểm toán `rev-005_2026-11-18_danh-gia-co-che-truyen-du-lieu-tikz-va-ve-do-thi.md`, nhiệm vụ của bạn là lập một **Kế hoạch Thực thi Kỹ thuật Chi tiết (Detailed Engineering Execution Plan & Roadmap)**. Kế hoạch này phải chuyển hóa 4 tầng nâng cấp và các hạng mục P0, P1, P2 trong báo cáo thành một trình tự làm việc cụ thể, an toàn, và có thể nghiệm thu rõ ràng.

Lưu toàn bộ kế hoạch vào thư mục `plans/` theo tên sau:
- `plans/plan-004_2026-11-18_ke-hoach-nang-cap-co-che-ve-do-thi-tikz.md`

**RÀNG BUỘC KẾ HOẠCH (CONSTRAINTS):**
1. **Tuân thủ quy trình phát triển:** Kế hoạch phải chia làm nhiều Phase (Giai đoạn) hoặc Sprint (Chu kỳ). Mỗi Phase phải đảm bảo khả năng biên dịch (compilable), không làm vỡ kiến trúc cũ (backward compatible), và phải đi kèm tiêu chí nghiệm thu qua bộ test `l3build`.
2. **Chi tiết đến cấp độ Module/Macro:** Phải liệt kê chính xác file nào cần tạo mới, file nào cần cập nhật, các hàm nội bộ `expl3` (`\__fastcalc_...`) và lệnh người dùng (`\FastCalc...`) dự kiến sẽ được thêm vào.
3. **Mô tả Giải pháp Kỹ thuật Cốt lõi:** Tóm tắt giải pháp thuật toán cho các thách thức lớn (như thuật toán Liang-Barsky để cắt tiệm cận xiên, hay thuật toán Heckbert chia vạch Nice Ticks).

---

# CẤU TRÚC KẾ HOẠCH BẮT BUỘC TRONG TỆP `plan-004`

Kế hoạch của bạn phải trình bày bằng tiếng Việt chuyên nghiệp, theo bố cục sau:

## 1. Tóm tắt Kế hoạch (Executive Roadmap Summary)
- Tuyên bố mục tiêu của kế hoạch (chuyển đổi từ vẽ đồ thị thủ công 25 dòng sang API 1 chạm 4 dòng, khắc phục méo hình và quản lý theme tập trung).
- Lịch trình triển khai tổng quan (Tóm lược P0 $\to$ P1 $\to$ P2).
- Tuyên bố về khả năng tương thích ngược (100% Backward Compatibility).

## 2. Giai đoạn 1 (P0): Tích hợp Theme Engine và Các Driver Render Chuyên biệt
Mục tiêu: Loại bỏ boilerplate thủ công cho người dùng vẽ bằng tay (vẽ tiệm cận, tiếp tuyến, nhãn).
- **Task 1.1: Đóng gói Built-in Theme Engine.**
  - Tạo mới file `drivers/fastcalc-themes.code.tex`.
  - Định nghĩa API người dùng: `\FastCalcSetTheme`, `\FastCalcDefineTheme`.
  - Đưa 6 theme chuẩn vào file.
- **Task 1.2: Bổ sung các Primitive Rendering Tools.**
  - Cập nhật file: `drivers/fastcalc-tikz-driver.sty`.
  - Triển khai `\FastCalcTikzAsymptotes`: Mô tả sơ lược cách cắt đoạn thẳng theo khung chữ nhật (Liang-Barsky).
  - Triển khai `\FastCalcTikzTangents`.
  - Triển khai `\FastCalcTikzLabelPoints`: Mô tả cơ chế nhận diện cực đại/cực tiểu/nghiệm để chọn vị trí `above`, `below`, `below right`.
- **Tiêu chí nghiệm thu Giai đoạn 1:** Các lệnh hoạt động độc lập, file ví dụ `example-002` giảm được 30% số dòng code (không cần vòng lặp thủ công).

## 3. Giai đoạn 2 (P1): Động cơ Viewport, Auto-Scaling và Nice Ticks
Mục tiêu: Chống méo hình khi $X \neq Y$, lưới tọa độ tự động. Đây là phần phức tạp nhất.
- **Task 2.1: Xây dựng Động cơ Viewport.**
  - Tạo file mới: `drivers/fastcalc-viewport.code.tex`.
  - Cơ chế nhận diện tự động tọa độ `xmin`, `xmax`, `ymin`, `ymax` từ dữ liệu đầu vào.
- **Task 2.2: Thuật toán Nice Ticks.**
  - Mô tả cách dùng `l3fp` để chia vạch theo bộ $\{1, 2, 2.5, 5\} \times 10^k$.
  - Cơ chế đặc biệt: Chế độ `ticks=pi` cho hàm lượng giác.
- **Task 2.3: Ánh xạ Kích thước Vật lý (Physical Mapping).**
  - Hàm quy đổi $(\tilde{x}, \tilde{y}) \in [0, W] \times [0, H]$ (cm) để đảm bảo hình luôn nằm gọn trong `width x height`.
  - Nội suy biên `y_clip` trong tầng `Core.Exporter` (cắt tiệm cận đứng chính xác tại $\pm y_{\text{clip}}$).
- **Tiêu chí nghiệm thu Giai đoạn 2:** Có thể vẽ đồ thị $y = x^3 - 300x$ vào khung $8cm \times 6cm$ mà chấm tròn tiếp điểm vẫn tròn (không bị méo dẹt).

## 4. Giai đoạn 3 (P2): Hoàn thiện Lớp API Đồ Thị Một Chạm (High-Level One-Liner)
Mục tiêu: Đưa trải nghiệm vẽ đồ thị lên ngang hàng với `\FastCalcTkzTab`.
- **Task 3.1: Xây dựng lệnh `\FastCalcPlot`.**
  - Cập nhật/Tạo mới file: `drivers/fastcalc-tikz-driver.sty` hoặc module riêng.
  - Phân tích cú pháp `l3keys` cho lệnh `\FastCalcPlot{...}`.
  - Sơ đồ luồng (Pipeline) chạy ngầm: *Quét Dữ liệu $\to$ Chạy Viewport $\to$ Mở TikZ (set Theme) $\to$ Vẽ Trục/Lưới $\to$ Vẽ Đường cong & Điểm $\to$ Đóng TikZ.*
- **Tiêu chí nghiệm thu Giai đoạn 3:** Khôi phục lại một đồ thị trong `example-004` (ví dụ hàm $y = \frac{x^2 - x + 1}{x-1}$) đúng y nguyên nhưng chỉ cần 4 dòng mã `\FastCalcPlot`.

## 5. Quy trình Kiểm thử và Đóng gói (Testing & Release Strategy)
- Cách tích hợp các thay đổi vào bộ test `l3build` hiện tại (bảo vệ các `.tlg` file).
- Cập nhật tài liệu API Reference (`api-002`) và Manual (`manuals/*`).
- Phát hành (Release script).

---

**LƯU Ý DÀNH CHO AI:** Hãy tư duy như một kiến trúc sư kỹ thuật. Văn phong cần sắc bén, ngắn gọn, đi trực tiếp vào cấu trúc dữ liệu, thuật toán và module. Đừng viết chung chung, hãy dùng chính xác tên các macro và file đã có trong dự án.