# Đánh giá & Khắc phục Lỗi Hiển thị "Công thức / Lệnh tiêu biểu của thư viện" trên `TeXAtlas`

- **Ngày đánh giá:** `2026-12-05`
- **Phạm vi:** `TeXAtlas/src/components/overview/LibraryOverview.tsx` (áp dụng chung cho cả 9 thư viện `*Compute`)
- **Trạng thái:** Đã triển khai và kiểm chứng (`lint` + `build` đạt)

---

## 1. Hiện tượng & Nguyên nhân gốc rễ

Trên trang tổng quan thư viện (`LibraryOverview.tsx`), mục **"Công thức tiêu biểu của thư viện"** luôn báo lỗi đỏ *"Không thể render công thức: Undefined control sequence"* đối với toàn bộ 9 gói `*Compute` do **2 nguyên nhân đồng thời**:

1. **Chọn sai lệnh đại diện (`commands[0]` thuộc Nhóm 1):**
   - Mã nguồn cũ lấy cứng `activeLibrary.majorGroups[0]?.groups[0]?.commands[0]?.exampleCode`.
   - Sau đợt chuẩn hóa `AGENTS.md` §9.1, Nhóm 1 của tất cả 9 gói đều là `1. Cấu hình, Phiên bản & Phạm vi`, nên `commands[0]` luôn là `\<Pfx>Version` (ví dụ: `Phiên bản \texttt{fastcalc}: \textbf{\CalcVersion}`) — hoàn toàn không phải lệnh toán học hay đồ họa đặc trưng của thư viện.
2. **Dùng sai trình render (`MathRenderer` / KaTeX thay vì `LatexLiveRenderer` / TeX Live):**
   - Mã nguồn cũ truyền `exampleCode` vào `<MathRenderer latex={firstSampleLatex} macros={activeLibrary.macros} />`.
   - `activeLibrary.macros` là `{}` (rỗng) và KaTeX thuần phía client không hỗ trợ các macro gói `*Compute` (`\CalcVersion`, `\TrigAngle`, `\texttt`, `\textbf`, `tikzpicture`, ...), dẫn tới lỗi `Undefined control sequence` trên mọi gói.

---

## 2. Giải pháp Khắc phục Triệt để

Chỉnh sửa [LibraryOverview.tsx](../../TeXAtlas/src/components/overview/LibraryOverview.tsx):

1. **Hàm chọn lệnh tiêu biểu `pickFeaturedCommand(library)`:**
   - Lọc bỏ nhóm đầu tiên bắt đầu bằng `1.` (`1. Cấu hình, Phiên bản & Phạm vi`), ưu tiên lấy lệnh đầu tiên có `exampleCode` khác rỗng ở nhóm chuyên môn kế tiếp (fallback về Nhóm 1 nếu thư viện không có nhóm nào khác).
2. **Render bằng TeX Live thật (`LatexLiveRenderer`) kèm mã nguồn (`LatexCodeBlock`):**
   - Thay thế `<MathRenderer>` bằng `<LatexCodeBlock code={featuredCommand.exampleCode} label="LaTeX Example" />` và `<LatexLiveRenderer key={`${activeLibrary.id}::${featuredCommand.id}`} packageId={activeLibrary.id} code={featuredCommand.exampleCode} immediate={true} fallbackLatex={featuredCommand.previewLatex} macros={activeLibrary.macros} />`.
   - Hiển thị rõ tên lệnh (`featuredCommand.name`) và mô tả tóm tắt (`featuredCommand.summary`) ngay tại tiêu đề mục.

---

## 3. Kết quả Kiểm chứng

| Lệnh kiểm tra | Kết quả |
| :--- | :--- |
| `npm run lint --prefix TeXAtlas` (`tsc --noEmit`) | **Đạt (`exit 0`)** |
| `npm run build --prefix TeXAtlas` (`vite build`) | **Đạt (`exit 0`)** |
