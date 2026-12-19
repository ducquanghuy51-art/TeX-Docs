# Quy tắc Dự án `TeX-Compute Packages`

Tài liệu quy chuẩn đầy đủ nằm tại `docs/design/design-000_2026-12-02_package-structure-rules.md`.

## 1. Phân cấp Dự án Tổng thể & Dự án Con

- **Dự án tổng thể (`TeX-Compute Packages/`):** Kho lưu trữ cấp cao quản lý kiến trúc chung, kế hoạch/đánh giá cấp workspace trong `docs/`, và tập hợp các gói LaTeX con. Thư mục `_backups/` chỉ dùng để lưu trữ dự phòng (không chỉnh sửa trực tiếp). Công cụ QA dùng chung cho 9 gói nằm ở `tools/`; cấu hình riêng của từng gói ở `<Pkg>/qa/config.py`, còn `gate/check.py`, `qa/check_api.py`, `qa/lint_dag.py`, `qa/qa.py` trong gói chỉ gọi sang `tools/` (riêng `qa.py` của `GeoCompute`, `LinAlgCompute` và `ProbCompute` là bộ kiểm thử riêng của gói).
- **Các dự án con (`<PkgName>Compute/`):** Gồm 9 gói độc lập (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`). Cả 9 gói là thư mục thường trong Git monorepo `TeX Docs` (không phải submodule, không có `.git` riêng); mỗi gói có `AGENTS.md` ở gốc gói kế thừa quy tắc này.

## 2. Quy tắc Thư mục `docs/` & Đặt tên Tài liệu

Áp dụng cho **dự án tổng thể** và **tương tự cho các dự án con**:

```text
docs/
├── README.md        # Chỉ mục tài liệu (nếu có)
├── design/          # Lưu tài liệu thiết kế, kiến trúc, quy chuẩn
├── plans/           # Lưu kế hoạch triển khai
├── reviews/         # Lưu báo cáo rà soát, kiểm toán, đánh giá
└── templates/       # Khuôn mẫu dùng chung cấp workspace (examples/, class-sync-demo/)
```

- **Định dạng đặt tên tệp bắt buộc:**
  ```text
  <tiền-tố>-<STT>_<YYYY-MM-DD>_<nội-dung-ngắn-không-dấu>.md
  ```
  - `docs/design/` → tiền tố `design-` (ví dụ: `design-000_2026-12-02_package-structure-rules.md`)
  - `docs/plans/` → tiền tố `plan-` (ví dụ: `plan-001_2026-12-02_chuan-hoa-tai-lieu.md`)
  - `docs/reviews/` → tiền tố `rev-` (ví dụ: `rev-001_2026-12-02_danh-gia-cau-truc.md`)
  - `<STT>`: 3 chữ số (`001`, `002`, ...; `000` cho quy chuẩn gốc). `<YYYY-MM-DD>`: ngày ISO-8601. `<nội-dung>`: chữ thường không dấu, nối bằng `-`, phân tách 3 cụm bằng `_`.
- **Lưu ý chuyển tiếp:** Tài liệu cấp dự án tổng thể đã gom về `docs/` tại gốc; riêng tại 9 gói con vẫn còn các thư mục `design/`, `plans/`, `reviews/` cũ ở cấp 1 (`gate/check.py` của 9 gói đang kiểm tra `plans/` ở cấp 1). Không tự ý di chuyển hàng loạt các thư mục cũ trong 9 gói con khi chưa có kế hoạch migration đồng bộ và cập nhật `gate/check.py`.

## 3. Quy tắc Chuẩn cho Các Dự án con `*Compute` (theo `design-000`)

- **Cấu trúc chuẩn một gói `<PkgName>Compute/`:**
  - Gốc gói: `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` và `AGENTS.md`.
  - Thư mục chuẩn: `src/`, `drivers/`, `tests/` (`bench/`, `visual/baseline/`), `testfiles/`, `qa/`, `examples/` (`common/`, `example-NN_YYYY-MM-DD_<mo-ta>/`), `api/`, `manuals/`, `design/`, `plans/`, `reviews/` (vị trí hiện tại; đích sau migration là `docs/{design,plans,reviews}/`, xem mục 2), `scripts/`, `support/`, `gate/`, `build/`.
- **Tên mã nguồn:** Chữ thường (`lowercase`), phân tách bằng `-` (`<pkg>.sty`, `<pkg>-<module>.code.tex`), không tạo hai tệp chỉ khác hoa/thường (Windows NTFS).
- **Điều CẤM tuyệt đối:**
  1. Không thêm tệp/thư mục ngoài chuẩn ở gốc gói (`bench/`, `tools/`, `src-draw/`, `core/`, `module1/`, `evaluation/`, `attic/`).
  2. Không nạp tương đối `\file_input:n { src/... }`; phải nạp phẳng để `l3build` hoạt động độc lập.
  3. Không trộn mã trình bày (TikZ, `\textbf`, màu sắc, bảng biểu, đề thi) vào `src/` — phải đặt ở `drivers/`.
  4. Không đặt `.sty`/`.code.tex`/`.log`/`.aux` vào `api/`.
  5. Không commit artifacts biên dịch (`*.aux`, `*.log`, `*.out`, `*.toc`, `*.listing`, `texput.log`, `build/`, `__pycache__/`).
  6. Không sửa trực tiếp tệp sinh tự động (`assemble.lua`, `gen-docs.lua`); phải sửa nguồn trong `src/` rồi chạy lại script.
  7. Không tự tạo driver/test giả.
- **Checklist kiểm chứng trước khi kết thúc công việc trên gói `<Pkg>`:**
  1. Kiểm tra cấu trúc & định tuyến tệp/tên tệp đúng chuẩn.
  2. Chạy `python <Pkg>/gate/check.py` → `exit 0`.
  3. Nếu có `qa/lint_dag.py`: chạy `python <Pkg>/qa/lint_dag.py` → `exit 0`.
  4. Nếu sửa mã nguồn/driver/testfile: chạy `l3build check` trong `<Pkg>/` → `All checks passed`.
  5. Nếu thêm/sửa `.tex` trong `tests/` hoặc `examples/`: chạy `python <Pkg>/qa/qa.py` trên `pdflatex`, `xelatex`, `lualatex`.
  6. Cập nhật `<Pkg>/CHANGELOG.md` (`[Unreleased]`), `<Pkg>/api/README.md`, `<Pkg>/examples/README.md` nếu liên quan.

## 4. Quy chuẩn Ví dụ Thực tế (`examples/`)

Quy chuẩn đầy đủ nằm tại `docs/design/design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md` (và quy tắc ràng buộc tại `.agents/rules/example-standards.md`). **Mọi ví dụ luôn phải nằm trong một thư mục con riêng** theo đúng quy tắc đặt tên `examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/` với tệp `.tex` và `.pdf` chính trùng tên thư mục (cấm đặt tệp rời trực tiếp ở `examples/`). Mọi ví dụ tạo mới phải ưu tiên bài toán thực tế (`Real-World Case Study`) hoặc SGK/đề thi chuẩn (`Exam / Textbook Problem`), ghi rõ nguồn gốc, và gồm đủ **6 thành phần bắt buộc**:

1. **Khung Metadata bài toán** (tiêu đề, gói & lệnh trọng tâm, phân loại, nguồn gốc, engine QA).
2. **Đề bài chuẩn** (đầy đủ giả thiết, điều kiện, đơn vị, ký hiệu chuẩn).
3. **Kết quả trực quan & Lời giải tự động** (sinh trực tiếp từ gói qua `\*Val`/`\*Print`/`\*Get`; cấm hard-code kết quả).
4. **Mã nguồn sử dụng gói** (dùng bộ tiền tố chuẩn `design-013`, khuyến nghị `tcblisting` / Single Source of Truth).
5. **Bảng các gói phụ trợ & Mục đích sử dụng** (liệt kê mọi gói ngoài gói chính và vai trò tương ứng).
6. **Đánh giá & Đề xuất tính năng mới cho gói** (điểm mạnh, điểm ma sát, đề xuất lệnh/khóa mới hoặc xác nhận chưa phát sinh đề xuất).

## 5. Quy chuẩn API, Tiền tố, Cú pháp Lệnh & Hệ thống Theme (`design-012`, `013`, `015`, `016`)

Quy tắc chi tiết nằm tại `.agents/rules/api-syntax-and-theme-standards.md`. Mọi lệnh/khóa/driver mới hoặc chỉnh sửa trên 9 gói `*Compute` **bắt buộc** tuân thủ:

1. **API (`design-012`) & Tiền tố (`design-013`):** Đủ 3 tệp `api/` (`README.md`, `*-user-api.md`, `*-developer-api.md`, khung `8+6`); lệnh công khai mới phải dùng đúng tiền tố chuẩn (`\Calc*`, `\Geo*`, `\Graph*`, `\LP*`, `\Prob*`, `\Seq*`/`\Fin*`, `\Set*`/`\Logic*`, `\Stat*`, `\Trig*`).
2. **Driver vẽ & Theme (`design-015`):** Nạp driver rời theo L1 (`[draw]`, `[nodraw]`, `[table]`, `[all]`) kèm guard báo lỗi; hỗ trợ đủ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) với `\<Pfx>Theme[*]` và `\<Pfx>DefineTheme`.
3. **Cú pháp lệnh & Khóa (`design-016`):**
   - Dùng cú pháp đơn thức `{ m O{} }`: `\<Pfx><Cmd>{<id>}[<keys>]` (**cấm** `[id=<id>, <keys>]` và **cấm** lặp `id=` trong `[...]`).
   - `\<Pfx>Val{<id>.<prop>}` dùng `\NewExpandableDocumentCommand { m }`; `\<Pfx>Get{<id>.<prop>}[into=\macro]`; `\<Pfx>Print{<id>.<prop>}[<opts>]`; `\<Pfx>Draw*{<id>}[<opts>]`.
   - **100% khóa `kebab-case`** (cấm `snake_case`/`camelCase`); **cấm tuyệt đối** argspec `g` và `{}`/`o` peek thủ công.

## 6. Quy tắc Quản trị: Bắt buộc Ghi Chuẩn hóa vào Quy tắc

- **Sau khi hoàn tất bất kỳ đợt chuẩn hóa nào (`design-NNN`), bắt buộc phải ghi rõ nội dung chuẩn hóa đó vào `AGENTS.md` và thư mục `.agents/rules/` ngay trong cùng đợt triển khai** để mọi lần thực hiện tiếp theo đều tự động tuân thủ nghiêm ngặt, không trôi lại chuẩn cũ.

## 7. Quy chuẩn Kiểm thử Hồi quy `l3build` (`design-017`, `T-Full`)

Quy tắc chi tiết nằm tại `.agents/rules/testing-standards.md` (và `docs/design/design-017_2026-12-02_chuan-hoa-kiem-thu-hoi-quy-l3build-t-full.md`). Mọi gói `*Compute` **bắt buộc** duy trì:

1. **Độ phủ ≥ 85% lệnh công khai** trong `testfiles/*.lvt`, đặt tên `<pkg>-NNN-<mo-ta>.lvt`, gồm đủ 2 bài kiểm thử hợp đồng `<pkg>-900-contract-syntax-theme.lvt` (tiền tố `design-013`, cú pháp `{ m O{} }` `design-016`, `4+1` theme `design-015`) và `<pkg>-901-nodraw-guard.lvt` (guard `[nodraw]`).
2. **Tệp `.lvt`/`.tlg` thuần ASCII, tương thích 3 engine (`pdftex`, `xetex`, `luatex`):** không đặt `\ExplSyntaxOn`/`\makeatletter` trong `\TEST{...}{...}`, bọc đầu ra TikZ/bảng biểu trong `\OMIT \hfuzz=\maxdimen \hbadness=10000 ... \par \TIMO`, và chỉ ghi giá trị xác định dạng ASCII qua `\TYPE{...}`.

## 8. Quy chuẩn Giao diện, Phân nhóm & Hiển thị trên `TeXAtlas`

Quy chuẩn chi tiết nằm tại `.agents/rules/texatlas-and-compute-sync-standards.md`. Mọi thư viện `*Compute` hiện tại và sau này khi đồng bộ lên `TeXAtlas` **bắt buộc** tuân thủ:

- **Bố cục giao diện (`TeXAtlas/src/App.tsx`):** Khóa chiều cao theo viewport (`h-screen overflow-hidden`) để thanh sidebar trái (`Sidebar` với `<nav className="flex-1 overflow-y-auto">`) tự cuộn độc lập khi danh sách lệnh dài, trong khi phần hiển thị bên phải (`TopBar` + `main`) luôn cố định vị trí trên màn hình và tự cuộn nội dung riêng khi cần.
- **Phân nhóm khoa học trong `TeXAtlas/scripts/sync-compute-libraries.mjs`:**
  - Nhóm đầu tiên luôn là **`1. Cấu hình, Phiên bản & Phạm vi`** (không trộn lệnh thao tác đối tượng như `\CalcSetParams` vào Nhóm 1).
  - Các lệnh vẽ phải **tách theo đối tượng** (Khung nhìn/Hệ trục/Tổng hợp; Đường cong/Đường thẳng; Điểm/Nhãn/Ký hiệu; Miền/ODE/3D); tách riêng Bảng biến thiên, Chiếu 3D, Xuất JSON; nhóm cuối cùng luôn là **`Hệ thống Theme`**.
  - Lệnh đa năng theo `type=` (như `\GeoSolve`) phải tách thành nhóm chuyên biệt phân chia theo từng `type`, liệt kê **đầy đủ 100% khóa tham số** (`SyntaxParameter { token, required, description }`), **tuyệt đối không dùng `...`**.
- **MWE (`TeXAtlas/scripts/mwe-registry/*.mjs`):** Bắt buộc dùng đúng tên trường payload và khóa thực tế từ `src/`, cho đầu ra hiển thị thực sự (không rỗng vế phải, không `undefined`/`nan`/`???`).
- **Kiểm chứng bắt buộc trên `TeXAtlas`:** Chạy `node TeXAtlas/scripts/sync-compute-libraries.mjs`, `npm run lint --prefix TeXAtlas`, `npm run build --prefix TeXAtlas`, và `node TeXAtlas/scripts/verify-renders.mjs <pkg-id> --strict` (`pdflatex` + `pdftotext` + quét `.log`) → `failed=0`.

## 9. Quy chuẩn Chuẩn hóa Đối xứng Giữa Các Gói `*Compute` (`GeoCompute` ↔ `FuncCompute`)

Quy chuẩn chi tiết nằm tại `.agents/rules/texatlas-and-compute-sync-standards.md`. Mọi gói `*Compute` hiện tại và tương lai phải bảo đảm tính đối xứng ở 3 trụ cột sau:

1. **Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi`):**
   - Đủ bộ 3 lệnh Phiên bản: `\<Pfx>Version`, `\<Pfx>VersionDate` (`\NewExpandableDocumentCommand`), và `\<Pfx>RequireVersion { m }` (`version-too-old`).
   - Toàn bộ lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` (cấm `\cs_new_protected:Npn` thô cho lệnh `\<Pfx>*`).
   - Cấu hình tập trung `\<Pfx>Setup { m }` (gồm `on-error={error,warning,silent}`, `locale`, `backend`/tùy chọn số học), kèm `\<Pfx>SetupPush`, `\<Pfx>SetupPop`, `\<Pfx>ScopeBegin`, `\<Pfx>ScopeEnd` (môi trường `<Pfx>Scope`), và `\<Pfx>ClearWorkspace`.
2. **Truy xuất Giá trị & An toàn mở rộng `expl3`:**
   - `\<Pfx>Val{<id>.<field>}` phải mở rộng khóa động (`\prop_item:ce` sau `\tl_trim_spaces:n`) để không trả về rỗng; đồng thời cung cấp `\<Pfx>ValStrict{<id>.<field>}` phát lỗi `l3msg` khi thiếu payload hoặc sai tên trường.
   - Hàm đánh giá `expl3` dùng trong `\tl_set:Ne` (như `piecewise`) phải thuần expandable (đệ quy đuôi `\q_recursion_tail`/`\q_recursion_stop`, cấm `\tl_map_inline:nn`), tách danh sách nhánh bằng `\clist_map_function:nN`, và không dùng `\tl_trim_spaces:n` lên token chưa mở rộng.
3. **Hệ thống Theme đối xứng:**
   - Đủ `4+1` theme `kebab-case` (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) + cầu nối `.cls`; mỗi gói **chỉ được phép có đúng 3 lệnh Theme công khai** (`\<Pfx>Theme { s m }`, `\<Pfx>DefineTheme { m O{sgk-vietnam} m }`, `\<Pfx>ThemeStyle { m }`); mọi khóa `theme=` ở driver vẽ đều phải qua chuẩn hóa tên theme.
   - **Cấm tuyệt đối** xuất hiện lệnh công khai quản lý theme/style phân mảnh hoặc alias vẽ TikZ đời cũ (`*Tikz*`, `*TikzSet`, `*DrawSet`, `*TikzDefineStyle`, `*PlotSetTheme*`, `*PlotDefineTheme*`, `*PlotThemeColor`, `*PlotThemePattern`, `*TkzTabTheme`) — mọi lệnh vẽ dùng thống nhất tiền tố `\<Pfx>Draw*` và `\<Pfx>ExportCoords`. Quy tắc này được kiểm tra tự động trong `TeXAtlas/scripts/sync-compute-libraries.mjs`.
