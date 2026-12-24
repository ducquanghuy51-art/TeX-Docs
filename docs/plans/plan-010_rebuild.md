# Plan 010: Xây lại `TeX-Compute Library` từ đầu

> Ngày: 2026-12-22. Tiến độ từng thẻ: [`plan-010/status.md`](plan-010/status.md) (nguồn duy nhất). Thay cho plan-006, plan-008, plan-009 (giữ lại làm lịch sử).
> Thiết kế: [design-001 bản 2](../design/design-001_tex-compute-library.md). Mọi mã luật (`K5`, `O2`, ...) trong plan này là của design-001.
> Phụ lục (cùng thư mục `plan-010/`):
> [A. Khuôn tệp](plan-010/A-templates.md) ·
> [B. Đặc tả lõi](plan-010/B-core-spec.md) ·
> [C. Đặc tả công cụ](plan-010/C-tools-spec.md) ·
> [D. Lỗi expl3 hay gặp](plan-010/D-expl3-pitfalls.md) ·
> [E. Thủ tục kiểm kê gói cũ](plan-010/E-catalog.md) ·
> `legacy-<gói>.md` (danh sách lệnh cũ, sinh bởi `inventory.py`)

Plan này viết để **một agent nhỏ** (ví dụ Claude Haiku, Gemini Flash) làm được từng thẻ mà không phải tự quyết định thiết kế. Plan **không phụ thuộc công cụ**: mọi bước chỉ dùng `git`, `python` và trình soạn tệp, nên Claude Code, Antigravity, Gemini CLI hay một người đều làm theo được như nhau. Mọi trạng thái nằm trong repo (`status.md`, nhánh, nhánh `ci-report`), không nằm trong trí nhớ của agent nào. Mọi quyết định đã nằm trong design-001 và các phụ lục. Khi thẻ không nói, thợ không tự sáng tạo: thợ dừng và báo (mục 0.5).

Nói thẳng về giới hạn: không có kế hoạch nào làm cho model nhỏ *nghĩ* như model lớn. Kế hoạch này làm cho **kết quả** giống nhau, theo ba cách: (1) mọi quyết định đã có sẵn; (2) mỗi thẻ đủ nhỏ để đọc hết trong một lần; (3) mọi kết quả phải qua cùng một bộ máy kiểm (oracle, `check.py`, test ba engine, so gói cũ). Model nhỏ có thể cần nhiều vòng CI hơn, nhưng không thể qua cổng với kết quả sai. Các thẻ cần suy luận nhiều được đánh dấu **M**; nếu giao cho model nhỏ thì phải chấp nhận nhiều vòng hơn.

---

## 0. Đọc trước: luật làm việc cho mọi agent

### 0.0 Bắt đầu mỗi phiên

Người dùng chỉ cần nói một câu, ví dụ "làm tiếp plan-010". Agent, dù là công cụ nào, làm đúng các bước sau, không hỏi lại:

1. Đọc hết mục 0 này và `plan-010/status.md`. Nói với người dùng bằng **tiếng Việt**, câu ngắn, dễ hiểu, tránh thuật ngữ khi không cần.
2. `git fetch origin`, rồi `git status`. Cây làm việc không sạch, tức là có thay đổi chưa commit mà không phải của thẻ đang làm: dừng, báo người dùng, không tự xóa.
3. Chọn thẻ theo `status.md`:
   - Có thẻ `đang làm` → làm tiếp thẻ đó trên nhánh ghi ở cột *Nhánh*. Đọc `git log` của nhánh để biết bước nào đã xong.
   - Không có → chọn thẻ `chưa làm` **đầu tiên** trong bảng mà mọi thẻ ở cột *Phụ thuộc* đều `xong`.
   - Chỉ còn thẻ `kẹt`, hoặc thẻ chờ thẻ `kẹt` → báo người dùng và dừng.
   - Thẻ có ghi chú "Hỏi người dùng" vẫn làm bình thường; tới bước đó thì hỏi, và chờ trả lời.
4. Đổi trạng thái thẻ thành `đang làm`, ghi nhánh, commit `status: <mã thẻ> đang làm` (mục 0.7 nói commit ở nhánh nào).
5. Làm thẻ theo 0.2–0.6.
6. Xong thẻ (đủ điều kiện "Xong khi"):
   - Gộp nhánh thẻ vào `rebuild`: `git switch rebuild`, `git merge --no-ff rebuild-<mã>`, rồi push.
   - Đổi trạng thái thành `xong`, ghi sha.
   - Báo người dùng theo mẫu 0.6.
7. Người dùng đã nói "làm hết" hoặc "làm tiếp nhiều thẻ" thì quay lại bước 3. Không thì dừng sau một thẻ.

### 0.1 Vai trò

| Vai trò | Ai | Làm gì |
| :--- | :--- | :--- |
| **Điều phối** | Một agent (model vừa trở lên) hoặc người | Giao thẻ, gộp nhánh, sửa `status.md`, sửa xung đột ở tệp chung (`keys.toml`), quyết định khi thợ báo "kẹt" |
| **Thợ** | Agent nhỏ | Làm đúng một thẻ, trên nhánh của thẻ, rồi báo cáo theo mẫu 0.6 |

Hai cách chạy, chọn theo công cụ:

- **Một agent** (một cuộc trò chuyện Antigravity, Gemini CLI hay Claude Code): agent vừa là điều phối vừa là thợ. Mỗi lần làm một thẻ, theo 0.0.
- **Nhiều agent song song** (Agent Manager của Antigravity, subagent của Claude Code, nhiều cửa sổ):
  - Chỉ một agent làm điều phối. Chỉ điều phối sửa `status.md` và gộp nhánh.
  - Mỗi thợ làm trong một thư mục riêng, tạo bằng `git worktree add "/tmp/w/<mã thẻ>" -b rebuild-<mã thẻ> rebuild` (trên Linux / Cloud sandbox) hoặc `git worktree add "D:/w/<mã thẻ>" -b rebuild-<mã thẻ> rebuild` (trên Windows).
  - Hai thợ không bao giờ sửa cùng một tệp. `keys.toml` chỉ điều phối sửa; thợ cần khóa mới thì ghi vào báo cáo.
  - Máy yếu: chạy song song tối đa **bốn** thợ. Việc nặng nằm trên Actions, nên mỗi thợ ở máy chỉ soạn tệp và chạy `git`.

### 0.2 Mười hai luật của thợ

1. Đọc **hết** thẻ trước khi làm. Chỉ đọc các tệp thẻ ghi ở mục "Đọc" (tối đa năm tệp), cộng mục 0 này.
2. Chỉ tạo và sửa các tệp ghi ở mục "Ra". Muốn sửa tệp khác thì dừng và báo.
3. Bắt đầu từ khuôn ở Phụ lục A. Chép khuôn, rồi chỉ thay các chỗ `«...»`. Không đổi thứ tự các phần, không đổi tên mục.
4. Không tự đặt tên: tên lệnh, khóa, trường, vai trò, tệp đều lấy từ `package.toml`, `keys.toml` hoặc thẻ.
5. Máy cục bộ yếu (Celeron, 8 GB RAM). Mọi việc **test** chạy trên Actions (mục 0.4), không chạy ở máy.
   - Ở máy **chỉ** được chạy: `python tools/check.py fast`, `python tools/tcgen.py ...`, `python <Gói>/oracle/<o>.py --show "..."` (tính một giá trị để đối chiếu), `git`, và biên dịch **một** tệp `.tex` nhỏ để bắt lỗi cú pháp.
   - CẤM chạy ở máy: `l3build` (mọi lệnh), `oracle.py`, `bench.py`, `legacy.py`, `images.py`, `check.py full|perf|tools`, `python -m unittest`, `--self-test`.
   - Claude Code có hook chặn các lệnh này (`.claude/hooks/block-local-tests.py`). Công cụ khác không có hook, nên agent phải tự giữ luật này.
6. `check.py fast` phải đạt trước **mỗi** commit (trước R1-03, `check.py fast` là bản chép từ tag, xem R0-02).
7. Commit nhỏ, thường xuyên: ít nhất sau mỗi bước "Làm" có tệp mới. Thông điệp commit: `<mã thẻ>: <việc>`, ví dụ `P-Prob-O-urn: oracle`. Dòng ghi công cuối thông điệp (nếu công cụ tự thêm) là của chính công cụ đang dùng; không chép dòng ghi công của model khác.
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

1. `check.py fast` đạt → commit → push (lệnh ở 0.7).
2. Actions chạy `full (<Gói>, pdftex|xetex|luatex|rest, latest)`. Mỗi job ghi báo cáo vào nhánh `ci-report`:
   ```
   git fetch -q origin ci-report
   git show origin/ci-report:reports/<nhánh, "/" thay bằng "_">/<Gói>-<phần>-latest.txt
   ```
   - Chỉ tin báo cáo có dòng `sha:` bằng `git rev-parse HEAD`.
   - Chưa có thì đợi 90 giây (PowerShell `Start-Sleep -Seconds 90`, bash `sleep 90`) rồi `fetch` lại. Mỗi vòng mất 4–8 phút.
   - Không cần trình duyệt. Người dùng muốn xem thì đưa đường dẫn `https://github.com/ducquanghuy51-art/TeX-Docs/actions`. Có `gh` thì `gh run list --branch <nhánh> --limit 5` cũng được.
   - Mọi job (`fast` khi lỗi, `tools`, `perf`, và bốn job `full`) đều ghi vào nhánh `ci-report` (`reports/<nhánh>/<job>.txt`). PDF tài liệu và ảnh render mới nhất từ `*-rest-latest` tự động xuất tại `origin/ci-report:previews/<nhánh>/<gói>/` (kèm mục lục `previews/README.md`) và trong GitHub Actions Artifacts (giữ 14 ngày).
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
Thời gian: <phút từ lúc nhận thẻ tới CI xanh; số vòng CI>
```

Ở chế độ một agent, báo cáo này gửi thẳng cho người dùng, bằng tiếng Việt, kèm một câu nói thẻ tiếp theo là gì.

### 0.7 Luật chung của dự án (mọi công cụ)

Các luật này trước đây chỉ nằm trong trí nhớ của một agent. Từ nay chúng nằm ở đây, và có hiệu lực với mọi agent.

**Git**
- Nhánh: thẻ R0 làm trên `style/p0-freeze`. Từ R0-02 trở đi, mọi thẻ làm trên `rebuild-<mã thẻ viết thường>`, tách từ `rebuild`.
- `status.md` và mục 9 (Nhật ký) chỉ sửa trên `style/p0-freeze` trước R0-02, và chỉ trên `rebuild` từ R0-02 trở đi.
- Push không hỏi mật khẩu:
  - bash: `GIT_TERMINAL_PROMPT=0 git push -u origin <nhánh>`
  - PowerShell: `$env:GIT_TERMINAL_PROMPT = '0'; git push -u origin <nhánh>`
  - Push đòi đăng nhập hoặc mật khẩu: dừng, nhờ người dùng. Không bao giờ gõ mật khẩu hay mã thay người dùng.
- Đường dẫn có dấu cách (`TeX Packages/...`) luôn đặt trong nháy kép.
- Không commit tệp bí mật (`.env`, khóa, mã truy cập).

**Phải hỏi người dùng trước** (một câu hỏi riêng một đoạn, nói rõ việc gì, trên cái gì, không dùng đường dẫn):
- Xóa nhánh, tag, thư mục hay tệp ngoài mục "Ra" của thẻ.
- Push lên `main`, push `--force`, tạo pull request, gộp vào `main`.
- `git reset --hard`, `git clean`, `git checkout -- <tệp>` trên thay đổi không phải của mình.
- Mọi việc gửi ra ngoài repo (đăng bài, gửi thư, tải tệp lạ về).

Ví dụ câu hỏi: "Tôi xóa bảy thư mục bản sao cũ trong D:/w (prob, set, seq, trig, stat, graph, func) nhé?"

**Không được làm**
- Không chạy `scripts/sync-packages.*` và không chép gói mới vào `~/.fasttex/packages/` hay `TeX Editor/builtin_packages/` trước R5-02.
- Không sửa gì trong `TeX Packages/TeX-Compute Packages/` (gói cũ). Chỉ đọc, cho tới R5-03.
- Không thêm driver nào ngoài `draw`. Không có driver `explain`, lời giải từng bước, bảng in hay đề thi (design-001 mục 19).
- Chỉ dừng chương trình do chính mình khởi động, theo mã tiến trình của nó.
- Không tự đổi design-001 hay khuôn. Cần đổi thì báo "kẹt"; điều phối ghi quyết định vào mục 9 rồi mới sửa.

**Báo cáo với người dùng**
- Tiếng Việt, ngắn, nói thẳng: cái gì xong, cái gì chưa, cái gì chưa kiểm được.
- Mọi khẳng định "nhanh hơn", "đúng" phải kèm số đo hay tên job CI xanh và sha.
- Không nói "xong" khi CI chưa xanh cho sha cuối.

### 0.8 Khi phiên bị ngắt

Phiên có thể bị ngắt giữa chừng: hết hạn mức, mất mạng, đóng cửa sổ. Vì vậy:

- Commit và push **sau mỗi bước** có tệp mới. Việc chưa commit coi như mất.
- Không giữ trạng thái trong trí nhớ của agent. Mọi thứ cần để làm tiếp phải đọc được từ `status.md`, `git log` của nhánh và nhánh `ci-report`.
- Phiên mới chỉ cần làm lại 0.0; bước 3 sẽ thấy thẻ `đang làm`.

---

## 1. Bản đồ

```text
R0 Chuẩn bị ──► R1 Công cụ ──► R2 Lõi ──► R3 Gói mẫu ──► R4 Chín gói ──► R5 Chuyển giao
                 (8 thẻ)        (16 thẻ)    (2 thẻ)        (song song)      (3 thẻ)
```

| Giai đoạn | Song song được | Ghi chú |
| :--- | :--- | :--- |
| R0 | Không | Một người điều phối làm |
| R1 | R1-01 trước; R1-02 đến R1-07 song song; R1-08 sau R1-03 | |
| R2 | Theo đồ thị ở mục 4 | Mỗi thẻ một module |
| R3 | Không | Chứng minh cả dây chuyền chạy |
| R4 | **Có**: mỗi gói một nhánh; trong một gói, các thẻ đối tượng song song | Tối đa số thợ = số đối tượng |
| R5 | Không | |

Nhánh: `rebuild` là nhánh chính của việc xây lại (tách từ `style/p0-freeze`). Mỗi thẻ một nhánh `rebuild-<mã thẻ viết thường>`, gộp vào `rebuild` khi xanh. CI coi `rebuild` là nhánh chính (kiểm mọi gói, hai bản TeX Live).

Giao thẻ theo mức:
- Thẻ **H**: model nhỏ làm được (Claude Haiku, Gemini Flash).
- Thẻ **M**: nên giao model lớn (Claude Opus, Gemini Pro). Giao model nhỏ vẫn được, nhưng sẽ tốn nhiều vòng CI hơn.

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
3. Tạo đúng cây của design-001 mục 4, chỉ gồm:
   - `AGENTS.md`, `README.md`, `LICENSE` (chép từ tag), `VERSION` (`0.1.0 2026-12-22`).
   - `keys.toml`: chỉ các khóa chung của design-001 mục 6, theo khuôn A1.
   - `build-common.lua`: chép từ tag, rồi sửa theo C8.
   - `bench/baseline.json` (`{}`).
   - `tools/`: **chép nguyên** thư mục `tools/` của tag. Đây là bản tạm để CI chạy được; mỗi thẻ R1 thay một công cụ.
4. `AGENTS.md` của thư viện: đúng ba dòng, trỏ tới design-001, plan-010 và luật 0.2.
5. CI tạm (R1-08 làm nốt phần còn lại):
   - Trong `.github/workflows/tc-library.yml`, thay mọi chữ `style/p0-freeze` bằng `rebuild`. Trong `tools/check.py`, đặt `MAINLINE = "rebuild"`.
   - Job `full` thêm `if: needs.plan.outputs.matrix != '{"include": []}'`, để không đỏ khi chưa có gói.
6. Commit, push `rebuild`. Xem job `fast` và `tools` (mục 0.4).
   - `tools` đỏ chỉ vì một test của tag cần gói đã xóa: xóa đúng test đó và ghi tên vào mục 9. Đây là ngoại lệ duy nhất của luật 11, chỉ cho thẻ này.
   - Đỏ vì lý do khác: báo "kẹt".

Kiểm: `git status` chỉ có các tệp trên.
Xong khi: nhánh `rebuild` đã push; job `fast` và `tools` xanh.
Không được: giữ lại tệp cũ "cho chắc". Bản cũ nằm ở tag.

### R0-03 · Ghi trạng thái
Mức: H · Phụ thuộc: R0-02
Làm: đánh dấu plan-006, plan-008, plan-009 là "thay bởi plan-010" ở dòng trạng thái (một dòng mỗi tệp).

### R0-04 · Dọn việc dở của lần trước
Mức: H · Phụ thuộc: không · **Hỏi người dùng**
Lần trước có bảy agent làm dở trên các bản sao `D:/w/<gói>` (nhánh `lib/<gói>`). Việc đó bị thay bởi plan-010 và không ai duyệt.
Làm:
1. Liệt kê các thư mục trong `D:/w/`. Với mỗi thư mục là repo git: in nhánh, commit cuối, và có thay đổi chưa commit không (`git -C <thư mục> status --short`).
2. Đưa danh sách cho người dùng, hỏi có xóa không (mẫu câu hỏi ở 0.7). Chỉ xóa thư mục người dùng đồng ý.
3. Kiểm `git ls-remote origin "lib/*"`. Có nhánh `lib/*` trên GitHub thì hỏi riêng trước khi xóa.

Xong khi: người dùng đã trả lời, và việc người dùng đồng ý đã làm. Ghi kết quả vào mục 9.
Không được: xóa khi chưa hỏi; xóa thư mục `D:/w/<mã thẻ>` do worktree của plan-010 tạo.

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
| R1-08 | `.github/workflows/tc-library.yml`, `.github/scripts/*` | H | bản hiện tại | Phần còn lại của C9 (R0-02 đã đổi `MAINLINE`): thứ tự bước `rest`, `images`, `--self-test` của oracle, dạng `[bless images ...]` |

Mỗi thẻ R1:
- Đọc: Phụ lục C (mục của thẻ), tệp tham khảo trong tag (cũng là tệp đang có trong `tools/` từ R0-02).
- Ra: tệp công cụ (thay bản tạm) và `tools/tests/test_<tên>.py`.
- Kiểm: push; job `tools` của CI chạy `python -m unittest discover -s tools/tests -q`. Không chạy ở máy (luật 5).
- Xong khi: job `tools` xanh.
- Thứ tự: R1-01 trước; R1-02 đến R1-07 song song; R1-08 sau R1-03.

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
Xong khi: mọi dòng của `legacy-<gói>.md` có kết luận; điều phối duyệt danh sách đối tượng. Ở chế độ một agent: agent tự duyệt theo bảng kiểm Phụ lục E2 bước 6, rồi ghi danh sách đối tượng (tên, nghĩa) vào báo cáo cho người dùng.

#### Thẻ `P-<G>-B` · Khai báo
Đọc: `catalog.md`, khuôn A1, A2, design-001 mục 5.3, 6, 7.3.
Ra: `package.toml`, `build.lua` (khuôn A3), dòng mới trong `keys.toml`, các tệp do `tcgen` sinh.
Làm:
1. Mỗi đối tượng trong catalog thành một bảng `[objects.<Kiểu>]` (khuôn A2).
2. Mỗi khóa mới: kiểm `keys.toml` đã có tên đó chưa. Có và cùng nghĩa: dùng lại. Có mà khác nghĩa: đổi tên (thêm danh từ, ví dụ `step` → `time-step`). Chưa có: thêm với `owner`.
3. `python tools/tcgen.py --package <G>Compute`.
4. Tạo tệp viết tay rỗng cho mỗi đối tượng bằng `python tools/tcgen.py --package <G>Compute --stubs`. Lệnh này chép khuôn A4–A7, đã thay tên.
5. Điều phối thêm vào `status.md`, ngay dưới dòng `P-<G>-B`, một dòng `P-<G>-O-<o>` cho mỗi đối tượng (phụ thuộc: `P-<G>-B`). Dòng `P-<G>-C` đổi phụ thuộc thành mọi thẻ O của gói.

Kiểm: `check.py fast` đạt. Stub chưa có thuật toán chỉ gây nhắc việc, không gây lỗi, khi gói còn `catalog.md` (Phụ lục C2.5).
Xong khi: bốn job xanh. Test hợp đồng chạy được trên stub.

#### Thẻ `P-<G>-O-<o>` · Một đối tượng
Đọc: `package.toml` (bảng của đối tượng), dòng catalog của đối tượng, khuôn A4–A7, Phụ lục D, mã cũ mà catalog chỉ (nhiều nhất ba tệp).
Ra: `oracle/<o>.py`, `src/<name>-<o>.dtx`, `testfiles/<o>-01.lvt` (+ `.tlg`), và nếu `draw = true`: `drivers/<name>-draw-<o>.dtx`, `testfiles/<o>-draw-01.lvt`.
Làm, đúng thứ tự:
1. **Oracle** (khuôn A6): hàm `solve(inputs) -> dict` từ định nghĩa toán; hàm `cases(rng, count)` sinh ≥ 200 ca, có ca biên (nhỏ nhất, lớn nhất theo `limits`, giá trị 0, âm, bằng nhau). Commit, push: job `rest` chạy `python <G>Compute/oracle/<o>.py --self-test`, phải ra `OK` (không chạy ở máy, luật 5).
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
| 2026-12-22 | R0-01 | Gắn mốc bản tham khảo trên `style/p0-freeze` | Đã tạo và push tag `compute-ref-2026-12-22` tại `ed38136973242d5b65ae180008c92ac028bc4051` |
| 2026-12-22 | R0-02 | `keys.toml` theo khuôn A1 (`[keys.<tên>]`, `map<text>`) không qua `check.py` cũ của tag | Chỉnh tối thiểu `KEY_TYPES` và `check_keys` trong `tools/check.py` để `check.py fast` đạt (bản tạm trước R1-03) |
| 2026-12-22 | R0-04 | Dọn bản sao cũ trong `D:/w/` và nhánh `lib/*` trên GitHub | Người dùng đồng ý: đã xóa 17 thư mục cũ trong `D:/w/` và 4 nhánh `lib/graph`, `lib/set`, `lib/stat`, `lib/trig` trên GitHub |
| 2026-12-22 | R0-02 | `tools/test_themes.py` đỏ trên CI vì đọc `core/src/tctheme-*.dtx` đã xóa; `SampleCompute-rest-latest` đỏ ở `clean_install` vì chưa có `core/` | Theo ngoại lệ R0-02: xóa `tools/test_themes.py`; chỉnh `clean_install` trong `tools/check.py` chỉ cài `core` khi thư mục `core/` tồn tại |
| 2026-12-22 | R2-03 | `tccore-number.dtx` gọi hàm của `bigint` và `rat` (`number = ["msg", "bigint", "rat"]` trong tag) | Người dùng duyệt đổi thứ tự: **R2-04 (`bigint`) → R2-05 (`rat`) → R2-03 (`number`)**, đổi thứ tự `modules` trong `core/package.toml` tương ứng |
| 2026-12-24 | R2-14 | `check.py` L6 chặn TikZ trong `core/src/tccore-draw.dtx`; `tcgen.py` sinh đè placeholder `core/drivers/tccore-draw.dtx` và nạp `draw` vô điều kiện | Miễn kiểm L6 riêng cho `core/src/tccore-draw.dtx`; sửa `tcgen.py` không sinh `drivers/tccore-draw.dtx` khi đã có `src/tccore-draw.dtx` và bỏ `draw` khỏi danh sách nạp vô điều kiện (giữ H6); xóa placeholder `core/drivers/tccore-draw.dtx` |
| 2026-12-24 | R2-15 | Sáu tệp `tctheme-*.dtx` thiếu `%<@@=tccore>` (bị L4 chặn) | Thêm `%<@@=tccore>` sau `%<*code>` ở cả 6 tệp |
| 2026-12-24 | R3-01 | `tcgen.py` nạp `tccore` trước `ProcessKeyOptions` (thiếu `[draw]`) và nạp theme trong `\ExplSyntaxOn` (mất khoảng trắng TikZ); `rule_H2` bắt nhầm đối số `axes`; `images.py` cần `l3build unpack` trước và `MIN_NON_BG_SHARE = 0.002` cho hình 1D | Đã sửa `tcgen.py` (nạp `tccore[draw]` sau `ProcessKeyOptions`, nạp theme qua `\ExplSyntaxOff \input{...} \ExplSyntaxOn`, thu gọn bảng `Commands`/`Keys`/`Fields`, khổ trang `9×4cm` cho `figures.tex`, xuống dòng `tc_object_begin:nnnn`), `check.py` (`rule_H2`), `images.py`, `tctheme-probe.code.tex`, `bless.sh`, và vẽ nền `background` trong `tc_draw_begin:n` |
| 2026-12-24 | R3-02 | Đối chiếu `SampleCompute` xanh (12/12 job) với Phụ lục A và `tools/templates/` | Đồng bộ `stub-module.dtx`/A4 (tách `\begin{function}`, chuẩn hóa `rat` bằng `\tc_value_read:nnNTF`), `stub-draw.dtx`/A7 (xuống dòng `\fp_eval:n`), `stub-test.lvt`/A5 (in đủ trường bằng `\SamplePrint` đạt O4), `stub-draw-test.lvt`/A7 (bọc `\par` tránh G6) |
| 2026-12-24 | P-LinAlg-B | Stub gói còn `catalog.md` làm đỏ `oracle.py`, `oracle --self-test`, `images.py`, `clean_install`; bảng `Commands`/`Keys`/`Fields` và `fastlinalg-api.dtx` sinh bởi `tcgen.py` gây `Overfull` G6 | Sửa `tools/check.py` và `tools/oracle.py` bỏ qua stub chứa `not-implemented` khi còn `catalog.md`; sửa `tools/tcgen.py` thu gọn bảng bằng `\footnotesize`, tách bảng `Fields` theo đối tượng, bọc dòng dài trong `*-api.dtx` (giữ `tc_object_declare:nnn` một dòng khi `<= 78` ký tự cho `test_tcgen.py`) |
| 2026-12-24 | P-Prob-B | `op` dùng chung giữa `fastlinalg` và `fastprob`; ví dụ `favorable`, `omega`, `event` có dấu `,`/`=` không bọc `{}` gây lỗi ở 3 test hợp đồng; `tccore-keys.dtx` và bảng tài liệu `fastprob` gây `Overfull` G6 | Chuyển `owner` của `op` sang `tccore` (gộp đủ 15 lựa chọn); bọc `{}` cho `favorable`, `omega`, `event` và dùng ASCII cho `row-labels`, `col-labels`; trong `tools/tcgen.py` bọc `choices` dài, chia nhỏ bảng `Commands` (14 dòng) và `Keys` (20 dòng), dùng `\scriptsize` + `lll` cho `Fields`, bọc `all_in` và `draw` dài trong `*-api.dtx` |
