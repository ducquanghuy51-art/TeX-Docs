import type { DocumentCategory } from '../../types/theme';

export const EDUCATION_CATEGORY: DocumentCategory = {
  id: 'education',
  name: 'Đề Thi & Tài Liệu Sư Phạm',
  subtitle: 'Đề kiểm tra trắc nghiệm/tự luận, giáo án, tài liệu ôn tập',
  iconName: 'GraduationCap',
  description: 'Định dạng câu hỏi A/B/C/D thẳng hàng, khung chấm điểm lời phê giáo viên, bảng công thức ghi nhớ nhanh.',
  styles: [
    {
      id: 'edu-audino',
      categoryId: 'education',
      name: 'Đề Thi & Hướng Dẫn Chấm Audino',
      englishName: 'Audino Master Exam & Solution',
      badge: 'AUDINO ROYAL EXAM',
      primaryColor: '#1A2F50',
      accentColor: '#C4820F',
      fontType: 'serif',
      fontName: 'TeX Gyre Pagella & Math 12pt',
      customPackageName: 'audino.sty',
      customPackageOptions: 'solution',
      requiredEngine: 'xelatex',
      description: 'Hệ thống đề thi tự luận và bản hướng dẫn chấm & biểu điểm chuyên nghiệp, ruy-băng điểm số 3D, Soft-Pill badge, và font TeX Gyre Pagella đồng bộ.',
      features: [
        'Khung thí sinh chuẩn hóa: Hệ ô vuông SBD 6 số & đường gióng nét mảnh',
        'Ruy-băng điểm số 3D bookmark và huy hiệu điểm Soft-Pill chống lem mờ khi in',
        'Header hoàng gia: Tùy biến Sở, Trường, Môn, Kỳ thi, Mã đề & Dải lưu ý phòng thi',
        'Phần Hướng dẫn giải & Biểu điểm chấm chi tiết (Rubric) căn lề phải chuyên nghiệp',
        'Dấu kết thúc Master Finial kim cương kép đối xứng, chuẩn mực xuất bản',
        'Typography đồng bộ toàn diện: TeX Gyre Pagella + OpenType Math'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,12pt',
      themeStyleParam: 'audino',
      sampleTemplate: `\\documentclass[12pt,a4paper]{article}
\\usepackage[top=1.7cm,bottom=2.1cm,left=1.9cm,right=1.9cm]{geometry}
\\usepackage[solution]{audino}   % Unified Typography: TeX Gyre Pagella + Pagella Math + Heros
                                     % Options: [navy] (default) | [forest] | [burgundy] | [mono] | [nosolution] | [nofont]

\\setaudino{
dept={SỞ GIÁO DỤC VÀ ĐÀO TẠO},
school={TRƯỜNG THPT CHUYÊN ÁNH DƯƠNG},
exam={KỲ KIỂM TRA CUỐI HỌC KỲ I},
year={NĂM HỌC 2026 – 2027},
eyebrow={ĐỀ KIỂM TRA CHẤT LƯỢNG},
subject={MÔN TOÁN},
sub={Lớp 12\\ \\ ·\\ \\ Chương trình Giáo dục phổ thông 2018},
code={101},
time={90 phút},
problems={04},
points={10,0},
solution=true
}

\\begin{document}

% ==========================================================================
%  PART 1: OFFICIAL EXAM PAPER
% ==========================================================================
\\audinoExamHeader

\\begin{problem}[2,0]{Phương trình và hệ phương trình}
Giải các phương trình và hệ phương trình sau:
\\begin{enumerate}
\\item $x^{2}-5x+6=0$;\\pts{0,5}
\\item $\\dfrac{x+1}{x-2}-\\dfrac{2}{x+2}=\\dfrac{8}{x^{2}-4}$;\\pts{0,75}
\\item $\\begin{cases} 2x+3y=7\\\\ 4x-y=-7. \\end{cases}$\\pts{0,75}
\\end{enumerate}
\\end{problem}

\\begin{problem}[2,5]{Hàm số bậc hai}
Cho parabol $(P)\\colon y=x^{2}$ và đường thẳng $(d)\\colon y=2x+m-1$ ($m$ là tham số).
\\begin{enumerate}
\\item Vẽ parabol $(P)$ trên mặt phẳng tọa độ $Oxy$.\\pts{0,75}
\\item Tìm $m$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt có hoành độ $x_1,x_2$ thỏa mãn
      $x_1^{2}+x_2^{2}=10$.\\pts{1,0}
\\item Chứng minh rằng với mọi $m$ thỏa mãn điều kiện ở câu b), biểu thức
      $A=\\dfrac{(x_1-x_2)^2}{4}$ luôn không âm.\\pts{0,75}
\\end{enumerate}
\\end{problem}

\\begin{problem}[3,0]{Hình học phẳng}
\\begin{minipage}[t]{.57\\linewidth}\\vspace{0pt}\\raggedright
Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, các đường cao $BE$, $CF$ cắt nhau tại $H$.
\\begin{enumerate}
\\item Chứng minh tứ giác $BCEF$ nội tiếp.\\pts{1,0}
\\item Gọi $K$ là giao điểm của $AH$ và $BC$. Chứng minh $AH\\cdot AK = AE\\cdot AC$.\\pts{1,0}
\\item Kẻ đường kính $AD$ của $(O)$, gọi $M$ là trung điểm $BC$. Chứng minh $BHCD$ là hình bình hành và ba điểm $H$, $M$, $D$ thẳng hàng.\\pts{1,0}
\\end{enumerate}
\\end{minipage}\\hfill
\\begin{minipage}[t]{.39\\linewidth}\\vspace{0pt}\\centering
\\begin{tikzpicture}[scale=1.05,line cap=round,line join=round,font=\\small]
\\coordinate(O)at(0,0);
\\coordinate(A)at(115:1.7);\\coordinate(B)at(210:1.7);\\coordinate(C)at(330:1.7);
\\coordinate(H)at($(A)+(B)+(C)$);\\coordinate(D)at($(O)-(A)$);
\\coordinate(E)at($(A)!(B)!(C)$);\\coordinate(F)at($(A)!(C)!(B)$);
\\coordinate(K)at($(B)!(A)!(C)$);\\coordinate(M)at($(B)!.5!(C)$);
\\draw[audinoMain!70,line width=.5pt](O)circle(1.7);
\\draw[audinoMain,line width=.8pt](A)--(B)--(C)--cycle;
\\draw[audinoMain,line width=.55pt](B)--(E)(C)--(F)(A)--(K);
\\draw[audinoGold!85!black,line width=.55pt,dashed](A)--(D)(B)--(D)(C)--(D);
\\draw[audinoGold!85!black,line width=.55pt,dotted](H)--(D);
\\foreach \\p in {A,B,C,D,E,F,H,K,M,O}{\\fill[audinoMain](\\p)circle(1.1pt);}
\\node[above left,inner sep=1.5pt]at(A){$A$};\\node[below left]at(B){$B$};\\node[below right]at(C){$C$};
\\node[below,inner sep=2pt]at(D){$D$};\\node[right]at(E){$E$};\\node[left]at(F){$F$};
\\node[left,inner sep=2pt]at(H){$H$};\\node[below,inner sep=2pt]at(K){$K$};
\\node[below,inner sep=2pt]at(M){$M$};\\node[above right,inner sep=1.5pt]at(O){$O$};
\\end{tikzpicture}
\\end{minipage}
\\end{problem}

\\begin{problem}[2,5]{Bất đẳng thức}
Cho các số thực dương $a,b,c$ thỏa mãn $a+b+c=3$. Chứng minh rằng:
\\begin{enumerate}
\\item $a^{2}+b^{2}+c^{2}\\ge 3$;\\pts{1,0}
\\item $\\dfrac1a+\\dfrac1b+\\dfrac1c\\ge 3$.\\pts{1,5}
\\end{enumerate}
\\end{problem}

\\audinoExamEnd

% ==========================================================================
%  PART 2: MARKING GUIDE & DETAILED SOLUTIONS
% ==========================================================================
\\newpage
\\audinoSolutionHeader

\\begin{solution}[BÀI 1: PHƯƠNG TRÌNH VÀ HỆ PHƯƠNG TRÌNH (2,0 ĐIỂM)]
\\begin{enumerate}
\\item Giải phương trình $x^{2}-5x+6=0$:
  \\begin{itemize}
    \\item Ta có $\\Delta = (-5)^{2} - 4\\cdot 1\\cdot 6 = 25 - 24 = 1 > 0$.\\rubric{0,25}
    \\item Phương trình có hai nghiệm phân biệt:
          $x_1 = \\dfrac{5+\\sqrt{1}}{2} = 3;\\quad x_2 = \\dfrac{5-\\sqrt{1}}{2} = 2$.\\rubric{0,25}
  \\end{itemize}
  \\answer{S = \\{2;\\ 3\\}}

\\item Giải phương trình $\\dfrac{x+1}{x-2}-\\dfrac{2}{x+2}=\\dfrac{8}{x^{2}-4}$:
  \\begin{itemize}
    \\item Điều kiện xác định: $x \\neq 2$ và $x \\neq -2$.\\rubric{0,25}
    \\item Quy đồng và khử mẫu thức chung $(x-2)(x+2)$:\\rubric{0,25}
          \\begin{align*}
            (x+1)(x+2) - 2(x-2) = 8 &\\iff x^{2}+3x+2 - 2x+4 = 8\\\\
                                   &\\iff x^{2}+x-2 = 0.
          \\end{align*}
    \\item Ta có $a+b+c = 1+1+(-2) = 0 \\implies x_1 = 1$ (thỏa mãn ĐKXĐ), $x_2 = -2$ (loại vì không thỏa mãn ĐKXĐ).\\rubric{0,25}
  \\end{itemize}
  \\answer{S = \\{1\\}}

\\item Giải hệ phương trình $\\begin{cases} 2x+3y=7\\\\ 4x-y=-7 \\end{cases}$:
  \\begin{itemize}
    \\item Từ phương trình thứ hai suy ra: $y = 4x+7$.\\rubric{0,25}
    \\item Thay vào phương trình đầu:\\rubric{0,25}
          $$\\begin{aligned}
            2x+3(4x+7)=7 &\\iff 14x+21=7\\\\
                         &\\iff 14x=-14 \\iff x=-1.
          \\end{aligned}$$
    \\item Với $x=-1 \\implies y = 4(-1)+7 = 3$.\\rubric{0,25}
  \\end{itemize}
  \\answer{(x; y) = (-1;\\ 3)}
\\end{enumerate}
\\end{solution}

\\begin{solution}[BÀI 2: HÀM SỐ BẬC HAI (2,5 ĐIỂM)]
\\begin{enumerate}
\\item Vẽ parabol $(P)\\colon y=x^{2}$:
  \\begin{itemize}
    \\item Bảng giá trị điểm thuộc đồ thị:\\rubric{0,25}
          \\begin{center}
          \\begin{tabular}{|c|c|c|c|c|c|}
          \\hline
          $x$ & $-2$ & $-1$ & $0$ & $1$ & $2$ \\\\
          \\hline
          $y=x^{2}$ & $4$ & $1$ & $0$ & $1$ & $4$ \\\\
          \\hline
          \\end{tabular}
          \\end{center}
    \\item Đỉnh $O(0;0)$, nhận trục $Oy$ làm trục đối xứng, bề lõm quay lên trên.\\rubric{0,25}
    \\item Đồ thị là đường cong parabol đi qua các điểm trên, vẽ đúng dạng đối xứng.\\rubric{0,25}
  \\end{itemize}

\\item Tìm $m$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt thỏa mãn $x_1^{2}+x_2^{2}=10$:
  \\begin{itemize}
    \\item Phương trình hoành độ giao điểm của $(d)$ và $(P)$:\\rubric{0,25}
          $$x^{2} = 2x+m-1 \\iff x^{2}-2x-(m-1)=0\\quad (*).$$
    \\item Đường thẳng $(d)$ cắt $(P)$ tại hai điểm phân biệt $\\iff$ phương trình $(*)$ có hai nghiệm phân biệt:\\rubric{0,25}
          $$\\Delta' = (-1)^{2}-1\\cdot [-(m-1)] = 1+m-1 = m > 0.$$
    \\item Theo định lý Vi-ét: $\\begin{cases} x_1+x_2 = 2\\\\ x_1 x_2 = 1-m \\end{cases}$.
    \\item Theo đề bài:\\rubric{0,25}
          \\begin{align*}
            x_1^{2}+x_2^{2}=10 &\\iff (x_1+x_2)^{2}-2x_1 x_2 = 10\\\\
                               &\\iff 2^{2}-2(1-m) = 10\\\\
                               &\\iff 2+2m=10 \\iff m=4.
          \\end{align*}
    \\item Kết hợp điều kiện $m > 0$, giá trị cần tìm là $m = 4$.\\rubric{0,25}
  \\end{itemize}
  \\answer{m = 4}

\\item Chứng minh $A = \\dfrac{(x_1-x_2)^{2}}{4} \\ge 0$ với mọi $m$ thỏa mãn câu b:
  \\begin{itemize}
    \\item Biến đổi biểu thức $A$:\\rubric{0,5}
          $$A = \\dfrac{(x_1+x_2)^{2}-4x_1 x_2}{4} = \\dfrac{4-4(1-m)}{4} = \\dfrac{4m}{4} = m.$$
    \\item Do ở câu b, điều kiện để $(d)$ cắt $(P)$ tại hai điểm phân biệt là $m > 0$, suy ra $A = m > 0 \\ge 0$ (đpcm).\\rubric{0,25}
  \\end{itemize}
\\end{enumerate}
\\end{solution}

\\begin{solution}[BÀI 3: HÌNH HỌC PHẲNG (3,0 ĐIỂM)]
\\begin{enumerate}
\\item Chứng minh tứ giác $BCEF$ nội tiếp:
  \\begin{itemize}
    \\item Do $BE \\perp AC \\implies \\widehat{BEC} = 90^\\circ$.\\rubric{0,25}
    \\item Do $CF \\perp AB \\implies \\widehat{BFC} = 90^\\circ$.\\rubric{0,25}
    \\item Hai đỉnh $E$ và $F$ kề nhau cùng nhìn đoạn thẳng $BC$ dưới góc $90^\\circ$.\\rubric{0,25}
    \\item Suy ra tứ giác $BCEF$ nội tiếp đường tròn đường kính $BC$ (đpcm).\\rubric{0,25}
  \\end{itemize}

\\item Chứng minh $AH\\cdot AK = AE\\cdot AC$:
  \\begin{itemize}
    \\item Vì $H$ là giao điểm hai đường cao $BE$ và $CF$ nên $H$ là trực tâm của tam giác $ABC$.\\rubric{0,25}
    \\item Suy ra $AH \\perp BC$ tại $K$, tức là $\\widehat{AKC} = 90^\\circ$.\\rubric{0,25}
    \\item Xét $\\triangle AHE$ và $\\triangle ACK$ có:
          $$\\widehat{AEH} = \\widehat{AKC} = 90^\\circ\\quad\\text{và}\\quad \\widehat{CAK}\\ \\text{chung}.$$
    \\item Do đó $\\triangle AHE \\sim \\triangle ACK$ (g.g) $\\implies \\dfrac{AH}{AC} = \\dfrac{AE}{AK} \\iff AH\\cdot AK = AE\\cdot AC$ (đpcm).\\rubric{0,25}
  \\end{itemize}

\\item Chứng minh $BHCD$ là hình bình hành và $H, M, D$ thẳng hàng:
  \\begin{itemize}
    \\item Ta có $\\widehat{ACD} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$ đường kính $AD$) $\\implies CD \\perp AC$.\\rubric{0,25}
    \\item Lại có $BH \\perp AC$ (do $BE \\perp AC$), suy ra $BH \\parallel CD$.\\rubric{0,25}
    \\item Tương tự, $\\widehat{ABD} = 90^\\circ \\implies BD \\perp AB$. Mà $CH \\perp AB \\implies CH \\parallel BD$.\\rubric{0,25}
    \\item Tứ giác $BHCD$ có $BH \\parallel CD$ và $CH \\parallel BD$ nên là hình bình hành.\\rubric{0,15}
    \\item Do $M$ là trung điểm đường chéo $BC$, suy ra $M$ cũng là trung điểm đường chéo $HD$. Vậy ba điểm $H, M, D$ thẳng hàng (đpcm).\\rubric{0,10}
  \\end{itemize}
\\end{enumerate}
\\end{solution}

\\begin{solution}[BÀI 4: BẤT ĐẲNG THỨC (2,5 ĐIỂM)]
\\begin{enumerate}
\\item Chứng minh $a^{2}+b^{2}+c^{2}\\ge 3$:
  \\begin{itemize}
    \\item Áp dụng bất đẳng thức Cauchy-Schwarz dạng Bunhiacôpxki:\\rubric{0,5}
          $$(1^{2}+1^{2}+1^{2})(a^{2}+b^{2}+c^{2}) \\ge (1\\cdot a + 1\\cdot b + 1\\cdot c)^{2} = (a+b+c)^{2}.$$
    \\item Thay $a+b+c=3$ vào ta được:
          $$3(a^{2}+b^{2}+c^{2}) \\ge 3^{2} = 9 \\implies a^{2}+b^{2}+c^{2} \\ge 3\\quad\\text{(đpcm)}.\\rubric{0,35}$$
    \\item Dấu đẳng thức xảy ra khi và chỉ khi $\\dfrac{a}{1}=\\dfrac{b}{1}=\\dfrac{c}{1} \\iff a=b=c=1$.\\rubric{0,15}
  \\end{itemize}

\\item Chứng minh $\\dfrac1a+\\dfrac1b+\\dfrac1c\\ge 3$:
  \\begin{itemize}
    \\item Áp dụng bất đẳng thức Cauchy-Schwarz dạng phân thức (bất đẳng thức Engel):\\rubric{0,75}
          $$\\dfrac1a+\\dfrac1b+\\dfrac1c \\ge \\dfrac{(1+1+1)^{2}}{a+b+c} = \\dfrac{3^{2}}{a+b+c} = \\dfrac{9}{a+b+c}.$$
    \\item Do $a+b+c=3$, ta có:
          $$\\dfrac1a+\\dfrac1b+\\dfrac1c \\ge \\dfrac{9}{3} = 3\\quad\\text{(đpcm)}.\\rubric{0,5}$$
    \\item Dấu đẳng thức xảy ra khi và chỉ khi $a=b=c=1$.\\rubric{0,25}
  \\end{itemize}
  \\answer{\\text{Đẳng thức xảy ra khi } a = b = c = 1}
\\end{enumerate}
\\end{solution}

\\audinoSolutionEnd

\\end{document}
`
    },
    {
      id: 'edu-exam',
      categoryId: 'education',
      name: 'Đề Thi Chuẩn Quốc Gia',
      englishName: 'National Standard Exam',
      badge: 'ĐỀ THI QUỐC GIA',
      primaryColor: '#2563EB',
      accentColor: '#1E40AF',
      fontType: 'serif',
      fontName: 'Times New Roman 12pt',
      description: 'Khung thông tin trường/lớp, ô chấm điểm, câu hỏi trắc nghiệm 4 đáp án xếp đều 4 cột.',
      features: [
        'Khung tiêu đề: Trường, Kỳ thi, Mã đề, Thời gian',
        'Bảng ghi điểm số và lời phê của giáo viên',
        'Đáp án trắc nghiệm tự động căn hàng đều',
        'Dòng kẻ chấm chấm (dotfill) cho phần tự luận'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,12pt',
      themeStyleParam: 'exam',
      sampleTemplate: `\\documentclass[a4paper,12pt]{article}
\\usepackage[top=1.8cm,bottom=1.8cm,left=1.8cm,right=1.8cm]{geometry}
\\usepackage{iftex}
\\ifPDFTeX
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\else
\\usepackage{fontspec}
\\setmainfont{TeX Gyre Termes}[Ligatures=TeX]
\\fi
\\usepackage{amsmath,amssymb}
\\usepackage{fastcolors}
\\usepackage[type=education,style=exam]{fasttheme}

\\begin{document}

\\fastExamHeader
{SỞ GIÁO DỤC VÀ ĐÀO TẠO TP. HỒ CHÍ MINH}
{TRƯỜNG THPT CHUYÊN LÊ HỒNG PHONG}
{KỲ THI KHẢO SÁT CHẤT LƯỢNG HỌC SINH GIỎI}
{NĂM HỌC 2026 -- 2027}
{Môn thi: TOÁN HỌC --- Lớp 12}
{Thời gian làm bài: 90 phút (không kể phát đề)}

\\fastStudentInfo{12 Toán 1}{120458}{08}{101}

\\fastExamScoreBox[10]

\\section*{PHẦN I: CÂU HỎI TRẮC NGHIỆM KHÁCH QUAN (6.0 ĐIỂM)}

\\cauhoi[0.5] Cho hàm số $y = f(x)$ có bảng biến thiên trên đoạn $[-2; 3]$. Giá trị nhỏ nhất của hàm số trên đoạn $[-2; 3]$ bằng:
\\bonlua{$-4$}{$0$}{$2$}{$-1$}

\\vspace{0.8em}
\\cauhoi[0.5] Họ tất cả các nguyên hàm của hàm số $f(x) = \\cos 2x$ trên $\\mathbb{R}$ là:
\\bonluahaidong{$\\dfrac{1}{2}\\sin 2x + C$}{$-\\dfrac{1}{2}\\sin 2x + C$}{$2\\sin 2x + C$}{$-2\\sin 2x + C$}

\\vspace{0.8em}
\\cauhoi[0.5] Trong không gian $Oxyz$, mặt phẳng đi qua điểm $M(1; 2; -3)$ và vuông góc với vectơ $\\vec{n} = (2; -1; 3)$ có phương trình là:
\\bonluahaidong{$2x - y + 3z + 9 = 0$}{$2x - y + 3z - 9 = 0$}{$x + 2y - 3z - 14 = 0$}{$2x - y + 3z + 5 = 0$}

\\section*{PHẦN II: CÂU HỎI TỰ LUẬN (4.0 ĐIỂM)}

\\cauhoi[2.0] Tính tích phân $I = \\int_0^1 (2x + 1) e^x \\,\\mathrm{d}x$.

\\noindent\\textit{Bài làm:}\\par
\\vspace{0.3em}
\\noindent\\dotfill\\par\\vspace{0.8em}
\\noindent\\dotfill\\par\\vspace{0.8em}
\\noindent\\dotfill\\par\\vspace{0.8em}
\\noindent\\dotfill

\\ketthucdethi

\\end{document}`
    },
    {
      id: 'edu-cornell',
      categoryId: 'education',
      name: 'Sổ Tay Ghi Chép Cornell',
      englishName: 'Cornell Study Notes',
      badge: 'CORNELL METHOD',
      primaryColor: '#059669',
      accentColor: '#4F46E5',
      fontType: 'sans',
      fontName: 'Inter Sans-serif',
      description: 'Phương pháp ghi chép khoa học chia cột: Câu hỏi gợi nhớ bên trái, ghi chép nội dung bên phải, tóm tắt chân trang.',
      features: [
        'Cột phụ bên trái ghi chú thuật ngữ & câu hỏi ôn tập',
        'Cột chính bên phải trình bày bài giảng chi tiết',
        'Khối Summary ở đáy trang củng cố kiến thức'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'cornell',
      sampleTemplate: `\\documentclass[a4paper,11pt]{article}
\\usepackage[top=2.0cm,bottom=2.0cm,left=2.0cm,right=2.0cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{fastcolors}
\\usepackage[type=education,style=cornell]{fasttheme}

\\title{\\Huge\\bfseries\\sffamily Sổ Tay Cornell: Giải Tích \\& Vi Tích Phân}
\\author{\\textbf{Học Phần: Giải Tích Toán Học II} \\\\ Giảng viên: GS. TS. Vũ Hoàng Minh}
\\date{Tuần 06 --- Học Kỳ II, 2026}

\\begin{document}
\\maketitle

\\section{Nguyên Hàm \\& Tích Phân Xác Định}

\\cornellCue{Định nghĩa nguyên hàm}
Cho hàm số $f$ xác định trên khoảng $K$. Hàm số $F$ được gọi là một nguyên hàm của $f$ trên $K$ nếu $F'(x) = f(x)$ với mọi $x \\in K$.

\\cornellCue{Định lý Newton-Leibniz}
Nếu $f(x)$ liên tục trên đoạn $[a, b]$ và $F(x)$ là một nguyên hàm bất kỳ của $f(x)$, thì:
\\[
\\int_a^b f(x)\\,\\mathrm{d}x = F(b) - F(a) = \\Big[ F(x) \\Big]_a^b
\\]

\\cornellCue{Phương pháp tích phân từng phần}
Công thức tích phân từng phần suy ra trực tiếp từ đạo hàm của một tích hai hàm khả vi:
\\[
\\int_a^b u(x)v'(x)\\,\\mathrm{d}x = \\Big[ u(x)v(x) \\Big]_a^b - \\int_a^b v(x)u'(x)\\,\\mathrm{d}x
\\]

\\vspace{1.5em}
\\begin{fastbox}[fastEmerald]{Tóm Tắt Bài Học (Summary Card)}
\\textbf{Trọng tâm ôn tập:}\\\\
1. Nguyên tắc chọn $u$ và $\\mathrm{d}v$ khi tích phân từng phần: \\textit{Nhất lô, nhì đa, tam lượng, tứ mũ}.\\\\
2. Luôn kiểm tra điều kiện liên tục của hàm số dưới dấu tích phân trên toàn bộ đoạn lấy giới hạn.
\\end{fastbox}

\\end{document}`
    },
    {
      id: 'edu-cheatsheet',
      categoryId: 'education',
      name: 'Cẩm Nang Tóm Tắt Kiến Thức',
      englishName: 'Quick Cheatsheet Grid',
      badge: 'CHEATSHEET',
      primaryColor: '#D97706',
      accentColor: '#2563EB',
      fontType: 'sans',
      fontName: 'Sans-serif 9pt compact',
      description: 'Tận dụng tối đa diện tích 1 trang A4 ngang thành 3-4 cột chứa trọn bộ công thức toán, phím tắt hoặc mã lệnh.',
      features: [
        'Bố cục 3 cột siêu nhỏ gọn (Compact Grid)',
        'Tối ưu hóa diện tích cho việc in mang theo ôn tập',
        'Khối tcolorbox mini phân loại theo màu sắc'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,landscape,9pt',
      themeStyleParam: 'cheatsheet',
      sampleTemplate: `\\documentclass[a4paper,landscape,9pt]{article}
\\usepackage[top=0.8cm,bottom=1.0cm,left=0.8cm,right=0.8cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{multicol}
\\usepackage{fastcolors}
\\usepackage[type=education,style=cheatsheet]{fasttheme}

\\begin{document}
\\begin{multicols*}{3}

\\begin{fastbox}[fastIndigo]{1. Bảng Đạo Hàm Cơ Bản \\& Hàm Hợp}
\\small
$\\bullet\\ (x^n)' = n x^{n-1} \\quad \\implies (u^n)' = n u^{n-1} u'$\\\\
$\\bullet\\ (\\sin x)' = \\cos x \\quad \\implies (\\sin u)' = u' \\cos u$\\\\
$\\bullet\\ (\\cos x)' = -\\sin x \\implies (\\cos u)' = -u' \\sin u$\\\\
$\\bullet\\ (\\tan x)' = \\frac{1}{\\cos^2 x} = 1 + \\tan^2 x$\\\\
$\\bullet\\ (e^x)' = e^x \\quad \\implies (e^u)' = u' e^u$\\\\
$\\bullet\\ (\\ln x)' = \\frac{1}{x} \\quad \\implies (\\ln |u|)' = \\frac{u'}{u}$
\\end{fastbox}

\\begin{fastbox}[fastEmerald]{2. Lượng Giác \\& Hạ Bậc}
\\small
$\\bullet\\ \\sin^2 x + \\cos^2 x = 1$\\\\
$\\bullet\\ \\sin 2x = 2\\sin x \\cos x$\\\\
$\\bullet\\ \\cos 2x = \\cos^2 x - \\sin^2 x = 2\\cos^2 x - 1$\\\\
$\\bullet\\ \\cos^2 x = \\frac{1 + \\cos 2x}{2}, \\quad \\sin^2 x = \\frac{1 - \\cos 2x}{2}$
\\end{fastbox}

\\begin{fastbox}[fastAmber]{3. Bảng Nguyên Hàm Trọng Tâm}
\\small
$\\bullet\\ \\int x^\\alpha \\,\\mathrm{d}x = \\frac{x^{\\alpha+1}}{\\alpha+1} + C \\quad (\\alpha \\neq -1)$\\\\
$\\bullet\\ \\int \\frac{1}{x}\\,\\mathrm{d}x = \\ln |x| + C$\\\\
$\\bullet\\ \\int e^{ax+b}\\,\\mathrm{d}x = \\frac{1}{a} e^{ax+b} + C$\\\\
$\\bullet\\ \\int \\cos(ax+b)\\,\\mathrm{d}x = \\frac{1}{a}\\sin(ax+b) + C$\\\\
$\\bullet\\ \\int \\sin(ax+b)\\,\\mathrm{d}x = -\\frac{1}{a}\\cos(ax+b) + C$
\\end{fastbox}

\\begin{fastbox}[fastIndigo]{4. Tích Phân Từng Phần}
\\small
$\\int_a^b u\\,\\mathrm{d}v = \\Big[ uv \\Big]_a^b - \\int_a^b v\\,\\mathrm{d}u$\\\\
\\textit{Thứ tự ưu tiên đặt $u$:}\\\\
$\\ln x \\longrightarrow \\text{Đa thức } P(x) \\longrightarrow \\sin x / \\cos x \\longrightarrow e^x$
\\end{fastbox}

\\begin{fastbox}[fastRose]{5. Số Phức \\& Dạng Lượng Giác}
\\small
$\\bullet\\ z = a + bi \\implies |z| = \\sqrt{a^2 + b^2}, \\quad \\bar{z} = a - bi$\\\\
$\\bullet\\ z = r(\\cos \\varphi + i\\sin \\varphi) = r e^{i\\varphi}$\\\\
$\\bullet\\ z^n = r^n (\\cos n\\varphi + i\\sin n\\varphi) \\quad \\text{(Moivre)}$
\\end{fastbox}

\\begin{fastbox}[fastCyan]{6. Hình Học Không Gian Oxyz}
\\small
$\\bullet\\ \\vec{a} \\cdot \\vec{b} = x_1 x_2 + y_1 y_2 + z_1 z_2$\\\\
$\\bullet\\ [\\vec{a}, \\vec{b}] = (y_1 z_2 - z_1 y_2; z_1 x_2 - x_1 z_2; x_1 y_2 - y_1 x_2)$\\\\
$\\bullet\\ d(M_0, (P)) = \\frac{|A x_0 + B y_0 + C z_0 + D|}{\\sqrt{A^2 + B^2 + C^2}}$
\\end{fastbox}

\\end{multicols*}
\\end{document}`
    }
  ]
}
