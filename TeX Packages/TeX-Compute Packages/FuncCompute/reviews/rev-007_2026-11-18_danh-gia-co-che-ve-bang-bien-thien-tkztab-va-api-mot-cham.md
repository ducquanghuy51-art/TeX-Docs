# Đánh Giá Kiến Trúc & DX: Cơ Chế Vẽ Bảng Biến Thiên `tkz-tab` và Nâng Cấp API Một Chạm (`rev-007`)

- **Mã đánh giá:** `rev-007`
- **Ngày lập:** 2026-11-18
- **Phạm vi:** `drivers/fastcalc-tkztab-driver.sty` (`\FastCalcTkzTab`, `\fastcalcTkzTab`, `\FastCalcTkzTabSign`) và tính nhất quán DX với `\FastCalcPlot`
- **Trạng thái:** **Đã xác nhận vấn đề & Đã triển khai nâng cấp**

---

## 1. Bối cảnh & Vấn đề được đặt ra

Sau khi Nhóm 5 (`fastcalc-tikz-driver`) ra mắt lệnh vẽ đồ thị một chạm `\FastCalcPlot{func=f, ...}`, người dùng đặt ra câu hỏi trực diện về sự bất đối xứng trải nghiệm (DX):

> *"Tại sao phải dùng `\FastCalcGetVariationTable{func=f}{vt}` rồi mới sử dụng `\FastCalcTkzTab{vt}`? Như `\FastCalcPlot` vẽ thẳng, đâu cần phải làm vậy?"*

---

## 2. Phân tích Nguyên nhân Gốc rễ (Root Cause Analysis)

### 2.1. Lý do Kiến trúc Lịch sử (Separation of Concerns)
Trong kiến trúc ban đầu của `fastCalc`:
1. **Lõi tính toán (`fastcalc`)** tách biệt hoàn toàn khỏi **Driver hiển thị (`fastcalc-tkztab-driver`)**. Lệnh `\FastCalcGetVariationTable{func=f}{vt}` thực hiện phần việc nặng (tìm điểm gián đoạn, giải $f'(x) = 0$, xét dấu đạo hàm, tính giới hạn trái/phải và $\pm\infty$) rồi đóng gói vào payload `vt`.
2. **Driver `tkz-tab`** chỉ đóng vai trò *consumer* (bên tiêu thụ payload): đọc `vt` qua `\__fastcalc_user_fetch:n` (hoặc biến `prop` nội bộ `\l_..._prop`) để sinh `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar`.

### 2.2. Giá trị thực tế của mô hình Payload (`vt`)
Việc giữ cơ chế payload `vt` có lợi ích rõ ràng trong các kịch bản phức tạp (**Compute Once, Use Many**):
- Một lần tính `vt` có thể dùng lại cho cả **Bảng xét dấu** (`\FastCalcTkzTabSign{vt}`), **Bảng biến thiên đầy đủ** (`\FastCalcTkzTab{vt}`), trích xuất khoảng đồng biến/nghịch biến vào văn bản hoặc xuất JSON (`\FastCalcJsonWrite{vt}{...}`) mà không phải tính toán lại.

### 2.3. Điểm nghẽn DX (Why it felt like Boilerplate)
Trong **90% trường hợp phổ thông**, giáo viên/tác giả chỉ cần khai báo hàm `f` rồi vẽ ngay Bảng biến thiên một lần duy nhất. Việc bắt buộc phải đặt thêm biến tạm `vt` qua 2 lệnh nối tiếp:
```latex
\FastCalcGetVariationTable{func=f}{vt}
\FastCalcTkzTab{vt}
```
tạo ra sự dư thừa không cần thiết và **lệch chuẩn trải nghiệm** so với `\FastCalcPlot{func=f, ...}` ở Nhóm 5.

---

## 3. So sánh Trước & Sau Nâng cấp

| Tiêu chí | Trước nâng cấp | Sau nâng cấp (One-Shot + Payload) |
| :--- | :--- | :--- |
| **Vẽ nhanh 1 chạm** | Không hỗ trợ (bắt buộc tạo `vt`) | `\FastCalcTkzTab[espcl=2.2]{func=f}` |
| **Bảng xét dấu 1 chạm** | Không hỗ trợ | `\FastCalcTkzTabSign{func=f, range={-3, 3}}` |
| **Tái sử dụng Payload** | `\FastCalcTkzTab{vt}` | Giữ nguyên 100% tương thích ngược (`vt` và `\l_..._prop`) |
| **Độ đồng nhất với Nhóm 5** | Thấp (2 bước thủ công) | **Cao** — đồng bộ tư duy *Declarative First* với `\FastCalcPlot` |

---

## 4. Giải pháp Kỹ thuật Đã Triển khai

Tại `drivers/fastcalc-tkztab-driver.sty`, đã bổ sung bộ phân giải thống nhất `\__fastcalc_tkz_resolve_payload:n` dùng chung cho cả `\FastCalcTkzTab`, `\fastcalcTkzTab` và `\FastCalcTkzTabSign`:

1. **Nhận diện chế độ Một chạm (One-Shot Detection):** Kiểm tra tham số thứ hai `#2` bằng `\tl_if_in:nnTF {#1} { = }`.
   - Nếu chứa `=` (ví dụ `func=f, range={-3, 3}, with_concavity=true`): chuẩn hóa khóa qua `\__fastcalc_user_keys:n` và gọi ngầm `\fastcalc_get_variation_table:nN` vào `\l__fastcalc_user_cur_prop` (không sinh ID rác toàn cục).
2. **Giữ nguyên chế độ Payload (Backward-Compatible):**
   - Nếu không chứa `=`: kiểm tra biến `prop` `expl3` (`\__fastcalc_user_tkz_legacy:N`) hoặc tra cứu payload ID trong registry (`\__fastcalc_user_fetch:n`).

---

## 5. Khuyến nghị Sử dụng (Best Practices)

- **Ưu tiên Một chạm (90% trường hợp):** Dùng thẳng `\FastCalcTkzTab{func=f}` hoặc `\FastCalcTkzTabSign{func=f, range={a, b}}` để giữ mã LaTeX gọn sạch.
- **Dùng Payload (`vt`) khi cần tái sử dụng:** Nếu bạn vừa cần vẽ `\FastCalcTkzTabSign{vt}`, vừa vẽ `\FastCalcTkzTab{vt}`, hoặc cần đọc thêm trường dữ liệu / xuất JSON từ cùng một kết quả khảo sát, hãy gọi `\FastCalcGetVariationTable{func=f}{vt}` một lần rồi truyền `{vt}`.
