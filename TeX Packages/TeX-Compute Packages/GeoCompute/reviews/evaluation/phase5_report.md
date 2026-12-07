# Báo cáo thực hiện Pha 5: Hiệu năng và bộ nhớ (10/11/2026)

Kế hoạch: mục "Pha 5" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit. Pha này **thay đổi hành vi mặc định** của `\GeoTriangle` (xem 2, 5.2).

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 5 (commit `16388e4`) | Sau Pha 5 |
|---|---|---|
| Kiểm tra số học (3 engine) | 930 PASS, 5 XFAIL | **975 PASS, 7 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| XFAIL (7) | | `-0` (3), chu vi elip Ramanujan (2), **điểm Fermat sai (2, mới phát hiện)** |
| Golden (60 tài liệu) | giống hệt | **giống hệt** (28 trong 119 tam giác được hoàn thiện theo yêu cầu) |
| `l3build check` | 8 kiểm thử | 9 kiểm thử xanh (`fastgeo-009-phase5`) |
| Số đối tượng/`\GeoTriangle` | 112 | **37** (mặc định), 1 (`objects=core`) |
| Ký tự string pool/tam giác | 29.700 | **9.100** (mặc định), 600 (core) |
| Số tam giác `id` khác nhau trước khi hết pool | khoảng 175 | **khoảng 520** (500 chạy được, 600 hết pool) |

Thời gian (cặp A/B xen kẽ so với Pha 4, chi tiết `docs/perf-results.md`): B1 10 tam giác 3,9 lần nhanh hơn; B1 40 tam giác 4,9 lần (45,0 s → 9,3 s); ví dụ Feuerbach 4,6 lần (12,7 → 2,8 s); B2 3,1 lần; B3 `\GeoOptimize` 4,8 lần (65,6 → 13,7 s), **1,7 s** với `objects=core`; B4 và vmo_2024 không đổi (0,97–1,0).

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **5.1** Lập hồ sơ | **Xong** | `docs/perf-profile.md`; công cụ `bench/profile.py` (bộ đếm trong **bản sao** của gói), `bench/ablate_triangle.py` (cắt theo mục), `bench/count_realizations.py`. Số liệu: một `\GeoTriangle` tạo **112** đối tượng (đánh giá cũ ghi 88), 642 ghi `fp` = 642 tên mới, 29.700 ký tự pool. Ba thành phần lớn nhất: khối mức 5 (39% thời gian), các đường tròn (29%), tâm nâng cao (16%); phần số của chính tam giác chỉ 1%. **Không tách riêng** chi phí đăng ký/số học/prop như kế hoạch đề ra (chỉ biết đếm và theo mục) |
| **5.2** Lazy | **Xong, theo mức (level)** | Mức 0 `objects=core`, 1 (mặc định, 36 đối tượng), 2 (tâm nâng cao), 4 (đường tròn), 5 (còn lại). Xây theo yêu cầu khi: có trong `centers=/lines=/circles=`; lệnh nhận `<tri>_<tên>` làm đối số (móc trong `\__fastgeo_require_obj`); lệnh nhận chính tam giác (`in=`, `of=`); `\GeoRealize`; `\GeoValCheck/Strict`. `objects=all` hoặc `\GeoSetup{triangle-objects=all}` khôi phục hành vi cũ. Công thức không đổi, chỉ thực thi có điều kiện |
| **5.3** Lưu trữ gọn | **Một phần** | Chỉ phương án D (không tạo thuộc tính chưa dùng). A (tên ngắn), B (một prop/đối tượng), C (mảng) **không** thử: sau D trần là ~520 tam giác |
| **5.4** Dọn dẹp | **Xong, với một kết luận âm** | Thử nghiệm xác nhận suy luận của kế hoạch: `\GeoClearWorkspace` và phạm vi **không** trả string pool (166.107 ký tự cho 200 cặp, giống nhau với/không dọn); chỉ tái dùng `id` giữ pool phẳng (76.401). Giá trị đã không đọc được từ Pha 2. Việc mới: `\GeoScopeEnd` tuyến tính (400 phạm vi sau 400 đối tượng: 27,7 s → 0,8 s); `\GeoScopeBegin` ghi một số thay vì sao chép cả danh sách. `docs/performance.md` ghi cách chuẩn: tái dùng `id`. **Không** làm `\GeoRecycle` (hồ bơi id): tái dùng `id` thủ công đã đủ |
| **5.5** `\GeoOptimize` | **Một phần** | Thân vòng lặp dùng `objects=core`: 1,7 s (từ 66 s). Thuật toán tối ưu không đổi. Chế độ "biểu thức" (`target` đánh giá trực tiếp) **không** làm. Mục tiêu "≤10 s" **không đạt với thân mặc định** (13,7 s), đạt với `objects=core` |
| **5.6** Kiểm tra lại | **Xong** | `docs/perf-results.md`; bảng mục tiêu/kết quả |

## 3. Thay đổi hành vi (cần đọc)

1. `\GeoVal{T_<tên>.x}` với tên thuộc mức 2/4/5 mà **chưa lệnh nào dùng hoặc yêu cầu** giờ ra `nan` (trước: giá trị). Lý do: `\GeoVal` khả triển không thể kích hoạt phép tính. Trong 60 tài liệu của kho không có trường hợp nào (golden giống hệt), nhưng tài liệu ngoài kho có thể có. Khắc phục: `\GeoRealize{T_tên}`, `centers=`, hoặc `\GeoSetup{triangle-objects=all}`.
2. Tam giác dùng làm đối số của bất kỳ lệnh nào gọi `\__fastgeo_require_obj` (gồm `in=T`, `of=T`) được hoàn thiện đầy đủ (mức 5), không chỉ phần cần thiết. Rộng hơn mức cần nhưng an toàn (không bao giờ ít hơn).
3. `\GeoValCheck` và `\GeoValStrict` (không khả triển) xây đối tượng còn thiếu của tam giác lean trước khi đọc.

## 4. Phát hiện ngoài kế hoạch

- **`T_fermat` không phải điểm Fermat.** Tam giác (0,0),(4,0),(0,3): gói cho (0,9988; 0,9252), tổng khoảng cách 6,8047; cực tiểu thật (Weiszfeld, và công thức a/sin(A+60°)) là (0,6958; 0,7512), tổng 6,7664. Trọng số barycentric dùng hằng số sai. Đăng ký là XFAIL `NEW` (2 kiểm tra), **chưa sửa** vì ngoài phạm vi pha này.
- Thời gian mỗi đối tượng tăng theo số tên đã định nghĩa (1,8 ms/điểm ở 1.000 điểm, 6 ms ở 8.000), kể cả khi danh sách đối tượng chia khối; không phải danh sách. Chưa tìm ra và chưa sửa nguyên nhân gốc (nghi ngờ tra cứu trong bảng băm của TeX khi số tên lớn).

## 5. Những điều chưa làm hoặc chưa chắc (trung thực)

1. Mức 1 mặc định vẫn là 36 đối tượng (0,07–0,15 s/tam giác); mặc định "chỉ đỉnh + tâm chính" nhanh hơn nhưng làm hỏng nhiều tài liệu hơn.
2. Khi cần **toàn bộ** đối tượng (75 đối tượng mức 2/4/5), chi phí vẫn 0,4 s/tam giác: chỉ hoãn, không rẻ hơn. Ví dụ vmo_2024 không nhanh hơn (ratio 0,995) vì nó dùng `T_ABC` làm đối số nên được hoàn thiện đầy đủ.
3. Số đo thời gian là từ cặp A/B xen kẽ nhưng chỉ 2–3 cặp mỗi kịch bản (B3, B1 N040: 2 cặp); B3b (core) chỉ một lần chạy.
4. Việc chia khối danh sách đối tượng (64 mỗi khối) **không** làm đăng ký nhanh hơn (đo: không khác biệt); tôi giữ lại vì nó làm `\GeoScopeEnd` tuyến tính và tránh sao chép danh sách, nhưng đó là mã mới với rủi ro riêng (có kiểm thử `perf/scopes_many`: phạm vi lồng nhau với 70 đối tượng mỗi lớp, dọn, tạo lại).
5. Móc `\__fastgeo_require_obj` thêm một `\cs_if_exist` cho mỗi đối số đối tượng của mọi lệnh; B4 (200 đối tượng) 1,026 (0,987–1,031), trong nhiễu.
6. `\GeoOptimize` vẫn chỉ tìm cực trị trong lưới thô + vàng (có thể bỏ sót); ghi trong `docs/performance.md`.
