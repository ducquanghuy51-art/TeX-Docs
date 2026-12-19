# Kiểm kê thành phần của thư viện cũ (plan-002, P0-04)

> Lập ngày 2026-12-19 từ mã nguồn và ví dụ của 14 gói ở tag `style-legacy`.
> Phạm vi: mọi môi trường do gói định nghĩa và mọi lệnh công khai **có dùng trong `examples/`** (712 mục).
> Phân loại **theo tên**, chưa đọc từng định nghĩa: khi viết lại mỗi style (P3, P4) phải rà lại phần của style đó.

Ký hiệu: **C** đã có trong giao diện chuẩn · **X** phần mở rộng phải thêm vào lõi `tsbook` · **D** không mang sang.

## 1. Tổng hợp theo nhóm

| Mã | Loại | Thành phần | Đích trong `tsbook` | Số style dùng | Số mục cũ |
| :--- | :---: | :--- | :--- | ---: | ---: |
| A1 | C | Cấu hình và metadata (`\BookSetup`, tùy chọn lớp) | `\BookSetup`, tùy chọn lớp | 8 | 33 |
| A3 | C | Mở chương, mục và phần (`\BookChapter`, `\BookSection`) | `\BookChapter`, `\BookSection`; mới: `\BookSubsection`, `\BookPart` | 12 | 42 |
| A4 | C | Mục tiêu (`BookObjectives`) | `BookObjectives`, `\BookItem` | 6 | 8 |
| A5 | C | Kiến thức trọng tâm (`BookConcept`) | `BookConcept` | 9 | 19 |
| A6 | C | Ví dụ (`BookExample`) | `BookExample` | 10 | 13 |
| A7 | C | Lời giải (`BookSolution`) | `BookSolution`; mới: `\BookStep` | 10 | 20 |
| A8 | C | Ghi chú, mẹo, cảnh báo (`BookNote`) | `\BookNote` (`kind=note\|tip\|warning`) | 10 | 32 |
| A9 | C | Tổng kết (`BookSummary`) | `BookSummary` | 7 | 12 |
| X1 | X | Định lý, định nghĩa, chứng minh (`BookTheorem`, `BookProof`) | mới: `BookTheorem` (`kind=definition\|theorem\|corollary\|property\|lemma\|claim\|remark`), `BookProof` | 4 | 15 |
| A2 | X | Bìa, trang tựa, trang đầu sách | `\BookTitlePage`; mới: `\BookCover`, `\BookBackCover`, `BookFrontMatter` | 9 | 24 |
| X2 | X | Giải thích từng bước, chiến lược, kiểm tra lại | mới: `BookStrategy` (`kind=strategy\|explain\|check\|similar`) | 8 | 28 |
| X3 | X | Bài tập, bài toán (`BookExercise`, `BookProblem`) | `BookExercise`, `\BookQuestion`; mới: `BookProblem`, `\BookSubquestion` | 13 | 59 |
| X4 | X | Trắc nghiệm, đúng–sai, trả lời ngắn | mới: `\BookChoices`, `\BookTrueFalse`, `\BookShortAnswer`, `BookEssay` | 4 | 29 |
| X5 | X | Gợi ý, đáp án, phiếu trả lời (`BookHint`, `\BookPrintSolutions`) | `\BookPrintSolutions`; mới: `BookHint`, `\BookAnswer`, `\BookPrintAnswers`, `\BookAnswerSheet` | 11 | 23 |
| X6 | X | Điểm và thang chấm | mới: `\BookScore`, `BookMarkScheme` | 4 | 12 |
| X7 | X | Đề thi (phần thi, phiếu, đầu đề) | mới: `BookExam`, `\BookExamPart` | 5 | 11 |
| X8 | X | Ghi chú lề và hình lề | mới: `\BookMarginNote`, `\BookMarginFigure` | 3 | 7 |
| X9 | X | Khung chuyên đề (tiểu sử, lịch sử, dự án, mô hình hóa, khảo sát) | mới: `BookFeature` (`type=` do style khai báo) | 7 | 36 |
| X10 | X | Hình, ảnh, chú thích, bố cục cạnh văn bản | mới: `\BookFigure`, `\BookBeside` | 11 | 20 |
| X11 | X | Bảng | mới: `BookTable` | 7 | 15 |
| X12 | X | Danh sách, checklist, tự đánh giá | mới: `BookChecklist`; danh sách dùng `enumitem` | 7 | 18 |
| X13 | X | Mục lục, chỉ mục, thuật ngữ | mới: `\BookContents`, `\BookTerm`, `\BookIndex`, `\BookGlossary`, `\BookPrintIndex` | 10 | 49 |
| X14 | X | Liên kết web, QR | mới: `\BookLink` (kèm QR) | 2 | 2 |
| X15 | X | Bố cục Cornell (cột gợi ý, thẻ nhớ, chỗ viết) | mới: `BookCueLayout`, `\BookCue`, `\BookFlashcard`, `\BookWriteSpace` | 1 | 9 |
| X16 | X | Toán: ký hiệu và công thức | `tsbook-math`: ký hiệu tập hợp, vi phân, công thức đánh số | 6 | 12 |
| D0 | D | Lệnh chuẩn của LaTeX bị định nghĩa lại | Dùng lệnh chuẩn của LaTeX, không định nghĩa lại | 9 | 26 |
| D1 | D | Nội bộ dàn trang: tọa độ, cỡ chữ, phông, chỉnh khoảng cách | Không mang sang | 11 | 104 |
| D2 | D | Vẽ hình, đồ thị, bảng biến thiên: chuyển sang gói `*Compute` hoặc TikZ trong tài liệu | Không mang sang style; dùng gói `*Compute` hoặc TikZ | 4 | 34 |

## 2. Ma trận nhóm × style

| Mã | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| A1 |  |  |  | ● | ● |  | ● | ● |  | ● |  | ● | ● | ● |
| A3 | ● | ● |  | ● | ● | ● | ● | ● | ● |  | ● | ● | ● | ● |
| A4 | ● |  |  |  |  |  |  | ● | ● | ● | ● |  |  | ● |
| A5 | ● | ● | ● |  |  |  |  | ● |  | ● | ● | ● | ● | ● |
| A6 | ● | ● |  |  |  | ● |  | ● | ● | ● | ● | ● | ● | ● |
| A7 | ● | ● | ● | ● | ● | ● |  |  | ● | ● | ● |  | ● |  |
| A8 | ● | ● | ● | ● |  |  | ● | ● | ● | ● |  |  | ● | ● |
| A9 | ● | ● |  |  |  | ● |  | ● | ● | ● |  | ● |  |  |
| X1 | ● |  |  |  | ● | ● |  |  | ● |  |  |  |  |  |
| A2 | ● |  |  | ● | ● | ● | ● | ● | ● |  | ● | ● |  |  |
| X2 | ● | ● | ● | ● |  | ● |  | ● | ● |  |  |  | ● |  |
| X3 | ● | ● |  | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| X4 | ● |  | ● | ● |  |  |  |  |  |  |  |  |  | ● |
| X5 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |  |  |  |
| X6 |  |  | ● | ● | ● |  |  |  |  | ● |  |  |  |  |
| X7 |  |  | ● | ● | ● |  |  |  |  |  | ● | ● |  |  |
| X8 | ● |  |  |  |  |  |  |  | ● |  |  |  |  | ● |
| X9 | ● |  |  |  |  | ● |  | ● | ● |  | ● |  | ● | ● |
| X10 | ● |  | ● | ● | ● | ● |  | ● | ● | ● | ● |  | ● | ● |
| X11 |  |  | ● |  |  |  | ● | ● | ● | ● | ● |  | ● |  |
| X12 | ● |  |  |  |  |  | ● |  |  | ● | ● | ● | ● | ● |
| X13 |  | ● |  |  | ● | ● | ● | ● | ● |  | ● | ● | ● | ● |
| X14 |  |  |  |  |  |  |  |  |  | ● |  |  | ● |  |
| X15 |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |
| X16 |  |  |  | ● |  | ● |  | ● |  |  | ● | ● |  | ● |

Số cột là số dự án cũ: 01 = `calculus-classic`, 02 = `further-pure`, 03 = `solution-manual`, 04 = `highschool-vn`, 05 = `olympiad-contest`, 06 = `olympiad-topic`, 07 = `cornell`, 08 = `physics-university`, 09 = `calculus-modern`, 10 = `pure-mathematics`, 11 = `physics-diploma`, 12 = `math-coursebook`, 13 = `math-lower-secondary`, 14 = `math-topics`.

## 3. Phạm vi lõi rút ra

Đề xuất chia làm hai lượt, theo số style cần đến:

| Lượt | Nhóm | Lý do |
| :--- | :--- | :--- |
| P2 (lõi 1.0) | A1, A3, A4, A5, A6, A7, A8, A9, A2, X2, X3, X5, X7, X9, X10, X11, X12, X13, X16 | Chuẩn, hoặc từ 5 style trở lên |
| P3–P4 (thêm khi làm style cần đến) | X1, X4, X6, X8, X14, X15 | Dưới 5 style |

## 4. Chi tiết theo style

### calculus-classic (`book-01`)

| Mã | Mục cũ |
| :--- | :--- |
| A3 | `stchapter` `stcmd` `stsection` `stsubsection` |
| A4 | `stobjectives` |
| A5 | `stcformula` `stconcept` `stdiscovery` `stformula` `stmindmap` |
| A6 | `stexample` |
| A7 | `loigiai` `stsolstep` `stsolution` `sttwocolsol` |
| A8 | `stpitfall` `sttip` `sttipitem` `stwarningmargin` |
| A9 | `stchapterreview` |
| X1 | `stcorollary` `stdefinition` `stproof` `stproperty` `sttheorem` |
| A2 | `stmainmatter` `sttitlepage` |
| X2 | `stcompare` `stexpart` `stexplain` `ststrategy` `sttipcasio` `stwhy` |
| X3 | `stessay` `stexercises` `stpractice` |
| X4 | `True` `choices` `stcsbox` `stcsgroup` `stcsrow` `stdung` `stmcq` `stsaq` `sttfq` `tfchoices` |
| X5 | `stkey` `stprintsolutions` |
| X8 | `stmarginfig` `stmarginnote` |
| X9 | `modelphase` `starg` `stbiobox` `stmodeling` `stproject` `stprojfig` `stresult` |
| X10 | `immini` `sticonlegend` |
| X12 | `stmmitem` |
| D0 | `tableofcontents` |
| D1 | `stcstheme` `stcurmode` `stcurtheme` `stexfulloff` `stexfullon` `stqedhere` `stswatch` |
| D2 | `stbbt` `stbbtcubic` `stbbtquad` `stbbtquartic` `stgraph` `stopt` `stsai` |

### further-pure (`book-02`)

| Mã | Mục cũ |
| :--- | :--- |
| A3 | `cpBack` `cpChapterOpener` |
| A5 | `KeyPoint` `Notation` |
| A6 | `ExMethodBlock` `ExMethodPair` `WorkedExample` |
| A7 | `ExSolution` |
| A8 | `Links` `WatchOut` `cpCallout` `cpCalloutBox` |
| A9 | `ChapterSummary` |
| X2 | `ProblemSolving` |
| X3 | `Challenge` `ExProblem` `ExerciseSet` `MixedExercise` `ReviewExercise` `cpQuestions` |
| X5 | `Hint` |
| X13 | `cpLink` |

### solution-manual (`book-03`)

| Mã | Mục cũ |
| :--- | :--- |
| A5 | `smformula` |
| A7 | `smcstep` `smrealworldsol` `smsolution` `smstep` `smtfstep` `smtwoways` |
| A8 | `smfasttip` `smnote` `smtrap` |
| X2 | `smcasio` `smcheck` `smexplain` `smidea` `smphase` `smplaus` `smplot` `smquickkey` `smsimilar` `smstrategy` `smthen` |
| X4 | `smfinalessay` `smfinalmcq` `smfinalsaq` `smfinaltf` `smtfitem` `smtfsolution` `smtfwhy` |
| X5 | `smkey` `smkeymcq` `smkeysaq` `smkeysection` `smkeytf` |
| X6 | `smexamreport` `smrubric` `smrubricdeduct` `smrubrichead` `smrubricitem` `smscore` `smtotalscore` |
| X7 | `smextend` `smheader` |
| X10 | `smfigure` `smimmini` |
| X11 | `smbbt` |
| D0 | `scriptsize` `small` `tiny` |
| D1 | `smalpha` `smaxes` `smgeneral` `smhl` `smlinksoff` `smlinkson` `smnoheader` `smopt` `smright` `smscreen` `smsffont` `smwaybreak` `smwrong` |

### highschool-vn (`book-04`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `SetBookAuthor` `SetBookCoverTitle` `SetBookEdition` `SetBookNavigation` `SetBookPublication` `SetBookRunningTitle` `SetBookSeries` `SetBookSpineTitle` `SetBookSubtitle` `SetBookTitle` `SetBookYear` `SetExamSolutionColumns` `SetPartSolutionColumns` `SetQuestionSolutionColumns` `vnthptsettheme` |
| A3 | `partdescription` |
| A7 | `solution` |
| A8 | `conclusion` `guidance` `hebpt` `heva` `hoac` `pitfall` `remarkbox` |
| A2 | `makebookbackcover` `makebookcover` `makebookpublicationpage` `makebooktitlepage` |
| X2 | `casio` |
| X3 | `argumentblock` `essayq` |
| X4 | `True` `choices` `drawsaqbox` `mcq` `saq` `tfchoices` `tfitem` `tfq` `tfsol` |
| X5 | `hint` `printallsolutions` |
| X6 | `scoring` |
| X7 | `exampart` `examtest` |
| X10 | `VNGraphic` `immini` |
| X16 | `VNMathText` `vndiff` `vnmathconditions` |
| D0 | `tableofcontents` `vec` |
| D1 | `vninlinefrac` `vnthpt` `vnthptanschar` `vnthptchoicesforce` `vnthptdisptf` `vnthptfeedback` `vnthptformattf` `vnthptgetkey` `vnthptmatrixcount` `vnthptmatrixtotal` `vnthptnkeys` `vnthptomrposition` `vnthptprintmatrix` |

### olympiad-contest (`book-05`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `bookauthor` `bookedition` `bookpublisher` `bookshorttitle` `booksubtitle` `booktitle` `settopicorder` |
| A3 | `partdescription` |
| A7 | `solution` |
| X1 | `proofofclaim` `thelemma` |
| A2 | `makecover` `maketitlepage` |
| X3 | `markitem` `problem` |
| X5 | `OBifanswers` `hint` `printallanswers` |
| X6 | `markscheme` `score` |
| X7 | `examset` `printexamstats` |
| X10 | `probfigure` |
| X13 | `printtopicindex` |
| D0 | `part` `tableofcontents` |

### olympiad-topic (`book-06`)

| Mã | Mục cũ |
| :--- | :--- |
| A3 | `olympsection` `olympshorttitle` `olympsubsection` |
| A6 | `olympex` |
| A7 | `olympsol` |
| A9 | `conattain` `conbound` `conconclude` |
| X1 | `chungminh` `keyestimate` `subproof` |
| A2 | `olympfrontmatter` `olympmainmatter` `olympmonograph` `olymptitlepage` |
| X2 | `construction` `motivation` `olympbrick` `postmortem` |
| X3 | `olympexercises` `olympproblem` |
| X5 | `exhint` `olymphint` |
| X9 | `olympcaption` `olympfoot` `techniqueatlas` |
| X10 | `olympfigure` `olympimmini` |
| X13 | `atlasrow` `notation` `notationgroup` `olympbib` `olympbibitem` `olymplistoftheorems` `olympnotation` `olympquickref` `olymptableofcontents` `printolympguide` |
| X16 | `feqlist` `feqsub` |
| D1 | `qend` `qz` `walkstep` |
| D2 | `olympangle` `olympcircumcenter` `olympcircumcircle` `olympcobweb` `olympequal` `olympgeofigure` `olympgrid` `olympgridmod` `olympincenter` `olympmidpoint` `olympngon` `olympngonat` `olymporthocenter` `olympplot` `olymppoint` `olympreflect` `olympright` `olympsegment` `olymptangent` |

### cornell (`book-07`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `CornellHeader` `CornellSetup` |
| A3 | `CornellChapterDivider` `CornellSection` |
| A8 | `CornellCSAlert` `CornellQuickTipBox` `CornellWarn` `CornellWatchOutBox` |
| A2 | `CornellBackCover` `CornellCover` |
| X3 | `CornellCueQuestion` `CornellFillBlank` `CornellQCChoice` `CornellQCExplanation` `CornellQCExplanation*` `CornellQCShortAnswer` `CornellQCTrueFalse` `CornellQuickCheck` |
| X5 | `CornellPrintAnswerKey` |
| X11 | `CornellCSTable` `CornellIndexTable` |
| X12 | `CornellCSBadge` `CornellCSBlock` `CornellCSItem` `CornellCSPriority` |
| X13 | `CornellIndexPage` `CornellPrintTagIndex` |
| X15 | `CornellCheatSheet` `CornellCueFlashcard` `CornellCueTag` `CornellFormula` `CornellFormulaCard` `CornellFormulaCompare` `CornellFormulaSplit` `CornellHandwritingSpace` `CornellPrintFlashcards` |
| D2 | `CornellCSCubicCurve` `CornellCSDecisionTree` `CornellCSKeySeq` `CornellCSRationalCurve` `CornellGeoPad` `CornellGeoSplit` `CornellGraphSketchPad` |

### physics-university (`book-08`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `PTChapterLabel` `PTRunningHead` `PTSetChapter` |
| A3 | `ChapterOpenerKit` `ChapterOpenerPage` `PTBriefChapter` `PTBriefPart` `PTSubsection` `SectionHead` |
| A4 | `PTGoalsLead` |
| A5 | `KeyTermsBlock` |
| A6 | `WorkedExample` |
| A8 | `CautionBox` |
| A9 | `ChapterSummary` `SummaryFig` `SummaryRow` |
| A2 | `PTCopyrightLine` `PTLeadChapterTitle` `PTLeadCopyright` `PTLeadNote` |
| X2 | `PCStep` `StrategyBox` |
| X3 | `PTProblemsLead` `ProblemItem` `ProblemSection` `ProblemSectionSpan` `ProblemsGrid` `ProblemsTitle` `TestYourUnderstanding` |
| X5 | `PTAnswerHead` `PTOpeningAnswer` |
| X9 | `FrontiersSidebar` |
| X10 | `FigNumber` `PTFigCaption` |
| X11 | `AcademicZebraTable` `PTZebraNoteLabel` `SigFig` `ZebraTableNote` `cancelunit` |
| X13 | `DetailedContents` `PTBriefContents` `TOCChapter` `TOCFront` `TOCPart` `TOCRow` `TOCSection` |
| X16 | `PTEquation` |
| D1 | `BodyRow` `FigIn` `FullSpan` `PCCautionFrame` `PCFrontierFrame` `PCLabel` `PCStrategyFrame` `PCTYUFrame` `PGFullWidth` `PTBase` `PTFontSans` `PTFontSerif` `PTSetSize` `PTSizeBoxBody` `PTSizeBoxTitle` `PTSizeCaption` `PTSizeChapterNum` `PTSizeChapterTitle` `PTSizeCopyright` `PTSizeRunningHead` `PTSizeSection` `ZebraRow` |

### calculus-modern (`book-09`)

| Mã | Mục cũ |
| :--- | :--- |
| A3 | `chapterimage` `chapternote` `sectionintro` |
| A4 | `focusonconcepts` |
| A6 | `example` |
| A7 | `solution` |
| A8 | `note` `warning` |
| A9 | `chapterreview` `chaptersummary` |
| X1 | `definition` `proof` `proof*` `remark` `theorem` |
| A2 | `biographycredit` `isbnline` |
| X2 | `makingconnections` `quickcheckanswers` |
| X3 | `exblank` `exercise` `exerciseset` `exfigure` `exgroup` `expart` `exparts` `exroman` `exwriting` `quickcheck` `reviewer` `reviewers` |
| X5 | `qcanswer` |
| X8 | `marginbox` `marginfigure` `marginphoto` `marginphotoimage` |
| X9 | `biography` `biographyimage` `bioname` `bioyears` `calcetann` `calcetbulletrow` `calcetsubhead` `calcetsubheading` `calcetvdots` `supplements` `techmastery` `term` |
| X10 | `calcetfigure` `runin` `subfig` `widefigure` |
| X11 | `calcetopentable` `calcettable` |
| X13 | `calcettocappendix` `calcettocitem` `calcettocplain` `calcettocweb` |
| D0 | `dfrac` `frac` `section` `subsection` `tableofcontents` `tfrac` |
| D1 | `calcetwide` `calcetwidepar` `exampledisplayend` |
| D2 | `graphpanel` |

### pure-mathematics (`book-10`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `apmsetup` |
| A4 | `apmobjectives` `apmprereq` `apmprereqrow` |
| A5 | `apmkeypoint` |
| A6 | `apmworked` |
| A7 | `apmsolline` `apmsolrow` `apmsoltext` |
| A8 | `apmtip` |
| A9 | `apmreview` |
| X3 | `apmcellpart` `apmcellq` `apmexercise` `apmexplore` `apmfirstpart` `apmparts` |
| X5 | `apmanswer` |
| X6 | `apmmark` `apmmarker` |
| X10 | `apmfigure` |
| X11 | `apmchecktable` |
| X12 | `apmchecklist` `apmckgroup` `apmckitem` `apmckrow` `apmcrosstopic` |
| X14 | `apmweblink` |
| D0 | `backmatter` `chapter` `frontmatter` `mainmatter` `tableofcontents` |
| D1 | `apmfrac` `apmsolskip` `apmstubpage` |

### physics-diploma (`book-11`)

| Mã | Mục cũ |
| :--- | :--- |
| A3 | `ibBackMatterHeads` `ibanschapter` `ibbackmattertitle` `ibchapter` `ibsection` |
| A4 | `ibessential` |
| A5 | `ibToK` `ibToKLead` |
| A6 | `ibExample` |
| A7 | `ibSolution` |
| A2 | `ibcredit` `ibcredits` |
| X3 | `ibQuestions` |
| X5 | `ans` `ansline` `ibkeygrid` |
| X7 | `ibExamSection` `ibexamfigure` `ibexampaper` `ibpaper` |
| X9 | `ibBandBox` |
| X10 | `ibfigure` |
| X11 | `ibtable` `ibtablefloat` |
| X12 | `ibbullets` |
| X13 | `gl` `ibglletter` `ibglobe` `ibtocentry` `ibtocgroup` `ibtoclist` |
| X16 | `ibhand` |
| D0 | `chapter` `tableofcontents` |
| D1 | `ibBackColumns` `ibBandEq` `ibBoxEq` `ibColumns` `ibEq` `ibFullBlock` `ibHtwo` `ibNoS` `ibPanel` `ibackpar` `ibfigureside` `ibfmtitle` `ibfrac` |

### math-coursebook (`book-12`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `igcUnit` |
| A3 | `chapterfigure` `chapteropener` `keywords` |
| A5 | `learnbox` |
| A6 | `workedexample` |
| A9 | `chaptersummary` |
| A2 | `acknowledgements` `igccredits` |
| X3 | `exercise` `subparts` |
| X7 | `exampractice` |
| X12 | `igcbullet` `igcbullet*` `igcnumlist` |
| X13 | `igctocpage` |
| X16 | `igcgraph` |
| D0 | `chapter` `section` |
| D1 | `igcfullwidth` `wecell` `westem` |

### math-lower-secondary (`book-13`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `mcsRunningChapter` `mcsRunningTitle` `mcsTheme` |
| A3 | `mcsChapterOpener` `mcsHero` `mcsIntroRhythm` `mcsLead` `mcsMinor` `mcsSection` `mcsSubsection` `mcsUnitHeading` |
| A5 | `mcsOpenBox` `mcsOpenBoxTwo` `mcsboxhead` `mcsboxpart` |
| A6 | `mcsexample` |
| A7 | `mcsSolution` |
| A8 | `mcsNoteLabel` `mcsbubble` `mcscallout` `mcsnote` |
| X2 | `mcsQBox` |
| X3 | `mcsexercise` `mcsp` `mcsparts` `mcsq` |
| X9 | `mcsFeature` `mcsSignature` `mcsclipping` `mcsdial` `mcsdual` `mcsruler` `mcsthermometer` |
| X10 | `mcsPinnedPhoto` `mcsRunIn` |
| X11 | `mcsdatatable` `mcsgridtable` |
| X12 | `mcsbullets` `mcsdashes` `mcsdots` |
| X13 | `mcsIndexPage` `mcsTocBack` `mcsTocChapter` `mcsTocClosing` `mcsTocGap` `mcsTocPage` `mcsTocSection` `mcsTocUnit` `mcsentry` `mcsseealso` |
| X14 | `mcsurl` |
| D1 | `mcsAdjust` `mcsColumns` `mcsD` `mcsDeclareFace` `mcsDeclareType` `mcsDotLeader` `mcsM` `mcsPair` `mcsSetMetric` `mcsTextSup` `mcsType` `mcsaxistable` `mcscellgrid` `mcsindexgap` `mcsindexragged` `mcsjump` `mcsmore` `mcsnewrow` `mcsnumberline` |

### math-topics (`book-14`)

| Mã | Mục cũ |
| :--- | :--- |
| A1 | `IgmLeadIn` |
| A3 | `panelchapter` `sylentry` `topic` `topicopener` |
| A4 | `syllabus` |
| A5 | `core` `extended` |
| A6 | `example` `workedexample` |
| A8 | `callout` `calloutanchor` |
| X3 | `exercise` `question` `questionfigure` `recur` |
| X4 | `assessment` `dottedtable` `eqrow` |
| X8 | `marginfig` |
| X9 | `factorladder` `historycard` `investigation` `investigationstep` `portrait` |
| X10 | `IgmImage` |
| X12 | `parts` |
| X13 | `idx` `idxsee` `igmindex` `keyterm` `printbookindex` `tocback` `tocfront` |
| X16 | `Nset` `Qset` `Rset` `Zset` |
| D0 | `chapter` `section` `tableofcontents` |
| D1 | `IgmBodyColumn` `bookfrac` `eqsep` `fullwidth` `sylcolumnbreak` |
