# Rà soát cấu trúc thư mục — `TrigCompute` (`fasttrig` v3.0.0)

> **Ngày rà soát:** 2026-11-28  
> **Phạm vi:** Chuẩn hóa cấu trúc thư mục bộ `*Compute` (Giai đoạn 1–5 của [plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md](../../plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md))

## 1. Tổng quan hiện trạng

* **Mã nguồn (src/):** 16 tệp .sty với điểm vào chính src/fasttrig.sty.
* **Drivers (drivers/):** Đã tách riêng tầng trình bày (	able-driver, exam, 	ikz-driver, 	ikz-themes).
* **Kiểm thử (	ests/, qa/, 	estfiles/):** Có 27 tệp kiểm thử chức năng trong 	ests/, các script QA (lint_dag.py) trong qa/, và smoke test l3build ($(System.Collections.Hashtable.pkg)-000-smoke.lvt) trong 	estfiles/.
* **Tài liệu (pi/, manuals/, design/, plans/, eviews/):** Đủ 5 thư mục tài liệu chuẩn; bộ 8 phần manuals/ và pi/fasttrig-api-reference.md hoàn chỉnh.
* **Ví dụ (examples/):** 9 thư mục ví dụ theo quy ước `example-NN_YYYY-MM-DD_<mo-ta>` kèm thư mục common/.

## 2. Kết quả chuẩn hóa đã thực hiện

* Bổ sung đầy đủ các tệp gốc bắt buộc: uild.lua, README.md, CHANGELOG.md, LICENSE (CC0 1.0), .gitignore.
* Bổ sung hạ tầng build/gate: uild/{test,result,local,unpacked}, scripts/, support/, gate/check.py và gate/check.sh.
* Bổ sung eviews/ (tài liệu này) và pi/README.md.

## 3. Đánh giá

Cấu trúc thư mục của **TrigCompute** hiện đã đạt chuẩn đầy đủ của bộ `*Compute`; l3build check và python gate/check.py đều vượt qua không lỗi.