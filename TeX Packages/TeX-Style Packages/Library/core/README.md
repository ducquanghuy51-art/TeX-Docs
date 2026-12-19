# Lõi `tsbook`

Lớp sách dùng chung cho mọi style: giao diện `\Book...`, token, phông, bố cục và toàn bộ cơ chế.

```latex
\documentclass[style=plain]{tsbook}
\BookSetup{title={Giải tích}, author={Tác giả}}
\begin{document}
\BookChapter{Đạo hàm}
\begin{BookConcept}[kind=definition] Nội dung. \end{BookConcept}
\end{document}
```

- Cài đặt: `node scripts/sync-packages.mjs` (chỉ LuaLaTeX).
- Hướng dẫn: [docs/user-guide.md](docs/user-guide.md). Tra cứu: [docs/api-reference.md](docs/api-reference.md).
- Ví dụ đầy đủ: [examples/conformance.tex](examples/conformance.tex).
- Giấy phép: chưa chọn (plan-002, cổng A4).
