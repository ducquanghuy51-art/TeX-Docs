# Giải thích & Đánh giá Trải nghiệm Người dùng (UX): `\GeoActivateLayers`, `\GeoActivatePrintStyles`, `\GeoAutoClip` và `\GeoAutoLabel`

- **Mã báo cáo:** `rev-003`
- **Ngày đánh giá:** `2026-11-19`
- **Phạm vi mã nguồn đối chiếu:** `src/fastgeo-draw.code.tex` (dòng 485–1210), `src/fastgeo-extra.code.tex` (dòng 2415–2434), `fastgeo-draw.sty` (dòng 285–374, 464–485, 716–741).

---

## 1. Bảng Tóm tắt Nhanh (Executive Verdict)

| Lệnh | Mục đích tồn tại cốt lõi | Mức độ cần thiết hiện nay | Điểm thân thiện (UX) | Kết luận thực tế |
|---|---|---|---:|---|
| `\GeoActivateLayers` | Khai báo thứ tự lớp Z-index TikZ (`geo-fill` $\dots$ `geo-nodes`) mà không ghi đè layer của gói ngoài | Thấp (chỉ cần khi tự dùng `scope` phân lớp thủ công) | **4.5 / 10** | Khó hiểu với người mới; các lệnh `\GeoDraw*` không dùng tới; dễ gây bối rối vị trí gọi. |
| `\GeoActivatePrintStyles` | Di sản cũ tạo style đen trắng (`geo primary`, `geo secondary`...) trước khi có hệ thống Theme | **Rất thấp (đã lỗi thời)** | **3.0 / 10** | **Bẫy kỳ vọng:** ở mặc định `themes=true`, lệnh này **không định nghĩa style nào cả**! Nên thay bằng `\GeoTheme{exam}`. |
| `\GeoAutoClip` | Tự tính khung cắt, lọc điểm ngoại lai (outlier), co hình vừa chiều rộng trang và cấp hộp cắt Liang–Barsky cho `\GeoDrawStraight` | **Rất cao** | **7.5 / 10** | Giải quyết đúng nỗi đau lớn nhất khi vẽ hình Olympiad, nhưng cần nhớ gọi trước khi vẽ và coi chừng bị cắt nhãn ở biên. |
| `\GeoAutoLabel` | Tự đặt nhãn điểm bằng thuật toán lực đẩy (né tâm cụm điểm, đường thẳng, đường tròn) kèm tự format `A'`, `M_1` | **Cao** | **7.0 / 10** | Tiết kiệm 80% thời gian đặt nhãn, nhưng phải gom mọi điểm vào 1 lệnh và vẫn phải khai báo `avoid=` thủ công nếu muốn né nét. |

---

## 2. Phân tích Chi tiết Từng Lệnh

### 2.1. `\GeoActivateLayers` (`src/fastgeo-draw.code.tex:1189–1210`)

#### Tại sao lại có lệnh này?
Trong TikZ thuần, mọi đối tượng được vẽ theo **thứ tự viết mã** (painter's algorithm): vẽ sau sẽ đè lên vẽ trước. Khi vẽ hình học phức tạp:
- Nếu tô nền một miền (`fill`) sau khi vẽ cạnh, màu tô có thể làm mờ nét cạnh.
- Nếu vẽ nhãn điểm sớm rồi vẽ thêm đường phụ đi qua, đường phụ sẽ gạch ngang qua chữ.

Vì vậy, `fastgeo` thiết kế hệ thống **5 tầng Z-index** từ dưới lên trên:
```text
geo-fill  <  geo-grid  <  main (mặc định TikZ)  <  geo-main  <  geo-nodes
```
Đồng thời cung cấp các style tiện ích `geo-fill`, `geo-grid`, `geo-main`, `geo-nodes` để dùng trong `\begin{scope}[geo-fill] ... \end{scope}`.

**Lý do phải tách thành lệnh kích hoạt thủ công (không tự bật khi `\usepackage{fastgeo}`):**  
Trong PGF/TikZ, `\pgfsetlayers{...}` là thiết lập toàn cục và **ghi đè** danh sách layer trước đó. Nếu `fastgeo` tự động gọi `\pgfsetlayers` khi nạp gói, nó sẽ phá hỏng cấu hình layer của người dùng hoặc các gói đồ họa khác (`pgfplots`, `tkz-euclide`, `circuitikz`). Do đó, gói chỉ dám khai báo trước 4 layer bằng `\pgfdeclarelayer` ở `\AtBeginDocument` (`src/fastgeo-draw.code.tex:1187`), còn việc kích hoạt thứ tự lớp (`\pgfsetlayers`) bắt buộc phải giao cho người dùng chủ động gọi `\GeoActivateLayers`.

#### Có thân thiện với người dùng không? — **Không (4.5 / 10)**
1. **Khái niệm kỹ thuật quá sâu với giáo viên Toán:** Người dùng chỉ muốn vẽ hình mà phải hiểu "layer Z-index", `\pgfdeclarelayer` vs `\pgfsetlayers`, và viết thêm `\begin{scope}[geo-fill]...\end{scope}`.
2. **Độ trễ / tách biệt với `fastgeo-draw.sty`:** Toàn bộ 13 lệnh vẽ của `fastgeo-draw.sty` (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawCircle`...) **không tự đẩy nét vào các layer này**. Nếu người dùng gọi `\GeoActivateLayers` rồi chỉ dùng `\GeoDraw*`, lệnh này gần như không mang lại tác dụng trực quan nào.
3. **Dễ quên gọi dẫn đến lỗi TikZ:** Nếu người dùng dùng `[geo-nodes]` mà quên gọi `\GeoActivateLayers` trước đó, TikZ sẽ báo lỗi không biết khóa `geo-nodes`.

---

### 2.2. `\GeoActivatePrintStyles` (`src/fastgeo-extra.code.tex:2416–2434`)

#### Tại sao lại có lệnh này?
Đây là **di sản lịch sử** từ các phiên bản `fastgeo` v2.1–v2.2, khi gói **chưa có** `fastgeo-draw.sty` và **chưa có** hệ thống Theme (`\GeoTheme`, `\GeoDefineTheme`).  
Ở thời điểm đó, giáo viên soạn đề thi in đen trắng gặp vấn đề: các đường màu xanh/đỏ khi in laser đen trắng đều thành màu xám na ná nhau. Vì thế tác giả tạo ra `\GeoActivatePrintStyles` để định nghĩa 6 TikZ style phân biệt bằng nhiều kênh thị giác (độ dày + kiểu đứt nét + hình dạng chấm điểm):
- `geo primary`: `1.0pt, solid, draw=black`
- `geo secondary`: `0.7pt, densely dashed, draw=black!80`
- `geo auxiliary`: `0.5pt, densely dotted, draw=black!65`
- `geo locus`: `0.9pt, dashdotted, draw=black!85`
- `geo aux point`: hình vuông trắng viền đen
- `geo locus point`: hình thoi (vuông xoay $45^\circ$) tô xám đậm

#### Có thân thiện với người dùng không? — **Rất kém, thậm chí gây bẫy ở phiên bản hiện tại (3.0 / 10)**
1. **Bẫy "gọi nhưng không có tác dụng" (Silent No-op) ở cấu hình mặc định:**  
   Hãy nhìn trực tiếp vào `src/fastgeo-extra.code.tex:2418–2420`:
   ```latex
   \GeoActivateLayers
   \__fastgeo_themes_if_on:F
     { \tikzset{ geo primary/.style = ..., ... } }
   ```
   Từ `fastgeo` v2.3+ (`compat=2.3` mặc định), cờ `themes=true` được bật sẵn. Điều này có nghĩa là:
   - Nếu bạn nạp `fastgeo-draw.sty`, các style `geo primary`, `geo secondary`... đã được `fastgeo-draw.sty` tự đăng ký theo Theme hiện hành (`fastgeo-draw.sty:366`).
   - Khi bạn gọi `\GeoActivatePrintStyles`, điều kiện `\__fastgeo_themes_if_on:F` là **sai**, nên toàn bộ khối định nghĩa style đen trắng bị **bỏ qua hoàn toàn**! Nếu bạn đang dùng `\GeoTheme{textbook}` (màu xanh/đỏ) và gọi `\GeoActivatePrintStyles` với kỳ vọng hình chuyển sang đen trắng để in đề thi, **hình vẫn giữ nguyên màu xanh/đỏ mà không có cảnh báo nào**.
2. **Bị thay thế hoàn toàn bởi `\GeoTheme{exam}`:**  
   Hiện tại `fastgeo-draw.sty` đã tích hợp sẵn preset `\GeoTheme{exam}` (đen trắng sắc nét, đầy đủ cả 20 phần tử từ nét vẽ, chấm điểm, dấu góc vuông, tô nền `black!10` tới cỡ chữ nhãn `\small`). Giữ `\GeoActivatePrintStyles` chỉ còn ý nghĩa tương thích ngược cho các tệp cũ dùng thuần `fastgeo.sty` với `compat=2.1|2.2`.

---

### 2.3. `\GeoAutoClip` (`src/fastgeo-draw.code.tex:613–840`)

#### Tại sao lại có lệnh này?
Trong hình học phẳng (đặc biệt là hình học Olympiad), hình vẽ rất dễ bị "nổ khung" vì 3 nguyên nhân:
1. Vẽ đường thẳng vô hạn (`\GeoDrawStraight`, `\GeoDrawLine`) kéo dài quá xa phần hình chính.
2. Một số điểm dựng phát sinh (giao điểm 2 đường gần song song, tâm vị tự ngoài, trực tâm tam giác góc tù) văng ra cách hình chính 30–50 đơn vị, khiến TikZ mở rộng bounding box ra cực đại gây lỗi `Dimension too large` hoặc tràn lề trang giấy.
3. Giáo viên cần hình vẽ chiếm **đúng** `0.6\linewidth` hoặc `8cm` trên trang đề thi mà không muốn ngồi thử-sai hệ số `scale=0.43`, `scale=0.47`...

`\GeoAutoClip` được sinh ra để giải quyết trọn gói cả 3 vấn đề trên:
- Tự tính bounding box từ danh sách điểm, đường tròn, tam giác trọng tâm + phần đệm (`padding=1` mặc định).
- Tự lọc điểm văng xa bằng thống kê trung vị (`outlier-factor=<f>`, tùy chọn vẽ mũi tên chỉ hướng `outlier-arrows=true`).
- Tự tính hệ số co giãn đơn vị `x, y` để hình khớp chính xác bề rộng/chiều cao mong muốn (`fit-width=`, `fit-height=`).
- Từ đợt tái cấu trúc lớp vẽ mới nhất, `\GeoAutoClip` còn lưu hộp cắt cục bộ và xuất qua `\GeoIfClipActive` / `\GeoClipVal`, giúp `\GeoDrawStraight` tự động cắt đường thẳng chính xác vào khung bằng thuật toán **Liang–Barsky** (`fastgeo-draw.sty:465–485`).

#### Có thân thiện với người dùng không? — **Khá thân thiện và cực kỳ hữu ích, nhưng còn 3 điểm cần lưu ý (7.5 / 10)**
**Điểm mạnh:**
- Cú pháp cơ bản cực gọn: chỉ cần `\GeoAutoClip{A,B,C,K}` hoặc `\GeoAutoClip[fit-width=0.65\linewidth]{A,B,C,K}`.
- Nhận `<TikZ opts>` trực tiếp khi cần vẽ khung (`\GeoAutoClip[draw, dashed, gray]{A,B,C}`).
- Liên kết tự động không cần cấu hình thêm với `\GeoDrawStraight` (cắt đường thẳng sạch sẽ đến tận biên khung).

**Điểm trừ UX (dễ vấp với người mới):**
1. **Nhạy cảm với thứ tự đặt lệnh:** Bắt buộc phải đặt **trước** các lệnh vẽ (vì `\clip` chỉ cắt những gì vẽ phía sau, và `fit-width`/`fit-height` chỉ đổi đơn vị cho những gì vẽ phía sau). Nếu đặt ở cuối hình sẽ vô tác dụng.
2. **Dễ xén mất nhãn ở sát biên:** Vì `\clip` cắt toàn bộ hình phía sau, nếu điểm `A` nằm đúng biên hộp và `padding` quá nhỏ (vd `padding=0.3`), nhãn `$A$` vẽ sau đó có thể bị cắt cụt nửa chữ.
3. **Nhận dạng đối số không đồng nhất chuẩn LaTeX:** Hỗ trợ cả `\GeoAutoClip[padding=1]{A,B}` lẫn dạng không có ngoặc nhọn `\GeoAutoClip[A,B]` (qua `\peek_meaning_ignore_spaces:NTF` tại dòng 621), hơi khó đoán khi đọc lướt cú pháp.

---

### 2.4. `\GeoAutoLabel` (`src/fastgeo-draw.code.tex:1124–1167`)

#### Tại sao lại có lệnh này?
Trong một hình học có 10–15 điểm, việc tự ngồi gõ `[above]`, `[below left]`, `[above right]` cho từng điểm là khâu tốn công và nhàm chán nhất của TikZ — chỉ cần đổi tọa độ một đỉnh tam giác là hàng loạt nhãn lại đè lên cạnh và phải sửa tay lại từ đầu.

`\GeoAutoLabel` giải quyết bằng **thuật toán lực đẩy (Force-Directed Labeling)**:
- Tính tâm cụm điểm $(g_x, g_y)$ của toàn bộ danh sách điểm được truyền vào, đẩy nhãn của mỗi điểm hướng ra phía ngoài cụm điểm.
- Cộng thêm lực đẩy tránh các đường thẳng (`avoid=`) và đường tròn (`avoid-circles=`) nằm trong bán kính `0.8` đơn vị tọa độ (`src/fastgeo-draw.code.tex:922–985`).
- Tự động định dạng tên ID thành ký hiệu toán học đẹp: `A'` $\to A^{\prime}$, `M_1` $\to M_{1}$ (`\__fastgeo_format_node_label:nN`, dòng 485–490).
- Hỗ trợ vẽ đường dẫn mảnh từ điểm ra nhãn (`leader=true`) khi điểm nằm ở vùng chật hẹp.

#### Có thân thiện với người dùng không? — **Tốt cho số đông (80/20), nhưng vẫn có giới hạn cơ học (7.0 / 10)**
**Điểm mạnh:**
- Chỉ 1 dòng `\GeoAutoLabel{A,B,C,D,H,O}` (hoặc gọi thống nhất qua `\GeoDrawLabel[auto=true]{A,B,C,D,H,O}`) cho ngay kết quả đọc được trong đa số bài toán cơ bản.
- Tự format `A'`, `H_a` rất đúng thói quen đặt tên ID của giáo viên Việt Nam.
- Đã được nâng cấp nhận `<TikZ opts>` trực tiếp (vd `\GeoAutoLabel[blue, font=\small]{A,B,C}`) và bỏ qua điểm `nan` êm ái thay vì dừng biên dịch.

**Điểm trừ UX:**
1. **Không tự nhận biết các nét đã vẽ:** Người dùng vẫn phải tự liệt kê `avoid={L1,L2}` và `avoid-circles={K}` nếu muốn nhãn né một đường thẳng/đường tròn cụ thể, vì TikZ không lưu cây đối tượng hình học để truy ngược.
2. **Bắt buộc gom điểm vào 1 lần gọi:** Nếu người dùng gọi rời rạc `\GeoAutoLabel{A}` rồi `\GeoAutoLabel{B}`, mỗi lần gọi chỉ có 1 điểm nên không có cụm điểm để tính hướng đẩy ra ngoài — nhãn sẽ đặt theo hướng cố định thay vì né hình.
3. **Không đổi được nội dung hiển thị riêng lẻ:** Khác với `\GeoDrawLabel[text={$O_1$}]{O}`, `\GeoAutoLabel` luôn suy tên nhãn trực tiếp từ ID.
4. **Khoảng cách `distance=3.5mm` bị ảnh hưởng bởi `scale=`:** Hàm `\__fastgeo_parse_dist:nN` (dòng 501) đổi `mm`/`pt` sang đơn vị tọa độ theo hằng số cố định `1cm = 28.45274pt` rồi cộng vào tọa độ `(x, y)`. Khi hình dùng `scale=0.5` hoặc `fit-width` thu nhỏ mạnh, nhãn bị kéo sát vào chấm điểm; ngược lại khi `scale=2`, nhãn bị văng ra khá xa.

---

## 3. Khuyến nghị Thực hành cho Người dùng & Định hướng Tiến hóa API

### 3.1. Người dùng hiện nay nên dùng gì?

| Nhu cầu thực tế | Cách dùng **khuyên dùng** (hiện đại, ít bẫy) | Cách cũ (không cần học thêm) |
|---|---|---|
| Vẽ hình đề thi đen trắng / sách giáo khoa / slide | `\usepackage{fastgeo-draw}` + `\GeoTheme{exam}` (hoặc `textbook`, `slide`) | ~~`\GeoActivatePrintStyles`~~ |
| Tránh hình bị tràn trang, cắt đường thẳng vô hạn gọn gàng | Đặt `\GeoAutoClip[padding=1]{...}` (hoặc `fit-width=...`) ở đầu `geofigure`, rồi dùng `\GeoDrawStraight{L}` | Tự tính tọa độ `\clip` thủ công |
| Đặt nhanh nhãn cho nhiều điểm | `\GeoDrawLabel[auto=true]{A,B,C,H,O}` (tự ủy quyền sang `\GeoAutoLabel`), sau đó chỉ chỉnh tay 1–2 điểm đặc biệt bằng `\GeoDrawLabel[pos=...]{P}` | Ngồi đoán `pos=` cho tất cả 15 điểm |
| Xếp thứ tự đè nét (tô nền dưới cạnh, nhãn trên nét) | Vẽ theo thứ tự tự nhiên: **Tô miền (`\GeoDrawSector`, `\GeoDrawPolygon[fill=...]`) $\to$ Đường/Tròn $\to$ Chấm điểm $\to$ Nhãn** | ~~`\GeoActivateLayers`~~ + `scope` phức tạp |

### 3.2. Gợi ý cải thiện độ thân thiện ở các phiên bản sau (`v3.0`)
1. **Đánh dấu `deprecated` chính thức cho `\GeoActivatePrintStyles`:** Phát cảnh báo gợi ý dùng `\GeoTheme{exam}` thay vì âm thầm bỏ qua khi `themes=true`.
2. **Bảo vệ nhãn khỏi bị `\GeoAutoClip` cắt cụt:** Có thể thêm khóa `clip-labels=false` hoặc mặc định tự tăng nhẹ `padding` dự phòng khi dùng `fit-width`.
3. **Cải thiện khoảng cách nhãn trong `\GeoAutoLabel`:** Chuyển sang dùng `shift` theo đơn vị màn hình (`([shift={(angle:3.5mm)}] x,y)`) thay vì cộng vào tọa độ hình học, để khoảng cách nhãn luôn giữ đúng `3.5mm` bất kể `scale=` hay `fit-width=` của hình.
