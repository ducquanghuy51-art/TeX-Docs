# Báo cáo Kiểm toán Hiệu năng (Đơ/Lag) & Lỗi Hiển thị trên `TeXAtlas`

> **Mã tài liệu:** `rev-020` · **Ngày:** `2026-12-04`  
> **Phạm vi kiểm toán:** Backend biên dịch (`TeXAtlas/vite.config.ts`), Frontend (`TeXAtlas/src/`), dữ liệu thư viện (`TeXAtlas/src/data/libraries/`), và bộ nhớ đệm (`TeXAtlas/.cache/renders/`)

---

## 1. Tóm tắt Điều hành (Executive Summary)

Qua kiểm tra trực tiếp mã nguồn và đo đạc thực tế trên `TeXAtlas`, tình trạng **đơ/lag liên tục**, **hiển thị nhầm hình** và **không hiển thị được kết quả** xuất phát từ **2 nhóm nguyên nhân hệ thống** ở cả tầng máy chủ biên dịch (`vite.config.ts`) lẫn tầng giao diện (`src/`) và dữ liệu (`data/libraries/`):

1. **Nguyên nhân gây Đơ & Lag:**
   - Máy chủ Vite gọi `execFileSync` **đồng bộ** (`pdflatex` + `pdfinfo` + `pdfcrop` + `pdftoppm`), làm **đóng băng toàn bộ Node.js Event Loop** `2–25 giây` mỗi lần biên dịch; không hủy tiến trình khi client abort.
   - Bundle JS chính nặng **`3,163.89 kB` (`~3.16 MB`)** vì import tĩnh toàn bộ 9 tệp `*Compute.ts` (`3.74 MB` dữ liệu thô, `1,812` lệnh).
   - Thiếu bộ nhớ đệm phía client và debounce gõ thử chỉ `300ms`.
2. **Nguyên nhân gây Hiển thị sai hình / Không ra kết quả:**
   - `LatexLiveRenderer.tsx` **không xóa kết quả cũ** khi đổi lệnh (`setResult(null)`), khiến ảnh của lệnh trước tiếp tục hiển thị trong lúc chờ biên dịch lệnh mới.
   - Cache key ở `.cache/renders/` **thiếu phiên bản mã nguồn `.sty` và cấu hình preamble**, dẫn đến trả ảnh cũ hoặc trạng thái `emptyOutput` lỗi thời.
   - **`7/9` thư viện còn lại vẫn còn `348` lệnh công khai dùng fallback stub hỏng** (`% Vi du su dung \...{<id/arg>}`), chưa được chuẩn hóa MWE như `FuncCompute` và `GeoCompute`.
   - Pipeline `pdflatex` chỉ chạy `1` pass, cố định khổ `18cm × 28cm` và `pdftoppm -singlefile` chỉ lấy trang 1.

---

## 2. Phân tích Chi tiết Nguyên nhân Gây Đơ & Lag

### 2.1. Backend chặn đứng Node.js Event Loop bằng `execFileSync` (Nghiêm trọng nhất)
- Tại [vite.config.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/vite.config.ts#L121-L189), hàm `compileLatexSnippet()` thực thi tuần tự **4 lệnh tiến trình con đồng bộ**:
  - `execFileSync('pdflatex', ...)` (`timeout: 25000`)
  - `execFileSync('pdfinfo', ...)` (`timeout: 5000`)
  - `execFileSync('pdfcrop', ...)` (`timeout: 15000`)
  - `execFileSync('pdftoppm', ...)` (`timeout: 15000`)
- **Hệ quả:**
  - Trong suốt thời gian `pdflatex` chạy (`2–6s` bình thường, tối đa `25s`), toàn bộ dev server Vite bị treo: không phục vụ được HMR, JS/CSS hay bất kỳ API request nào khác.
  - Khi người dùng bấm chuyển nhanh giữa 3–4 lệnh liên tiếp hoặc gõ trong ô `"Chỉnh sửa thử"`, dù frontend có gọi `controller.abort()`, server **vẫn không hủy `pdflatex`** mà tiếp tục chạy nối tiếp các lệnh đã xếp hàng trong OS socket queue → gây đơ liên tục `10–30 giây`.

### 2.2. Bundle JS một cục nặng `3,163.89 kB` (`3.74 MB` dữ liệu nạp tĩnh)
- Tại [index.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/data/libraries/index.ts#L7-L27), ứng dụng import tĩnh toàn bộ 9 thư viện ngay lúc khởi động:
  - `statCompute.ts` (`841.3 KB`), `geoCompute.ts` (`587.9 KB`), `funcCompute.ts` (`476.0 KB`), `setCompute.ts` (`339.6 KB`), `seqCompute.ts` (`332.6 KB`), `graphCompute.ts` (`367.2 KB`), `linAlgCompute.ts` (`306.2 KB`), `trigCompute.ts` (`297.7 KB`), `probCompute.ts` (`197.4 KB`).
- **Hệ quả:** Thời gian tải ban đầu, parse JSON/JS và cập nhật HMR chậm; trình duyệt phải giữ toàn bộ `1,812` lệnh (kể cả phần `definition` dài) trong bộ nhớ dù mỗi lần chỉ xem `1` thư viện.

### 2.3. Thiếu cache phía Client & Debounce soạn thảo quá ngắn (`300ms`)
- Tại [LatexLiveRenderer.tsx](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/components/ui/LatexLiveRenderer.tsx#L38-L66):
  - Không có `Map` cache in-memory ở trình duyệt: chuyển từ lệnh A → B → quay lại A vẫn phải đợi `300ms` + gửi HTTP request lại.
  - Khi đang sửa code trực tiếp trong `<textarea>`, `300ms` là quá ngắn so với độ trễ biên dịch `pdflatex`, làm server nhận nhiều request thừa khi người dùng chưa gõ xong.

---

## 3. Phân tích Chi tiết Nguyên nhân Hiển thị Sai Hình / Không Ra Kết Quả

### 3.1. Giữ lại `result` cũ khi chuyển lệnh (`LatexLiveRenderer.tsx`)
- Tại [LatexLiveRenderer.tsx](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/components/ui/LatexLiveRenderer.tsx#L32-L149):
  - Khi prop `code` hoặc `packageId` thay đổi, `useEffect` **không gọi `setResult(null)`**.
  - Kết hợp với `useEffect` trễ 1 nhịp ở [CommandDetail.tsx](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/components/detail/CommandDetail.tsx#L30-L33), trong suốt `300ms` + thời gian server bị lag, màn hình **hiển thị ảnh của lệnh trước** (chỉ có badge nhỏ `"Đang cập nhật..."` ở góc trên phải). Khi gặp lỗi timeout hoặc bị abort, người dùng thấy sai hình hoàn toàn.

### 3.2. Cache Key trên ổ đĩa (`.cache/renders/`) thiếu dấu vân tay gói & preamble
- Tại [vite.config.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/vite.config.ts#L76-L81):
  ```ts
  const hash = crypto.createHash('sha256').update(`${packageId}\n${pkg.sty}\n${body}`).digest('hex').slice(0, 24);
  ```
- `hash` không bao gồm:
  1. Phiên bản / `mtime` của các tệp `.sty` / `.code.tex` trong `<PkgName>Compute/{src,drivers}/`.
  2. Phiên bản template LaTeX (`geometry`, `extraPackages`, số pass).
- Do đó, sau khi sửa lỗi trong gói `*Compute`, `.cache/renders/` (hiện có `219` tệp, `1.69 MB`) vẫn trả lại kết quả cũ hoặc `emptyOutput: true` đã cache trước đó.

### 3.3. `348` lệnh công khai ở `7` thư viện còn lại vẫn là Fallback Stub hỏng
Thống kê hiện trạng toàn bộ `9` thư viện đang hiển thị trên `TeXAtlas`:

| Thư viện | Tệp dữ liệu | Tổng lệnh công khai | Số lệnh stub hỏng (`% Vi du su dung`) | Tỉ lệ hỏng ước tính |
|---|---|---:|---:|---:|
| `FuncCompute` | `funcCompute.ts` | 97 | **0** | 0% *(đã xử lý)* |
| `GeoCompute` | `geoCompute.ts` | 150 | **0** | 0% *(đã xử lý)* |
| `GraphCompute` | `graphCompute.ts` | 55 | **12** | 21.8% |
| `LinAlgCompute` | `linAlgCompute.ts` | 60 | **30** | 50.0% |
| `ProbCompute` | `probCompute.ts` | 52 | **35** | 67.3% |
| `SeqCompute` | `seqCompute.ts` | 62 | **40** | 64.5% |
| `SetCompute` | `setCompute.ts` | 59 | **40** | 67.8% |
| `StatCompute` | `statCompute.ts` | 203 | **179** | **88.2%** |
| `TrigCompute` | `trigCompute.ts` | 54 | **12** | 22.2% |
| **Tổng cộng** | **9 gói** | **792** | **348** | **43.9%** |

Ngoài các stub, một số lệnh trong 7 gói này còn có thể gặp lỗi thiếu driver/khóa nếu `[all]` chưa nạp đủ hoặc `api/*-user-api.md` có ví dụ `> 700` ký tự bị `sync-compute-libraries.mjs` bỏ qua.

### 3.4. Giới hạn của Pipeline `pdflatex` → `pdfcrop` → `pdftoppm`
- **`pdftoppm -singlefile`:** Nếu ví dụ dài hơn 1 trang, các trang 2+ bị bỏ qua hoàn toàn.
- **`pdflatex` 1 pass:** Lệnh dùng `remember picture, overlay` (TikZ) hoặc bảng `longtable` cần 2 pass mới ra đúng tọa độ/kích thước.
- **Khổ giấy `18cm × 28cm` cố định:** Các bảng/ma trận/đồ thị rộng bị cắt hoặc gãy dòng; khi `pdfcrop` lỗi và fallback về `doc.pdf`, ảnh hiển thị cả trang trắng `18cm × 28cm`.

---

## 4. Đề xuất Giải pháp Khắc phục Triệt để

### Giải pháp 1: Chuyển Compiler Backend sang Bất đồng bộ + Hàng đợi + Hủy tiến trình (`vite.config.ts`)
1. **Thay `execFileSync` bằng `spawn` / `execFile` bất đồng bộ (`Promise`):**
   - Không bao giờ khóa Node.js Event Loop; Vite dev server luôn mượt mà.
   - Hỗ trợ `req.on('close', ...)` để gọi `child.kill('SIGTERM')` ngay lập tức khi client chuyển lệnh hoặc abort request.
2. **In-flight Deduplication + Concurrency Pool (tối đa `2` tiến trình `pdflatex` song song):**
   - Nếu 2 request cùng `hash` đang chạy, gộp chung 1 `Promise`.
   - Giới hạn concurrency (semaphore `2` worker) để tránh nghẽn CPU/disk khi gõ nhanh.
3. **Nâng cấp Cache Key:**
   - Đưa `CACHE_SCHEMA_VERSION` + `mtimeMax` của thư mục `src/` & `drivers/` của gói vào chuỗi băm `sha256` để tự động vô hiệu hóa cache cũ khi gói `*Compute` thay đổi.
4. **Hỗ trợ đa trang & `standalone`/rộng hơn:**
   - Chuyển `pdftoppm -png -r 180` không `-singlefile` (hoặc ghép/trả mảng `imageDataUrls: string[]`), dùng `paperwidth=24cm,paperheight=34cm` hoặc `varwidth` để tránh tràn lề.

### Giải pháp 2: Sửa Triệt để Frontend (`LatexLiveRenderer.tsx`, `CommandDetail.tsx`, Code Splitting)
1. **Xóa state cũ ngay khi đổi lệnh & thêm Client In-Memory Cache:**
   - Dùng `key={command.id}` cho `<LatexLiveRenderer>` trong `CommandDetail.tsx` (hoặc gọi `setResult(null)` ngay đầu `useEffect` khi `packageId`/`code` đổi) để **tuyệt đối không bao giờ hiện nhầm ảnh của lệnh trước**.
   - Thêm `Map<string, CompileResult>` (LRU `100` mục) phía client để chuyển qua lại giữa các lệnh đã xem **tức thì (`0ms`)**.
   - Tách debounce: `0ms` khi chọn lệnh có sẵn (chỉ đổi `command.id`), và `700ms` khi đang gõ trong ô `"Chỉnh sửa thử"` (kèm nút `"Chạy ngay"`).
2. **Lazy-load dữ liệu thư viện (`Code Splitting`):**
   - Thay import tĩnh 9 tệp `*Compute.ts` trong `src/data/libraries/index.ts` bằng `import('./funcCompute')` động theo thư viện đang chọn (chỉ giữ metadata nhẹ ở `index.ts`) → giảm bundle khởi động từ **`3.16 MB`** xuống dưới **`300–400 KB`**.

### Giải pháp 3: Hoàn thiện MWE Registry cho `7` thư viện `*Compute` còn lại (`348` stub)
- Áp dụng cùng quy trình đã xử lý thành công `FuncCompute` (`97/97`) và `GeoCompute` (`150/150`):
  1. Kiểm tra `verify-renders.mjs` trên từng gói (`graph-compute`, `linalg-compute`, `prob-compute`, `seq-compute`, `set-compute`, `stat-compute`, `trig-compute`).
  2. Xây dựng `TeXAtlas/scripts/mwe-registry/<pkg>.mjs` cho `348` lệnh đang bị stub (ưu tiên `StatCompute` 179 stub, `SeqCompute` 40, `SetCompute` 40, `ProbCompute` 35, `LinAlgCompute` 30, `GraphCompute` 12, `TrigCompute` 12) và đồng bộ ngược vào `api/*-user-api.md` của từng gói.
  3. Xác nhận `verify-renders.mjs` đạt **`failed=0`** trên toàn bộ **9/9 gói (`792/792` lệnh công khai)**.
