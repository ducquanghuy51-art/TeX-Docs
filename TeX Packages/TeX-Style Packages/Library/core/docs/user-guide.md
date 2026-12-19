# Hướng dẫn dùng `tsbook`

## Bắt đầu nhanh

```powershell
node scripts/sync-packages.mjs
```

```latex
\documentclass[style=plain, solutions=end]{tsbook}
\BookSetup{title={Giải tích}, author={Tác giả}}
\begin{document}
\BookTitlePage{Giải tích}
\BookContents
\BookChapter{Đạo hàm}
\begin{BookExample}
Tính $(x^2)'$.
\begin{BookSolution}$2x$.\end{BookSolution}
\end{BookExample}
\BookPrintSolutions
\end{document}
```

Dựng bằng `latexmk -lualatex`. Ghi chú lề, mục lục, tham chiếu và chỉ mục cần nhiều lượt; `latexmk` tự lo.

## Đổi thiết kế

Chỉ đổi `style=`. Thân tài liệu giữ nguyên. Màu khác trong cùng thiết kế: `\BookSetup{theme=<tên>}`
(tên do style khai; `default` luôn có).

## Lời giải

`solutions=inline` in tại chỗ, `end` dồn tới `\BookPrintSolutions`, `hide` bỏ đi. Đáp án ngắn khai bằng khóa
`answer=` hoặc `\BookAnswer`, in bằng `\BookPrintAnswers`.

## In ấn và đen trắng

`mode=print` cộng bleed 3 mm mỗi cạnh và vẽ vạch cắt. `color=gray` chuyển toàn bộ sang thang xám.

## Gói tính toán

`compute={calc,graph}` nạp `fastcalc`, `fastgraph`. Màu của chúng theo style qua các tên `tc*`.

## Phông và tiếng Việt

TeX Gyre Termes, Heros, Cursor và Termes Math từ TeX Live. Thiếu phông là lỗi, không tự thay.

## Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| `tsbook needs LuaLaTeX` | Dùng `lualatex` |
| `Style '..' not found` | Chạy đồng bộ gói; kiểm tên style |
| `Unknown key '..'` | Xem [api-reference.md](api-reference.md) |
| `Command ... already defined` | Gói nạp thêm định nghĩa lại ký hiệu của `unicode-math` (ví dụ `amssymb`): bỏ gói đó |
| Lỗi trong `BookSolution` có `\verb` | Đưa mã nguồn ra ngoài khối lời giải |

## Giới hạn đã biết

- Ghi chú lề chỉ đẩy nhau theo thứ tự xuất hiện; quá nhiều ghi chú trên một trang sẽ tràn đáy trang.
- `\BookGlossary` sắp theo mã ký tự.
- PDF chưa được gắn thẻ (ACC-6); văn bản thay thế của hình ghi bằng `accsupp`.
