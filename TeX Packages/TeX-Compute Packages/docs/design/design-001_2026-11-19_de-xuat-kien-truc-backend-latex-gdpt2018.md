# Đề Xuất Kiến Trúc Các Bộ Backend Tính Toán LaTeX Mới Theo Chương Trình GDPT 2018

- **Căn cứ chương trình:** *Chương trình Giáo dục Phổ thông Môn Toán (Thông tư số 32/2018/TT-BGDĐT ngày 26/12/2018 của Bộ trưởng Bộ Giáo dục và Đào tạo)*
- **Hiện trạng hệ sinh thái:** Đã hoàn thiện 3 trụ cột lõi gồm **Hình học (`geo` / `fastgeo`)**, **Thống kê (`stats`)** và **Giải tích (`calc` / `olympcalc`)**.
- **Nguyên tắc thiết kế:** Kiến trúc tách biệt Engine tính toán thuần túy (`expl3`/Lua) và Driver hiển thị (TikZ / `nicematrix` / bảng biểu) thông qua Payload Contracts.

---

## 1. Tổng Quan 6 Bộ Backend Đề Xuất

Dựa trên toàn bộ khung chương trình cốt lõi và các chuyên đề học tập lựa chọn cấp THPT, 6 mảng kiến thức dưới đây có tần suất xuất hiện cao trong đề thi/tài liệu giảng dạy và tốn nhiều công sức tính toán/vẽ tay nhất trong LaTeX:

| Ưu tiên | Tên đề xuất | Mạch kiến thức trong CT GDPT 2018 | Bài toán "đau đầu" nhất khi soạn LaTeX được giải quyết |
| :---: | :--- | :--- | :--- |
| **1** | **`fastLinAlg` / `LPCompute`** | Hệ phương trình, Hệ BPT bậc nhất hai ẩn (Lớp 9–11); Chuyên đề Hệ PT bậc nhất 3 ẩn (Mục V.1.B). | Tự tìm đa giác miền nghiệm của hệ BPT 2 ẩn, tính tọa độ các đỉnh, tối ưu $F(x,y)$ và xuất tọa độ tô miền cho TikZ; giải hệ 3 ẩn bằng Gauss trên số hữu tỉ. |
| **2** | **`fastTrig` / `TrigCompute`** | Lượng giác (Lớp 9, 10, 11); Mô hình góc và cung lượng giác (Mục IV.2). | Biểu diễn họ nghiệm $x = \alpha + k\frac{2\pi}{n}$ lên đường tròn lượng giác, tự động hợp/giao các họ nghiệm và xuất góc/điểm ngọn cho TikZ. |
| **3** | **`fastProb` / `ProbCompute`** | Đại số tổ hợp (Lớp 10), Xác suất (Lớp 2–12); Chuyên đề Biến ngẫu nhiên rời rạc (Mục V.1.B). | Tính chính xác $P_n, A_n^k, C_n^k$, bảng phân bố xác suất, $E(X), V(X)$, công thức Bayes và xuất Payload vẽ **sơ đồ cây xác suất (Tree Diagram)**. |
| **4** | **`fastGraph` / `GraphCompute`** | Chuyên đề Một số yếu tố của Lí thuyết đồ thị (Mục V.1.B). | Chạy thuật toán Dijkstra, Prim, Kruskal, tìm chu trình Euler/Hamilton; xuất bảng từng bước chạy và tọa độ đỉnh/cạnh có trọng số cho TikZ. |
| **5** | **`fastSet` / `LogicCompute`** | Mệnh đề, Tập hợp (Lớp 10); Trục số thực (Lớp 6–7). | Thực hiện phép giao/hợp/hiệu/phần bù trên các khoảng số thực, xuất Payload vẽ **trục số gạch bỏ phần không lấy**; tự sinh bảng chân trị mệnh đề. |
| **6** | **`fastSeq` / `FinCompute`** | Dãy số, Cấp số cộng/nhân (Lớp 11); Giáo dục tài chính, lãi suất (Mục II.1, Lớp 5–7). | Tính số hạng tổng quát $u_n$, tổng $S_n$, hội tụ dãy số, và lập bảng dòng tiền lãi kép / trả góp ngân hàng. |

---

## 2. Chi Tiết Kiến Trúc Từng Backend Đề Xuất

### 2.1. `fastLinAlg` — Hệ phương trình, Ma trận & Quy hoạch tuyến tính
* **Căn cứ chương trình:** Mạch *Phương trình, hệ phương trình* (Lớp 8–11), *Bất phương trình, hệ bất phương trình* (Lớp 9–11), và Chuyên đề *Hệ phương trình bậc nhất ba ẩn* ứng dụng trong Vật lí (mạch điện) và Hoá học (cân bằng phản ứng).
* **Tính năng Backend cốt lõi:**
  * Giải hệ phương trình tuyến tính $n$ ẩn bằng khử Gauss-Jordan trên trường số hữu tỉ chính xác (`Rat`), xuất từng bước biến đổi sơ cấp.
  * **Bộ giải Hệ BPT bậc nhất 2 ẩn (Lớp 10 & Chuyên đề 12.2):** Nhận danh sách nửa mặt phẳng $a_i x + b_i y \le c_i$, dùng thuật toán cắt nửa mặt phẳng (Half-plane Intersection) để tìm chính xác các đỉnh của đa giác miền nghiệm theo thứ tự ngược chiều kim đồng hồ và tìm $\max / \min$ của hàm mục tiêu $F(x, y) = px + qy$.
* **Payload xuất ra:** Danh sách đỉnh đa giác miền nghiệm + vector pháp tuyến của các bờ để TikZ tự động tô gạch chéo phần bị loại (chuẩn sách giáo khoa Việt Nam), kèm bảng giá trị $F(x, y)$ tại các đỉnh.

### 2.2. `fastTrig` — Đường tròn Lượng giác & Phương trình Lượng giác
* **Căn cứ chương trình:** Mạch *Lượng giác* (Lớp 9–11), mục tiêu *biến đổi biểu thức siêu việt (lượng giác)* và công cụ *mô hình góc và cung lượng giác* (Mục IV.2).
* **Tính năng Backend cốt lõi:**
  * Số học góc chính xác theo bội hữu tỉ của $\pi$ (ví dụ $\frac{k}{m}\pi$).
  * Giải phương trình lượng giác cơ bản, kiểm tra điều kiện xác định ($\tan, \cot$), **hợp nghiệm** và **loại nghiệm** tự động trên đường tròn lượng giác.
* **Payload xuất ra:** Danh sách các điểm ngọn (tọa độ $(\cos\alpha, \sin\alpha)$, nhãn góc dạng `\frac{\pi}{6}`), các cung cần tô đậm, và các điểm bị gạch chéo (điều kiện loại nghiệm) để Driver TikZ vẽ đường tròn lượng giác chuẩn xác không cần tính tay tọa độ.

### 2.3. `fastProb` — Tổ hợp, Xác suất & Biến ngẫu nhiên rời rạc
* **Căn cứ chương trình:** Mạch *Đại số tổ hợp* (Lớp 10), *Một số yếu tố xác suất* (xuyên suốt Lớp 2–12), và Chuyên đề *Biến ngẫu nhiên rời rạc và các số đặc trưng* (Chuyên đề 12.1).
* **Tính năng Backend cốt lõi:**
  * Số học số nguyên lớn (BigInt trong `expl3`/Lua) để tính chính xác $n!, A_n^k, C_n^k$ và phân số xác suất tối giản (tránh tràn số 32-bit của TeX khi $n > 12$).
  * Tính bảng phân bố xác suất cho phân phối Nhị thức $B(n, p)$, kỳ vọng $E(X)$, phương sai $V(X)$, độ lệch chuẩn $\sigma(X)$, và công thức xác suất toàn phần / Bayes.
* **Payload xuất ra:** Cấu trúc cây (nút, nhánh, xác suất trên nhánh, xác suất tích ở lá) để Driver TikZ tự động dàn trang **Sơ đồ cây xác suất (Probability Tree)** mà không bị chồng chữ.

### 2.4. `fastGraph` — Lí thuyết Đồ thị
* **Căn cứ chương trình:** Chuyên đề học tập *Một số yếu tố của lí thuyết đồ thị* (Chuyên đề 11.3).
* **Tính năng Backend cốt lõi:**
  * Lưu trữ đồ thị (vô hướng/có hướng, có trọng số) qua danh sách kề.
  * Cài đặt các thuật toán chuẩn: kiểm tra liên thông, bậc đỉnh, tìm đường đi/chu trình **Euler**, **Hamilton**, đường đi ngắn nhất (**Dijkstra**), và cây khung nhỏ nhất (**Prim / Kruskal**).
* **Payload xuất ra:** Chuỗi cạnh thuộc lời giải (để TikZ tự tô màu nổi bật đường đi ngắn nhất hoặc cây khung) + bảng ma trận kề / bảng vết từng bước của Dijkstra.

### 2.5. `fastSet` — Tập hợp, Trục số & Mệnh đề Logic
* **Căn cứ chương trình:** Mạch *Mệnh đề*, *Tập hợp* (Lớp 10) và biểu diễn tập số trên trục số thực (Lớp 6–7).
* **Tính năng Backend cốt lõi:**
  * Phép toán trên hợp các khoảng số thực: Giao ($\cap$), Hợp ($\cup$), Hiệu ($\setminus$), Phần bù ($C_{\mathbb{R}} A$) với quản lý chính xác ngoặc vuông `[ ]` và ngoặc tròn `( )`.
  * Bộ phân tích biểu thức logic ($P \Rightarrow Q, P \Leftrightarrow Q, \neg P \lor Q$) tự động sinh bảng chân trị.
* **Payload xuất ra:** Chuỗi đoạn và loại đầu mút để Driver TikZ tự động vẽ **trục số biểu diễn tập nghiệm** (rất phổ biến trong đề thi và phiếu bài tập Toán 10).

### 2.6. `fastSeq` — Dãy số, Cấp số & Toán Tài chính
* **Căn cứ chương trình:** Mạch *Dãy số, cấp số cộng, cấp số nhân* (Lớp 11), *Giới hạn của dãy số* (Lớp 11), Chuyên đề *Phương pháp quy nạp toán học* (Chuyên đề 10.1), và nội dung *Giáo dục tài chính* (tính lãi suất tiết kiệm, vay vốn ngân hàng, dư nợ — Chuyên đề 12.3).
* **Tính năng Backend cốt lõi:**
  * Sinh dãy truy hồi tuyến tính bậc 1, bậc 2; tính chính xác $u_n, S_n$ của cấp số cộng/nhân; tính bài toán lãi kép, gửi góp hàng tháng, trả góp dư nợ giảm dần.
* **Payload xuất ra:** Bảng lịch trả nợ / bảng giá trị dãy số và luồng tọa độ $(n, u_n)$ vẽ biểu đồ chấm rời rạc (dot plot) minh họa sự hội tụ của dãy số.

---

## 3. Khuyến Nghị Lộ Trình Triển Khai

- **Ưu tiên triển khai ngay:** **`fastLinAlg`** (giải quyết bài toán vẽ miền nghiệm hệ BPT 2 ẩn và quy hoạch tuyến tính cực kỳ tốn công trong TikZ) hoặc **`fastTrig`** (vẽ đường tròn lượng giác & hợp nghiệm).
- **Khả năng tích hợp trực tiếp:** Toàn bộ các bộ backend trên có thể xuất Payload trực tiếp vào khung phác thảo của `cornellnote.sty` (`\CornellGeoPad`, `\CornellGraphSketchPad`, `CornellFormulaCard`) theo đúng chuẩn kiến trúc *Separation of Concerns* đã thiết lập.