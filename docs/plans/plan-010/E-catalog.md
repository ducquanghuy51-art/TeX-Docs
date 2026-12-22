# Plan 010 · Phụ lục E: Thủ tục kiểm kê một gói cũ (thẻ `P-<G>-A`)

Kết quả của thẻ là `<G>Compute/catalog.md`: danh sách **đối tượng** của gói mới, và kết luận cho **mọi** lệnh cũ. Thủ tục là các bước cố định, làm theo đúng thứ tự.

## E1 · Đầu vào

- `docs/plans/plan-010/legacy-<gói>.md`: mọi lệnh cũ, tệp nguồn, chữ ký, và kết luận sơ bộ theo luật tên (cột *Xử lý*). Sinh lại bằng `python docs/plans/plan-010/inventory.py` nếu gói cũ đổi.
- Mã nguồn gói cũ: chỉ mở tệp ghi ở cột *Tệp*.
- Tài liệu gói cũ (`README.md`, thư mục `doc` hoặc `docs`) để hiểu một lệnh làm gì.

## E2 · Các bước

**Bước 1. Nhận kết luận chắc chắn.** Mọi dòng có *Xử lý* là `BỎ`, `LÕI` hay `TRƯỜNG` được chép sang catalog như sau:

| *Xử lý* | Kết luận ghi vào catalog |
| :--- | :--- |
| `BỎ` | `bỏ: <lý do của cột Lý do>` |
| `LÕI` | `lõi: <lệnh chung thay thế>` (`Setup`, `Scope`, `Val`, `Print`, `Clear`, `Show`, `Export`, `\TCTheme`) |
| `TRƯỜNG` | `trường: <Đối tượng>.<trường>`, để điền ở bước 4 |

**Bước 2. Lệnh `XÉT`** (tên kết thúc bằng `Table` hoặc `Matrix`). Mở mã cũ:

- Lệnh in một bảng từ kết quả đã có → `bỏ: bảng`.
- Lệnh tính ra một ma trận hay bảng số mới (ví dụ ma trận kề, bảng tần số) → coi là `TÍNH`.

**Bước 3. Gom các lệnh `N2`, `N3`, `TÍNH` thành đối tượng.** Với mỗi lệnh, hỏi lần lượt và dừng ở câu đúng đầu tiên:

1. Lệnh này tạo dữ kiện của một bài toán (danh sách số, hàm số, đồ thị, tam giác ...)? → nó là `Define` của một đối tượng. Tên đối tượng là **danh từ chính** trong tên lệnh cũ, viết hoa chữ đầu, tiếng Anh, số ít: `\StatCreateGrouped` → `Grouped`; `\CalcNewFunction` → `Function`; `\GraphCreate...` → `Graph`.
2. Lệnh này tính một kết quả từ dữ kiện đã có? → nó là `Solve`, hoặc một trường của `Solve`, của đối tượng chứa dữ kiện đó.
3. Lệnh này vẽ? → `Draw` của đối tượng mà nó vẽ.
4. Không câu nào đúng → ghi `kẹt` (plan-010 mục 0.5).

Gộp theo bốn luật:

- **G1. Biến thể là khóa** (K7). Các lệnh chỉ khác cách nhập dữ kiện (`CreateFreq`, `CreateFreqLists`, `CreateFreqFromTally`) là **một** `Define` với khóa `form = <tên biến thể>` (giá trị: phần đuôi tên viết `kebab-case`: `lists`, `from-tally`).
- **G2. Phương pháp là khóa.** Các lệnh chỉ khác thuật toán (`ODE`, `ODERungeKutta`) là **một** `Solve` với khóa `method`.
- **G3. Getter là trường.** `...At`, `...Of`, `Get...` → trường của `Solve`; có chỉ số thì là `list<T>` (đọc bằng `id.trường.k`).
- **G4. Một đối tượng không quá 12 trường kết quả và 10 khóa nhập.** Vượt thì tách đối tượng theo kết quả (ví dụ `Function` và `FunctionStudy`).

**Bước 4. Ghi bảng đối tượng.** Mỗi đối tượng một mục:

```markdown
## Đối tượng `Grouped`

Nghĩa: Số liệu ghép nhóm.
Khóa nhập: `bounds` (list<rat>, bắt buộc), `counts` (list<int>, bắt buộc), `form` (choice: bounds, midpoints, uniform)
Khóa giải: (không)
Trường: `total` (int), `mean` (rat), `variance` (rat), `median` (rat), `mode` (rat), `quartiles` (list<rat>)
Vẽ: có; đọc `bounds`, `counts`
Giới hạn: `counts` tối đa 50 nhóm
Lệnh cũ gộp vào: `\StatCreateGrouped`, `\StatCreateGroupedBounds`, `\StatCreateGroupedMidpoints`, `\StatMean` (trường mean) ...
Nguồn thuật toán: `src/faststats-m1-grouped.code.tex` dòng 120–340
```

Kiểu trường: chọn kiểu **chính xác** khi gói cũ cho ra phân số hay số nguyên. Chọn `real` chỉ khi kết quả vốn là số vô tỉ không biểu diễn được bằng `surd` (ví dụ độ lệch chuẩn khi phương sai không chính phương, giá trị hàm `sin` tổng quát).

**Bước 5. Bảng kết luận.** Cuối `catalog.md`, một bảng có đúng một dòng cho mỗi dòng của `legacy-<gói>.md`:

```markdown
| Lệnh cũ | Kết luận |
| :--- | :--- |
| `\StatCreateGrouped` | Define `Grouped` (form = bounds) |
| `\StatMean` | trường `Grouped.mean`, `Raw.mean` |
| `\StatPrintSteps` | bỏ: lời giải |
```

**Bước 6. Tự kiểm.**

- Số dòng của bảng kết luận bằng số lệnh trong `legacy-<gói>.md`.
- Mỗi tên khóa mới đã được tra trong `keys.toml` (nghĩa khác thì đổi tên, plan-010 thẻ B bước 2).
- Không đối tượng nào có tên trùng một đối tượng đã có trong gói khác mà nghĩa khác.

## E3 · Duyệt

Điều phối duyệt danh sách đối tượng (chỉ tên, nghĩa, khóa nhập, trường). Sau khi duyệt, catalog **không đổi nữa**, trừ khi một thẻ O báo kẹt và điều phối ghi quyết định vào Nhật ký của plan-010.
