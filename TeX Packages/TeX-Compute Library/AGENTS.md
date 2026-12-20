# Quy tắc `TeX-Compute Library`

Đặc tả bắt buộc: `docs/plans/plan-003_compute-library.md` ở gốc monorepo. Tệp này không lặp lại đặc tả.

- Chỉ sửa `.dtx`; không đưa `.sty`, `.code.tex`, `.ins` vào Git.
- Test `contract-*.lvt` sinh từ `tools/templates/`: sửa mẫu rồi chạy `python tools/check.py --generate`.
- Xong việc: `python tools/check.py` đạt.
- CẤM đồng bộ gói của thư viện này vào `~/.fasttex/packages/` khi đang phát triển (mục 11).
