"""Concise, textbook-faithful exam answers in bullet points, checked against local key, book and slides.

Sections answer the question directly in short keyword-focused bullet points.
Bank source pages are matched by content because the two PDFs differ at 1.11–1.14.
"""
from copy import deepcopy


def part(heading, text, formula=None, blocks=None):
    result=dict(lead=heading, text=text)
    if formula:result['formula']=formula
    if blocks:result['blocks']=blocks
    return result


def answer(title, chapter, keywords, *sections):
    return dict(title=title,chapter=chapter,keywords=keywords.split('|'),steps=list(sections))


THEORY={
'color': answer('Mô hình màu',4,'mô hình màu|RGB|CMY',
    part('Khái niệm',
         '• Biểu diễn màu sắc bằng các thành phần số theo màu cơ sở hoặc thuộc tính màu.\n'
         '• Mỗi mô hình có phạm vi màu (gamut) hữu hạn, chỉ bao phủ một phần màu mắt người thấy.'),
    part('Các mô hình thông dụng',
         '• RGB (Đỏ, Lục, Lam): dùng cho màn hình, thiết bị phát sáng.\n'
         '• CMY / CMYK (Lục lam, Đỏ tía, Vàng, Đen): dùng trong in ấn (bề mặt phản xạ).\n'
         '• HSV, HSL: tách tông màu, độ bão hòa, độ sáng — trực quan khi chọn/chỉnh màu.')),
'cmy': answer('CMY và sự khác nhau với RGB',4,'phối màu trừ|phối màu cộng|phần bù',
    part('Mô hình CMY',
         '• Gồm 3 màu cơ bản: Cyan (lục lam), Magenta (đỏ tía), Yellow (vàng).\n'
         '• Nguyên lý phối màu trừ: mực hấp thụ bớt ánh sáng chiếu tới, mắt thấy phần ánh sáng phản xạ.\n'
         '• Phù hợp với in ấn, hội họa (bề mặt phản xạ).'),
    part('So sánh với RGB',
         '• RGB (Red, Green, Blue): phối màu cộng (cộng nguồn sáng), dùng cho màn hình/máy chiếu.\n'
         '• Quan hệ phần bù: C, M, Y lý tưởng là phần bù của R, G, B.\n'
         '• Cực trị: RGB (0,0,0) = đen, cực đại = trắng; CMY không mực = trắng, đủ 3 mực lý tưởng = đen.\n'
         '• Dải màu CMY hữu hạn, không biểu diễn được mọi màu trong phổ nhìn thấy.')),
'hsv': answer('Mục đích và các thành phần HSV, HSL',4,'Hue|Saturation|Value|Lightness',
    part('Lý do phát triển',
         '• Mô tả màu gần với cảm nhận thị giác con người hơn RGB và CMY.\n'
         '• Tách riêng tông màu khỏi độ bão hòa và độ sáng giúp chọn, hiệu chỉnh màu trực quan.'),
    part('Ý nghĩa các chữ cái',
         '• H (Hue): tông màu / sắc màu chủ đạo.\n'
         '• S (Saturation): độ bão hòa (độ tinh khiết, độ đậm của màu).\n'
         '• V (Value — HSV): cường độ sáng của màu.\n'
         '• L (Lightness — HSL): độ sáng từ đen → màu thuần → trắng (V khác L, không đồng nhất).')),
'raster': answer('Lưu trữ raster và vector',2,'pixel|tọa độ|độ phân giải',
    part('Mô hình raster',
         '• Biểu diễn ảnh bằng lưới điểm ảnh (pixel) có vị trí xác định.\n'
         '• Mỗi pixel lưu mức xám hoặc giá trị màu; điểm/đường/vùng là tập hợp pixel.'),
    part('Khác với vector',
         '• Vector lưu đối tượng hình học bằng tọa độ, phương trình (điểm, đường, vùng khép kín).\n'
         '• Raster phụ thuộc độ phân giải → phóng to bị răng cưa, vỡ hạt.\n'
         '• Vector tính lại hình học khi co giãn → giữ nét trơn, không vỡ hạt.'),
    part('Trường hợp sử dụng',
         '• Raster: ảnh chụp, ảnh cảm biến, bề mặt tự nhiên nhiều biến thiên màu.\n'
         '• Vector: logo, sơ đồ, bản vẽ kỹ thuật cần phóng to/thu nhỏ nhiều lần.')),
'vector': answer('Lưu trữ vector và lý do vẫn dùng raster',2,'tọa độ|hình học|ảnh tự nhiên',
    part('Mô hình vector',
         '• Lưu đối tượng ảnh bằng tọa độ và mô tả hình học/toán học.\n'
         '• Điểm: tọa độ; đường: chuỗi điểm/phương trình; vùng: đường bao khép kín.'),
    part('So sánh với raster',
         '• Raster lưu giá trị mức xám/màu tại từng ô lưới pixel; vector lưu hình dạng và vị trí.\n'
         '• Vector mạnh về đồ họa co giãn; raster mạnh về ảnh chụp và xử lý từng pixel.'),
    part('Lý do raster vẫn cần thiết',
         '• Cảm biến quang học lấy mẫu ảnh tự nhiên trực tiếp thành lưới pixel.\n'
         '• Ảnh tự nhiên có kết cấu, màu sắc phức tạp → chuyển sang vector rất khó và mất chi tiết thực.')),
'halftone': answer('Kỹ thuật nửa cường độ trong in ấn',4,'nửa cường độ|chấm mực|cường độ trung bình',
    part('Mục đích sử dụng',
         '• Máy in đen trắng chỉ tạo 2 trạng thái tại mỗi điểm: có mực (đen) hoặc không mực (trắng).\n'
         '• Nửa cường độ (halftone) mô phỏng ảnh đa cấp xám chỉ bằng 2 mức nhị phân này.'),
    part('Ý tưởng cơ bản',
         '• Thay đổi kích thước, mật độ hoặc bố trí chấm mực đen trong từng vùng nhỏ.\n'
         '• Nhìn từ xa, mắt người tích hợp không gian thành cường độ sáng trung bình: chấm dày = tối, chấm thưa = sáng.')),
'print-gray': answer('In ảnh đa cấp xám bằng mực đen',4,'halftone|sai số lượng tử|bù sai số',
    part('Kỹ thuật sử dụng',
         '• Dùng kỹ thuật nửa cường độ (halftone): phân bố mật độ chấm mực đen–trắng để tạo cảm giác đa cấp xám.'),
    part('Vai trò của khuếch tán lỗi',
         '• Lượng tử hóa từng pixel về 0 (đen) hoặc 255 (trắng), rồi truyền sai số lượng tử sang các pixel lân cận chưa xử lý.\n'
         '• Nhờ bù sai số, độ sáng trung bình cục bộ của vùng ảnh được bảo toàn.'),
    part('Ưu điểm so với tách ngưỡng',
         '• Tách ngưỡng xử lý độc lập từng điểm → vùng xám đồng nhất bị gộp hết về đen/trắng, mất chi tiết.\n'
         '• Khuếch tán lỗi giữ độ sáng trung bình và tái hiện chuyển tiếp sáng–tối mượt hơn.')),
'diffusion': answer('Khuếch tán lỗi một chiều và hai chiều',4,'sai số lượng tử|cùng dòng|dòng dưới',
    part('Khái niệm và khác biệt với tách ngưỡng',
         '• Là kỹ thuật halftone giảm số mức xám bằng cách truyền sai số lượng tử sang các điểm chưa xử lý.\n'
         '• Khác tách ngưỡng độc lập: có cơ chế bù sai số nên giữ độ sáng trung bình vùng ảnh tốt hơn.'),
    part('Một chiều và hai chiều',
         '• Khuếch tán 1 chiều: quét từng dòng, truyền 100% sai số sang pixel kế tiếp cùng dòng (bỏ dư cuối dòng).\n'
         '• Khuếch tán 2 chiều: phân bổ sai số theo trọng số cho pixel kế tiếp cùng dòng và các pixel lân cận dòng dưới.'),
    part('Nhược điểm được khắc phục',
         '• Khắc phục hiện tượng vệt giả / đường sọc theo hướng quét của khuếch tán 1 chiều.\n'
         '• Sai số được phân tán đều theo không gian 2 chiều thay vì tích tụ trên một dòng.')),
'brightness': answer('Tăng, giảm độ sáng ảnh',3,'toán tử điểm|cộng hằng số|cắt ngưỡng',
    part('Cách thực hiện và loại toán tử',
         '• Cộng hằng số c vào mức xám từng pixel: c > 0 ảnh sáng hơn, c < 0 ảnh tối đi.\n'
         '• Là toán tử điểm (point operator): đầu ra tại mỗi vị trí chỉ phụ thuộc chính pixel đó, không phụ thuộc lân cận.'),
    part('Công thức',
         '• r: mức xám vào; s: mức xám ra; c: hằng số sáng; L: số mức xám.\n'
         '• Cắt ngưỡng trong [0, L−1] (ảnh 8 bit: < 0 gán 0, > 255 gán 255):',
         r's=\min\{L-1,\max(0,r+c)\}')),
'equalize': answer('Cân bằng tần suất',3,'histogram|tích lũy|tương phản',
    part('Khái niệm và mục đích',
         '• Biến đổi mức xám dựa trên tần suất tích lũy để các mức xám phân bố đều và trải rộng hơn.\n'
         '• Đặc trưng histogram: ảnh tối dồn trái; ảnh sáng dồn phải; tương phản thấp co cụm hẹp.\n'
         '• Mục đích: tận dụng hết dải động mức xám, tăng tương phản toàn cục.'),
    part('Công thức trong giáo trình',
         '• h(g): tần suất mức g; t(g): tần suất tích lũy; N: tổng pixel; L: số mức xám; TB = N/L:',
         r't(g)=\sum_{i=0}^{g}h(i),\quad TB=N/L,\quad f(g)=\max\{0,\operatorname{round}(t(g)/TB)-1\}'),
    part('Ảnh cân bằng lý tưởng',
         '• Mọi mức xám đều có số pixel bằng nhau: h′(g) = N/L với mọi g.\n'
         '• Ảnh số thực tế hiếm đạt lý tưởng vì mức xám rời rạc và các pixel cùng mức cũ bị gộp về cùng mức mới.\n'
         '• Tăng tương phản tự động nhưng không đảm bảo luôn đẹp hơn về thị giác với mọi ảnh.')),
'window': answer('Biến đổi cửa sổ di chuyển',3,'toán tử không gian|cửa sổ|lân cận',
    part('Loại toán tử và ý tưởng',
         '• Thuộc toán tử không gian cục bộ (lân cận).\n'
         '• Trượt cửa sổ mặt nạ qua từng pixel; giá trị đầu ra tại tâm tính từ các pixel trong cửa sổ.\n'
         '• Lọc tuyến tính: tổng tích pixel với trọng số mặt nạ; lọc trung vị: lấy phần tử giữa sau khi sắp xếp.'),
    part('Xử lý biên ảnh',
         '• Tại rìa ảnh cửa sổ tràn khung → cần quy ước: bỏ qua biên, đệm 0 (zero-padding), lặp rìa (replicate) hoặc phản xạ.\n'
         '• Cần nêu rõ quy ước vì giá trị tại hàng/cột biên phụ thuộc trực tiếp vào cách đệm.')),
'noise': answer('Mô hình nhiễu và suy giảm ảnh',3,'ảnh gốc|hàm suy giảm|nhiễu',
    part('Khái niệm và mục đích',
         '• Biểu diễn quan hệ toán học giữa ảnh quan sát, ảnh gốc, hàm suy giảm và nhiễu.\n'
         '• Mục đích: phân tích nguyên nhân suy giảm, chọn bộ lọc khử nhiễu và khôi phục ảnh gốc.'),
    part('Mô hình liên tục',
         '• f(α,β): ảnh gốc; h(x,y;α,β): hàm suy giảm; η(x,y): nhiễu cộng; g(x,y): ảnh quan sát:',
         r'g(x,y)=\iint h(x,y;\alpha,\beta)f(\alpha,\beta)\,d\alpha\,d\beta+\eta(x,y)'),
    part('Mô hình rời rạc',
         '• Hệ tuyến tính bất biến dịch: tích chập ảnh gốc với hàm suy giảm cộng nhiễu.\n'
         '• Nếu không mờ (chỉ nhiễu cộng): g[m,n] = f[m,n] + η[m,n]:',
         r'g[m,n]=\sum_i\sum_j h[i,j]f[m-i,n-j]+\eta[m,n]'),
    part('Các loại nhiễu thường gặp',
         '• Nhiễu Gaussian (phân bố chuẩn), nhiễu xung/muối tiêu (salt-and-pepper), nhiễu đều, nhiễu tuần hoàn.\n'
         '• Lọc trung vị khử tốt muối tiêu; lọc trung bình giảm nhiễu Gaussian nhẹ nhưng làm mờ biên.')),
'edge': answer('Biên và phát hiện biên trực tiếp',5,'biên|biến đổi đột ngột|đạo hàm',
    part('Khái niệm biên',
         '• Điểm biên: điểm ảnh có sự biến thiên đột ngột về mức xám (hoặc màu/kết cấu).\n'
         '• Đường biên: tập điểm biên liên tiếp tạo ranh giới giữa các vùng đối tượng.'),
    part('Phát hiện trực tiếp và ví dụ',
         '• Phát hiện trực tiếp dựa vào độ biến thiên mức xám cục bộ qua đạo hàm bậc nhất hoặc bậc hai.\n'
         '• Ví dụ: Prewitt, Sobel (đạo hàm bậc nhất / Gradient); Laplace (đạo hàm bậc hai / đổi dấu); Canny (Gaussian + gradient + làm mảnh + 2 ngưỡng).')),
'indirect': answer('Biên và phát hiện biên gián tiếp',5,'phân vùng|ranh giới|đồng nhất',
    part('Khái niệm biên',
         '• Biên là ranh giới ngăn cách các vùng ảnh có đặc trưng khác nhau (mức xám đổi đột ngột).\n'
         '• Xác định hình dạng và phạm vi hình học của đối tượng.'),
    part('Phát hiện gián tiếp',
         '• Phân vùng ảnh thành các miền đồng nhất trước, sau đó trích xuất ranh giới giữa các miền làm đường biên.\n'
         '• Không tính trực tiếp đạo hàm mức xám tại từng pixel.'),
    part('Ví dụ',
         '• Ví dụ 1: Tách ngưỡng (như Otsu) chia đối tượng–nền rồi lấy đường bao vùng đối tượng.\n'
         '• Ví dụ 2: Tách–hợp vùng (cây tứ phân) theo tiêu chuẩn đồng nhất rồi lấy ranh giới giữa các vùng kề.')),
'edge-noise': answer('Phân biệt biên và nhiễu',5,'ranh giới|ngẫu nhiên|liên tục',
    part('Biên và nhiễu',
         '• Điểm biên: ranh giới có cấu trúc giữa các vùng đối tượng.\n'
         '• Điểm nhiễu: sai lệch mức xám ngẫu nhiên, rời rạc khi thu nhận/truyền ảnh.\n'
         '• Cả hai đều gây đạo hàm lớn → chỉ xét độ lớn đạo hàm tại 1 điểm dễ nhầm nhiễu thành biên.'),
    part('Cách phân biệt',
         '• Tính liên tục không gian: biên thật tạo đường liên tục có hướng; nhiễu đứng cô lập, ngẫu nhiên.\n'
         '• Kỹ thuật: lọc làm trơn (Gaussian) trước khi lấy đạo hàm, xét hướng gradient, làm mảnh và nối biên bằng hai ngưỡng (Canny).')),
'why-compress': answer('Mục đích nén ảnh',6,'dư thừa|lưu trữ|có tổn thất',
    part('Lý do nén ảnh',
         '• Ảnh số chưa nén có dung lượng lớn, tốn bộ nhớ lưu trữ và băng thông truyền tải.\n'
         '• Giảm số bit bằng cách loại bỏ 3 loại dư thừa: mã hóa, tương quan giữa pixel, tâm lý thị giác.'),
    part('Khác với nén dữ liệu thông thường',
         '• Dữ liệu văn bản/chương trình bắt buộc nén không tổn thất (khôi phục chính xác 100% từng bit).\n'
         '• Nén ảnh cho phép nén có tổn thất (lossy): bỏ chi tiết mắt ít nhạy để đạt tỷ lệ nén rất cao.')),
'mix': answer('Phối màu cộng và phối màu trừ',4,'cộng ánh sáng|hấp thụ|RGB',
    part('Phối màu cộng',
         '• Tổng hợp (chồng) các nguồn ánh sáng màu: cơ bản là R (Đỏ), G (Lục), B (Lam).\n'
         '• Đỏ + Lục = Vàng; R + G + B cực đại = Trắng.\n'
         '• Ứng dụng: màn hình, tivi, máy chiếu (thiết bị tự phát sáng).'),
    part('Phối màu trừ',
         '• Mực/chất màu hấp thụ bớt ánh sáng chiếu tới, phản xạ phần còn lại: cơ bản là C, M, Y.\n'
         '• Cyan + Yellow hấp thụ đỏ và lam → phản xạ màu lục.\n'
         '• Ứng dụng: in ấn, hội họa (bề mặt phản xạ ánh sáng).')),
'rgb-cmy': answer('CMY và phép chuyển từ RGB',4,'phối màu trừ|phần bù|255',
    part('CMY và lý do sử dụng',
         '• Gồm 3 màu mực Cyan, Magenta, Yellow hoạt động theo nguyên lý phối màu trừ.\n'
         '• Phù hợp in ấn vì lớp mực hấp thụ một phần ánh sáng trắng chiếu lên giấy và phản xạ phần còn lại.'),
    part('Chuyển hệ màu',
         '• C, M, Y là phần bù tương ứng của R, G, B (khi chuẩn hóa trên [0, 1]):',
         r'C=1-R,\quad M=1-G,\quad Y=1-B'),
    part('Trường hợp ảnh 8 bit',
         '• Với kênh RGB nguyên trong [0, 255], lấy 255 trừ từng kênh (hằng số chuẩn là 255, không phải 225):',
         r'C=255-R,\quad M=255-G,\quad Y=255-B')),
'filters': answer('So sánh ba bộ lọc không gian',3,'trung vị|trung bình|k gần nhất|ngưỡng',
    part('Lọc trung vị',
         '• Sắp xếp các mức xám trong cửa sổ tăng dần, lấy phần tử chính giữa.\n'
         '• Khử rất hiệu quả nhiễu xung (muối tiêu), giữ biên tốt hơn lọc trung bình.'),
    part('Lọc trung bình',
         '• Lấy trung bình cộng mọi pixel trong cửa sổ.\n'
         '• Giảm nhiễu cộng Gaussian nhẹ nhưng làm mờ biên và chi tiết ảnh.'),
    part('Trung bình k giá trị gần nhất',
         '• Chọn k pixel trong cửa sổ (gồm tâm) có mức xám gần tâm nhất rồi lấy trung bình cộng.\n'
         '• Khử nhiễu trong cùng vùng đồng nhất, tránh trộn qua biên (k = 1: giữ nguyên; k = cỡ cửa sổ: lọc trung bình).'),
    part('Biến thể có ngưỡng trong giáo trình',
         '• Tính giá trị đại diện v(P) (trung vị / trung bình / k gần nhất) và so với ngưỡng θ.\n'
         '• Chỉ thay I(P) bằng v(P) khi |I(P) − v(P)| > θ; ngược lại giữ nguyên I(P) để tránh làm biến dạng điểm không nhiễu:',
         r'g(P)=\begin{cases}v(P),&|I(P)-v(P)|>\theta\\I(P),&|I(P)-v(P)|\le\theta\end{cases}')),
'derivative': answer('Đạo hàm và mặt nạ sai phân',5,'đạo hàm bậc nhất|sai phân|gradient',
    part('Nguyên lý phát hiện biên',
         '• Tại biên, mức xám thay đổi đột ngột → độ lớn đạo hàm bậc nhất đạt cực đại cục bộ.\n'
         '• Vector Gradient (đạo hàm theo 2 phương vuông góc) cho biết cường độ và hướng biến thiên để dò biên.'),
    part('Ý nghĩa hai mặt nạ',
         '• Mặt nạ hàng (−1, 1): sai phân theo phương ngang x.\n'
         '• Mặt nạ cột (−1, 1)ᵀ: sai phân theo phương dọc y:',
         r'G_x(r,c)=I(r,c+1)-I(r,c),\quad G_y(r,c)=I(r+1,c)-I(r,c)'),
    part('Độ lớn gradient',
         '• Chuẩn Euclid: G = √(Gx² + Gy²); thực hành thường dùng G ≈ |Gx| + |Gy| để tránh bình phương và khai căn bậc hai, tính nhanh hơn mà vẫn giữ độ lớn không âm.\n'
         '• Không dùng tổng có dấu Gx + Gy vì hai thành phần trái dấu có thể triệt tiêu nhau tại biên:',
         r'G=\sqrt{G_x^2+G_y^2}\approx |G_x|+|G_y|')),
'kernels': answer('Prewitt, Sobel và Frei–Chen',5,'Prewitt|Sobel|Frei–Chen|gradient',
    part('Nguyên lý',
         '• Dùng cặp mặt nạ 3×3 xấp xỉ đạo hàm bậc nhất theo phương ngang và dọc.\n'
         '• Kết hợp sai phân theo phương đạo hàm với làm trơn theo phương vuông góc để giảm nhiễu.'),
    part('Mặt nạ Prewitt',
         '• Trọng số làm trơn đều (1, 1, 1) ở cả 3 hàng/cột:',
         r'H_x=\begin{bmatrix}-1&0&1\\-1&0&1\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-1&-1\\0&0&0\\1&1&1\end{bmatrix}'),
    part('Mặt nạ Sobel',
         '• Trọng số giữa bằng 2 (tỷ lệ 1–2–1) → nhấn mạnh điểm gần tâm, làm trơn khử nhiễu tốt hơn Prewitt:',
         r'H_x=\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{bmatrix}'),
    part('Mặt nạ Frei–Chen',
         '• Trọng số giữa bằng √2 → đáp ứng gradient đồng đều hơn theo mọi hướng:',
         r'H_x=\begin{bmatrix}-1&0&1\\-\sqrt2&0&\sqrt2\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-\sqrt2&-1\\0&0&0\\1&\sqrt2&1\end{bmatrix}'),
    part('Các bước tạo ảnh biên',
         '• Bước 1: Nhân chập ảnh I với Hx, Hy được đáp ứng Gx, Gy.\n'
         '• Bước 2: Tính độ lớn G = √(Gx² + Gy²) ≈ |Gx| + |Gy| (đảo dấu mặt nạ không đổi G).\n'
         '• Bước 3: Phân ngưỡng G, làm mảnh và liên kết biên để thu ảnh biên nhị phân:',
         r'G_x=I\otimes H_x,\quad G_y=I\otimes H_y,\quad G\approx |G_x|+|G_y|')),
'canny': answer('Thuật toán Canny',5,'Gaussian|cực đại địa phương|hai ngưỡng',
    part('Năm bước',
         '• Bước 1: Làm trơn ảnh bằng bộ lọc Gaussian để khử nhiễu.\n'
         '• Bước 2: Tính đạo hàm bậc nhất Gx, Gy (mặt nạ Prewitt/Sobel).\n'
         '• Bước 3: Tính độ lớn và hướng vector gradient tại từng pixel.\n'
         '• Bước 4: Triệt tiêu phi cực đại (loại điểm không phải cực đại địa phương theo hướng gradient).\n'
         '• Bước 5: Phân ngưỡng kép và nối biên bằng hai ngưỡng cao (T_H) và thấp (T_L).'),
    part('Vai trò của những bước then chốt',
         '• Bước 4 (triệt tiêu phi cực đại): làm mảnh dải biên dày thành đường biên rộng 1 pixel.\n'
         '• Bước 5 (hai ngưỡng T_H, T_L): T_H chốt điểm biên mạnh; T_L nối các điểm biên yếu liên thông với biên mạnh.\n'
         '• Kết hợp cả hai: biên mảnh, giảm biên giả do nhiễu và không đứt gãy biên thật.')),
'background': answer('Thuật toán đối xứng nền',3,'đỉnh nền|đối xứng|tích lũy',
    part('Khái niệm và giả thiết',
         '• Tìm ngưỡng tự động dựa vào tính đối xứng của phân bố nền quanh đỉnh cao nhất maxp.\n'
         '• Giả thiết: vùng nền chiếm đa số (tạo đỉnh maxp trội rõ) và sườn nền đối xứng qua maxp.'),
    part('Các bước và công thức',
         '• Bước 1: Tìm đỉnh nền maxp (mức xám có tần suất lớn nhất).\n'
         '• Bước 2: Từ phân phối tích lũy P(a), tìm mức phân vị a ứng với tỷ lệ p% ở sườn nền không bị đối tượng che.\n'
         '• Bước 3: Lấy đối xứng a qua maxp để suy ra ngưỡng T = 2·maxp − a:',
         r'P(a)=\frac{\sum_{g=0}^{a}h(g)}{N},\quad T=\mathrm{maxp}-(a-\mathrm{maxp})=2\mathrm{maxp}-a'),
    part('Điều kiện cho kết quả tốt',
         '• Nền chiếm đa số, đỉnh nền nhọn rõ, phân bố nền gần đối xứng.\n'
         '• Tránh chọn p% quá lớn (đẩy a ra sát đuôi làm lệch ngưỡng T).\n'
         '• Với histogram rời rạc: giữ nhất quán quy ước chọn phân vị a (≥ p% đầu tiên hoặc ≤ p% cuối cùng).')),
'triangle': answer('Thuật toán tam giác',3,'đỉnh trội|đuôi dài|khoảng cách lớn nhất',
    part('Ý tưởng và cách thực hiện',
         '• Tìm ngưỡng dựa vào hình học của biểu đồ tần suất h(g).\n'
         '• Bước 1: Kẻ đường thẳng Δ nối đỉnh cao nhất với điểm cuối phía đuôi dài.\n'
         '• Bước 2: Tính khoảng cách vuông góc từ từng điểm (g, h(g)) giữa hai đầu mút tới Δ.\n'
         '• Bước 3: Chọn mức xám có khoảng cách vuông góc lớn nhất làm ngưỡng T.'),
    part('Trường hợp phù hợp và không phù hợp',
         '• Phù hợp: histogram có 1 đỉnh nền trội lệch một phía và 1 đuôi dài thoải (đỉnh đối tượng yếu).\n'
         '• Không phù hợp: histogram có nhiều đỉnh tương đương hoặc đỉnh duy nhất nằm chính giữa không có đuôi dài.')),
'split': answer('Tách cây tứ phân, hợp và tách–hợp vùng',5,'đồng nhất|tứ phân|vị từ',
    part('Ý tưởng chung',
         '• Chia ảnh thành các vùng con thỏa mãn vị từ đồng nhất P(R) (theo mức xám, màu hoặc kết cấu).\n'
         '• P(R) = Đúng nếu vùng R đồng nhất; P(R) = Sai nếu R chưa đồng nhất.'),
    part('Tách, hợp và kết hợp',
         '• Tách (Quadtree split): xuất phát từ toàn ảnh; vùng chưa thỏa P thì chia đệ quy thành 4 vùng con 1/4.\n'
         '• Hợp (Merge): gộp 2 vùng kề nhau nếu hợp của chúng vẫn thỏa vị từ P.\n'
         '• Tách–hợp (Split & Merge): kết hợp tách vùng không đồng nhất và hợp vùng lân cận cùng tính chất.'),
    part('Yếu tố quyết định kết quả',
         '• Phụ thuộc cách chọn đặc trưng, định nghĩa vị từ P và ngưỡng đồng nhất (độ lệch chuẩn hoặc max − min).\n'
         '• Phân vùng hợp lệ: phủ kín ảnh, các vùng rời nhau đôi một, mọi vùng thỏa P và không thể gộp thêm 2 vùng kề.')),
'kmeans': answer('Kỹ thuật K trung bình',8,'phân cụm|tâm cụm|khởi tạo',
    part('Khái niệm và mục tiêu',
         '• Thuật toán phân cụm không giám sát (unsupervised clustering).\n'
         '• Mục tiêu: chia tập mẫu thành K cụm sao cho tổng bình phương khoảng cách từ các mẫu tới tâm cụm cực tiểu.'),
    part('Các bước',
         '• Bước 1: Chọn số cụm K và khởi tạo K tâm cụm ban đầu.\n'
         '• Bước 2: Gán mỗi mẫu vào cụm có tâm gần nhất.\n'
         '• Bước 3: Cập nhật lại từng tâm cụm bằng trung bình cộng các mẫu trong cụm.\n'
         '• Bước 4: Lặp bước 2–3 cho đến khi tâm cụm (hoặc phân hoạch) không đổi.'),
    part('Yếu tố ảnh hưởng hiệu suất',
         '• Phụ thuộc mạnh vào số cụm K và vị trí khởi tạo tâm ban đầu (dễ rơi vào cực tiểu cục bộ khác nhau).\n'
         '• Chi phí tính toán tăng theo số mẫu, số chiều đặc trưng, số cụm K và số vòng lặp.')),
'knn': answer('Kỹ thuật K láng giềng gần nhất',8,'phân lớp|khoảng cách|đa số',
    part('Khái niệm và ứng dụng',
         '• Thuật toán phân lớp có giám sát dựa trên tập mẫu huấn luyện đã biết nhãn.\n'
         '• Ứng dụng: gán nhãn lớp cho đối tượng ảnh mới dựa trên vector đặc trưng.'),
    part('Ý tưởng và các bước',
         '• Bước 1: Tính khoảng cách (thường Euclid) từ mẫu mới tới mọi mẫu huấn luyện.\n'
         '• Bước 2: Chọn K mẫu có khoảng cách nhỏ nhất (K láng giềng gần nhất).\n'
         '• Bước 3: Gán nhãn theo lớp chiếm đa số trong K láng giềng (có quy tắc phá hòa).\n'
         '• Ảnh hưởng của K: K quá nhỏ dễ nhạy nhiễu; K quá lớn làm ranh giới quá trơn, dễ lẫn lớp ít mẫu.')),
'hopfield': answer('Mạng Hopfield',8,'tự kết hợp|lưỡng cực|trạng thái ổn định',
    part('Khái niệm',
         '• Mạng nơron hồi quy thực hiện bộ nhớ tự kết hợp (auto-associative memory).\n'
         '• Từ mẫu đầu vào nhiễu/khuyết, lặp hồi tiếp để khôi phục mẫu chuẩn đã lưu.'),
    part('Cấu tạo',
         '• Một lớp nơron kết nối đầy đủ, không tự kết nối về chính mình.\n'
         '• Tín hiệu lưỡng cực {−1, +1}; hàm kích hoạt dấu (sign/hard-limiter).\n'
         '• Ma trận trọng số W đối xứng (w_ij = w_ji) và đường chéo chính bằng 0 (w_ii = 0).'),
    part('Hoạt động',
         '• Giai đoạn học: tính cố định ma trận trọng số W từ các mẫu chuẩn.\n'
         '• Giai đoạn nhận dạng: khởi tạo bằng mẫu vào → tính tổng có trọng số + hàm dấu → phản hồi lại làm đầu vào.\n'
         '• Dừng khi trạng thái hội tụ ổn định (đầu ra không đổi); suốt quá trình nhận dạng ma trận W không thay đổi.')),
'kohonen': answer('Mạng Kohonen',8,'bản đồ tự tổ chức|cạnh tranh|lân cận',
    part('Tên gọi và ý nghĩa',
         '• Còn gọi là Bản đồ tự tổ chức — Self-Organizing Map (SOM).\n'
         '• Học không giám sát: tự sắp xếp các mẫu giống nhau về các nơron gần nhau trên bản đồ.'),
    part('Ý tưởng cơ bản',
         '• Các nơron đầu ra bố trí trên lưới 1D hoặc 2D.\n'
         '• Khi đưa mẫu vào: nơron cạnh tranh tìm nơron chiến thắng (trọng số gần mẫu vào nhất).\n'
         '• Cập nhật trọng số cho nơron chiến thắng và vùng lân cận tiến gần mẫu vào (tốc độ học và bán kính lân cận giảm dần).'),
    part('Khía cạnh mô phỏng não người',
         '• Mô phỏng tính tổ chức theo vùng chức năng (bản đồ cảm giác) và kích hoạt cục bộ của vỏ não.\n'
         '• Kích thích tương tự kích hoạt các nơron lân cận → bảo toàn cấu trúc tôpô dữ liệu.')),
'rlc': answer('Mã hóa loạt dài RLC',6,'loạt lặp|độ dài|chi phí mã',
    part('Khái niệm và hiệu quả',
         '• Thay mỗi dãy ký hiệu giống nhau liên tiếp (loạt chạy) bằng cặp (giá trị, độ dài loạt).\n'
         '• Hiệu quả với ảnh nhị phân hoặc ảnh nhiều vùng đồng nhất (loạt lặp dài).\n'
         '• Kém hiệu quả (nở dữ liệu) khi ảnh biến thiên liên tục tạo nhiều loạt rất ngắn.'),
    part('Ví dụ bằng số',
         '• Quy ước: mỗi loạt dùng 9 bit (1 bit giá trị + 8 bit độ dài).\n'
         '• Giảm dung lượng: 64 bit 0 → cặp (0, 64) chỉ tốn 9 bit (64 bit → 9 bit).\n'
         '• Nở dung lượng: dãy 00000 (5 bit) → cặp (0, 5) cần 9 bit (tăng từ 5 bit lên 9 bit).')),
'jpeg-dct': answer('DCT và tính bảo toàn trong JPEG',6,'miền tần số|tập trung năng lượng|lượng tử hóa',
    part('Mục đích của DCT',
         '• Chuyển khối ảnh 8×8 từ miền không gian sang miền tần số, khử tương quan giữa pixel lân cận.\n'
         '• Tập trung phần lớn năng lượng vào hệ số DC và vài hệ số AC tần số thấp để dễ loại bỏ cao tần.'),
    part('Bước gây mất thông tin',
         '• Về lý thuyết, DCT là phép biến đổi trực giao khả nghịch (có IDCT) → bản thân DCT không mất thông tin.\n'
         '• Bước lượng tử hóa (chia Q(u,v) rồi làm tròn nguyên) mới là bước gây mất thông tin không đảo ngược.'),
    part('Trường hợp tính toán thực tế',
         '• Trên máy tính, biểu diễn dấu chấm động hữu hạn tạo sai số làm tròn rất nhỏ khi tính DCT/IDCT.\n'
         '• Sai số này chỉ là sai số số học nhỏ; tổn thất chủ yếu có chủ đích của JPEG vẫn ở bước lượng tử hóa.')),
}

THEORY.update({
'laplace': answer('Phát hiện biên Laplace',5,'đạo hàm bậc hai|đổi dấu|nhiễu',
    part('Nguyên lý',
         '• Là toán tử đạo hàm bậc hai đẳng hướng (tổng 2 đạo hàm riêng bậc hai theo x và y).\n'
         '• Tại biên, đạo hàm bậc nhất đạt cực trị → đạo hàm bậc hai cắt qua 0 (đổi dấu / zero-crossing).'),
    part('Hai mặt nạ thường dùng',
         '• Mặt nạ 3×3 cho 4 láng giềng (H₄) và 8 láng giềng (H₈) (đảo dấu mặt nạ không đổi vị trí đổi dấu):',
         r'H_4=\begin{bmatrix}0&-1&0\\-1&4&-1\\0&-1&0\end{bmatrix},\quad H_8=\begin{bmatrix}-1&-1&-1\\-1&8&-1\\-1&-1&-1\end{bmatrix}'),
    part('Từ đáp ứng đến ảnh biên',
         '• Kết quả nhân chập mới là đáp ứng có dấu, chưa phải ảnh biên nhị phân.\n'
         '• Cần làm trơn trước khi lọc, sau đó tìm điểm đổi dấu qua 0 (zero-crossing) hoặc lấy trị tuyệt đối và phân ngưỡng.'),
    part('Nhược điểm',
         '• Rất nhạy với nhiễu (đạo hàm bậc hai khuếch đại nhiễu mạnh hơn bậc nhất).\n'
         '• Không cung cấp hướng biên; dễ tạo biên kép nếu chỉ phân ngưỡng độ lớn.')),
'smooth': answer('Làm trơn histogram trước khi tìm ngưỡng',5,'trung bình trượt|đỉnh giả|cửa sổ',
    part('Mục đích',
         '• Histogram ảnh thực thường răng cưa, có nhiều cực đại/cực tiểu cục bộ giả do nhiễu.\n'
         '• Làm trơn giúp khử dao động nhỏ, làm nổi rõ đỉnh và thung lũng chính trước khi tìm ngưỡng.'),
    part('Công thức',
         '• Cửa sổ trung bình trượt kích thước lẻ W (ngoài miền mức xám lấy h = 0, vẫn chia W):',
         r'h_s(g)=\frac1W\sum_{j=-(W-1)/2}^{(W-1)/2}h(g-j)'),
    part('Ảnh hưởng của W',
         '• W càng lớn: biểu đồ càng phẳng, khử nhiễu càng mạnh.\n'
         '• W quá lớn: làm bẹt và gộp các đỉnh thật gần nhau, xóa mất thung lũng và làm lệch ngưỡng.')),
'otsu': answer('Otsu và đẳng điệu ISODATA',5,'phương sai giữa lớp|cực đại|trung bình hai lớp',
    part('Otsu: ý tưởng và các bước',
         '• Ý tưởng: chọn ngưỡng tối ưu làm cực đại phương sai giữa hai lớp đối tượng–nền.\n'
         '• Các bước: chuẩn hóa p(i) → duyệt mọi ngưỡng k chia C₁={0..k}, C₂={k+1..L−1} → tính P₁(k), m(k), σ_B²(k) → chọn k* đạt max σ_B²(k).'),
    part('Tiêu chuẩn Otsu',
         '• P₁(k): xác suất tích lũy lớp ≤ k; m(k): mômen tích lũy; m_G: trung bình toàn ảnh:',
         r'P_1(k)=\sum_{i=0}^k p(i),\quad m(k)=\sum_{i=0}^k i p(i),\quad \sigma_B^2(k)=\frac{[m_G P_1(k)-m(k)]^2}{P_1(k)[1-P_1(k)]}'),
    part('Trường hợp nhiều ngưỡng',
         '• Liệt kê đủ tập các ngưỡng cùng đạt cực đại σ_B².\n'
         '• Chỉ lấy trung bình cộng nếu điểm trung bình vẫn đạt cực đại; ngược lại chọn 1 nghiệm trong tập cực đại theo quy ước phá hòa.'),
    part('ISODATA: các bước và điều kiện dừng',
         '• Bước 1: Chọn ngưỡng đầu t₀ (hai nhóm ≤ t₀ và > t₀ khác rỗng).\n'
         '• Bước 2: Tính trung bình có trọng số μ₁(t_n), μ₂(t_n) của hai nhóm.\n'
         '• Bước 3: Cập nhật t_{n+1} = (μ₁ + μ₂)/2 (làm tròn nếu đề yêu cầu); dừng khi t_{n+1} = t_n:',
         r't_{n+1}=\frac{\mu_1(t_n)+\mu_2(t_n)}2')),
'thresholds': answer('So sánh các thuật toán tìm ngưỡng',3,'Otsu|ISODATA|đối xứng nền|tam giác',
    part('Otsu',
         '• Nguyên lý: tối đa hóa phương sai giữa 2 lớp trên toàn miền mức xám.\n'
         '• Đặc điểm: không cần tham số khởi tạo, tìm cực đại toàn cục; hợp biểu đồ 2 đỉnh (bimodal).\n'
         '• Nhiều cực đại: chỉ lấy trung bình nếu vẫn đạt cực đại, không thì chọn 1 nghiệm theo quy tắc phá hòa.'),
    part('Đẳng điệu ISODATA',
         '• Nguyên lý: lặp cập nhật ngưỡng bằng trung bình cộng 2 trung bình lớp (μ₁ + μ₂)/2.\n'
         '• Đặc điểm: cần ngưỡng khởi tạo t₀ và điều kiện dừng; hợp 2 cụm mức xám tương đối cân đối.'),
    part('Đối xứng nền',
         '• Nguyên lý: tìm đỉnh nền maxp và phân vị a ứng với p%, suy ra T = 2·maxp − a.\n'
         '• Đặc điểm: cần tham số p% và quy ước phân vị rời rạc; hợp nền áp đảo và đối xứng quanh đỉnh.'),
    part('Tam giác',
         '• Nguyên lý: chọn mức xám có khoảng cách vuông góc lớn nhất tới đường nối đỉnh trội và chân đuôi dài.\n'
         '• Đặc điểm: không cần tham số khởi tạo hay p%; hợp biểu đồ 1 đỉnh lệch một phía kèm đuôi dài.')),
'restoration': answer('Tăng cường, khôi phục và lọc nhiễu',3,'cảm nhận|mô hình suy giảm|miền không gian',
    part('Tăng cường và khôi phục',
         '• Tăng cường ảnh (Enhancement): cải thiện khả năng quan sát theo cảm nhận chủ quan (đổi sáng, cân bằng histogram).\n'
         '• Khôi phục ảnh (Restoration): tái tạo ảnh gốc theo tiêu chuẩn khách quan dựa trên mô hình suy giảm và nhiễu.'),
    part('Miền không gian và miền tần số',
         '• Miền không gian: tác động trực tiếp lên giá trị pixel hoặc cửa sổ lân cận.\n'
         '• Miền tần số: biến đổi sang miền tần số (Fourier/DCT), lọc hệ số rồi biến đổi ngược.'),
    part('Trung bình số học và hình học',
         '• Trung bình số học: tổng/số phần tử → giảm nhiễu Gaussian nhưng làm mờ biên.\n'
         '• Trung bình hình học: căn bậc mn của tích → giữ chi tiết tốt hơn số học, nhưng bằng 0 nếu có pixel = 0.'),
    part('Trung bình điều hòa và phản điều hòa',
         '• Trung bình điều hòa: khử tốt nhiễu muối (sáng) và Gaussian; hỏng với nhiễu tiêu (= 0).\n'
         '• Phản điều hòa bậc Q: Q > 0 khử nhiễu tiêu; Q < 0 khử nhiễu muối; không khử đồng thời cả hai.'),
    part('Trung vị, min và max',
         '• Trung vị: phần tử giữa dãy sắp xếp → khử mạnh nhiễu muối tiêu, giữ biên tốt.\n'
         '• Lọc Min: chọn giá trị nhỏ nhất → khử nhiễu muối (xung sáng).\n'
         '• Lọc Max: chọn giá trị lớn nhất → khử nhiễu tiêu (xung tối).'),
    part('Điểm giữa và trung bình cắt tỉa',
         '• Điểm giữa (Midpoint): (max + min)/2 → hợp nhiễu Gaussian và nhiễu đều.\n'
         '• Cắt tỉa alpha (Alpha-trimmed mean): bỏ d/2 nhỏ nhất và d/2 lớn nhất rồi lấy trung bình → hợp nhiễu hỗn hợp muối tiêu + Gaussian.')),
'cmyk': answer('CMY, RGB và vai trò mực đen K',4,'phối màu trừ|phối màu cộng|mực đen',
    part('Khác nhau giữa CMY và RGB',
         '• RGB: phối màu cộng (Đỏ, Lục, Lam) cho thiết bị phát sáng (màn hình, máy chiếu).\n'
         '• CMY: phối màu trừ (Cyan, Magenta, Yellow) cho bề mặt phản xạ (in ấn).\n'
         '• C, M, Y lý tưởng là phần bù của R, G, B.'),
    part('Vì sao thêm K',
         '• Mực C, M, Y thực tế không tinh khiết → trộn đều chỉ ra nâu sẫm/xám đục, không đen tuyền.\n'
         '• Thêm mực đen K: tạo màu đen sâu sắc nét (đặc biệt cho chữ), tiết kiệm mực màu và tránh ướt nhòe giấy.')),
'color-tf': answer('Nhận định về màu và halftone',4,'phối màu trừ|vector|cường độ trung bình',
    part('(a) Sai — CMY là phối màu trừ',
         '• SAI: CMY là mô hình phối màu trừ (mực hấp thụ bớt ánh sáng).\n'
         '• RGB mới là mô hình phối màu cộng (cộng nguồn sáng).'),
    part('(b) Sai — vector không vỡ hạt như raster',
         '• SAI: Ảnh vector lưu bằng tọa độ/phương trình hình học nên phóng to vẫn sắc nét.\n'
         '• Chỉ ảnh raster (lưới pixel cố định) mới bị vỡ hạt khi phóng quá độ phân giải.'),
    part('(c) Đúng — mắt cảm nhận trung bình vùng nhỏ',
         '• ĐÚNG: Nhìn từ khoảng cách đủ xa, mắt không tách từng chấm mực nhỏ.\n'
         '• Thị giác tích hợp diện tích chấm đen và nền trắng thành cường độ xám trung bình.'),
    part('(d) Sai — khuếch tán lỗi không giữ nguyên số mức xám',
         '• SAI: Khuếch tán lỗi lượng tử hóa giảm số mức xám (in đen trắng chỉ còn 2 mức 0 và 255).\n'
         '• Kỹ thuật này chỉ bù sai số để bảo toàn độ sáng trung bình cục bộ, không giữ số mức xám gốc.')),
'lzw': answer('Nguyên lý LZW và so sánh với Huffman',6,'từ điển thích nghi|chuỗi lặp|đồng bộ',
    part('Ý tưởng cơ bản',
         '• Nén không tổn thất dựa trên từ điển thích nghi xây dựng động khi quét dữ liệu.\n'
         '• Mã hóa: tìm chuỗi dài nhất w có trong từ điển → xuất mã w → thêm chuỗi mới w + c vào từ điển.\n'
         '• Giải mã: từ cùng từ điển gốc, tự tái tạo đúng các mục từ điển mới từ chuỗi mã nhận được.'),
    part('Vấn đề và cách xử lý',
         '• Tràn từ điển: giới hạn cỡ từ điển tối đa, sau đó đóng băng hoặc phát mã xóa (CLEAR) khởi tạo lại.\n'
         '• Nở dữ liệu: xảy ra với ảnh nhỏ/ít lặp khi từ mã dài hơn ký hiệu gốc.\n'
         '• Đồng bộ: hai phía phải thống nhất từ điển gốc, quy tắc cấp mã và thời điểm tăng số bit mã.'),
    part('So sánh với Huffman',
         '• LZW: mã hóa chuỗi độ dài thay đổi → từ mã cố định (hoặc tăng bậc), không cần thống kê tần suất trước, không phải gửi bảng từ điển.\n'
         '• Huffman tĩnh: mã hóa từng ký hiệu/khối theo xác suất, cần thống kê tần suất trước và phải gửi kèm bảng mã/cây.')),
'redundancy': answer('Dữ liệu, thông tin và dư thừa',6,'dư thừa mã hóa|tương quan|tâm lý thị giác',
    part('Dữ liệu và thông tin',
         '• Thông tin: nội dung cần truyền đạt; dữ liệu: số bit/ký hiệu biểu diễn thông tin đó.\n'
         '• Phần dữ liệu vượt quá mức cần thiết để biểu diễn cùng một lượng thông tin là dư thừa dữ liệu.'),
    part('Tỷ lệ nén và dư thừa tương đối',
         '• n₁: số bit trước nén; n₂: số bit sau nén (cùng đơn vị); CR: tỷ lệ nén; RD: dư thừa tương đối:',
         r'C_R=n_1/n_2,\quad R_D=1-1/C_R=1-n_2/n_1'),
    part('Ba kiểu dư thừa',
         '• Dư thừa mã hóa: dùng từ mã độ dài cố định chưa tối ưu theo xác suất → giảm bằng Huffman.\n'
         '• Dư thừa giữa các pixel: tương quan không gian/lặp lại giữa điểm lân cận → giảm bằng RLC, LZW, DPCM, DCT.\n'
         '• Dư thừa tâm lý thị giác: chi tiết mắt ít nhạy (cao tần) → loại bỏ bằng lượng tử hóa (JPEG).')),
'huffman': answer('Mã hóa Huffman',6,'hai trọng số nhỏ nhất|tiền tố|khối',
    part('Nguyên lý và các bước',
         '• Nguyên lý: ký hiệu xác suất cao gán từ mã ngắn; xác suất thấp gán từ mã dài.\n'
         '• Các bước: (1) Thống kê tần suất; (2) Lặp ghép 2 nút nhỏ nhất thành nút cha mang tổng trọng số đến khi còn 1 gốc; (3) Gán nhánh 0/1 đọc mã từ gốc xuống lá; (4) Thay ký hiệu bằng từ mã.'),
    part('Giải mã tức thời',
         '• Là mã tiền tố (prefix code): không từ mã nào là phần đầu của từ mã khác.\n'
         '• Duyệt bit từ trái sang phải theo cây: chạm lá là xác định duy nhất 1 ký hiệu, không cần dấu phân cách.'),
    part('Vì sao chia khối ảnh nhị phân',
         '• Ảnh nhị phân chỉ có 2 mức {0, 1} → mã từng pixel tốn tối thiểu 1 bit/pixel, không nén được.\n'
         '• Gom khối (vd 2×2 gồm 16 mẫu 4 bit): tần suất các mẫu khối chênh lệch mạnh → Huffman giảm xuống dưới 4 bit/khối.'),
    part('Hai nhược điểm',
         '• Phải thống kê tần suất trước (quét 2 lượt với Huffman tĩnh) và phải lưu/gửi kèm bảng mã.\n'
         '• Dễ lan truyền lỗi: sai 1 bit làm lệch ranh giới tách từ mã, mất đồng bộ các ký hiệu phía sau.')),
'compression': answer('Nén không tổn thất và có tổn thất',6,'phục hồi chính xác|lượng tử hóa|sai số',
    part('Nén không tổn thất',
         '• Khôi phục giống hệt ảnh gốc tại mọi pixel (sai số = 0).\n'
         '• Phương pháp: RLC, Huffman, LZW; tỷ lệ nén vừa phải (thường 2–10 lần theo slide); dùng cho ảnh y tế, bản vẽ.'),
    part('Nén có tổn thất',
         '• Chấp nhận mất vĩnh viễn thông tin mắt ít nhạy (qua lượng tử hóa) để đạt tỷ lệ nén rất cao.\n'
         '• Phương pháp tiêu biểu: JPEG (DCT + lượng tử hóa); dùng cho ảnh chụp, web, đa phương tiện.'),
    part('Tiêu chí đánh giá',
         '• Chủ quan: mắt người đánh giá độ nét, giữ chi tiết, méo dạng (hiệu ứng khối blocking).\n'
         '• Khách quan: đo sai lệch giữa ảnh gốc f và ảnh khôi phục f̂ bằng e_rms và SNR_ms.'),
    part('Hai công thức khách quan',
         '• e_rms càng nhỏ, SNR_ms càng lớn ⇒ chất lượng càng cao (theo slide, tử số SNR_ms là năng lượng ảnh khôi phục ∑ f̂²):',
         r'e_{rms}=\sqrt{\frac1{MN}\sum_{x,y}(\hat f(x,y)-f(x,y))^2},\quad SNR_{ms}=\frac{\sum_{x,y}\hat f(x,y)^2}{\sum_{x,y}(\hat f(x,y)-f(x,y))^2}')),
'coder': answer('Mô hình mã hóa ảnh',6,'mapper|quantizer|symbol encoder',
    part('Các khối chính',
         '• Hệ thống gồm Bộ mã hóa (Encoder) và Bộ giải mã (Decoder).\n'
         '• Bộ mã hóa nguồn gồm 3 khối nối tiếp: Mapper → Quantizer → Symbol Encoder.'),
    part('Chức năng từng khối',
         '• Mapper (Ánh xạ): đổi biểu diễn (DCT, DPCM, RLC) giảm dư thừa tương quan pixel; thường khả nghịch.\n'
         '• Quantizer (Lượng tử hóa): giảm số mức biểu diễn để loại dư thừa tâm lý thị giác.\n'
         '• Symbol Encoder (Mã hóa ký hiệu): gán từ mã tối ưu (Huffman) giảm dư thừa mã hóa.'),
    part('Phần không khôi phục chính xác',
         '• Quantizer là khối duy nhất gây mất thông tin không đảo ngược (nhiều giá trị gộp về 1 mức).\n'
         '• Phía giải mã chỉ gồm Symbol Decoder và Inverse Mapper, không đảo ngược được hoàn toàn lượng tử hóa.')),
'jpeg': answer('Quy trình JPEG ảnh xám',6,'8×8|zig-zag|DPCM|RLE',
    part('Các bước nén',
         '• Bước 1: Chia ảnh xám thành các khối 8×8 không chồng lấn.\n'
         '• Bước 2: Biến đổi DCT 2 chiều từng khối 8×8 → 64 hệ số tần số T(u,v).\n'
         '• Bước 3: Lượng tử hóa: T′(u,v) = round(T(u,v) / Q(u,v)).\n'
         '• Bước 4: Quét zig-zag thành vector 1×64 → mã DC bằng DPCM, AC bằng RLE → mã hóa entropy (Huffman).'),
    part('Lý do dùng khối 8×8',
         '• Đủ nhỏ để các pixel trong khối tương quan cao và giảm độ phức tạp tính DCT.\n'
         '• Đủ lớn để tập trung năng lượng tốt (nhược điểm: nén quá mạnh gây hiệu ứng ô vuông blocking).'),
    part('Quét zig-zag',
         '• Sắp xếp 64 hệ số theo tần số tăng dần từ góc trên–trái (0,0) đến dưới–phải (7,7).\n'
         '• Gom các hệ số cao tần bằng 0 thành chuỗi 0 dài ở cuối để RLE nén mạnh và kết thúc sớm bằng EOB (0,0).'),
    part('DC dùng DPCM, AC dùng RLE',
         '• DC (độ sáng trung bình khối) ít thay đổi giữa các khối kề → DPCM (d_i = DC_i − DC_{i−1}) làm nhỏ biên độ cần mã.\n'
         '• 63 hệ số AC sau lượng tử hóa chứa rất nhiều số 0 → RLE theo cặp (số số 0, giá trị khác 0) đạt hiệu quả nén cao.')),
'compression-tf': answer('Nhận định về nén ảnh',6,'entropy|từ điển|lượng tử hóa',
    part('(a) Sai — không luôn bằng entropy',
         '• SAI: Độ dài mã trung bình Huffman thỏa mãn H ≤ L < H + 1.\n'
         '• Chỉ đạt L = H khi mọi xác suất có dạng p_i = 2^{−k_i}.'),
    part('(b) Sai — LZW tự tái tạo từ điển',
         '• SAI: Hai phía LZW chỉ cần thống nhất từ điển cơ sở ban đầu.\n'
         '• Phía giải mã tự tái tạo toàn bộ mục từ điển mới từ chuỗi mã, không cần gửi kèm bảng từ điển.'),
    part('(c) Sai về mặt lý thuyết — DCT khả nghịch',
         '• SAI về lý thuyết: DCT là biến đổi trực giao khả nghịch nên tự nó không mất thông tin.\n'
         '• Tổn thất chủ yếu trong JPEG nằm ở bước lượng tử hóa (tính thực tế chỉ có sai số dấu chấm động rất nhỏ).'),
    part('(d) Đúng trong ngữ cảnh đang xét',
         '• ĐÚNG: DCT mở rộng đối xứng chẵn nên giảm gián đoạn biên khối tốt hơn mở rộng tuần hoàn của DFT.\n'
         '• Tuy nhiên lượng tử hóa độc lập từng khối 8×8 khi nén mạnh vẫn gây hiệu ứng blocking.'),
    part('(e) Đúng với bảng lượng tử JPEG thường dùng',
         '• ĐÚNG: Mắt người ít nhạy với tần số cao hơn tần số thấp.\n'
         '• Bảng lượng tử JPEG dùng bước Q(u,v) lớn ở cao tần để ép phần lớn hệ số cao tần về 0.')),
'morphology': answer('Hình thái học, phần tử cấu trúc, fit và hit',7,'hình dạng|phần tử cấu trúc|fit|hit',
    part('Hình thái học và SE',
         '• Hình thái học (Morphology): phân tích, biến đổi hình dạng/cấu trúc đối tượng; thường dùng ở giai đoạn hậu xử lý sau phân ngưỡng/phân vùng (lọc nhiễu, tách biên, lấp lỗ, thành phần liên thông) trước mô tả và nhận dạng.\n'
         '• Phần tử cấu trúc (SE): mặt nạ nhỏ có hình dạng xác định, gồm các ô hoạt động (1) và điểm gốc (thường ở tâm).'),
    part('Fit và hit',
         '• Fit (vừa khớp): đặt gốc SE tại p, TẤT CẢ các ô 1 của SE đều trùng điểm 1 của đối tượng.\n'
         '• Hit (chạm): đặt gốc SE tại p, có ÍT NHẤT MỘT ô 1 của SE trùng điểm 1 của đối tượng.'),
    part('Quan hệ giữa fit và hit',
         '• Với SE khác rỗng: Fit ⇒ Hit (đã khớp hết thì chắc chắn có chạm).\n'
         '• Chiều ngược lại sai (Hit ⇏ Fit): có thể chạm một phần nhưng các ô 1 khác rơi vào nền 0.')),
'erode-dilate': answer('Co và giãn ảnh nhị phân',7,'fit|hit|gốc SE|phản xạ',
    part('Công thức theo quy ước fit/hit của bộ bài',
         '• B: tập độ lệch các ô bằng 1 của SE tính từ tâm.\n'
         '• Co (Erosion): gán 1 khi SE Fit (phép AND); Giãn theo dò Hit trực tiếp bằng B: gán 1 khi SE Hit (phép OR):',
         r'g_{co}(p)=\bigwedge_{b\in B}f(p+b),\quad g_{hit}(p)=\bigvee_{b\in B}f(p+b)'),
    part('Phân biệt với giãn tập hợp chuẩn',
         '• Giãn chuẩn A ⊕ B dùng f(p − b), tương đương dò Hit bằng SE phản xạ B̂ qua gốc tọa độ.\n'
         '• SE đối xứng (B̂ = B): hai cách trùng nhau; SE bất đối xứng: kết quả khác nhau (ngoài khung lấy 0):',
         r'g_{std}(p)=\bigvee_{b\in B}f(p-b)'),
    part('Tác dụng và ứng dụng',
         '• Phép co: thu nhỏ đối tượng, xóa nhiễu trắng nhỏ, cắt cầu nối mảnh, tách biên trong.\n'
         '• Phép giãn: phình to đối tượng, lấp lỗ/khe nhỏ, nối đoạn đứt gần nhau, lan trong làm đầy vùng.'),
    part('Ảnh hưởng của SE',
         '• Cỡ SE càng lớn → co/giãn càng mạnh.\n'
         '• Hình dạng, hướng và vị trí gốc SE quyết định hướng biến đổi và chi tiết nào bị xóa/nối.')),
'open-close': answer('Phép mở và phép đóng',7,'co rồi giãn|giãn rồi co|bao hàm',
    part('Định nghĩa',
         '• Phép mở (Opening): co trước rồi giãn với cùng SE B.\n'
         '• Phép đóng (Closing): giãn trước rồi co với cùng SE B:',
         r'A\circ B=(A\ominus B)\oplus B,\quad A\bullet B=(A\oplus B)\ominus B'),
    part('Tác dụng',
         '• Phép mở: làm trơn biên ngoài, cắt eo/cầu nối mảnh, xóa chi tiết nhô và hạt nhiễu nhỏ hơn SE.\n'
         '• Phép đóng: làm trơn biên trong, nối khe hẹp, hàn vết đứt nhỏ, lấp lỗ thủng nhỏ hơn SE.'),
    part('Vì sao mở không phục hồi ảnh gốc',
         '• Co và giãn không phải hai phép toán ngược của nhau.\n'
         '• Chi tiết nhỏ hơn SE bị bước co xóa sạch về 0 → bước giãn sau không còn điểm hạt giống để khôi phục.'),
    part('Bao hàm và lũy đẳng',
         '• Bao hàm: mở thu hẹp (A ∘ B ⊆ A); đóng mở rộng (A ⊆ A • B).\n'
         '• Lũy đẳng (Idempotence): áp dụng mở hoặc đóng nhiều lần liên tiếp với cùng SE B không làm đổi kết quả:',
         r'A\circ B\subseteq A\subseteq A\bullet B,\quad (A\circ B)\circ B=A\circ B,\quad (A\bullet B)\bullet B=A\bullet B')),
'clean': answer('Làm sạch ảnh nhị phân bằng mở và đóng',7,'mở|đóng|kích thước SE',
    part('Cách xử lý muối và tiêu',
         '• Phép mở (A ∘ B): xóa chấm nhiễu trắng lẻ loi trên nền đen (nhiễu muối ngoài đối tượng).\n'
         '• Phép đóng (A • B): lấp lỗ đen nhỏ bên trong đối tượng trắng (nhiễu tiêu trong đối tượng).\n'
         '• Kết hợp nối tiếp Mở–Đóng (hoặc Đóng–Mở) để lọc đồng thời cả hai loại nhiễu.'),
    part('Chọn SE và thứ tự',
         '• Cỡ SE: lớn hơn hạt nhiễu/lỗ cần xóa nhưng nhỏ hơn chi tiết thật của đối tượng.\n'
         '• Thứ tự (không giao hoán): nền nhiều nhiễu muối nên Mở trước rồi Đóng sau để tránh bước giãn gộp các hạt nhiễu thành cụm lớn.')),
'boundary': answer('Tách biên bằng hình thái và MATLAB',7,'ảnh gốc trừ ảnh co|độ dày biên|đệm 0',
    part('Công thức và ý nghĩa',
         '• Phép co A ⊖ B bóc lớp vỏ ngoài, giữ phần lõi đối tượng.\n'
         '• Lấy hiệu A trừ (A ⊖ B) (hay A ∩ (A ⊖ B)ᶜ) giữ lại đúng đường biên trong β(A):',
         r'\beta(A)=A\setminus(A\ominus B)=A\cap(A\ominus B)^c'),
    part('Ảnh hưởng của SE',
         '• SE càng lớn → lớp bị bóc càng sâu → biên β(A) càng dày.\n'
         '• SE vuông 3×3 (8 láng giềng): biên dày hơn, khép kín 4-liên thông ở góc; SE chữ thập (4 láng giềng): biên mảnh hơn (8-liên thông).'),
    part('Các lệnh MATLAB',
         '• Lưu ý quy ước ngoài biên: MATLAB mặc định `imerode` trên ảnh nhị phân đệm ngoài khung bằng 1 (khác quy ước bài tập đệm 0) → phải đệm viền 0 (`padarray`), gọi `imerode`, cắt lại cỡ gốc rồi lấy `A & ~E`:',
         blocks=[dict(type='code',language='MATLAB',code="A = logical(A);\nB = strel('square', 3);\nAp = padarray(A, [1 1], 0, 'both');\nEp = imerode(Ap, B);\nE = Ep(2:end-1, 2:end-1);\nbeta = A & ~E;")])),
'fill': answer('Thuật toán làm đầy vùng',7,'hạt giống|giao phần bù|ổn định',
    part('Khởi tạo và công thức',
         '• A: ảnh biên kín; Aᶜ: phần bù của A; X₀: điểm hạt giống bên trong vùng kín.\n'
         '• Lặp: giãn X_{k−1} bằng SE B rồi giao với Aᶜ:',
         r'X_k=(X_{k-1}\oplus B)\cap A^c'),
    part('Điều kiện dừng và kết quả',
         '• Dừng khi tập điểm ổn định: X_k = X_{k−1}.\n'
         '• Hợp X_k với biên A ban đầu được đối tượng đã tô đầy:',
         r'X_k=X_{k-1}\ \Rightarrow\ A_{filled}=A\cup X_k'),
    part('Vì sao phải giao với Aᶜ',
         '• Phép giãn tự do sẽ lan tràn ra toàn bộ khung ảnh.\n'
         '• Giao với Aᶜ làm tường chắn, chặn vết lan tại đường biên A để chỉ tô bên trong vùng kín.'),
    part('Chọn SE và hạn chế',
         '• Biên 8-liên thông (tiếp xúc chéo ở góc): phải dùng SE chữ thập (4 hướng); dùng SE vuông 3×3 (8 hướng) sẽ rò qua khe chéo ra nền ngoài.\n'
         '• Hạn chế: cần biết trước tọa độ hạt giống bên trong từng vùng và đường biên phải khép kín hoàn toàn.')),
'component': answer('Trích xuất thành phần liên thông',7,'giao A|4 hướng|8 hướng',
    part('Công thức và điều kiện dừng',
         '• Khởi tạo X₀ là 1 điểm thuộc đối tượng A (X₀ ⊆ A).\n'
         '• Lặp giãn X_{k−1} bằng SE B rồi giao với chính A cho đến khi X_k = X_{k−1}:',
         r'X_k=(X_{k-1}\oplus B)\cap A'),
    part('So sánh với làm đầy vùng',
         '• Giống nhau: đều xuất phát từ X₀, lặp giãn có điều kiện với SE B, dừng khi X_k = X_{k−1}.\n'
         '• Khác nhau: trích thành phần liên thông giao với A (lan trên đối tượng mức 1); làm đầy vùng giao với Aᶜ (lan trong lỗ mức 0 rồi hợp biên A).'),
    part('SE và ứng dụng',
         '• SE chữ thập 3×3 → liên thông 4 (ngang–dọc); SE vuông 3×3 → liên thông 8 (cả đường chéo).\n'
         '• Ứng dụng: tách từng vật thể, đếm số đối tượng, đo diện tích và phân tích hình dạng.')),
'morph-tf': answer('Nhận định về hình thái học',7,'phản xạ SE|lũy đẳng|đối ngẫu',
    part('(a) Sai — co và giãn không luôn đảo ngược',
         '• SAI: Phép co có thể xóa sạch chi tiết nhỏ hơn SE.\n'
         '• Phép giãn sau đó (phép mở) không thể khôi phục chi tiết đã bị xóa về 0.'),
    part('(b) Đúng khi gốc SE là điểm 1',
         '• ĐÚNG: Gốc SE = 1 ⇒ điều kiện Fit buộc điểm tâm thuộc A (A ⊖ B ⊆ A); giãn chuẩn luôn chứa chính điểm tâm (A ⊆ A ⊕ B):',
         r'A\ominus B\subseteq A\subseteq A\oplus B'),
    part('(c) Sai — mở có tính lũy đẳng',
         '• SAI: Phép mở có tính lũy đẳng (A ∘ B) ∘ B = A ∘ B.\n'
         '• Sau lần mở đầu, mọi phần còn lại đều chứa lọt SE B nên mở tiếp lần 2 không đổi kết quả.'),
    part('(d) Đúng — đóng có thể nối khe hẹp',
         '• ĐÚNG: Bước giãn trong phép đóng làm hai bờ khe hẹp chạm vào nhau.\n'
         '• Khi đã nối thành khối đủ rộng, bước co sau không tách lại nữa nên khe được lấp kín.'),
    part('(e) Sai — cần phân biệt B và B phản xạ',
         '• SAI: Dò Hit trực tiếp bằng B dùng ∨ f(p + b), còn giãn tập hợp chuẩn dùng ∨ f(p − b) (dò Hit bằng phản xạ B̂).\n'
         '• Khi SE bất đối xứng (B̂ ≠ B), hai cách cho kết quả khác nhau.'),
    part('(f) Đúng — đối ngẫu co và giãn',
         '• ĐÚNG: Co và giãn đối ngẫu qua phép lấy phần bù.\n'
         '• Phần bù của co A bằng B bằng giãn nền Aᶜ bằng phản xạ B̂:',
         r'(A\ominus B)^c=A^c\oplus\hat B'),
    part('(g) Đúng với SE lan chuẩn trên miền ảnh đang xét',
         '• ĐÚNG: Bỏ giao Aᶜ → phép lặp thành giãn tự do X_k = X_{k−1} ⊕ B.\n'
         '• Với SE chữ thập/vuông 3×3 có tâm = 1, vết lan xuyên qua biên và phủ kín toàn bộ khung ảnh.')),
})

# Complete responses to the additional clauses of individual source questions.
POINT_TRANSFORMS=part('Ba biến đổi mức xám cơ bản',
    '• Âm bản (Negative) s = L − 1 − r: đảo sáng–tối, làm rõ chi tiết sáng trên nền tối.\n'
    '• Logarithm s = c·ln(1 + r): giãn dải xám tối, nén dải xám sáng.\n'
    '• Lũy thừa (gamma) s = c·r^γ (r ∈ [0, 1]): γ < 1 tăng sáng vùng tối; γ > 1 làm tối ảnh.',
    r's=L-1-r,\quad s=c\ln(1+r),\quad s=c r^\gamma')

def resolve_answer(ident,concept):
    if ident in ['bank-2-3','uyen-lt-2-3']:
        return deepcopy(THEORY['vector'])
    result=deepcopy(THEORY[concept])
    if ident=='bank-1-11':
        result['steps']=[deepcopy(THEORY['noise']['steps'][0]),deepcopy(THEORY['noise']['steps'][2])]+deepcopy(THEORY['edge']['steps'])
    elif ident=='uyen-lt-1-11':
        result['steps']=[result['steps'][0],result['steps'][2]]
    elif ident=='uyen-3-L1':result['steps'].append(deepcopy(POINT_TRANSFORMS))
    elif ident=='uyen-5-L1':
        result['steps']+=deepcopy([THEORY['kernels']['steps'][1],THEORY['kernels']['steps'][2],THEORY['kernels']['steps'][-1]])
    elif ident=='uyen-5-L8':result['steps']+=deepcopy(THEORY['triangle']['steps'])
    # No formula or reasoning is dropped when a source asks more than one topic.
    return result


THEORY_KEY_PAGES={
    '1.1':[2], '1.2':[2,3], '1.3':[3], '1.4':[3,4], '1.5':[4],
    '1.6':[4,5], '1.7':[5], '1.8':[5,6], '1.9':[6], '1.10':[6,7],
    '1.11':[7,8], # Key 1.11 + direct-edge 1.12 jointly answer bank 1.11.
    '2.1':[9], '2.2':[9,10], '2.3':[10], '2.4':[11,12], '2.5':[12],
    '2.6':[13,14], '2.7':[14], '2.8':[15], '2.9':[15], '2.10':[16],
    '2.11':[16,17], '2.12':[17,18], '2.13':[18,19], '2.14':[19,20],
    '2.15':[20], '2.16':[20,21],
}

CORRECTIONS={
    'bank-1-2':'Đáp án tham khảo ghi CMY sử dụng được mọi màu trong phổ nhìn thấy. Nhận định này không đúng; câu trả lời giữ mô hình phối màu trừ và phạm vi màu hữu hạn theo lý thuyết.',
    'bank-2-2':'Đáp án tham khảo trang PDF 10 ghi nhầm 225−R, 225−G, 225−B. Với RGB 8 bit, công thức đúng là 255−R, 255−G, 255−B, phù hợp phép lấy phần bù trong giáo trình.',
    'bank-2-6':'Đáp án tham khảo có mặt nạ Prewitt ghi trọng số giữa là 2. Phân biệt theo lý thuyết: Prewitt dùng 1, Sobel dùng 2, Frei–Chen dùng √2; độ lớn gradient không phải tổng có dấu Gx+Gy.',
}
