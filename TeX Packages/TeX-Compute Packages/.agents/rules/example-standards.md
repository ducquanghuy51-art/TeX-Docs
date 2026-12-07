# Quy chuẩn Ví dụ Thực tế (`examples/`)

Chi tiết đầy đủ xem tại `docs/design/design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md`.
Khuôn mẫu LaTeX dùng chung (`tc-example.sty`, `example-template.tex`) nằm tại `docs/templates/examples/` và đã đồng bộ vào `<Pkg>/examples/common/` của cả 9 gói. Khi tạo ví dụ mới, **bắt buộc khởi tạo từ khuôn mẫu `tc-example.sty` / `example-template.tex`** để đảm bảo đồng bộ giao diện toàn dự án.

1. **Quy tắc Thư mục & Đặt tên Ví dụ (Bắt buộc):**
   - Mọi ví dụ **luôn phải nằm trong một thư mục con riêng** bên trong `<Pkg>/examples/`, **tuyệt đối không** đặt tệp `.tex`/`.pdf` rời trực tiếp ở `<Pkg>/examples/`.
   - Quy chuẩn tên thư mục: `example-<NN>_<YYYY-MM-DD>_<mo-ta-ngan-khong-dau>/` (`<NN>` 2 chữ số `01`, `02`, ...; `<YYYY-MM-DD>` ngày ISO-8601; `<mo-ta>` chữ thường không dấu nối bằng `-`).
   - Tên tệp `.tex` và `.pdf` chính bên trong thư mục **bắt buộc trùng khớp hoàn toàn** với tên thư mục: `examples/example-NN_YYYY-MM-DD_<mo-ta>/example-NN_YYYY-MM-DD_<mo-ta>.tex` (và `.pdf`).

2. **Định hướng & Phân loại Ví dụ:**
   - Ưu tiên hàng đầu là **`Real-World Case Study`** (bài toán thực tế) hoặc **`Exam / Textbook Problem`** (SGK GDPT 2018, đề THPT QG, HSG, giáo trình chuẩn).
   - Mọi ví dụ **bắt buộc ghi rõ nguồn gốc** (tên tài liệu/kỳ thi/năm/trang/URL hoặc đánh dấu `[Tự xây dựng theo bối cảnh thực tế — <lĩnh vực>]`). Không tạo bài toán rỗng thiếu ngữ cảnh.

3. **6 Thành phần Bắt buộc trong Nội dung Một Ví dụ (`.tex` / `.pdf`):**
   1. **Khung Metadata bài toán:** Tiêu đề, Gói & nhóm lệnh trọng tâm, Phân loại, Nguồn gốc, Engine kiểm chứng.
   2. **Đề bài chuẩn:** Nêu lại nguyên văn hoặc chuẩn mực, đầy đủ giả thiết, điều kiện, đơn vị đo trong khung `Đề bài`.
   3. **Kết quả trực quan & Lời giải tự động:** Toàn bộ số liệu, bảng, đồ thị/hình vẽ phải sinh trực tiếp từ lệnh của gói (truy xuất qua `\*Val`, `\*Print`, `\*Get`, ...).
   4. **Mã nguồn sử dụng gói:** Hiển thị rõ ràng đoạn mã sử dụng gói (khuyến nghị `tcblisting` / Single Source of Truth) và bắt buộc dùng **bộ tiền tố chuẩn mới theo `design-013`** (`\Calc*`, `\LinAlg*`, `\Geo*`, `\Graph*`, `\Prob*`, `\Seq*`/`\Fin*`, `\Set*`/`\Logic*`, `\Stat*`, `\Trig*`, `\<Pfx>Draw*`, `\<Pfx>Theme`).
   5. **Bảng các gói phụ trợ & Mục đích sử dụng:** Bảng 3 cột (`Tên gói`, `Vai trò trong ví dụ`, `Phân loại phụ thuộc`) liệt kê mọi gói bên ngoài gói chính (kể cả tệp dùng chung trong `examples/common/`).
   6. **Đánh giá & Đề xuất tính năng mới cho gói:** Ghi nhận điểm mạnh, điểm ma sát (boilerplate/thiếu khóa), và bảng đề xuất tính năng/lệnh mới (ưu tiên `P1`/`P2`/`P3`), hoặc ghi rõ chưa phát sinh đề xuất mới.

4. **Các điều CẤM tuyệt đối (Hard Rules):**
   - **KHÔNG** đặt tệp `.tex`/`.pdf` ví dụ rời trực tiếp ngoài thư mục `example-NN_YYYY-MM-DD_<mo-ta>/`.
   - **KHÔNG** hard-code kết quả tính toán bằng tay trong lời giải văn bản.
   - **KHÔNG** dùng alias cũ hoặc macro `[Deprecated]` trong ví dụ mới (trừ test tương thích riêng).
   - **KHÔNG** bỏ qua nguồn gốc bài toán, bảng các gói phụ trợ, hoặc mục đề xuất tính năng.
   - **KHÔNG** để sót artifacts biên dịch (`*.aux`, `*.log`, `*.out`, `*.listing`, `texput.log`, `missfont.log`) hay tệp `_v2` song song trong thư mục ví dụ.

5. **Checklist kiểm chứng bắt buộc trước khi chốt ví dụ:**
   1. Đúng thư mục & tên tệp `examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/` (`.tex` và `.pdf` trùng tên thư mục).
   2. Đủ 6 thành phần bắt buộc và dùng tiền tố chuẩn `design-013`.
   3. Biên dịch ra `.pdf` sạch đẹp, không lỗi `Overfull \hbox` nghiêm trọng hay chồng lấn nhãn.
   4. Chạy `python <Pkg>/qa/qa.py` pass trên `pdflatex`, `xelatex`, `lualatex` (hoặc ghi chú rõ nếu dùng `lualatex` cho `backend=lua`).
   5. Chạy `python <Pkg>/gate/check.py` → `exit 0`.
   6. Dọn sạch artifacts và cập nhật `<Pkg>/examples/README.md` + `<Pkg>/CHANGELOG.md` (`[Unreleased]`).
