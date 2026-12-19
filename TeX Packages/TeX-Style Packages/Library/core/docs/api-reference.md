# `tsbook` 1.0.0: tra cứu giao diện

Mọi mục dưới đây có từ phiên bản 1.0.0. Khóa lạ và giá trị `kind` lạ là **lỗi**. “Khối” là môi trường
`begin`/`end`; `[..]` là khóa tùy chọn.

## 1. Tùy chọn lớp

| Khóa | Giá trị | Mặc định |
| :--- | :--- | :--- |
| `style` | tên style | `plain` |
| `mode` | `screen`, `print` (bleed 3 mm, vạch cắt, TrimBox) | `screen` |
| `color` | `color`, `gray` | `color` |
| `lang` | `vi`, `en` | `vi` |
| `solutions` | `inline`, `end`, `hide` | `inline` |
| `paper` | `a4`, `b5`, `17x24` | `a4` |
| `draft` | có hoặc không (khung lề) | không |
| `compute` | danh sách trong `calc, geo, graph, linalg, prob, seq, set, stats, trig` | rỗng |

## 2. Đầu sách và đề mục

| Lệnh | Khóa | Ví dụ |
| :--- | :--- | :--- |
| `\BookSetup{keys}` | `title`, `subtitle`, `author`, `year`, `theme` | `\BookSetup{title={Giải tích}}` |
| `\BookCover[keys]{tiêu đề}` | `subtitle`, `author`, `year`, `image` | `\BookCover{Toán}` |
| `\BookTitlePage[keys]{tiêu đề}` | như trên | `\BookTitlePage[year=2026]{Toán}` |
| `\BookBackCover{nội dung}` | | `\BookBackCover{Lời giới thiệu}` |
| khối `BookFrontMatter` | | đánh số La Mã |
| `\BookContents[keys]` | `depth` | `\BookContents[depth=2]` |
| `\BookPart`, `\BookChapter`, `\BookSection`, `\BookSubsection` `[keys]{tiêu đề}` | `number` (`none` hoặc số), `short`, `intro`, `summary`, `image` | `\BookChapter[number=3]{Tích phân}` |

## 3. Kiến thức

| Khối hoặc lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `BookObjectives` + `\BookItem{..}` | `title` | |
| `BookConcept` | `title`, `kind=definition\|theorem\|keypoint` | |
| `BookTheorem` | `title`, `kind=definition\|theorem\|corollary\|property\|lemma\|claim\|remark` | đánh số theo chương, mặc định `theorem` |
| `BookProof` | `title` | kết thúc bằng ô vuông |
| `BookStrategy` | `title`, `kind=strategy\|explain\|check\|similar` | |
| `BookFormula` | `title` | một công thức đánh số |
| `\BookNote[keys]{..}` | `title`, `kind=note\|tip\|warning` | |
| `BookFeature` | `title`, `type=biography\|history\|project\|investigation\|modelling` | style khai thêm loại |
| `BookSummary` | `title` | |

## 4. Ví dụ, lời giải, bài tập

| Khối hoặc lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `BookExample` | `title` | đánh số theo chương |
| `BookSolution`, `BookHint`, `BookMarkScheme` | `title` | theo `solutions`; **nhận thân làm đối số** nên không chứa `\verb` |
| `\BookStep[keys]{..}` | `title` | đếm lại ở mỗi ví dụ |
| `BookExercise` | `title`, `lead` | chứa các câu hỏi |
| `\BookQuestion[keys]{..}` | `score`, `answer` | `\label` sau lệnh trỏ tới câu |
| `\BookSubquestion[keys]{..}` | `score`, `answer` | a), b), … |
| `BookProblem` | `title`, `score`, `answer`, `topic`, `level` (số sao), `source` | `topic` cũng vào chỉ mục |
| `\BookAnswer{..}` | | ghi đáp án cho mục hiện tại |
| `\BookPrintSolutions` | | in rồi xóa lời giải đã dồn |
| `\BookPrintAnswers` | | in rồi xóa đáp án; không in khi `solutions=hide` |
| `\BookScore{n}` | | nhận dấu phẩy thập phân |

## 5. Trắc nghiệm và đề

| Khối hoặc lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `\BookChoices[keys]{{..},{..}}` | `columns` (mặc định 4), `answer` | |
| `\BookTrueFalse[keys]{{..},{..}}` | `answer` | |
| `\BookShortAnswer[keys]` | `answer` | |
| `BookEssay` | `title`, `lines` | dòng kẻ để viết |
| `BookExam` | `title`, `duration`, `code` | đặt lại tổng điểm |
| `\BookExamPart[keys]{tiêu đề}` | `score` | đánh số La Mã |
| `\BookAnswerSheet{số câu}` | | phiếu A–D |
| `\BookWriteSpace[keys]` | `lines` (mặc định 5) | |

## 6. Hình, bảng, lề, liên kết

| Khối hoặc lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `\BookFigure[keys]{tệp}` | `caption`, `label`, `alt`, `width`, `float` | tại chỗ, trừ khi `float` |
| `BookTable` | `caption`, `label` | chứa `tabular` |
| `\BookBeside[keys]{trái}{phải}` | `ratio` (mặc định 0.5) | |
| `\BookMarginNote[keys]{..}` | `title` | dùng được trong khối; cần dựng ít nhất hai lần |
| `\BookMarginFigure[keys]{tệp}` | `caption` | |
| `\BookLink[keys]{url}` | `title`, `qr` | |
| `BookChecklist` + `\BookItem{..}` | | |
| `\BookNumberSet{R}`, `\BookDiff{x}` | | ký hiệu tập số, vi phân |

## 7. Thuật ngữ, chỉ mục, Cornell

| Lệnh | Ghi chú |
| :--- | :--- |
| `\BookTerm{từ}{nghĩa}` | in đậm, vào chỉ mục và bảng thuật ngữ |
| `\BookGlossary` | chỉ gồm thuật ngữ đã khai **trước** đó; sắp theo mã ký tự, chưa theo thứ tự tiếng Việt |
| `\BookIndex{mục}`, `\BookPrintIndex` | cần `makeindex` (`latexmk` tự chạy) |
| khối `BookCueLayout`, `\BookCue{..}` | cột gợi ý bên trái |
| `\BookFlashcard{mặt trước}{mặt sau}` | |

## 8. Dành cho style

| Giao diện | Việc |
| :--- | :--- |
| `\tsbook_implement:nn {thành phần} {mã}` | Vẽ lại một thành phần; tên trong `\c_tsbook_components_clist` |
| `\l_tsbook_<khóa>_tl`, `\l_tsbook_kind_str`, `\l_tsbook_items_clist` | Giá trị truyền cho phần vẽ |
| `\tsbook_token_set:nn`, `\tsbook_token:n` | Kích thước: `space/block`, `box/*`, `rule/thin`, `page/*`, `margin/*`, `cue/width`, `write/step` |
| `\tsbook_theme_new:nn {tên} {mã}` | Bảng màu khác, chọn bằng `theme=` |
| `\tsbook_label_set:nnn {tên} {vi} {en}` | Đổi hoặc thêm nhãn |
| `\tsbook_feature_type:nn {loại} {tên nhãn}` | Thêm loại `BookFeature` |
| `\tcbset{tsbook/<vai>/.style=...}` | Đổi dáng hộp |
| `\BookCheckComplete` | Báo thành phần chưa có phần vẽ |
| `\l_tsbook_ref_tl` | Số chạy của bài hoặc ví dụ, và của lời giải dồn cuối thuộc về nó |
| `\tsbook_page_ref:n {tên}` | Trang của `item.<số>`, `solution.<số>`, `hint.<số>`, `markscheme.<số>` |
| `\tsbook_problem_meta:` | Dòng chủ đề, nguồn, độ khó của bài |
