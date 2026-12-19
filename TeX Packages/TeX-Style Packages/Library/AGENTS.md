# Quy tắc làm việc trong `Library/`

Tiêu chuẩn đầy đủ: [TSS 2.0](../../../docs/guides/tex-style-standard-guide.md).

1. Lệnh `\Book...` chỉ định nghĩa trong `core/src/tsbook-api.sty`. Style vẽ lại bằng `\tsbook_implement:nn`.
2. Mã expl3; LaTeX2e thô chỉ giữa `\ExplSyntaxOff` và `\ExplSyntaxOn`, có chú thích lý do.
3. Màu dạng số chỉ trong tệp token hoặc giữa `% <tokens>` và `% </tokens>`.
4. Thêm hoặc đổi lệnh: sửa `api-reference.md`, `conformance.tex`, test và `CHANGELOG.md` cùng commit.
5. Đổi mã lõi thì chạy `.\scripts\verify-style.ps1`. Chỉ `l3build save` khi hiểu vì sao log đổi.
6. Trong lượt vẽ, không lặp TikZ hàng nghìn phần tử (dùng `\leaders`); `style-ci` giới hạn 300 giây mỗi tài liệu.
7. Không giữ alias, không chép mã từ thư viện cũ (tag `style-legacy`).
