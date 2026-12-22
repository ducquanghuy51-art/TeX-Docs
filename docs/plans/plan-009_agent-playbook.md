# Plan 009: Quy trình làm một gói song song (dành cho người và subagent)

> Ngày: 2026-12-21. Trạng thái: **thay bởi [plan-010](plan-010_rebuild.md)**. Mục đích: chuyển Set, Seq, Trig, Stat, Graph, Func và hoàn tất Prob càng nhanh càng tốt mà vẫn đúng. Mọi gói chạy song song, mỗi gói một nhánh, mỗi nhánh một bản clone riêng. Máy cục bộ yếu nên **kiểm tra nặng chỉ chạy trên GitHub Actions**.

Đọc trước: `TeX Packages/TeX-Compute Library/AGENTS.md`, `docs/plans/plan-003_compute-library.md` (các quy tắc N1–N8, A4, H1, S6, G1–G7, T1–T9), `plan-006` (mục 2, 2.1), `plan-007` (lõi dùng chung `tccore`). Mẫu để bắt chước: `LinAlgCompute` và `ProbCompute` (bố cục thư mục, `package.toml`, mô-đun `msg`, `parse`, `store`, `solve-*`, driver `draw`, test, oracle, bench).

## 1. Thiết lập (một lần)

Clone thưa vào đường dẫn ngắn (Windows giới hạn độ dài đường dẫn):

```
git clone --filter=blob:none --sparse --branch style/p0-freeze https://github.com/ducquanghuy51-art/TeX-Docs.git D:/w/<gói>
cd D:/w/<gói>
git config core.longpaths true
git sparse-checkout set ".github" "docs" "TeX Packages/TeX-Compute Library" "TeX Packages/TeX-Compute Packages/<Gói>Compute"
git switch -c lib/<gói>
```

Mọi lệnh sau chạy trong thư mục clone, không bao giờ trong `D:\texdocs`. Chỉ sửa thư mục gói của mình, `docs/plans/plan-0NN_<gói>-migration.md`, `tools/oracles/<gói>*.py`, `tools/legacy/<gói>.py`, và **thêm** (không sửa dòng cũ) vào `keys.toml`. Không sửa `core/`, các gói khác, hay `.github/`. Nếu cần lõi mới: ghi vào `docs/plans/core-requests-<gói>.md` (hàm cần, lý do) và tạm tự cài trong gói bằng tên `@@` riêng; người điều phối sẽ đưa vào lõi.

## 2. Việc được và không được chạy ở máy

- Được: sửa tệp; `python "TeX Packages/TeX-Compute Library/tools/check.py" fast` (tức thì, chạy mỗi lần trước khi commit); `... check.py --generate`; một lần `l3build unpack` rồi biên dịch **một** tệp `.tex` nhỏ bằng pdflatex để bắt lỗi cú pháp expl3 (vài giây).
- Cấm: `l3build check`, `l3build doc`, `l3build ctan`, `oracle.py`, `bench.py`, `check.py full`, chạy lại nhiều test cùng lúc. Lý do: máy rất yếu; người dùng đã yêu cầu mọi kiểm tra nặng ở Actions. Vi phạm là lỗi quy trình.

## 3. Vòng lặp với Actions (không cần API, không cần token)

1. `check.py fast` đạt, commit, `git push -u origin lib/<gói>` (nếu bị từ chối vì xác thực, dừng và báo; không thử cách khác).
2. Actions chạy các job `full (<Gói>, pdftex|xetex|luatex|rest, latest)`. Mỗi job, đạt hay hỏng, ghi báo cáo lên nhánh `ci-report`. Đọc bằng git:
   ```
   git fetch -q origin ci-report
   git show origin/ci-report:reports/lib_<gói>/<Gói>Compute-pdftex-latest.txt     # xetex, luatex, rest tương tự
   ```
   Dòng đầu báo `status:` (success/failure) và `sha:`; chỉ tin báo cáo có `sha` bằng `git rev-parse HEAD` của bạn. Chưa khớp thì đợi 90 giây rồi `fetch` lại (mỗi vòng thường 4–8 phút). Trong lúc đợi, làm tiếp phần khác của gói.
   Báo cáo chứa cuối log và các tệp `.fc` (khác biệt giữa `.tlg` và kết quả thật).
3. Test mới cần tệp `.tlg`. Đặt trong thông điệp commit một dòng `[bless pdftex <Gói>Compute tên1 tên2 ...]` (hoặc `all`), push; job `bless` sinh `.tlg` và ghi vào `origin/ci-report:bless/lib_<gói>/<Gói>Compute/`. Lấy về bằng `git show` hoặc `git checkout origin/ci-report -- bless/...`, **đọc từng tệp** xem có đúng ý (không có dòng `!`, không cảnh báo, kết quả đúng toán), chép vào `testfiles/`, commit, push. Chỉ dùng `[bless xetex ...]`, `[bless luatex ...]` khi hai engine in khác pdftex (sinh `tên.xetex.tlg`).
4. Lặp đến khi bốn job (pdftex, xetex, luatex, rest) đều `success`. Job `rest` gồm `l3build doc`, `l3build ctan`, cài sạch, so ảnh, oracle.

## 4. Thứ tự làm trong một gói

| Đợt | Việc | Xong khi |
| :--- | :--- | :--- |
| A | Kiểm kê gói cũ (lệnh, khóa, thông báo, giới hạn) → `plan-0NN_<gói>-migration.md` ngắn: bảng lệnh cũ → lệnh mới (`\<Tiền tố><Động từ><Đối tượng>`, một nhóm N1–N8 mỗi lệnh, N5 không tính toán); mục nào bỏ thì ghi lý do. **Không có `explain`, bảng, đề thi.** | `check.py fast` |
| B | `package.toml` đầy đủ; mô-đun `msg`, `parse`, `store` (dùng `tccore`, không viết lại số lớn, phân số, biểu thức, phân tích khóa) | 4 job xanh |
| C | Các mô-đun `solve-*`, mỗi mô-đun: `.dtx` ≤600 dòng mã, test `solve-*-NN.lvt`, oracle Python độc lập `tools/oracles/<tên>.py` | 4 job xanh |
| D | Driver `draw` (`drivers/<tên>-draw.dtx`): chỉ vẽ, mọi màu/cỡ qua vai trò theme của `tccore`; nếu thiếu vai trò, xin ở `core-requests` | 4 job xanh, test theme |
| E | So với gói cũ: `tools/legacy/<gói>.py` theo mẫu `tools/legacy/linalg.py` (≥100 ca mỗi loại bài); sai khác phải giải thích | báo cáo `compare` |
| F | `bench/solve.tex`, README, CHANGELOG, tài liệu `l3build doc` không cảnh báo | 4 job xanh |

Cứ xong một đợt (hay một nửa đợt) thì commit và push; đừng gom nhiều giờ làm trước khi cho CI chạy.

## 5. Quy tắc tóm tắt (đầy đủ ở plan-003)

- Một việc, một chỗ: dùng lại `tccore` (`tc_bigint_*`, `tc_rat_*`, `tc_surd_*`, `tc_expr_*`, `tc_store_*`, `tc_msg_*`, `tc_theme_*`); không gọi hàm `__` của gói khác.
- Chỉ `expl3`, tệp `.dtx`, ≤600 dòng mã mỗi tệp, ≤60 dòng mỗi hàm, dòng mã ≤ ~74 ký tự.
- Gói chỉ phụ thuộc `tccore`; mọi chuỗi hiển thị nằm trong `msg`; không màu, không TikZ ngoài `drivers/`.
- Lệnh người dùng không gọi lệnh người dùng (A4). Mọi lệnh, khóa, thông báo xuất hiện trong test (T2).
- Không tương thích ngược với gói cũ. Không đồng bộ gói mới vào `~/.fasttex/packages/`. Không động vào gói cũ.
- Thông báo `.tlg` không được có dòng bắt đầu bằng `!`: dùng `\tl_set:Nn \l_tc_msg_on_error_tl { warning }` và `\msg_redirect_class:nn { warning } { info }`.
- Trong `\TEST{}` không đổi catcode: định nghĩa hàm trợ giúp ở phần mở đầu.

## 6. Kết thúc

Báo trung thực: đợt nào xong và xanh trên Actions (kèm sha), đợt nào chưa, lệnh gói cũ nào bị bỏ hay hoãn, yêu cầu lõi còn mở. Không báo "xong" khi còn job đỏ.
