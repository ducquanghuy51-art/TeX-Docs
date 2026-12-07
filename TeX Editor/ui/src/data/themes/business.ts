import type { DocumentCategory } from '../../types/theme';

export const BUSINESS_CATEGORY: DocumentCategory = {
  id: 'business',
  name: 'Báo Cáo & Đề Án Doanh Nghiệp',
  subtitle: 'Đề xuất dự án, báo cáo tài chính, chiến lược kinh doanh',
  iconName: 'TrendingUp',
  description: 'Phong cách chuyên nghiệp cho các tập đoàn, công ty tư vấn, bảng biểu tài chính số liệu chuẩn xác.',
  styles: [
    {
      id: 'biz-executive',
      categoryId: 'business',
      name: 'Báo Cáo Tập Đoàn Cấp Cao',
      englishName: 'Executive Corporate Report',
      badge: 'MCKINSEY / BAIN',
      primaryColor: '#1C375B',
      accentColor: '#CD4236',
      fontType: 'hybrid',
      fontName: 'Serif tiêu đề + Sans nội dung',
      description: 'Tông màu xanh Navy trầm uy quyền, kết hợp bảng số liệu kẻ sọc (Zebra striping) và chân trang bảo mật.',
      features: [
        'Bìa khối phẳng màu Navy đẳng cấp quốc tế',
        'Bảng số liệu tài chính có sọc xen kẽ mượt mà',
        'Header/Footer đánh số "Trang X / Tổng số trang"',
        'Khối Executive Summary nổi bật'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'executive',
      sampleTemplate: `\\documentclass[a4paper,11pt]{article}
\\usepackage[top=2.2cm,bottom=2.2cm,left=2.2cm,right=2.2cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=business,style=executive]{fasttheme}

\\title{\\Huge\\bfseries BÁO CÁO CHIẾN LƯỢC TẬP ĐOÀN Q4 \\\\[1.5ex] \\Large ĐÁNH GIÁ HIỆU QUẢ ĐẦU TƯ \\& CHUYỂN ĐỔI SỐ HẠ TẦNG}
\\author{\\textbf{Hội Đồng Quản Trị \\& Ban Điều Hành} \\\\ \\textit{Tập Đoàn Công Nghệ \\& Tài Chính Tiên Phong}}
\\date{Quý IV, Năm Tài Chính 2026}

\\begin{document}
\\maketitle

\\section{Tóm Tắt Điều Hành (Executive Summary)}
Năm tài chính 2026 ghi nhận mức tăng trưởng vượt bậc của các bộ phận kinh doanh cốt lõi nhờ việc tái cơ cấu chuỗi cung ứng và tự động hóa quy trình nghiệp vụ. Ban Giám đốc trân trọng đệ trình lên Hội đồng Quản trị các kết quả vận hành then chốt:

\\begin{fastbox}[fastIndigo]{Chỉ Số KPI Trọng Yếu Năm Tài Chính 2026}
\\begin{itemize}
\\item \\textbf{Doanh thu hợp nhất:} $428{,}5$ tỷ VNĐ (vượt $18{,}4\\%$ kế hoạch đại hội cổ đông).
\\item \\textbf{Biên lợi nhuận gộp (Gross Margin):} Đạt $43{,}2\\%$, tăng $420$ điểm cơ bản so với cùng kỳ.
\\item \\textbf{Chỉ số hài lòng khách hàng doanh nghiệp (NPS):} Đạt $89/100$ điểm.
\\item \\textbf{Thời gian thu hồi vốn đầu tư hạ tầng (ROI):} Rút ngắn từ 24 tháng xuống 14 tháng.
\\end{itemize}
\\end{fastbox}

\\section{Phân Tích Hiệu Suất Tài Chính}
Dưới đây là chi tiết phân bổ doanh thu và chi phí hoạt động theo từng quý:

\\begin{table}[h]
\\centering
\\begin{tabular}{lrrrr}
\\toprule
\\textbf{Chỉ Tiêu Tài Chính} & \\textbf{Quý I} & \\textbf{Quý II} & \\textbf{Quý III} & \\textbf{Quý IV (Dự Kiến)} \\\\
\\midrule
Doanh thu thuần (tỷ VNĐ) & $92{,}4$ & $104{,}8$ & $112{,}5$ & $118{,}8$ \\\\
Giá vốn hàng bán & $54{,}2$ & $60{,}1$ & $63{,}4$ & $66{,}2$ \\\\
Lợi nhuận gộp & $38{,}2$ & $44{,}7$ & $49{,}1$ & $52{,}6$ \\\\
EBITDA Tự do & $18{,}5$ & $22{,}4$ & $25{,}8$ & $28{,}1$ \\\\
\\bottomrule
\\end{tabular}
\\caption{Bảng tổng hợp chỉ tiêu tài chính qua 4 quý.}
\\end{table}

\\section{Khuyến Nghị Chiến Lược Năm 2027}
\\begin{fastbox}[fastAmber]{Ba Trọng Tâm Hành Động Cấp Cao}
1. Ưu tiên mở rộng hệ sinh thái sản phẩm SaaS hướng tới doanh nghiệp vừa và nhỏ (SME);\\\\
2. Đầu tư $15\\%$ ngân sách R\\&D vào các mô hình tự động hóa quy trình nghiệp vụ;\\\\
3. Duy trì tỷ lệ an toàn vốn lưu động tối thiểu ở mức $180\\%$ nhu cầu chi trả ngắn hạn.
\\end{fastbox}

\\end{document}`
    },
    {
      id: 'biz-startup',
      categoryId: 'business',
      name: 'Đề Án Khởi Nghiệp & Công Nghệ',
      englishName: 'Tech Startup Proposal',
      badge: 'STARTUP PITCH',
      primaryColor: '#4F46E5',
      accentColor: '#10B981',
      fontType: 'sans',
      fontName: 'Inter Sans-serif',
      description: 'Phong cách Silicon Valley năng động, phông chữ không chân sắc nét, hộp card thể hiện tính năng sản phẩm.',
      features: [
        'Phong cách thẻ (Card-based Layout) hiện đại',
        'Điểm nhấn màu Chàm và Xanh Neon tăng độ thu hút',
        'Bảng phân bổ ngân sách tối giản'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'startup',
      sampleTemplate: `\\documentclass[a4paper,11pt]{article}
\\usepackage[top=2.2cm,bottom=2.2cm,left=2.2cm,right=2.2cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=business,style=startup]{fasttheme}

\\title{\\Huge\\bfseries\\sffamily ĐỀ ÁN GỌI VỐN VÒNG SEED \\\\[1.5ex] \\Large NỀN TẢNG XUẤT BẢN KHOA HỌC THỜI GIAN THỰC FASTTEX}
\\author{\\textbf{Nhóm Sáng Lập FastTeX Studio} \\\\ \\texttt{contact@fasttex.io}}
\\date{Vòng Huy Động Vốn: Seed Round 2026}

\\begin{document}
\\maketitle

\\section{Vấn Đề Thị Trường \\& Giải Pháp Đột Phá}

\\begin{fastbox}[fastIndigo]{1. Nỗi Đau Thị Trường (The Problem)}
Hơn 12 triệu nhà khoa học, giảng viên và sinh viên STEM toàn cầu phải chịu đựng độ trễ biên dịch từ 3 -- 15 giây mỗi lần nhấn Save, làm đứt gãy mạch tư duy sáng tạo và tiêu tốn hàng triệu giờ lao động mỗi năm.
\\end{fastbox}

\\begin{fastbox}[fastEmerald]{2. Giải Pháp Đột Phá (The Solution)}
FastTeX Studio tiên phong ứng dụng công nghệ bộ nhớ bóng (Shadow Workspace) và format pre-dumping, rút ngắn thời gian phản hồi xuống dưới \\textbf{15ms} (tương đương tốc độ gõ phím tức thời).
\\end{fastbox}

\\section{Quy Mô Thị Trường (TAM - SAM - SOM)}
Dữ liệu khảo sát thị trường giáo dục STEM và nghiên cứu học thuật:

\\begin{table}[h]
\\centering
\\begin{tabular}{llr}
\\toprule
\\textbf{Thước Đo} & \\textbf{Phạm Vi Thị Trường} & \\textbf{Giá Trị Định Lượng} \\\\
\\midrule
TAM (Total Addressable Market) & Toàn cầu: Phần mềm biên soạn khoa học & $4.2\\,\\text{tỷ USD}$ \\\\
SAM (Serviceable Available Market) & Phân khúc giáo dục đại học \\& R\\&D & $860\\,\\text{triệu USD}$ \\\\
SOM (Serviceable Obtainable Market) & Mục tiêu 3 năm đầu tại Châu Á -- TBD & $48\\,\\text{triệu USD}$ \\\\
\\bottomrule
\\end{tabular}
\\caption{Ước tính quy mô thị trường mục tiêu.}
\\end{table}

\\section{Lộ Trình Triển Khai \\& Kế Hoạch Sử Dụng Vốn}
Khoản đầu tư hạt giống $500{,}000\\,\\text{USD}$ sẽ được phân bổ tối ưu:
\\begin{itemize}
\\item \\textbf{60\\% R\\&D Core Engine:} Hoàn thiện bộ biên dịch Rust và đồng bộ SyncTeX đa luồng;
\\item \\textbf{25\\% Phát Triển Cộng Đồng:} Xây dựng kho gói mẫu chuyên biệt cho các trường đại học;
\\item \\textbf{15\\% Vận Hành \\& Hạ Tầng:} Bảo đảm độ tin cậy dịch vụ 99.99\\%.
\\end{itemize}

\\end{document}`
    },
    {
      id: 'biz-nordic',
      categoryId: 'business',
      name: 'Tối Giản Bắc Âu',
      englishName: 'Nordic Minimal Clean',
      badge: 'SCANDINAVIAN',
      primaryColor: '#2E3440',
      accentColor: '#88C0D0',
      fontType: 'sans',
      fontName: 'Lato / Fira Sans',
      description: 'Gam màu xám than ấm và xanh băng tuyết. Không viền thừa, tập trung tuyệt đối vào sự tinh gọn của dữ liệu.',
      features: [
        'Độ tương phản dịu nhẹ, sang trọng',
        'Khoảng cách dòng thoáng (leadingRelaxed)',
        'Không sử dụng đường kẻ trang trí rườm rà'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'nordic',
      sampleTemplate: `\\documentclass[a4paper,11pt]{article}
\\usepackage[top=2.2cm,bottom=2.2cm,left=2.2cm,right=2.2cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=business,style=nordic]{fasttheme}

\\title{\\Huge\\bfseries\\sffamily Whitepaper: Bền Vững Trong Kiến Trúc Số \\\\[1ex] \\large Nguyên Tắc Tối Giản Cho Hệ Thống Phần Mềm Hiện Đại}
\\author{\\textbf{Viện Nghiên Cứu Thiết Kế Tối Giản Bắc Âu} \\\\ Stockholm $\\cdot$ Helsinki $\\cdot$ Copenhagen}
\\date{\\today}

\\begin{document}
\\maketitle

\\section{Triết Lý Tinh Gọn (The Minimalist Paradigm)}
Thiết kế tối giản không phải là sự nghèo nàn về tính năng, mà là sự tôn trọng tuyệt đối tính mạch lạc của tư duy. Trong xuất bản tài liệu kỹ thuật, mỗi đường kẻ trang trí không mang thông tin đều làm phân tán sự tập trung của độc giả vào số liệu cốt lõi.

\\section{Hiệu Quả Sử Dụng Tài Nguyên}
Khi cấu trúc dữ liệu được thiết kế tinh giản, mức tiêu thụ năng lượng của các trung tâm dữ liệu giảm rõ rệt theo thời gian:

\\begin{table}[h]
\\centering
\\begin{tabular}{lrrr}
\\toprule
\\textbf{Phiên Bản Kiến Trúc} & \\textbf{Chu Kỳ CPU (Mflop)} & \\textbf{Bộ Nhớ Đệm (MB)} & \\textbf{Tiết Kiệm} \\\\
\\midrule
Kiến trúc cồng kềnh truyền thống & $14{,}820$ & $256$ & Cơ sở ($0\\%$) \\\\
Tối ưu hóa tầng giao diện & $9{,}240$ & $128$ & $37{,}6\\%$ \\\\
\\textbf{Kiến trúc Tối giản Bắc Âu} & $\\mathbf{1,180}$ & $\\mathbf{18}$ & $\\mathbf{92.0}\\%$ \\\\
\\bottomrule
\\end{tabular}
\\caption{Đo lường mức tiêu hao tài nguyên máy chủ.}
\\end{table}

\\section{Khuyến Nghị Triển Khai}
Hãy loại bỏ các yếu tố giao diện thừa thãi, tận dụng khoảng trắng thị giác để làm nổi bật thông điệp khoa học, và đặt trải nghiệm người đọc lên trên mọi sự phô trương hình thức.

\\end{document}`
    }
  ]
};
