# Quy chuẩn Chuẩn hóa Liên gói `*Compute` & Hiển thị trên `TeXAtlas`

Quy tắc bắt buộc áp dụng cho cả **9 gói `*Compute` hiện tại** (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`), mọi thư viện mới bổ sung trong tương lai, và giao diện/pipeline `TeXAtlas`.

---

## 1. Chuẩn hóa Nhóm 1 (`1. Cấu hình, Phiên bản & Phạm vi`)

Mọi gói `*Compute` đều phải đồng bộ Nhóm 1 theo chuẩn đối xứng giữa `GeoCompute` và `FuncCompute`:

1. **Bộ 3 lệnh Phiên bản bắt buộc:**
   - `\<Pfx>Version` (`\NewExpandableDocumentCommand { }`): trả về chuỗi phiên bản (`major.minor.patch`).
   - `\<Pfx>VersionDate` (`\NewExpandableDocumentCommand { }`): trả về ngày phát hành khớp `\ProvidesExplPackage`.
   - `\<Pfx>RequireVersion { m }` (`\NewDocumentCommand`): quy đổi `major * 1000000 + minor * 1000 + patch` và báo lỗi `l3msg` `version-too-old` nếu phiên bản đang nạp thấp hơn yêu cầu.
2. **Cấu hình tập trung & Stack ngữ cảnh:**
   - Toàn bộ lệnh công khai phải khai báo bằng `\NewDocumentCommand` hoặc `\NewExpandableDocumentCommand` (**cấm** dùng `\cs_new_protected:Npn` thô cho lệnh người dùng `\<Pfx>*`).
   - `\<Pfx>Setup { m }` tập trung các khóa cấu hình toàn cục (`on-error={error,warning,silent}`, `locale`, `backend`/tùy chọn số học đặc thù).
   - Cung cấp cặp ngăn xếp `\<Pfx>SetupPush { }` và `\<Pfx>SetupPop { }` để lưu/khôi phục trạng thái cấu hình toàn cục giữa các môi trường/hình vẽ.
3. **Phạm vi đối tượng & Dọn dẹp Workspace:**
   - Cung cấp `\<Pfx>ScopeBegin { }`, `\<Pfx>ScopeEnd { }` và môi trường `<Pfx>Scope` để cô lập và tự động thu hồi các đối tượng sinh ra bên trong phạm vi.
   - Cung cấp `\<Pfx>ClearWorkspace { }` xóa toàn bộ đối tượng đã đăng ký trong workspace (tách biệt với lệnh xóa theo danh sách tên đối tượng).
   - Không xếp lệnh thao tác thuộc tính của một đối tượng cụ thể (như `\CalcSetParams`) vào Nhóm 1; phải đặt ở Nhóm 2 (`Khai báo & Quản lý Đối tượng`).

---

## 2. Chuẩn hóa Truy xuất Giá trị, Chẩn đoán & Đánh giá `expl3`

1. **Mở rộng khóa động khi truy xuất (`\*Val` & `\*ValStrict`):**
   - Trong lệnh expandable `\<Pfx>Val{<id>.<field>}`, khi chuẩn hóa/cắt khoảng trắng tên trường (`\tl_trim_spaces:n {#2}`), **bắt buộc** dùng biến thể mở rộng khóa (ví dụ `\prop_item:ce` thay cho `\prop_item:cn`), tránh tra cứu chuỗi lệnh thô dẫn đến trả về rỗng.
   - Cung cấp `\<Pfx>ValStrict{<id>.<field>}` (`\NewDocumentCommand`, đối xứng `\GeoValStrict` / `\CalcValStrict`): phát lỗi `l3msg` (`user-unknown-payload` / `user-no-field`) khi thiếu payload hoặc gõ sai tên trường.
2. **An toàn mở rộng trong `expl3`:**
   - Các hàm đánh giá biểu thức được gọi bên trong `\tl_set:Ne` (như bộ đánh giá hàm từng khúc `piecewise`) phải là **thuần expandable** (dùng đệ quy đuôi `\q_recursion_tail` / `\q_recursion_stop`), **cấm** dùng `\tl_map_inline:nn` hay thao tác `\tex_global:D` bên trong bối cảnh mở rộng.
   - Khi phân tích danh sách phần tử phân tách bởi dấu phẩy (`branches = { {...}, {...} }`), dùng `\clist_map_function:nN` (tránh `\tl_map_function:nN` vốn xử lý nhầm dấu `,` thành phần tử rỗng).
   - Khi truyền tham số vào hàm chuẩn hóa chuỗi (`\tl_trim_spaces:n`), cần lưu ý `\tl_trim_spaces:n` bọc kết quả bằng `\exp_not:n` — phải dùng `:Ne` lên `#1` trước hoặc truyền biến `:V` rồi dùng `\tl_trim_spaces:N`.

---

## 3. Chuẩn hóa Hệ thống Theme Đối xứng

1. **Bộ 4+1 Theme chuẩn (`kebab-case`) & Cầu nối `.cls`:**
   - Mọi gói có driver vẽ phải định nghĩa thật đủ 4+1 theme chuẩn: `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`, kèm token cầu nối `.cls` (`tcCanvas`..`tcGrid`) và hook `begindocument` kiểm tra `\tcClassThemeActive`.
2. **3 Lệnh Theme chuẩn:**
   - `\<Pfx>Theme { s m }`: kích hoạt cục bộ (không `*`) hoặc toàn cục (`*`); tự chuẩn hóa `_` → `-` và alias phổ biến; ở gói có bảng biến thiên thì tự đồng bộ luôn theme cho bảng.
   - `\<Pfx>DefineTheme { m O{sgk-vietnam} m }`: kế thừa thật từ `<base>` cả style TikZ lẫn slot giá trị (không gán thô khóa vào `/tikz/*`).
   - `\<Pfx>ThemeStyle { m }`: `\NewExpandableDocumentCommand` trả về chuỗi style TikZ của `<slot>` trong theme hiện hành.
3. **Chuẩn hóa khóa `theme=` ở tầng Driver:**
   - Mọi khóa `theme=` trong lệnh vẽ (`\CalcDraw`, `\CalcDrawSubplots`, `geofigure`, ...) phải đi qua hàm chuẩn hóa tên theme trước khi tra cứu bảng đăng ký.
   - Xóa bỏ hoàn toàn các lệnh theme deprecated cũ (như `\GeoActivatePrintStyles`) khỏi `src/`, `testfiles/`, `tests/`, `api/`, và `TeXAtlas`.

---

## 4. Quy chuẩn Phân nhóm, MWE & Hiển thị trên `TeXAtlas`

1. **Giao diện (`TeXAtlas/src/App.tsx`):**
   - Khóa chiều cao theo viewport (`h-screen overflow-hidden`), thanh sidebar trái cuộn độc lập (`<nav className="flex-1 overflow-y-auto">`), vùng hiển thị bên phải (`TopBar` + `main`) luôn cố định vị trí và tự cuộn nội dung riêng.
2. **Quy tắc phân nhóm khoa học (`TeXAtlas/scripts/sync-compute-libraries.mjs`):**
   - **Nhóm 1** luôn là **`1. Cấu hình, Phiên bản & Phạm vi`**.
   - **Các nhóm vẽ** phải chia rành mạch **theo đối tượng** (ví dụ: Tổng hợp/Khung nhìn/Hệ trục riêng; Đường thẳng/Đa giác/Đường cong riêng; Đường tròn/Conic/Quỹ tích riêng; Không gian 3D riêng; Điểm/Nhãn/Ký hiệu riêng; Tích phân/ODE riêng).
   - **Tách riêng** Bảng biến thiên, Chiếu 3D, Xuất JSON thành các nhóm độc lập.
   - **Nhóm cuối cùng** của mỗi thư viện luôn là **`Hệ thống Theme`**.
   - **Lệnh đa năng theo `type=`** (như `\GeoSolve`): phải tách khỏi nhóm đo lường, phân chia thành các nhóm chuyên biệt theo chức năng của từng `type`, liệt kê **đầy đủ 100% khóa tham số** trong `syntax.signature` và `syntax.parameters` (đúng cấu trúc `SyntaxParameter { token, required, description }`), **tuyệt đối không viết `...`**.
3. **Quy chuẩn MWE (`TeXAtlas/scripts/mwe-registry/`):**
   - Mọi MWE phải dùng đúng tên trường payload thực tế xuất ra từ `src/` (đối chiếu trực tiếp `exporter` / `testfiles/`, không đoán tên trường).
   - Dùng đúng kiểu đối tượng/khóa bắt buộc (ví dụ `\begin{geofigure}[projection=cavalier]` cho 3D, đối tượng `\GeoTriangle` cho `tri1`/`tri2`, `in={A,B,C}` và `coords-out={bu,bv,bw}` cho tọa độ tỉ cự).
   - Mọi MWE phải cho đầu ra thực tế rõ ràng, không rỗng vế phải, không `undefined` / `nan` / `???` ngoài ý muốn.

---

## 5. Quy trình Kiểm chứng Bắt buộc trước khi Hoàn tất

Mỗi khi cập nhật mã nguồn gói `*Compute` hoặc danh mục/MWE trên `TeXAtlas`, bắt buộc chạy đủ các cổng sau:

1. `python <Pkg>/gate/check.py` → `exit 0` (đủ 3 tệp `api/`, cấu trúc `8+6`, 100% độ phủ lệnh công khai, `0 broken links`).
2. `python <Pkg>/qa/lint_dag.py` → `exit 0` (nếu có).
3. `l3build check` trong `<Pkg>/` trên cả 3 engine (`pdftex`, `xetex`, `luatex`) → `All checks passed`.
4. `node TeXAtlas/scripts/sync-compute-libraries.mjs` → đồng bộ lại `.ts`.
5. `npm run lint --prefix TeXAtlas` (`tsc --noEmit`) và `npm run build --prefix TeXAtlas` → `exit 0`.
6. `node TeXAtlas/scripts/verify-renders.mjs <pkg-id> --strict` → `failed=0` (biên dịch `pdflatex` + trích xuất `pdftotext` + quét `.log`, chặn tự động mọi MWE có vế phải rỗng `=`/`:`, `undefined`, `nan`, `???`, hoặc `Package ... Warning`).
