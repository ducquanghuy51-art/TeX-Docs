# Plan 010: Xây lại `TeX-Compute Library` từ đầu

> Ngày: 2026-12-22. Trạng thái: **chờ duyệt**. Thay cho plan-006, plan-008, plan-009 (giữ lại làm lịch sử).
> Thiết kế: [design-001 bản 2](../design/design-001_tex-compute-library.md). Mọi mã luật (`K5`, `O2`, ...) trong plan này là của design-001.
> Phụ lục (cùng thư mục `plan-010/`):
> [A. Khuôn tệp](plan-010/A-templates.md) ·
> [B. Đặc tả lõi](plan-010/B-core-spec.md) ·
> [C. Đặc tả công cụ](plan-010/C-tools-spec.md) ·
> [D. Lỗi expl3 hay gặp](plan-010/D-expl3-pitfalls.md) ·
> [E. Thủ tục kiểm kê gói cũ](plan-010/E-catalog.md) ·
> `legacy-<gói>.md` (danh sách lệnh cũ, sinh bởi `inventory.py`)

Plan này viết để **một agent nhỏ** (mức Haiku) làm được từng thẻ mà không phải tự quyết định thiết kế. Mọi quyết định đã nằm trong design-001 và các phụ lục. Khi thẻ không nói, thợ không tự sáng tạo: thợ dừng và báo (mục 0.5).

Nói thẳng về giới hạn: không có kế hoạch nào làm cho model nhỏ *nghĩ* như model lớn. Kế hoạch này làm cho **kết quả** giống nhau, theo ba cách: (1) mọi quyết định đã có sẵn; (2) mỗi thẻ đủ nhỏ để đọc hết trong một lần; (3) mọi kết quả phải qua cùng một bộ máy kiểm (oracle, `check.py`, test ba engine, so gói cũ). Model nhỏ có thể cần nhiều vòng CI hơn, nhưng không thể qua cổng với kết quả sai. Các thẻ cần suy luận nhiều được đánh dấu **M**; nếu giao cho model nhỏ thì phải chấp nhận nhiều vòng hơn.

---

## 0. Đọc trước: luật làm việc cho mọi agent

### 0.1 Vai trò

| Vai trò | Ai | Làm gì |
| :--- | :--- | :--- |
| **Điều phối** | Một agent (model vừa trở lên) hoặc người | Giao thẻ, gộp nhánh, sửa xung đột ở tệp chung (`keys.toml`), quyết định khi thợ báo "kẹt" |
| **Thợ** | Agent nhỏ | Làm đúng một thẻ, trên nhánh của thẻ, rồi báo cáo theo mẫu 0.6 |

### 0.2 Mười hai luật của thợ

1. Đọc **hết** thẻ trước khi làm. Chỉ đọc các tệp thẻ ghi ở mục "Đọc" (tối đa năm tệp), cộng mục 0 này.
2. Chỉ tạo và sửa các tệp ghi ở mục "Ra". Muốn sửa tệp khác thì dừng và báo.
3. Bắt đầu từ khuôn ở Phụ lục A. Chép khuôn, rồi chỉ thay các chỗ `«...»`. Không đổi thứ tự các phần, không đổi tên mục.
4. Không tự đặt tên: tên lệnh, khóa, trường, vai trò, tệp đều lấy từ `package.toml`, `keys.toml` hoặc thẻ.
5. Máy cục bộ yếu: **chỉ** được chạy `python tools/check.py fast`, `python tools/tcgen.py`, và biên dịch **một** tệp `.tex` nhỏ để bắt lỗi cú pháp. CẤM chạy `l3build check`, `l3build doc`, `l3build ctan`, `oracle.py`, `bench.py`, `legacy.py`, `check.py full` ở máy. Chúng chạy trên Actions (mục 0.4).
6. `check.py fast` phải đạt trước **mỗi** commit.
7. Commit nhỏ, thường xuyên: ít nhất sau mỗi bước "Làm" có tệp mới. Thông điệp commit: `<mã thẻ>: <việc>`, ví dụ `P-Prob-O-urn: oracle`.
8. Oracle viết **trước** mã TeX, từ định nghĩa toán (T11), không nhìn mã TeX.
9. Không bao giờ sửa `.tlg` cho khớp khi chưa hiểu vì sao khác. `.tlg` chỉ đến từ job `bless` (mục 0.4), và phải đọc từng dòng trước khi nhận.
10. Một lỗi CI sửa tối đa ba lần. Lần thứ ba vẫn hỏng: dừng, báo "kẹt" (0.5).
11. Không xóa test, không nới dung sai, không thêm ngoại lệ vào `[exceptions]` để qua cổng.
12. Hết việc của thẻ thì dừng. Không làm thẻ khác.

### 0.3 Mẫu một thẻ

```text
### <Mã thẻ> · <tên>
Mức: H | M        Phụ thuộc: <mã thẻ>        Nhánh: <nhánh>
Đọc:  <tệp 1>, <tệp 2>, ...
Ra:   <tệp tạo hoặc sửa>
Làm:  1. ...  2. ...
Kiểm: <lệnh> → <kết quả mong đợi>
Xong khi: <điều kiện, luôn gồm "bốn job CI xanh cho sha cuối">
Không được: <điều dễ làm sai>
```

### 0.4 Vòng với Actions

Đã có sẵn trong repo (workflow `tc-library.yml`, `.github/scripts/report.sh`, `bless.sh`); R1-08 đưa chúng sang thư viện mới.

1. `check.py fast` đạt → commit → `git push -u origin <nhánh>`.
2. Actions chạy `full (<Gói>, pdftex|xetex|luatex|rest, latest)`. Mỗi job ghi báo cáo vào nhánh `ci-report`:
   ```
   git fetch -q origin ci-report
   git show origin/ci-report:reports/<nhánh, "/" thay bằng "_">/<Gói>-<phần>-latest.txt
   ```
   Chỉ tin báo cáo có dòng `sha:` bằng `git rev-parse HEAD`. Chưa có thì đợi 90 giây rồi `fetch` lại. Mỗi vòng mất 4–8 phút.
3. Test mới cần `.tlg`: commit có dòng `[bless pdftex <Gói> <test1> <test2>]` (hoặc `all`). Lấy kết quả ở `origin/ci-report:bless/<nhánh>/<Gói>/`. Đọc từng tệp theo bảng kiểm 0.4.1, rồi chép vào `testfiles/` và commit (không có dòng `bless`).
4. Lặp tới khi bốn job `success` cho sha cuối.

#### 0.4.1 Bảng kiểm khi nhận một `.tlg`

- Không có dòng bắt đầu bằng `!`.
- Không có `Warning` (trừ khi test cố ý gây cảnh báo và đã chuyển thành thông tin).
- Mỗi giá trị in ra khớp với giá trị oracle tính cho cùng đầu vào (chạy `python <Gói>/oracle/<object>.py --show "<đầu vào>"`).
- Mỗi `TEST` có ít nhất một dòng kết quả.

### 0.5 Khi bị kẹt

Thợ dừng và báo "kẹt" khi gặp một trong các trường hợp:

- Thẻ không nói phải làm gì.
- Cùng một lỗi CI sau ba lần sửa.
- Cần sửa tệp ngoài mục "Ra".
- Oracle và gói cũ cho kết quả khác nhau, và không rõ bên nào đúng.
- Một tệp sắp vượt 600 dòng mã.

Báo "kẹt" gồm: mã thẻ, bước đang làm, đoạn lỗi (tối đa 30 dòng), ba điều đã thử. Điều phối quyết định, ghi quyết định vào mục "Nhật ký quyết định" (mục 9) để thẻ sau không hỏi lại.

### 0.6 Báo cáo cuối thẻ (đúng mẫu)

```text
Thẻ: <mã>    Nhánh: <nhánh>    Sha: <sha>
CI: pdftex <success|failure> · xetex ... · luatex ... · rest ...
Đã làm: <danh sách tệp>
Chưa làm: <hoặc "không">
Lệnh cũ bỏ hay hoãn: <hoặc "không">
Câu hỏi cho điều phối: <hoặc "không">
```

---

## 1. Bản đồ

```text
R0 Chuẩn bị ──► R1 Công cụ ──► R2 Lõi ──► R3 Gói mẫu ──► R4 Chín gói ──► R5 Chuyển giao
                 (8 thẻ)        (16 thẻ)    (2 thẻ)        (song song)      (3 thẻ)
```

| Giai đoạn | Song song được | Ghi chú |
| :--- | :--- | :--- |
| R0 | Không | Một người điều phối làm |
| R1 | R1-01 trước; R1-02 đến R1-07 song song; R1-08 cuối | |
| R2 | Theo đồ thị ở mục 4 | Mỗi thẻ một module |
| R3 | Không | Chứng minh cả dây chuyền chạy |
| R4 | **Có**: mỗi gói một nhánh; trong một gói, các thẻ đối tượng song song | Tối đa số thợ = số đối tượng |
| R5 | Không | |

Nhánh: `rebuild` là nhánh chính của việc xây lại (tách từ `style/p0-freeze`). Mỗi thẻ một nhánh `rebuild-<mã thẻ viết thường>`, gộp vào `rebuild` khi xanh. CI coi `rebuild` là nhánh chính (kiểm mọi gói, hai bản TeX Live).

---

## 2. R0 · Chuẩn bị

### R0-01 · Gắn mốc bản tham khảo
Mức: H · Phụ thuộc: không · Nhánh: `style/p0-freeze`
Làm:
1. `git tag compute-ref-2026-12-22` trên commit hiện tại của `style/p0-freeze`, rồi `git push origin compute-ref-2026-12-22`.
2. Ghi vào mục 9 (Nhật ký): tên tag và sha.

Xong khi: `git ls-remote --tags origin compute-ref-2026-12-22` trả về một dòng.

Bản tham khảo chứa lõi `tccore`, `LinAlgCompute`, `ProbCompute` mới đã chạy xanh. Các thẻ R1, R2, R4 được **chép rồi sửa** từ đó theo đặc tả. Đọc bằng `git show compute-ref-2026-12-22:<đường dẫn>`, không cần checkout.

### R0-02 · Dọn và dựng khung
Mức: H · Phụ thuộc: R0-01 · Nhánh: `rebuild`
Ra: toàn bộ `TeX Packages/TeX-Compute Library/` mới (khung rỗng)
Làm:
1. `git switch -c rebuild style/p0-freeze`.
2. `git rm -r -q "TeX Packages/TeX-Compute Library"`.
3. Tạo đúng cây của design-001 mục 4, chỉ gồm: `AGENTS.md`, `README.md`, `LICENSE` (chép từ tag), `VERSION` (`0.1.0 2026-12-22`), `keys.toml` (chỉ các khóa chung của design-001 mục 6, theo khuôn A1), `build-common.lua` (chép từ tag, rồi sửa theo C8), `tools/` rỗng (chỉ `README.md` một dòng), `bench/baseline.json` (`{}`).
4. `AGENTS.md` của thư viện: đúng ba dòng, trỏ tới design-001, plan-010 và luật 0.2.

Kiểm: `git status` chỉ có các tệp trên.
Xong khi: commit và push nhánh `rebuild`.
Không được: giữ lại tệp cũ "cho chắc". Bản cũ nằm ở tag.

### R0-03 · Ghi trạng thái
Mức: H · Phụ thuộc: R0-02
Làm: đánh dấu plan-006, plan-008, plan-009 là "thay bởi plan-010" ở dòng trạng thái (một dòng mỗi tệp).

---

## 3. R1 · Công cụ

Đặc tả chi tiết của mọi công cụ: [Phụ lục C](plan-010/C-tools-spec.md). Mỗi thẻ R1 có test `unittest` trong `tools/tests/`, chạy trong job `tools` của CI.

| Thẻ | Tệp | Mức | Chép từ tag | Việc chính |
| :--- | :--- | :---: | :--- | :--- |
| R1-01 | `tools/texrun.py` | H | `tools/texrun.py` | Tìm thư viện, liệt kê gói, chạy TeX, môi trường |
| R1-02 | `tools/tcgen.py`, `tools/templates/` | **M** | (mới) | Sinh tệp theo C2 từ `package.toml`, `keys.toml`; `--check`; chép khuôn A4–A7 vào `tools/templates/` cho `--stubs` |
| R1-03 | `tools/check.py` | **M** | `tools/check.py` | Viết lại theo C3: một hàm `rule_<mã>` mỗi luật |
| R1-04 | `tools/oracle.py` | H | `tools/oracle.py` | Theo C4: gom `cases()` của mọi `oracle/<object>.py` |
| R1-05 | `tools/images.py` | H | `tools/images.py` | Theo C5: so ảnh mọi hàm vẽ, theme thử |
| R1-06 | `tools/bench.py` | H | `tools/bench.py` | Theo C6: giữ nguyên cách đo; đổi tên bài `load-draw` |
| R1-07 | `tools/legacy.py` | H | `tools/compare_legacy.py` | Theo C7: đọc hồ sơ `<Gói>/oracle/legacy.py` |
| R1-08 | `.github/workflows/tc-library.yml`, `.github/scripts/*` | H | bản hiện tại | Đổi `MAINLINE` thành `rebuild`; thêm job `images` vào phần `rest` |

Mỗi thẻ R1:
- Đọc: Phụ lục C (mục của thẻ), tệp tham khảo trong tag.
- Ra: tệp công cụ và `tools/tests/test_<tên>.py`.
- Kiểm: `python -m unittest discover -s tools/tests -q` → `OK` (chạy được ở máy, nhẹ).
- Xong khi: job `tools` xanh.

---

## 4. R2 · Lõi `tccore`

Đặc tả từng module (hàm, chữ ký, ý nghĩa, test bắt buộc): [Phụ lục B](plan-010/B-core-spec.md). Thứ tự và phụ thuộc:

```text
msg ──► number ──► bigint ──► rat ──► surd ──► value ──► parse ──► setup ──► command ──► store ──► object
                                                   └──► expr ──► eval ──► lua
theme ──► draw ──► themes (6 thẻ nhỏ, song song)
```

| Thẻ | Module | Mức | Chép từ tag | Ghi chú |
| :--- | :--- | :---: | :--- | :--- |
| R2-01 | `package.toml` của lõi, `tccore.dtx` (sinh) | H | `core/package.toml` | Lõi cũng dùng `tcgen` cho tệp vào và thông báo |
| R2-02 | `msg` | H | `tccore-msg.dtx` | Thêm `wrong-type`, `not-solved` (B2) |
| R2-03 | `number` | H | `tccore-number.dtx` | |
| R2-04 | `bigint` | **M** | `tccore-bigint.dtx` | Thêm nhân theo khối 4 chữ số (B4); đo trước, sau |
| R2-05 | `rat` | H | `tccore-rat.dtx` | Thêm `pow`, `floor` (B5) |
| R2-06 | `surd` | H | `tccore-surd.dtx` | |
| R2-07 | `value` | **M** | (mới) | Ba dạng của mọi kiểu (design-001 mục 7.2), B7 |
| R2-08 | `parse` | H | `tccore-parse.dtx` | Đọc mọi kiểu khóa của design-001 mục 5.3 |
| R2-09 | `setup`, `command` | H | `tccore-setup.dtx`, `tccore-command.dtx` | Thêm `\tc_key_get:nN`, `\tc_key_if_given:nTF` (B9) |
| R2-10 | `store`, `object` | **M** | `tccore-store.dtx`; `object` mới | Giao dịch (design-001 mục 7.4), B10 |
| R2-11 | `expr` | H | `tccore-expr.dtx` | Giữ ngữ pháp (design-001 mục 8.3) |
| R2-12 | `eval`, `lua` | H | `tccore-eval.dtx`, `tccore-lua.dtx` | Thêm bảng giá trị, nghiệm số (B12) |
| R2-13 | `theme` | H | `tccore-theme.dtx` | Bỏ hẳn vai trò của `explain` |
| R2-14 | `draw` | **M** | (mới; xem cách LinAlg vẽ trong tag) | Lớp vẽ design-001 mục 9.1, B14 |
| R2-15 | Sáu theme | H | `tctheme-*.dtx` | Một thợ một theme được |
| R2-16 | Chốt lõi | H | | `bench/solve.tex` của lõi, `README`, `CHANGELOG`, tài liệu không cảnh báo |

Mỗi thẻ R2:
- Đọc: mục B của module, tệp tham khảo trong tag, Phụ lục D.
- Ra: `core/src/tccore-<module>.dtx`, `core/testfiles/<module>-01.lvt` (+ `.tlg` qua `bless`), mục tương ứng trong `tools/tests/oracle_core.py` nếu B ghi có oracle.
- Làm: (1) chép tệp tham khảo; (2) đổi tên theo B; (3) thêm hàm mới theo B; (4) viết test theo danh sách "test bắt buộc" của B; (5) `check.py fast`; (6) push, `bless`, nhận `.tlg`.
- Xong khi: bốn job của `core` xanh.

---

## 5. R3 · Gói mẫu `SampleCompute`

Gói mẫu là bằng chứng dây chuyền chạy từ đầu tới cuối, và là khuôn sống cho mọi gói. Nó có đúng **một** đối tượng `Pair` (hai số hữu tỉ `a`, `b`; `Solve` tính `sum`, `product`, `quotient`; `Draw` vẽ hai điểm trên trục số).

### R3-01 · Dựng `SampleCompute`
Mức: H · Phụ thuộc: R1, R2 · Nhánh: `rebuild-r3-01`
Đọc: Phụ lục A (mọi khuôn), design-001 mục 5, 7, 9.
Ra: `SampleCompute/` đầy đủ theo design-001 mục 4.
Làm: theo đúng quy trình gói (mục 6.2), với một đối tượng.
Xong khi: bốn job xanh; `tcgen --check` không đổi gì; oracle 200 ca khớp; ảnh chuẩn có.

### R3-02 · Chốt khuôn
Mức: H · Phụ thuộc: R3-01
Làm: so từng tệp viết tay của `SampleCompute` với khuôn Phụ lục A và `tools/templates/`; chỗ nào khác thì sửa **khuôn** (cả hai nơi) cho khớp tệp đang chạy xanh. Ghi vào Nhật ký.

---

## 6. R4 · Chín gói

### 6.1 Thứ tự và nguồn

| Thứ tự | Gói | Nguồn thuật toán | Đối tượng dự kiến (chốt ở thẻ A) |
| :---: | :--- | :--- | :--- |
| 1 | `LinAlgCompute` | **tag**: `LinAlgCompute/` mới (đã đúng thuật toán) | System, Matrix, Region, Objective, Reaction |
| 2 | `ProbCompute` | **tag**: `ProbCompute/` mới; gói cũ cho phần vẽ | Count, Newton, Classical, Urn, IncExc, Events, Tree, Table, Distribution, RV |
| 3 | `SetCompute` | gói cũ | (thẻ A) |
| 4 | `SeqCompute` | gói cũ | (thẻ A) |
| 5 | `TrigCompute` | gói cũ | (thẻ A) |
| 6 | `StatCompute` | gói cũ | (thẻ A) |
| 7 | `GraphCompute` | gói cũ | (thẻ A) |
| 8 | `FuncCompute` | gói cũ | (thẻ A) |
| 9 | `GeoCompute` | gói cũ | (thẻ A) |

LinAlg và Prob đi trước vì thuật toán đã có ở dạng mới: chúng chứng minh khuôn trên gói thật. Các gói 3 đến 9 chạy song song sau khi LinAlg xanh.

### 6.2 Quy trình chuẩn của một gói

Mỗi gói đi qua đúng các thẻ sau. `<G>` là tên gói, `<o>` là tên đối tượng viết thường.

| Thẻ | Việc | Mức | Song song |
| :--- | :--- | :---: | :--- |
| `P-<G>-A` | Kiểm kê, viết `catalog.md` theo Phụ lục E | **M** | Không |
| `P-<G>-B` | `package.toml` từ catalog; khóa mới vào `keys.toml`; chạy `tcgen` | H | Không |
| `P-<G>-O-<o>` | Một đối tượng: oracle → module → test → vẽ | H | **Có**, mỗi đối tượng một thợ |
| `P-<G>-C` | `oracle/legacy.py`, chạy so gói cũ trên CI, giải thích mọi sai khác | H | Sau mọi thẻ O |
| `P-<G>-D` | `bench/solve.tex`, README, CHANGELOG, tài liệu; chốt G1–G7 | H | Cuối |

#### Thẻ `P-<G>-A` · Kiểm kê
Đọc: Phụ lục E, `plan-010/legacy-<gói>.md`, tệp nguồn gói cũ mà E chỉ.
Ra: `<G>Compute/catalog.md` (tạm thời, xóa ở thẻ D sau khi chép vào CHANGELOG).
Làm: đúng các bước của Phụ lục E. Mỗi lệnh cũ có một dòng kết luận: thuộc đối tượng nào, thành khóa hay trường nào, hay bị bỏ (kèm lý do của E).
Xong khi: mọi dòng của `legacy-<gói>.md` có kết luận; điều phối duyệt danh sách đối tượng.

#### Thẻ `P-<G>-B` · Khai báo
Đọc: `catalog.md`, khuôn A1, A2, design-001 mục 5.3, 6, 7.3.
Ra: `package.toml`, `build.lua` (khuôn A3), dòng mới trong `keys.toml`, các tệp do `tcgen` sinh.
Làm:
1. Mỗi đối tượng trong catalog thành một bảng `[objects.<Kiểu>]` (khuôn A2).
2. Mỗi khóa mới: kiểm `keys.toml` đã có tên đó chưa. Có và cùng nghĩa: dùng lại. Có mà khác nghĩa: đổi tên (thêm danh từ, ví dụ `step` → `time-step`). Chưa có: thêm với `owner`.
3. `python tools/tcgen.py --package <G>Compute`.
4. Tạo tệp viết tay rỗng cho mỗi đối tượng bằng `python tools/tcgen.py --package <G>Compute --stubs`. Lệnh này chép khuôn A4–A7, đã thay tên.

Kiểm: `check.py fast` đạt. Stub chưa có thuật toán chỉ gây nhắc việc, không gây lỗi, khi gói còn `catalog.md` (Phụ lục C2.5).
Xong khi: bốn job xanh. Test hợp đồng chạy được trên stub.

#### Thẻ `P-<G>-O-<o>` · Một đối tượng
Đọc: `package.toml` (bảng của đối tượng), dòng catalog của đối tượng, khuôn A4–A7, Phụ lục D, mã cũ mà catalog chỉ (nhiều nhất ba tệp).
Ra: `oracle/<o>.py`, `src/<name>-<o>.dtx`, `testfiles/<o>-01.lvt` (+ `.tlg`), và nếu `draw = true`: `drivers/<name>-draw-<o>.dtx`, `testfiles/<o>-draw-01.lvt`.
Làm, đúng thứ tự:
1. **Oracle** (khuôn A6): hàm `solve(inputs) -> dict` từ định nghĩa toán; hàm `cases(rng, count)` sinh ≥ 200 ca, có ca biên (nhỏ nhất, lớn nhất theo `limits`, giá trị 0, âm, bằng nhau). Chạy `python <G>Compute/oracle/<o>.py --self-test` (chạy được ở máy, nhẹ) → `OK`.
2. **Module** (khuôn A4): `\<name>_<o>_define:` kiểm và chuẩn hóa đầu vào; `\<name>_<o>_solve:` tính và ghi mọi trường của `solve.fields`. Đọc thuật toán trong mã cũ, viết lại bằng hàm lõi (Phụ lục B). Hàm dài quá 60 dòng thì tách hàm `\@@_<o>_<bước>:`.
3. **Test** (khuôn A5): một `TEST` cho mỗi nhóm: ca thường, mỗi giới hạn (đúng và vượt), mỗi lỗi có thể xảy ra, mỗi `method`. Dùng `\SHOW{id}` để in mọi trường.
4. Push với `[bless pdftex <G>Compute <o>-01]`, nhận `.tlg` theo bảng kiểm 0.4.1.
5. **Vẽ** (nếu có, khuôn A7): `\<name>_<o>_draw:` chỉ đọc trường, chỉ gọi `\tc_draw_*`. Test vẽ ghi các lệnh vẽ ra log ở chế độ `\tc_draw_trace:n { on }` (B14), không cần PDF; ảnh do `images.py` kiểm.
6. Push, lặp tới khi bốn job xanh (job `rest` gồm oracle và ảnh).

Xong khi: bốn job xanh cho sha cuối; `oracle` đạt cho đối tượng; `check.py` không còn nhắc việc cho đối tượng.
Không được: gọi `\tc_store_set` (O6); dùng `\fp_` khi đối tượng không có trường `real` (E2); viết TikZ (H1); chép thuật toán vào oracle từ mã TeX (T11).

#### Thẻ `P-<G>-C` · So gói cũ
Đọc: khuôn A8, `catalog.md`, `tools/legacy.py` (chỉ phần "hồ sơ").
Ra: `oracle/legacy.py`, test mới cho mỗi sai khác đã giải thích.
Làm: mỗi đối tượng một hạng mục, ≥ 100 ca. CI chạy `legacy.py <G>` trong job `rest`. Mỗi sai khác: (a) gói cũ sai → ghi lý do trong `legacy.py` (`KNOWN`), thêm ca vào test mới; (b) gói mới sai → sửa module (thẻ O mở lại); (c) khác cách in → chuẩn hóa trong hồ sơ.
Xong khi: báo cáo `legacy` không còn sai khác chưa giải thích; G3 không chậm hơn ở hạng mục nào.

#### Thẻ `P-<G>-D` · Chốt
Đọc: khuôn A9, A10, A11.
Ra: `bench/solve.tex`, `README.md`, `CHANGELOG.md`; xóa `catalog.md` (nội dung "lệnh cũ bỏ" chép vào CHANGELOG).
Xong khi: bốn job xanh; `perf` có mốc; bảng G1–G7 của gói ghi vào CHANGELOG kèm số đo.

### 6.3 Riêng từng gói (điều thẻ A phải biết)

| Gói | Điều cần biết |
| :--- | :--- |
| LinAlg | Chép thuật toán từ tag; chỉ đổi khung (đối tượng, giao dịch, `tc_draw`). Ba tính năng hoãn từ bước 4 (vẽ từng bước trong beamer, chiếu đỉnh lên trục, hướng miền không bị chặn) ghi vào catalog là "hoãn tới R5" |
| Prob | Chép thuật toán từ tag. `\@@_positive:nnN` cũ báo `bad-input` hai lần: sửa khi chép. Bảng nhị thức chính xác lớn chậm: đặt `limits` theo số đo |
| Set | Tiền tố `Logic` gộp vào `Set`. Venn, Karnaugh, trục số, Hasse là hàm vẽ |
| Seq | Tiền tố `Fin` gộp vào `Seq`. Quy nạp, lời giải từng bước bị bỏ |
| Trig | Góc đặc biệt `p/q·π` chính xác bằng `surd`; góc khác là `real` |
| Stat | 195 lệnh cũ, phần lớn là biến thể và getter: theo luật E (thành khóa `form` hoặc trường). `fastplots` thành hàm vẽ biểu đồ dùng `\tc_draw_bar`, `\tc_draw_path` |
| Graph | Gói cũ là một tệp 7.300 dòng: tách theo họ thuật toán ở thẻ A |
| Func | Biểu thức dùng `tccore-expr`; nếu cần biến nhiều chữ hoặc `log(b,x)`, thẻ A báo điều phối để thêm vào lõi trước (một thẻ R2 bổ sung) |
| Geo | Làm cuối; 162 lệnh cũ; chia đối tượng theo hình (Point, Line, Circle, Triangle, Polygon, Solid ...) |

---

## 7. R5 · Chuyển giao

| Thẻ | Việc | Mức |
| :--- | :--- | :---: |
| R5-01 | Ba tính năng LinAlg hoãn; mọi mục "hoãn tới R5" trong CHANGELOG các gói | H |
| R5-02 | Trỏ `scripts/sync-packages.mjs`, `test-clean-install.mjs`, `dev.ps1`, `TeXAtlas`, TeX Editor sang thư viện mới; test của các script đó xanh | H |
| R5-03 | Gắn tag `compute-legacy`, xóa `TeX Packages/TeX-Compute Packages/`, gộp `rebuild` vào `main` qua pull request | H (điều phối duyệt) |

---

## 8. Cổng của cả kế hoạch

Xong plan-010 khi:

- Chín gói và lõi: bốn job xanh trên nhánh `rebuild`, hai bản TeX Live.
- Mỗi gói: G1–G7 ghi trong CHANGELOG, kèm số đo.
- `legacy.py` không còn sai khác chưa giải thích.
- `tcgen.py --check` không đổi gì ở mọi gói.
- Không còn tệp, thư mục ngoài cây của design-001 mục 4.

---

## 9. Nhật ký quyết định

Điều phối ghi mỗi quyết định khi thợ báo "kẹt": ngày, thẻ, câu hỏi, quyết định, có cần sửa khuôn hay design-001 không.

| Ngày | Thẻ | Câu hỏi | Quyết định |
| :--- | :--- | :--- | :--- |
| | | | |
