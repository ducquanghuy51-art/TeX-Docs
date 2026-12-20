# Design 001: Chọn thiết kế `rat` và `store` (plan-003, bước 2)

> Ngày: 2026-12-20. Bài đo: `bench/step2/run.py`, commit `f004728`.
> Máy đo: GitHub Actions `ubuntu-latest`, pdfTeX, TeX Live 2026
> ([lượt 50585033296](https://github.com/ducquanghuy51-art/TeX-Docs/actions/runs/50585033296)).
> Chỉ so các cột với nhau; không so với `bench/baseline.json` (đo trên máy khác).

Trước khi đo, cả 5 nhân `rat` đúng 154/154 ca đối chiếu với `fractions`; 3 cách lưu `store` đúng.

## Quyết định

1. **`rat`: thiết kế A (mở rộng được)**, đường nhanh bằng `\int`, số lớn dùng kernel số nguyên lớn của `GraphCompute`.
2. **`store`: mỗi trường một control sequence kèm danh sách trường** (`stwo`), và **ghi đè PHẢI xóa đối tượng cũ trước**.

## `rat` (µs mỗi phép)

| Phép | A | B (`protected`) | graph cũ | linalg cũ | prob cũ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cộng nhỏ | 19,8 | 19,7 | 198 | 160 | 12.920 |
| Cộng vừa | 42,3 | 41,0 | 267 | 442 | 81.566 |
| Nhân nhỏ | 12,8 | 12,4 | 182 | 207 | 21.750 |
| Cộng vượt 32 bit | 10.060 | 36.362 | 9.684 | 37.755 | 184.625 |
| Cộng 30 chữ số | 18.980 | 14.110 | 18.434 | 14.132 | 167.838 |
| Nhân 30 chữ số | 48.932 | 56.000 | 46.981 | 56.435 | 370.004 |
| Chuỗi 40 phép cộng `1/k` (ms) | 4.947 | 4.657 | 4.962 | 4.764 | 6.336 |

- Đường nhanh của A và B ngang nhau (chênh dưới 5%), nên tính mở rộng được của A gần như không tốn gì.
- Đường nhanh nhanh hơn nhân cũ tốt nhất 6 lần (cộng vừa) đến 14 lần (nhân nhỏ).
- Chênh lệch ở số lớn là do kernel số nguyên lớn bên dưới (A mượn graph, B mượn linalg), không do kiểu `protected` hay mở rộng được.
  Chọn graph vì nhanh hơn 3,8 lần ở ca vượt 32 bit và hơn ở phép nhân 30 chữ số.

## `store` (µs mỗi lần)

`sone`: một `prop` mỗi đối tượng. `sonep`: như trên với `prop` liên kết. `stwo`: mỗi trường một control sequence.

| Trường hợp | `sone` | `sonep` | `stwo` |
| :--- | ---: | ---: | ---: |
| Đọc trường cuối, 8 trường | 7,5 | 2,1 | 1,7 |
| Đọc trường cuối, 500 trường | 397 | 2,6 | 2,5 |
| Ghi + xóa, 8 trường | 29,6 | 47,6 | 28,8 |
| Ghi + xóa, 50 trường | 336 | 257 | 188 |
| Ghi + xóa, 500 trường | 42.631 | 2.752 | 9.857 |

- `sone` đọc và ghi chậm dần theo số trường: loại.
- `stwo` đọc nhanh nhất hoặc ngang, ghi nhanh nhất ở 8 và 50 trường. Ở 500 trường, ghi chậm hơn `sonep` 3,6 lần; chấp nhận vì đối tượng lớn như vậy hiếm.
- Số đối tượng có sẵn (1 hay 1000) không làm đổi số đo: đạt P5.

## Việc còn mở khi viết `tccore` (bước 3)

- Bản thử `stwo_write` **không xóa trường cũ**: ghi đè bằng đối tượng ít trường hơn sẽ để lại giá trị cũ. Bản thật phải xóa trước khi ghi (chi phí tính theo hàng "ghi + xóa") và có test cho ca này.
- **G3 ở số lớn:** A không nhanh hơn nhân graph cũ, và chậm hơn nhân linalg cũ 34% ở phép cộng 30 chữ số. Cần tối ưu phép cộng và rút gọn số lớn, hoặc ghi ngoại lệ kèm số đo, trước khi chuyển `LinAlgCompute` (bước 4).
- Bản A đang gọi `\fastgraph_rat_*`; `tccore` phải chép kernel vào chính nó (L7).
