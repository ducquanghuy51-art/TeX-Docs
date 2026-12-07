# Báo cáo thực hiện Pha 8: Dạng đại số (surd / phân số) (10/11/2026)

Kế hoạch: mục "Pha 8" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit. Quy ước in số: [`docs/api-conventions.md`](../docs/api-conventions.md).

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 8 (commit `854bd7c`) | Sau Pha 8 |
|---|---|---|
| Kiểm tra số học (3 engine) | 1036 PASS, 4 XFAIL | **1064 PASS, 4 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| Dạng `(a+b√n)/d` được nhận | 0/6 (ĐG-03 #29), quét 400 dạng ngẫu nhiên: 0 | 6/6; quét **400/400** (pdflatex), 200/200 (lualatex) |
| Dạng `√m ± √k` | 0 | quét **47/47** (pdflatex), 25/25 (lualatex) |
| `format=frac` cho `2√3` | `\frac{18817}{5432}` (xấp xỉ 1e-8 in như chính xác) | `3.4641` |
| Golden (60 tài liệu) | giống hệt | giống hệt **sau khi ghi lại 1 tài liệu** (`descartes_soddy_circles`, xem 4) |
| `l3build check` | 10 kiểm thử | 11 kiểm thử xanh (mới `fastgeo-011-phase8`) |
| Lint, kiểm tra ráp, bảng surd còn mới | sạch | sạch |
| Chi phí | | **+~18 ms cho mỗi giá trị vô tỉ không nhận ra** (14 → 32 ms mỗi giá trị gồm cả `\GeoPoint`+`\GeoGet`, đo 300 số thập phân ngẫu nhiên); 0 cho giá trị đã nhận ở bước trước. Tài liệu thật (vmo_2018/2020, ~22 lần in): không đo được khác biệt |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **8.1** Nhận dạng `(a+b√n)/d` | **Xong, khác phương pháp đề xuất** | Quét `d`, `n`, `b` mất ~0,3 ms mỗi phép thử (đo: 50 000 phép thử = 17 s) nên quét thẳng cần ~1 s mỗi số. Thay vào đó: vì `d·x − a = b√n`, phần thập phân của `d·x` bằng phần thập phân của `b√n`. Bảng 238 giá trị `{b√n}` đã sắp xếp (23 giá trị `n`, `|b|√n ≤ 20`, sinh bởi `tools/gen_surd_table.py`), tìm nhị phân cho `d = 1..12`; mỗi ứng viên được dựng lại từ `(a,b,n,d)` và chỉ chấp nhận nếu sai lệch ≤ 5e-12 (tương đối) – tức là kiểm ngược bắt buộc của kế hoạch (kế hoạch đề nghị 10^-(độ chính xác − 2) = 1e-14; tôi dùng 5e-12 tương đối vì giá trị lưu có sai số cỡ 1e-13). `√m ± √k`: bình phương được nhận như `a + b√n` với `d = 1`, phân tích `a² − b²n = r²`, kiểm ngược. Tắt bằng `\GeoSetup{surd-search=false}` |
| **8.2** `frac` chặt | **Xong cho `frac`; cố ý không đổi cho `surd`** | `format=frac`: dung sai 1e-12 tương đối; số vô tỉ in thập phân. Với `surd`, dung sai phân số 1e-8 **giữ nguyên**: tôi đã thử siết (1e-11) và `vmo_2021_geometry` đổi vì tài liệu nhập `3.0882353` (8 chữ số) cho 105/34 và mong nhận lại phân số; đã hoàn tác |

## 3. Kiểm thử (viết trước, thấy đỏ rồi mới sửa)

- `tests/degenerate/d34_surd_forms.tex` (28 kiểm tra, so khớp chuỗi): trước sửa 13 FAIL (11 dạng + 2 `frac`), 15 điều khiển PASS; sau sửa 28 PASS. Điều khiển: `π`, `0,1234567`, `1,2345678901`, `e`, `∛2`, `355/113`, `2√3`, `√2/2` không đổi.
- `qa/surd_sweep.py`: 400 dạng `(a+b√n)/d` ngẫu nhiên + 47 dạng lồng + 400 số thập phân ngẫu nhiên; phiên bản trước Pha 8: 0/400 và 0/47 (xác nhận kiểm thử có hiệu lực).
- `testfiles/fastgeo-011-phase8.lvt` (+ `.tlg`).
- Phát hiện nhờ quét: bước "x² hữu tỉ" của chế độ surd (dung sai tuyệt đối 1e-8, q ≤ 2500) đúng ngẫu nhiên cho vài phần trăm số, làm lỡ ~5% dạng; đã cho bước dạng toàn phương chạy cả ở nhánh đó (400/400).

## 4. Thay đổi hiển thị

- `descartes_soddy_circles`: bán kính Soddy giờ in dạng đúng `(8√2 − 10)/7` và `(10 + 8√2)/7` thay cho `0.1877` và `3.0448` (kiểm tra bằng số: 0,18767 và 3,04482). Đã ghi lại golden của tài liệu này. Không tài liệu nào khác đổi (vmo_2021 chỉ đổi khi tôi siết dung sai, đã hoàn tác).
- Giá trị trước đây in thập phân mà là số toàn phương (như trên) nay in dạng đại số: đây là hành vi mới có chủ đích, tắt được bằng `surd-search=false`.

## 5. Những điều chưa làm hoặc chưa chắc (trung thực)

1. **Phạm vi nhận dạng có giới hạn**: `d ≤ 12`, `n` thuộc 23 giá trị không chính phương tự do ≤ 41, `|b|√n ≤ 20`, `|x| < 10 000`. Dạng như `(1+√43)/2`, `5+9√2` (b√n = 12,7 ok) nhưng `30 + 15√2` (21,2 > 20) không nhận. Kế hoạch đề nghị `|a|,|b|,d ≤ 50`; không đạt (chi phí/bộ nhớ).
2. **Dạng lồng chỉ có `√m ± √k` với bình phương nhận được** (nghĩa là `n` thuộc bảng): ví dụ `√22 + √10` (bình phương = 32 + 4√55, `n = 55` ngoài bảng) in thập phân. Không nhận `√(2+√3)`, `∛`, `√2+√3+√5`.
3. **Số có sai số > 5e-12 không được nhận** (ví dụ giá trị tính qua chuỗi phép tính xấu hoặc gõ 9 chữ số): in thập phân. Mong muốn trái ngược với `surd` cho phân số (nhận 8 chữ số): hai dung sai khác nhau là cố ý nhưng không đối xứng.
4. **Phân số sai vẫn xảy ra**: khoảng 1/400 số thập phân ngẫu nhiên 12 chữ số được in thành phân số (ví dụ `-28.218350750373` → `-24296/861`) vì dung sai 1e-8 của bước 1 (giữ nguyên, xem 2). Nhận dạng `c√n/d` dùng cùng dung sai.
5. Chi phí: mỗi giá trị không nhận ra tốn ~18 ms; tài liệu in hàng trăm số vô tỉ lạ sẽ chậm thêm vài giây. Bảng được tạo thành 238 hằng ở lần dùng đầu tiên trong mỗi tài liệu (chi phí đó chưa đo riêng, nằm trong số đo 18 ms ở trên).
6. Tôi đã viết nhầm vài tệp vì ký tự `\f`, `\t` trong chuỗi Python qua here-document (sinh ký tự điều khiển); đã quét toàn bộ tệp thay đổi bằng script (`bytes 7, 8, 11, 12`) và sửa; chỉ còn dấu ngắt trang hợp lệ trong `qa/golden/*/text.txt`.
7. Sổ tay vẫn có 80 lỗi PGF `nan` như trước Pha 7 (tác vụ 9.5); số lỗi không đổi sau Pha 8. Sổ tay có thêm mục "Quadratic Irrationals".
