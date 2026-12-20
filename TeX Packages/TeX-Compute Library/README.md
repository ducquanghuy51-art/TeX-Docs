# TeX-Compute Library

Thư viện tính toán viết lại từ nhóm gói `TeX-Compute Packages`. Đặc tả: [plan-003](../../docs/plans/plan-003_compute-library.md).

```powershell
python tools/check.py          # đầy đủ
python tools/check.py fast     # cấu trúc và quy tắc mã
python tools/check.py perf     # so với bench/baseline.json
```

## Thêm gói mới

1. Chép `tools/templates/SampleCompute/` thành `<Tên>Compute/`, đổi `fastsample` và `Sample`.
2. `python tools/check.py --generate`, rồi `l3build save contract-load-01 contract-load-02` trong gói.
3. `python tools/check.py fast`.

Cần Python 3.11 trở lên và TeX Live có `l3build`.
