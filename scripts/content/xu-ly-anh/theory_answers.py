"""Complete exam-style answers, checked against the local key, book and slides.

Sections answer the question itself in clear bullet points; they are not directions for writing an answer.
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
         '• Mô hình màu là cách biểu diễn màu sắc bằng các thành phần số ứng với những màu cơ sở hoặc thuộc tính của màu.\n'
         '• Mỗi mô hình biểu diễn được một phạm vi màu (gamut) nhất định, thường chỉ là một phần các màu mắt người có thể nhìn thấy.'),
    part('Các mô hình thông dụng',
         '• Các mô hình thông dụng gồm: RGB (đỏ, lục, lam), CMY (lục lam, đỏ tía, vàng), CMYK (CMY có thêm mực đen), HSV và HSL.\n'
         '• RGB được dùng cho màn hình và thiết bị phát sáng.\n'
         '• CMY/CMYK được dùng trong in ấn trên bề mặt phản xạ.\n'
         '• HSV/HSL tách tông màu, độ bão hòa và độ sáng nên thuận tiện cho chọn và hiệu chỉnh màu.')),
'cmy': answer('CMY và sự khác nhau với RGB',4,'phối màu trừ|phối màu cộng|phần bù',
    part('Mô hình CMY',
         '• CMY gồm ba thành phần màu cơ bản: Cyan (lục lam), Magenta (đỏ tía) và Yellow (vàng).\n'
         '• Đây là mô hình phối màu trừ: mực hoặc chất màu hấp thụ một phần ánh sáng chiếu tới, mắt nhìn thấy phần ánh sáng còn lại phản xạ từ bề mặt.\n'
         '• Vì dựa trên cơ chế hấp thụ và phản xạ ánh sáng, CMY phù hợp với in ấn và hội họa.'),
    part('So sánh với RGB',
         '• RGB dùng ba thành phần Red, Green, Blue theo nguyên lý phối màu cộng (cộng các nguồn sáng), phù hợp với màn hình và máy chiếu.\n'
         '• Trong mô hình lý tưởng, C, M, Y là các phần bù tương ứng của R, G, B.\n'
         '• Trong RGB: cả ba bằng 0 cho màu đen, cả ba cực đại cho màu trắng; trong CMY: không có mực cho nền trắng, đủ ba mực lý tưởng cho màu đen.\n'
         '• CMY có dải màu hữu hạn, không biểu diễn được mọi màu trong phổ nhìn thấy.')),
'hsv': answer('Mục đích và các thành phần HSV, HSL',4,'Hue|Saturation|Value|Lightness',
    part('Lý do phát triển',
         '• HSV và HSL được phát triển để mô tả màu gần với cách con người cảm nhận và lựa chọn màu hơn so với RGB hay CMY.\n'
         '• Việc tách riêng tông màu khỏi độ bão hòa và thành phần sáng giúp thao tác chọn, điều chỉnh màu trực quan hơn.'),
    part('Ý nghĩa các chữ cái',
         '• H (Hue): tông màu hay sắc màu chủ đạo.\n'
         '• S (Saturation): độ bão hòa (độ tinh khiết hay độ đậm đặc của màu).\n'
         '• V (Value) trong HSV: giá trị cường độ sáng của màu.\n'
         '• L (Lightness) trong HSL: độ sáng biến thiên từ đen qua màu thuần tới trắng.\n'
         '• Thành phần S và cách biểu diễn độ sáng ở hai hệ được định nghĩa khác nhau, nên không thể đồng nhất V với L.')),
'raster': answer('Lưu trữ raster và vector',2,'pixel|tọa độ|độ phân giải',
    part('Mô hình raster',
         '• Raster biểu diễn ảnh bằng một lưới các điểm ảnh (pixel).\n'
         '• Mỗi pixel có vị trí xác định trong lưới và lưu mức xám hoặc giá trị màu.\n'
         '• Điểm, đường và vùng được biểu diễn bằng một pixel, chuỗi pixel hoặc tập hợp các pixel.'),
    part('Khác với vector',
         '• Vector lưu các đối tượng hình học bằng tọa độ và quan hệ hình học (điểm, đoạn thẳng, đường cong, vùng khép kín).\n'
         '• Raster phụ thuộc độ phân giải nên khi phóng quá lớn dễ thấy răng cưa hoặc vỡ hạt.\n'
         '• Vector tính lại hình học khi thay đổi kích thước nên đường nét giữ được độ trơn, không vỡ hạt theo cách của raster.'),
    part('Trường hợp sử dụng',
         '• Raster phù hợp với ảnh chụp, ảnh cảm biến và bề mặt tự nhiên có nhiều biến thiên màu, mức xám (ví dụ: ảnh chụp phong cảnh).\n'
         '• Vector phù hợp với logo, bản vẽ kỹ thuật, sơ đồ và đối tượng đồ họa cần phóng to, thu nhỏ thường xuyên.')),
'vector': answer('Lưu trữ vector và lý do vẫn dùng raster',2,'tọa độ|hình học|ảnh tự nhiên',
    part('Mô hình vector',
         '• Vector lưu đối tượng ảnh bằng các cặp tọa độ và mô tả toán học/hình học.\n'
         '• Một điểm được xác định bằng tọa độ; đường được mô tả bằng chuỗi điểm hoặc phương trình đường; vùng được mô tả bằng đường bao khép kín.'),
    part('So sánh với raster',
         '• Raster lưu trực tiếp giá trị mức xám/màu tại từng ô của lưới pixel, còn vector lưu hình dạng và vị trí hình học của đối tượng.\n'
         '• Vector thuận lợi cho thiết kế đồ họa và co giãn kích thước; raster thuận lợi cho biểu diễn ảnh chụp và xử lý mức xám, màu tại từng điểm ảnh.'),
    part('Lý do raster vẫn cần thiết',
         '• Ảnh tự nhiên có kết cấu và biến thiên màu phức tạp, đồng thời dữ liệu thu từ cảm biến quang học vốn được lấy mẫu trực tiếp thành lưới pixel.\n'
         '• Chuyển toàn bộ chi tiết ảnh tự nhiên sang các đối tượng vector rất phức tạp và làm mất chi tiết thực, nên vector không thể thay thế hoàn toàn raster.')),
'halftone': answer('Kỹ thuật nửa cường độ trong in ấn',4,'nửa cường độ|chấm mực|cường độ trung bình',
    part('Mục đích sử dụng',
         '• Máy in đen trắng chỉ tạo được hai trạng thái cơ bản tại mỗi điểm in: có mực (đen) và không có mực (trắng).\n'
         '• Kỹ thuật nửa cường độ (halftone) cho phép mô phỏng cảm nhận ảnh đa cấp xám chỉ bằng hai trạng thái in nhị phân đó.'),
    part('Ý tưởng cơ bản',
         '• Halftone thay đổi diện tích, mật độ hoặc cách bố trí các chấm mực đen trong từng vùng nhỏ.\n'
         '• Khi quan sát từ khoảng cách đủ xa, mắt người tích hợp không gian và cảm nhận cường độ sáng trung bình của vùng: mật độ chấm đen dày/lớn tạo vùng tối, mật độ thưa/nhỏ tạo vùng sáng.')),
'print-gray': answer('In ảnh đa cấp xám bằng mực đen',4,'halftone|sai số lượng tử|bù sai số',
    part('Kỹ thuật sử dụng',
         '• Để in ảnh đa cấp xám chỉ bằng mực đen, sử dụng kỹ thuật nửa cường độ (halftone).\n'
         '• Các chấm đen–trắng được phân bố theo mật độ khác nhau để tạo cảm giác thị giác về các mức xám trung gian.'),
    part('Vai trò của khuếch tán lỗi',
         '• Khuếch tán lỗi lượng tử hóa mỗi pixel về đen (0) hoặc trắng (255), sau đó truyền sai số lượng tử sang các pixel lân cận chưa xử lý.\n'
         '• Nhờ bước bù trừ này, sai số không bị triệt tiêu tại từng điểm mà được phân tán để giữ độ sáng trung bình của vùng.'),
    part('Ưu điểm so với tách ngưỡng',
         '• Tách ngưỡng thông thường xử lý từng pixel độc lập nên gán toàn bộ vùng xám đồng nhất về cùng một mức đen hoặc trắng, làm mất chi tiết.\n'
         '• Khuếch tán lỗi bảo toàn độ sáng trung bình cục bộ và tái hiện chi tiết chuyển tiếp tốt hơn (dù ảnh đầu ra vẫn chỉ gồm hai mức nhị phân).')),
'diffusion': answer('Khuếch tán lỗi một chiều và hai chiều',4,'sai số lượng tử|cùng dòng|dòng dưới',
    part('Khái niệm và khác biệt với tách ngưỡng',
         '• Khuếch tán lỗi là kỹ thuật halftone đưa ảnh đa mức xám về ít mức bằng cách truyền sai số lượng tử của điểm vừa xử lý sang các điểm chưa xử lý.\n'
         '• Khác với tách ngưỡng độc lập từng điểm, khuếch tán lỗi có cơ chế bù sai số nên giữ cảm nhận về độ sáng trung bình của vùng ảnh tốt hơn.'),
    part('Một chiều và hai chiều',
         '• Khuếch tán lỗi một chiều: quét tuần tự trên từng dòng, truyền toàn bộ sai số sang pixel kế tiếp cùng dòng và bỏ phần dư ở cuối dòng.\n'
         '• Khuếch tán lỗi hai chiều: phân bố sai số theo bộ trọng số cho cả pixel kế tiếp cùng dòng và các pixel lân cận ở dòng ngay dưới.'),
    part('Nhược điểm được khắc phục',
         '• Truyền sai số theo hai chiều khắc phục được hiện tượng xuất hiện các vệt giả hoặc đường sọc theo hướng quét ngang/dọc của khuếch tán một chiều.\n'
         '• Sai số được phân tán đều ra không gian hai chiều thay vì chỉ tích tụ dọc theo một dòng đơn lẻ.')),
'brightness': answer('Tăng, giảm độ sáng ảnh',3,'toán tử điểm|cộng hằng số|cắt ngưỡng',
    part('Cách thực hiện và loại toán tử',
         '• Để thay đổi độ sáng, cộng cùng một hằng số c vào giá trị mức xám của mỗi pixel: c > 0 làm ảnh sáng hơn, c < 0 làm ảnh tối đi.\n'
         '• Đây là toán tử điểm (point operator) vì giá trị đầu ra tại mỗi vị trí chỉ phụ thuộc vào giá trị của chính pixel đầu vào đó, không phụ thuộc các pixel lân cận.'),
    part('Công thức',
         '• Gọi r là mức xám đầu vào, s là mức xám đầu ra và c là hằng số thay đổi độ sáng.\n'
         '• Với ảnh có L mức xám, kết quả phải được giới hạn (cắt ngưỡng) trong đoạn [0, L−1]; riêng ảnh 8 bit (L=256), giá trị < 0 gán bằng 0 và > 255 gán bằng 255.',
         r's=\min\{L-1,\max(0,r+c)\} theirs'.replace(' theirs',''))),
'equalize': answer('Cân bằng tần suất',3,'histogram|tích lũy|tương phản',
    part('Khái niệm và mục đích',
         '• Cân bằng tần suất (cân bằng histogram) là phép biến đổi mức xám dựa trên phân phối tần suất tích lũy nhằm làm các mức xám đầu ra phân bố đều và trải rộng hơn.\n'
         '• Đặc trưng histogram: ảnh tối tập trung ở vùng mức xám thấp; ảnh sáng tập trung ở vùng mức xám cao; ảnh tương phản thấp co cụm trong một khoảng xám hẹp.\n'
         '• Mục đích: khai thác hết dải động mức xám và tăng độ tương phản toàn cục cho ảnh.'),
    part('Công thức trong giáo trình',
         '• Gọi h(g) là số pixel có mức xám g, t(g) là tần suất tích lũy đến g, N là tổng số pixel và L là số mức xám.\n'
         '• Công thức giáo trình PTIT dùng số pixel trung bình mỗi mức TB = N/L để ánh xạ sang mức xám mới f(g):',
         r't(g)=\sum_{i=0}^{g}h(i),\quad TB=N/L,\quad f(g)=\max\{0,\operatorname{round}(t(g)/TB)-1\}'),
    part('Ảnh cân bằng lý tưởng',
         '• Ảnh cân bằng lý tưởng là ảnh có số lượng pixel bằng nhau ở mọi mức xám (h′(g) = N/L với mọi g).\n'
         '• Ảnh số thực tế thường không đạt lý tưởng vì mức xám và số lượng pixel là rời rạc, đồng thời mọi pixel có cùng mức xám cũ phải được ánh xạ sang cùng một mức xám mới.\n'
         '• Cân bằng histogram tự động tăng tương phản toàn cục nhưng không đảm bảo mọi ảnh đều có chất lượng thị giác tốt hơn.')),
'window': answer('Biến đổi cửa sổ di chuyển',3,'toán tử không gian|cửa sổ|lân cận',
    part('Loại toán tử và ý tưởng',
         '• Biến đổi cửa sổ di chuyển (biến đổi cuộn) thuộc nhóm toán tử không gian cục bộ (lân cận).\n'
         '• Một cửa sổ mặt nạ được dịch chuyển qua từng điểm ảnh; giá trị đầu ra tại tâm cửa sổ được tính từ các pixel nằm trong vùng cửa sổ đó.\n'
         '• Với lọc tuyến tính: nhân từng pixel trong cửa sổ với trọng số mặt nạ rồi cộng lại; với lọc trung vị: sắp xếp các mức xám trong cửa sổ rồi lấy giá trị đứng giữa.'),
    part('Xử lý biên ảnh',
         '• Tại rìa ảnh, cửa sổ tràn ra ngoài khung ảnh nên cần quy ước xử lý biên: bỏ qua các điểm biên, đệm hằng số 0 (zero-padding), lặp lại điểm rìa (replicate) hoặc phản xạ qua biên.\n'
         '• Phải công bố rõ quy ước xử lý biên vì kết quả tại các hàng/cột rìa ảnh thay đổi trực tiếp theo cách đệm biên được chọn.')),
'noise': answer('Mô hình nhiễu và suy giảm ảnh',3,'ảnh gốc|hàm suy giảm|nhiễu',
    part('Khái niệm và mục đích',
         '• Mô hình nhiễu và suy giảm biểu diễn mối quan hệ toán học giữa ảnh quan sát thu được, ảnh gốc ban đầu, hàm suy giảm của hệ thống và thành phần nhiễu.\n'
         '• Mục đích: làm cơ sở để phân tích nguyên nhân suy giảm, chọn bộ lọc khử nhiễu và khôi phục lại ảnh gốc.'),
    part('Mô hình liên tục',
         '• Trong miền liên tục: f(α,β) là ảnh gốc, h(x,y;α,β) là hàm suy giảm (đáp ứng xung), η(x,y) là nhiễu cộng và g(x,y) là ảnh quan sát:',
         r'g(x,y)=\iint h(x,y;\alpha,\beta)f(\alpha,\beta)\,d\alpha\,d\beta+\eta(x,y)'),
    part('Mô hình rời rạc',
         '• Với hệ thống tuyến tính bất biến dịch trong miền rời rạc, ảnh quan sát bằng tích chập của ảnh gốc với hàm suy giảm cộng với nhiễu.\n'
         '• Nếu hệ thống không làm mờ mà chỉ có nhiễu cộng thì mô hình rút gọn thành g[m,n] = f[m,n] + η[m,n].',
         r'g[m,n]=\sum_i\sum_j h[i,j]f[m-i,n-j]+\eta[m,n]'),
    part('Các loại nhiễu thường gặp',
         '• Các loại nhiễu phổ biến gồm: nhiễu Gaussian (phân bố chuẩn), nhiễu xung hay muối tiêu (salt-and-pepper), nhiễu đều (uniform) và nhiễu tuần hoàn.\n'
         '• Lọc trung vị hiệu quả với nhiễu xung muối tiêu; lọc trung bình giảm được nhiễu cộng Gaussian nhẹ nhưng làm mờ biên.')),
'edge': answer('Biên và phát hiện biên trực tiếp',5,'biên|biến đổi đột ngột|đạo hàm',
    part('Khái niệm biên',
         '• Điểm biên là điểm ảnh có sự thay đổi đột ngột về mức xám (hoặc đặc trưng màu/kết cấu).\n'
         '• Đường biên là tập hợp các điểm biên liên tiếp tạo thành ranh giới phân cách giữa các vùng đối tượng khác nhau trong ảnh.'),
    part('Phát hiện trực tiếp và ví dụ',
         '• Phát hiện biên trực tiếp làm nổi bật và trích xuất các điểm biên dựa trực tiếp vào độ biến thiên cục bộ của mức xám thông qua đạo hàm bậc nhất hoặc bậc hai.\n'
         '• Ví dụ: toán tử Prewitt và Sobel dùng mặt nạ xấp xỉ đạo hàm bậc nhất (Gradient) rồi phân ngưỡng; toán tử Laplace dùng đạo hàm bậc hai tìm điểm đổi dấu; thuật toán Canny kết hợp lọc Gaussian, gradient, làm mảnh và phân ngưỡng kép.')),
'indirect': answer('Biên và phát hiện biên gián tiếp',5,'phân vùng|ranh giới|đồng nhất',
    part('Khái niệm biên',
         '• Biên là ranh giới ngăn cách giữa các vùng ảnh có đặc trưng khác nhau, thường gắn liền với sự biến thiên đột ngột của mức xám.\n'
         '• Đường biên xác định hình dạng hình học và phạm vi của đối tượng trong ảnh.'),
    part('Phát hiện gián tiếp',
         '• Phát hiện biên gián tiếp thực hiện phân vùng ảnh thành các miền đồng nhất trước, sau đó mới trích xuất ranh giới tiếp giáp giữa các miền đã phân vùng để làm đường biên.\n'
         '• Như vậy, đường biên được suy ra từ kết quả phân vùng thay vì tính trực tiếp đạo hàm mức xám tại từng điểm.'),
    part('Ví dụ',
         '• Ví dụ 1: Tách ngưỡng (như Otsu) để phân chia ảnh thành vùng đối tượng và vùng nền, rồi lấy đường bao ngoài của vùng đối tượng.\n'
         '• Ví dụ 2: Tách–hợp vùng (cây tứ phân) theo tiêu chuẩn đồng nhất mức xám, sau đó lấy ranh giới giữa các vùng liền kề.')),
'edge-noise': answer('Phân biệt biên và nhiễu',5,'ranh giới|ngẫu nhiên|liên tục',
    part('Biên và nhiễu',
         '• Điểm biên là ranh giới có cấu trúc hình học nằm giữa các vùng đối tượng khác nhau.\n'
         '• Điểm nhiễu là sự sai lệch mức xám ngẫu nhiên, không mong muốn xuất hiện rời rạc trong quá trình thu nhận hoặc truyền ảnh.\n'
         '• Cả biên và nhiễu đều tạo ra biến thiên mức xám lớn (đạo hàm lớn), nên chỉ xét độ lớn đạo hàm tại một điểm riêng lẻ rất dễ nhầm nhiễu thành biên.'),
    part('Cách phân biệt',
         '• Dựa vào tính liên tục không gian: biên thật tạo thành đường liên tục có hướng dọc theo ranh giới đối tượng, trong khi nhiễu thường đứng cô lập hoặc phân bố ngẫu nhiên.\n'
         '• Trong xử lý thực tế: lọc làm trơn (như Gaussian) trước khi tính đạo hàm, kết hợp xét hướng gradient, làm mảnh biên và liên kết biên bằng hai ngưỡng (như trong Canny) để loại bỏ nhiễu mà vẫn giữ được biên thật.')),
'why-compress': answer('Mục đích nén ảnh',6,'dư thừa|lưu trữ|có tổn thất',
    part('Lý do nén ảnh',
         '• Ảnh số chưa nén có dung lượng dữ liệu rất lớn, gây tốn không gian lưu trữ và băng thông truyền tải.\n'
         '• Nén ảnh làm giảm số bit biểu diễn bằng cách loại bỏ dư thừa mã hóa, dư thừa tương quan giữa các pixel lân cận và dư thừa tâm lý thị giác.'),
    part('Khác với nén dữ liệu thông thường',
         '• Nén dữ liệu văn bản hoặc chương trình máy tính bắt buộc phải là nén không tổn thất (khôi phục chính xác tuyệt đối từng bit).\n'
         '• Nén ảnh ngoài chế độ không tổn thất còn cho phép nén có tổn thất (lossy): chấp nhận mất một phần thông tin ít nhạy với mắt người để đổi lấy tỷ lệ nén cao hơn nhiều lần.')),
'mix': answer('Phối màu cộng và phối màu trừ',4,'cộng ánh sáng|hấp thụ|RGB',
    part('Phối màu cộng',
         '• Tạo màu mới bằng cách tổng hợp (chồng) các nguồn ánh sáng màu lại với nhau.\n'
         '• Ba màu cơ bản là Đỏ (R), Lục (G), Lam (B); ví dụ: ánh sáng đỏ cộng ánh sáng lục tạo ra màu vàng, cộng cả ba màu ở cường độ cực đại tạo ra ánh sáng trắng.\n'
         '• Ứng dụng cho màn hình, tivi, máy chiếu vì đây là các thiết bị trực tiếp phát ra ánh sáng.'),
    part('Phối màu trừ',
         '• Tạo màu bằng cách dùng mực hoặc chất màu hấp thụ bớt một số thành phần của ánh sáng chiếu tới và phản xạ phần còn lại vào mắt người.\n'
         '• Ba màu cơ bản là Cyan (C), Magenta (M), Yellow (Y); ví dụ: mực cyan trộn mực yellow hấp thụ đỏ và lam, phản xạ ánh sáng lục.\n'
         '• Ứng dụng trong in ấn và hội họa vì giấy in và tranh vẽ là các bề mặt phản xạ ánh sáng.')),
'rgb-cmy': answer('CMY và phép chuyển từ RGB',4,'phối màu trừ|phần bù|255',
    part('CMY và lý do sử dụng',
         '• Hệ màu CMY gồm ba màu mực Cyan (lục lam), Magenta (đỏ tía) và Yellow (vàng), hoạt động theo nguyên lý phối màu trừ.\n'
         '• Hệ CMY phù hợp với kỹ thuật in ấn vì lớp mực trên giấy hấp thụ bớt các bước sóng ánh sáng trắng chiếu tới và phản xạ phần màu còn lại.'),
    part('Chuyển hệ màu',
         '• Các thành phần C, M, Y lần lượt là phần bù của R, G, B.\n'
         '• Khi các kênh màu đã được chuẩn hóa trong đoạn [0, 1], công thức chuyển đổi là:',
         r'C=1-R,\quad M=1-G,\quad Y=1-B'),
    part('Trường hợp ảnh 8 bit',
         '• Khi mỗi kênh màu RGB của ảnh 8 bit nhận giá trị nguyên trong đoạn [0, 255], ta lấy mức cực đại 255 trừ đi từng kênh tương ứng.\n'
         '• Lưu ý hằng số chuẩn của ảnh 8 bit là 255 (không phải 225):',
         r'C=255-R,\quad M=255-G,\quad Y=255-B')),
'filters': answer('So sánh ba bộ lọc không gian',3,'trung vị|trung bình|k gần nhất|ngưỡng',
    part('Lọc trung vị',
         '• Sắp xếp các giá trị mức xám trong cửa sổ lọc theo thứ tự tăng dần rồi lấy phần tử đứng chính giữa làm giá trị đại diện.\n'
         '• Khử rất hiệu quả nhiễu xung (nhiễu muối tiêu) vì các điểm cực trị bị đẩy về hai đầu dãy và ít làm nhòe biên hơn lọc trung bình.'),
    part('Lọc trung bình',
         '• Tính trung bình cộng của tất cả các điểm ảnh trong cửa sổ lọc nên mọi điểm lân cận đều đóng góp vào kết quả.\n'
         '• Phù hợp để làm trơn và giảm nhiễu cộng ngẫu nhiên nhẹ (như nhiễu Gaussian), nhưng có nhược điểm làm mờ biên và chi tiết ảnh.'),
    part('Trung bình k giá trị gần nhất',
         '• Chọn ra đúng k điểm ảnh trong cửa sổ (tính cả tâm) có mức xám gần với mức xám của điểm tâm nhất, rồi lấy trung bình cộng của k điểm đó.\n'
         '• Giúp làm trơn nhiễu trong cùng một vùng đồng nhất mà hạn chế trộn lẫn các điểm thuộc bên kia biên; khi k = 1 ảnh giữ nguyên, khi k bằng kích thước cửa sổ thì trùng với lọc trung bình.'),
    part('Biến thể có ngưỡng trong giáo trình',
         '• Trong biến thể có ngưỡng θ của giáo trình, trước hết tính giá trị đại diện v(P) (bằng trung vị, trung bình hoặc trung bình k gần nhất).\n'
         '• Chỉ thay giá trị điểm tâm I(P) bằng v(P) nếu độ lệch |I(P) − v(P)| > θ; ngược lại nếu |I(P) − v(P)| ≤ θ thì giữ nguyên I(P) để tránh làm biến dạng các điểm ảnh không bị nhiễu.',
         r'g(P)=\begin{cases}v(P),&|I(P)-v(P)|>\theta\\I(P),&|I(P)-v(P)|\le\theta\end{cases}')),
'derivative': answer('Đạo hàm và mặt nạ sai phân',5,'đạo hàm bậc nhất|sai phân|gradient',
    part('Nguyên lý phát hiện biên',
         '• Tại vùng biên, mức xám thay đổi đột ngột nên độ lớn đạo hàm bậc nhất đạt cực đại cục bộ.\n'
         '• Tính đạo hàm riêng theo hai phương vuông góc tạo thành vector Gradient, cho biết cường độ và hướng biến thiên mức xám để xác định biên.'),
    part('Ý nghĩa hai mặt nạ',
         '• Mặt nạ hàng (−1, 1) tính hiệu hai điểm ảnh kề nhau theo chiều ngang (dọc theo cột), xấp xỉ đạo hàm theo phương x.\n'
         '• Mặt nạ cột (−1, 1)ᵀ tính hiệu hai điểm ảnh kề nhau theo chiều dọc (dọc theo hàng), xấp xỉ đạo hàm theo phương y:',
         r'G_x(r,c)=I(r,c+1)-I(r,c),\quad G_y(r,c)=I(r+1,c)-I(r,c)'),
    part('Độ lớn gradient',
         '• Độ lớn chuẩn của vector Gradient là căn bậc hai của tổng bình phương hai đạo hàm riêng.\n'
         '• Trong thực hành thường dùng xấp xỉ |Gx| + |Gy| để bỏ phép nhân bình phương và khai căn, giúp tăng tốc độ tính toán.\n'
         '• Không được dùng tổng đại số có dấu Gx + Gy làm độ lớn vì hai thành phần trái dấu có thể tự triệt tiêu nhau tại điểm biên.',
         r'G=\sqrt{G_x^2+G_y^2}\approx |G_x|+|G_y|')),
'kernels': answer('Prewitt, Sobel và Frei–Chen',5,'Prewitt|Sobel|Frei–Chen|gradient',
    part('Nguyên lý',
         '• Cả ba toán tử Prewitt, Sobel và Frei–Chen đều dùng cặp mặt nạ 3×3 để xấp xỉ đạo hàm bậc nhất theo phương ngang và phương dọc.\n'
         '• Chúng kết hợp lấy sai phân theo hướng đạo hàm với làm trơn theo hướng vuông góc để phát hiện biên và giảm bớt ảnh hưởng của nhiễu.'),
    part('Mặt nạ Prewitt',
         '• Dùng trọng số làm trơn đồng đều (1, 1, 1) ở ba hàng/cột khi lấy sai phân:',
         r'H_x=\begin{bmatrix}-1&0&1\\-1&0&1\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-1&-1\\0&0&0\\1&1&1\end{bmatrix}'),
    part('Mặt nạ Sobel',
         '• Tăng trọng số ở hàng hoặc cột đi qua tâm lên 2 (tỷ lệ 1–2–1) thay cho 1 của Prewitt.\n'
         '• Giúp nhấn mạnh điểm ảnh gần tâm hơn và tăng hiệu quả làm trơn khử nhiễu theo phương vuông góc:',
         r'H_x=\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{bmatrix}'),
    part('Mặt nạ Frei–Chen',
         '• Dùng trọng số √2 ở vị trí hàng hoặc cột giữa tương ứng để đáp ứng gradient đồng đều hơn theo các hướng:',
         r'H_x=\begin{bmatrix}-1&0&1\\-\sqrt2&0&\sqrt2\\-1&0&1\end{bmatrix},\quad H_y=\begin{bmatrix}-1&-\sqrt2&-1\\0&0&0\\1&\sqrt2&1\end{bmatrix}'),
    part('Các bước tạo ảnh biên',
         '• Bước 1: Nhân chập ảnh I với Hx và Hy để thu được hai đáp ứng đạo hàm Gx và Gy.\n'
         '• Bước 2: Tổng hợp độ lớn gradient G = √(Gx² + Gy²) hoặc xấp xỉ G ≈ |Gx| + |Gy| (đảo dấu mặt nạ không làm đổi độ lớn).\n'
         '• Bước 3: Phân ngưỡng độ lớn G, kết hợp làm mảnh và liên kết biên để thu được đường biên nhị phân rõ nét.',
         r'G_x=I\otimes H_x,\quad G_y=I\otimes H_y,\quad G\approx |G_x|+|G_y|')),
'canny': answer('Thuật toán Canny',5,'Gaussian|cực đại địa phương|hai ngưỡng',
    part('Năm bước',
         '• Bước 1: Làm trơn ảnh bằng bộ lọc Gaussian để giảm nhiễu.\n'
         '• Bước 2: Tính hai thành phần đạo hàm bậc nhất Gx, Gy bằng mặt nạ gradient (như Prewitt hoặc Sobel).\n'
         '• Bước 3: Tính độ lớn và hướng của vector gradient tại từng điểm ảnh.\n'
         '• Bước 4: Triệt tiêu phi cực đại (loại bỏ các điểm không phải cực đại địa phương theo hướng gradient).\n'
         '• Bước 5: Phân ngưỡng kép và lần theo biên bằng hai ngưỡng cao (T_H) và thấp (T_L).'),
    part('Vai trò của những bước then chốt',
         '• Vai trò bước 4 (triệt tiêu phi cực đại): chỉ giữ lại điểm có gradient đạt cực đại dọc theo phương vuông góc với biên, giúp làm mảnh dải đáp ứng dày thành đường biên rộng 1 pixel.\n'
         '• Vai trò bước 5 (phân ngưỡng kép và nối biên): dùng ngưỡng cao để xác định các điểm biên mạnh chắc chắn, sau đó dùng ngưỡng thấp để nối tiếp các điểm biên yếu liên thông với biên mạnh.\n'
         '• Sự kết hợp hai bước này vừa tạo biên mảnh, vừa hạn chế biên giả do nhiễu mà không làm đứt gãy đường biên thật.')),
'background': answer('Thuật toán đối xứng nền',3,'đỉnh nền|đối xứng|tích lũy',
    part('Khái niệm và giả thiết',
         '• Đối xứng nền là phương pháp tìm ngưỡng tự động trên histogram dựa vào tính đối xứng của phân bố mức xám vùng nền quanh đỉnh cao nhất maxp.\n'
         '• Giả thiết áp dụng: vùng nền chiếm tỷ lệ áp đảo so với đối tượng (tạo đỉnh maxp rõ rệt) và nhánh sườn phía không bị đối tượng chồng lấn có dạng đối xứng qua maxp.'),
    part('Các bước và công thức',
         '• Bước 1: Tìm mức xám có tần suất lớn nhất trên biểu đồ làm đỉnh nền maxp.\n'
         '• Bước 2: Từ phân phối tích lũy P(a), xác định mức phân vị a ứng với tỷ lệ p% ở phía sườn nền không bị đối tượng làm nhiễu.\n'
         '• Bước 3: Lấy đối xứng điểm a qua đỉnh maxp để suy ra ngưỡng phân vùng T = 2·maxp − a:',
         r'P(a)=\frac{\sum_{g=0}^{a}h(g)}{N},\quad T=\mathrm{maxp}-(a-\mathrm{maxp})=2\mathrm{maxp}-a'),
    part('Điều kiện cho kết quả tốt',
         '• Phương pháp cho kết quả tốt khi nền chiếm đa số diện tích ảnh, đỉnh nền nhọn rõ và phân bố nền gần đối xứng.\n'
         '• Không nên chọn p% quá lớn vì sẽ đẩy mức phân vị a ra sát biên đuôi phân bố, làm ngưỡng T bị kéo lệch.\n'
         '• Với biểu đồ rời rạc, cần áp dụng nhất quán quy ước chọn mức phân vị a (mức đầu tiên đạt ≥ p% hoặc mức cuối cùng ≤ p% theo quy định của đề).')),
'triangle': answer('Thuật toán tam giác',3,'đỉnh trội|đuôi dài|khoảng cách lớn nhất',
    part('Ý tưởng và cách thực hiện',
         '• Thuật toán tam giác xác định ngưỡng dựa trực tiếp vào hình dạng hình học của biểu đồ tần suất h(g).\n'
         '• Bước 1: Xác định đỉnh cao nhất của histogram và điểm cuối của phía đuôi dài, kẻ đường thẳng Δ nối hai điểm này.\n'
         '• Bước 2: Tính khoảng cách vuông góc từ từng điểm (g, h(g)) trên đoạn giữa hai đầu mút tới đường thẳng Δ.\n'
         '• Bước 3: Chọn mức xám có khoảng cách vuông góc lớn nhất làm ngưỡng phân vùng T.'),
    part('Trường hợp phù hợp và không phù hợp',
         '• Phù hợp: khi histogram có một đỉnh nền trội rõ nằm lệch về một phía và một đuôi dài thoải (đỉnh của đối tượng nhỏ bị lẫn vào sườn đuôi).\n'
         '• Không phù hợp: khi histogram có hai hay nhiều đỉnh lớn tương đương nhau, hoặc đỉnh duy nhất nằm ngay chính giữa biểu đồ không có phía đuôi dài rõ rệt.')),
'split': answer('Tách cây tứ phân, hợp và tách–hợp vùng',5,'đồng nhất|tứ phân|vị từ',
    part('Ý tưởng chung',
         '• Phân vùng theo miền chia bức ảnh thành các vùng con sao cho mỗi vùng đều thỏa mãn một tiêu chuẩn đồng nhất P (về mức xám, màu sắc hoặc kết cấu).\n'
         '• Vị từ logic P(R) trả về đúng nếu vùng R đồng nhất và trả về sai nếu vùng R chưa đồng nhất.'),
    part('Tách, hợp và kết hợp',
         '• Tách vùng theo cây tứ phân (Quadtree split): xuất phát từ toàn ảnh; nếu một vùng chưa thỏa mãn vị từ P thì chia đều thành 4 vùng con 1/4 và lặp lại đệ quy.\n'
         '• Hợp vùng (Merge): bắt đầu từ các vùng nhỏ, gộp hai vùng kề nhau thành một vùng lớn hơn nếu hợp của chúng vẫn thỏa mãn vị từ đồng nhất P.\n'
         '• Tách–hợp kết hợp (Split and Merge): đan xen việc tách vùng không đồng nhất thành 4 phần và hợp các vùng lân cận cùng tính chất để tránh phân mảnh quá vụn.'),
    part('Yếu tố quyết định kết quả',
         '• Kết quả phân vùng phụ thuộc trực tiếp vào cách chọn đặc trưng, định nghĩa vị từ P và ngưỡng đánh giá đồng nhất (thường dựa trên độ lệch chuẩn hoặc hiệu max–min mức xám).\n'
         '• Một phân vùng hoàn chỉnh phải phủ kín ảnh, các vùng rời nhau đôi một, mỗi vùng đều thỏa P và không có hai vùng kề nhau nào có thể gộp lại mà vẫn thỏa P.')),
'kmeans': answer('Kỹ thuật K trung bình',8,'phân cụm|tâm cụm|khởi tạo',
    part('Khái niệm và mục tiêu',
         '• K-means là thuật toán phân cụm không giám sát (unsupervised clustering) trong nhận dạng và phân vùng ảnh.\n'
         '• Mục tiêu: chia tập mẫu dữ liệu thành K cụm sao cho các mẫu trong cùng cụm gần nhau nhất (tổng bình phương khoảng cách từ các mẫu tới tâm cụm tương ứng đạt cực tiểu).'),
    part('Các bước',
         '• Bước 1: Chọn trước số cụm K và khởi tạo K tâm cụm ban đầu.\n'
         '• Bước 2: Tính khoảng cách từ từng mẫu tới K tâm cụm và gán mỗi mẫu vào cụm có tâm gần nhất.\n'
         '• Bước 3: Cập nhật lại tọa độ từng tâm cụm bằng trung bình cộng các mẫu vừa được gán vào cụm đó.\n'
         '• Bước 4: Lặp lại bước 2 và bước 3 cho đến khi các tâm cụm (hoặc phân hoạch cụm) không còn thay đổi.'),
    part('Yếu tố ảnh hưởng hiệu suất',
         '• Phụ thuộc mạnh vào việc chọn số cụm K và vị trí khởi tạo K tâm ban đầu (khởi tạo khác nhau có thể hội tụ về cực tiểu cục bộ khác nhau).\n'
         '• Chi phí tính toán tăng theo số lượng mẫu, số chiều đặc trưng, số cụm K và số vòng lặp cho tới khi hội tụ.')),
'knn': answer('Kỹ thuật K láng giềng gần nhất',8,'phân lớp|khoảng cách|đa số',
    part('Khái niệm và ứng dụng',
         '• K láng giềng gần nhất (K-NN) là thuật toán phân lớp có giám sát dựa trên tập mẫu huấn luyện đã biết trước nhãn lớp.\n'
         '• Trong nhận dạng ảnh, K-NN dùng để gán nhãn lớp cho một đối tượng mới dựa trên vector đặc trưng của đối tượng đó.'),
    part('Ý tưởng và các bước',
         '• Bước 1: Tính khoảng cách (thường dùng khoảng cách Euclid) từ mẫu cần nhận dạng tới tất cả các mẫu đã biết nhãn trong tập tham chiếu.\n'
         '• Bước 2: Chọn ra K mẫu tham chiếu có khoảng cách nhỏ nhất (K láng giềng gần nhất).\n'
         '• Bước 3: Gán mẫu cần nhận dạng vào lớp chiếm đa số phiếu bầu trong K láng giềng đó (kèm quy tắc phá hòa nếu số phiếu bằng nhau).\n'
         '• Ảnh hưởng của K: K quá nhỏ dễ bị nhạy với các mẫu nhiễu; K quá lớn làm ranh giới phân lớp bị trơn quá mức và dễ lẫn các lớp ít mẫu.')),
'hopfield': answer('Mạng Hopfield',8,'tự kết hợp|lưỡng cực|trạng thái ổn định',
    part('Khái niệm',
         '• Mạng Hopfield là mạng nơron hồi quy thực hiện bộ nhớ tự kết hợp (auto-associative memory).\n'
         '• Từ một mẫu đầu vào bị nhiễu, khuyết thiếu hoặc biến dạng, mạng có khả năng lặp hồi tiếp để hồi tưởng và khôi phục lại mẫu chuẩn đã học.'),
    part('Cấu tạo',
         '• Mạng gồm một lớp nơron kết nối đầy đủ với nhau (số nơron bằng số thành phần của vector mẫu đầu vào) và không có tự kết nối về chính nó.\n'
         '• Các tín hiệu trong giáo trình biểu diễn ở dạng lưỡng cực {−1, +1}; các nơron dùng hàm kích hoạt dấu (sign/hard-limiter).\n'
         '• Ma trận trọng số kết nối W là ma trận đối xứng (w_ij = w_ji) và có các phần tử trên đường chéo chính bằng 0 (w_ii = 0).'),
    part('Hoạt động',
         '• Giai đoạn học: Tính cố định ma trận trọng số W từ các vector mẫu chuẩn cần ghi nhớ.\n'
         '• Giai đoạn nhận dạng: Gán trạng thái khởi tạo của các nơron bằng mẫu đầu vào cần nhận dạng, tính trạng thái mới qua tổng có trọng số và hàm dấu, rồi đưa đầu ra quay lại làm đầu vào cho bước lặp kế tiếp.\n'
         '• Điều kiện dừng: Lặp cho tới khi vector trạng thái hội tụ ổn định (đầu ra bước sau trùng với bước trước); trong suốt quá trình nhận dạng, ma trận trọng số W không thay đổi.')),
'kohonen': answer('Mạng Kohonen',8,'bản đồ tự tổ chức|cạnh tranh|lân cận',
    part('Tên gọi và ý nghĩa',
         '• Mạng Kohonen còn được gọi là Bản đồ tự tổ chức — Self-Organizing Map (SOM).\n'
         '• Tên gọi này phản ánh cơ chế học không giám sát: mạng tự động sắp xếp và ánh xạ các vector đầu vào có đặc trưng tương tự nhau về các nơron nằm gần nhau trên bản đồ.'),
    part('Ý tưởng cơ bản',
         '• Các nơron đầu ra được bố trí trên một lưới hình học một chiều hoặc hai chiều.\n'
         '• Khi đưa một mẫu đầu vào, các nơron cạnh tranh nhau để tìm ra một nơron chiến thắng (có vector trọng số gần mẫu đầu vào nhất).\n'
         '• Mạng cập nhật trọng số của nơron chiến thắng và các nơron trong vùng lân cận dịch chuyển lại gần mẫu đầu vào (biên độ học và bán kính lân cận giảm dần theo thời gian).'),
    part('Khía cạnh mô phỏng não người',
         '• Mạng mô phỏng tính tổ chức theo vùng chức năng (bản đồ cảm giác) và cơ chế kích hoạt cục bộ của vỏ não người.\n'
         '• Các kích thích đầu vào gần giống nhau sẽ kích hoạt các nơron nằm trong cùng một vùng lân cận trên lưới bản đồ, bảo toàn cấu trúc tôpô của dữ liệu.')),
'rlc': answer('Mã hóa loạt dài RLC',6,'loạt lặp|độ dài|chi phí mã',
    part('Khái niệm và hiệu quả',
         '• Mã hóa loạt dài (Run-Length Coding — RLC) thay thế mỗi dãy ký hiệu giống nhau liên tiếp (một loạt chạy) bằng cặp thông tin gồm giá trị ký hiệu và độ dài của loạt đó.\n'
         '• RLC nén hiệu quả đối với ảnh nhị phân hoặc ảnh có nhiều vùng màu đồng nhất tạo ra các loạt lặp dài.\n'
         '• Ngược lại, nếu ảnh biến thiên liên tục khiến các loạt đều rất ngắn, việc phải ghi kèm độ dài cho từng loạt sẽ làm dung lượng sau mã hóa phình to hơn dữ liệu gốc.'),
    part('Ví dụ bằng số',
         '• Quy ước ví dụ: Với ảnh nhị phân, mỗi loạt được mã hóa bằng 9 bit gồm 1 bit giá trị (0 hoặc 1) và 8 bit biểu diễn độ dài loạt.\n'
         '• Trường hợp giảm kích thước: Dãy 64 bit 0 liên tiếp được mã hóa thành một cặp (0, 64) chỉ tốn 9 bit (giảm từ 64 bit xuống 9 bit).\n'
         '• Trường hợp làm dữ liệu nở: Nhưng dãy 00000 vốn chỉ có 5 bit lại cần 9 bit cho (0,5), nên tăng kích thước từ 5 bit lên 9 bit.')),
'jpeg-dct': answer('DCT và tính bảo toàn trong JPEG',6,'miền tần số|tập trung năng lượng|lượng tử hóa',
    part('Mục đích của DCT',
         '• Biến đổi Cosin rời rạc (DCT) chuyển khối ảnh 8×8 từ miền không gian sang miền tần số, khử tương quan giữa các điểm ảnh lân cận.\n'
         '• DCT tập trung phần lớn năng lượng của khối ảnh vào hệ số DC và một số ít hệ số AC tần số thấp, tạo điều kiện cho bước lượng tử hóa triệt tiêu các hệ số tần số cao về 0.'),
    part('Bước gây mất thông tin',
         '• Về mặt lý thuyết toán học, phép biến đổi DCT là phép biến đổi trực giao khả nghịch (có biến đổi ngược IDCT khôi phục nguyên vẹn) nên bản thân DCT không làm mất thông tin.\n'
         '• Bước lượng tử hóa (chia hệ số DCT cho bước lượng tử Q(u,v) rồi làm tròn về số nguyên) mới là bước không bảo toàn thông tin vì gộp nhiều giá trị thực khác nhau về cùng một mức nguyên.'),
    part('Trường hợp tính toán thực tế',
         '• Trong tính toán máy tính thực tế, do biểu diễn số thực dấu chấm động có độ chính xác hữu hạn, việc làm tròn số học khi nhân ma trận cosin của DCT/IDCT có thể sinh ra sai số tính toán rất nhỏ.\n'
         '• Cần phân biệt rõ: sai số dấu chấm động chỉ là sai số làm tròn số học của phần cứng/phần mềm, còn tổn thất chủ yếu có chủ đích của chuẩn JPEG nằm ở bước lượng tử hóa.')),
}

THEORY.update({
'laplace': answer('Phát hiện biên Laplace',5,'đạo hàm bậc hai|đổi dấu|nhiễu',
    part('Nguyên lý',
         '• Toán tử Laplace là toán tử đạo hàm bậc hai đẳng hướng, bằng tổng hai đạo hàm riêng bậc hai theo phương ngang và phương dọc.\n'
         '• Tại vùng chuyển tiếp biên, đạo hàm bậc nhất đạt cực trị nên đạo hàm bậc hai Laplace sẽ đi qua điểm không; đường biên được xác định tại các vị trí đáp ứng đổi dấu (zero-crossing) có độ chênh vượt ngưỡng.'),
    part('Hai mặt nạ thường dùng',
         '• Hai mặt nạ 3×3 thông dụng xấp xỉ Laplace cho 4 láng giềng (H₄) và 8 láng giềng (H₈) (nếu đảo dấu toàn bộ mặt nạ thì chỉ đảo dấu đáp ứng, vị trí đổi dấu không thay đổi):',
         r'H_4=\begin{bmatrix}0&-1&0\\-1&4&-1\\0&-1&0\end{bmatrix},\quad H_8=\begin{bmatrix}-1&-1&-1\\-1&8&-1\\-1&-1&-1\end{bmatrix}'),
    part('Từ đáp ứng đến ảnh biên',
         '• Ma trận sau khi nhân chập với mặt nạ Laplace mới chỉ là đáp ứng đạo hàm bậc hai có dấu, chưa phải là ảnh biên nhị phân.\n'
         '• Để thu được ảnh biên, cần kết hợp lọc làm trơn trước đó, rồi tìm các điểm đổi dấu qua 0 (zero-crossing) hoặc lấy trị tuyệt đối và phân ngưỡng theo quy ước của bài toán.'),
    part('Nhược điểm',
         '• Rất nhạy với nhiễu vì đạo hàm bậc hai khuếch đại các biến thiên tần số cao mạnh hơn đạo hàm bậc nhất.\n'
         '• Không cho biết thông tin về hướng của biên và dễ tạo hiệu ứng biên kép quanh một chuyển tiếp mức xám nếu chỉ lấy ngưỡng độ lớn đơn giản.')),
'smooth': answer('Làm trơn histogram trước khi tìm ngưỡng',5,'trung bình trượt|đỉnh giả|cửa sổ',
    part('Mục đích',
         '• Biểu đồ tần suất rời rạc của ảnh thực tế thường có dạng răng cưa với nhiều cực đại và cực tiểu cục bộ giả do nhiễu hoặc dao động thống kê.\n'
         '• Làm trơn histogram trước khi phân ngưỡng giúp khử các dao động nhỏ này, làm lộ rõ các đỉnh và thung lũng chính của phân bố mức xám.'),
    part('Công thức',
         '• Với cửa sổ trung bình trượt kích thước lẻ W, tần suất làm trơn tại mức g bằng trung bình cộng của W mức xám lân cận quanh g (ngoài biên mức xám quy ước h = 0, mẫu số vẫn chia cho W):',
         r'h_s(g)=\frac1W\sum_{j=-(W-1)/2}^{(W-1)/2}h(g-j)'),
    part('Ảnh hưởng của W',
         '• Độ rộng cửa sổ W càng lớn thì biểu đồ sau làm trơn càng phẳng và loại bỏ nhiễu mạnh hơn.\n'
         '• Tuy nhiên nếu chọn W quá lớn sẽ làm bẹt và gộp luôn các đỉnh thật gần nhau, xóa mất thung lũng phân cách hai lớp và làm lệch vị trí ngưỡng.')),
'otsu': answer('Otsu và đẳng điệu ISODATA',5,'phương sai giữa lớp|cực đại|trung bình hai lớp',
    part('Otsu: ý tưởng và các bước',
         '• Ý tưởng: Chọn ngưỡng tối ưu sao cho phương sai giữa hai lớp (đối tượng và nền) đạt giá trị cực đại.\n'
         '• Các bước: Lập biểu đồ tần suất chuẩn hóa p(i); duyệt qua mọi ngưỡng k tách ảnh thành hai lớp không rỗng C₁ = {0..k} và C₂ = {k+1..L−1}; tính xác suất tích lũy P₁(k), mômen tích lũy m(k) và phương sai giữa hai lớp σ_B²(k); chọn ngưỡng k* đạt cực đại σ_B²(k).'),
    part('Tiêu chuẩn Otsu',
         '• Gọi P₁(k) là xác suất lớp ≤ k, m(k) là mômen tích lũy đến mức k (chưa chia cho P₁) và m_G là mức xám trung bình toàn ảnh:',
         r'P_1(k)=\sum_{i=0}^k p(i),\quad m(k)=\sum_{i=0}^k i p(i),\quad \sigma_B^2(k)=\frac{[m_G P_1(k)-m(k)]^2}{P_1(k)[1-P_1(k)]}'),
    part('Trường hợp nhiều ngưỡng',
         '• Khi có nhiều mức xám cùng đạt giá trị phương sai cực đại, cần liệt kê đầy đủ tập các ngưỡng tối ưu đó.\n'
         '• Chỉ lấy trung bình cộng của các ngưỡng cực đại khi mức trung bình vẫn giữ nguyên phân hoạch tối ưu (đạt cùng giá trị cực đại); nếu các cực đại rời nhau và điểm giữa không tối ưu thì chọn một nghiệm trong tập cực đại kèm quy ước phá hòa.'),
    part('ISODATA: các bước và điều kiện dừng',
         '• Bước 1: Khởi tạo ngưỡng ban đầu t₀ (bắt buộc hai nhóm ≤ t₀ và > t₀ đều khác rỗng).\n'
         '• Bước 2: Chia histogram thành hai nhóm theo ngưỡng hiện tại t_n và tính mức xám trung bình có trọng số μ₁(t_n), μ₂(t_n) của từng nhóm.\n'
         '• Bước 3: Cập nhật ngưỡng mới t_{n+1} = (μ₁ + μ₂)/2 (làm tròn ở mỗi bước nếu đề yêu cầu) và lặp lại cho đến khi hội tụ t_{n+1} = t_n.',
         r't_{n+1}=\frac{\mu_1(t_n)+\mu_2(t_n)}2')),
'thresholds': answer('So sánh các thuật toán tìm ngưỡng',3,'Otsu|ISODATA|đối xứng nền|tam giác',
    part('Otsu',
         '• Nguyên lý: Tối đa hóa phương sai giữa hai lớp mức xám trên toàn miền ngưỡng.\n'
         '• Đặc điểm: Không cần tham số khởi tạo, luôn tìm được cực đại toàn cục; phù hợp nhất với biểu đồ hai đỉnh (bimodal).\n'
         '• Khi có nhiều ngưỡng cùng đạt cực đại: chỉ lấy trung bình nếu mức trung bình đó vẫn đạt cực đại, ngược lại chọn một nghiệm tối ưu theo quy tắc phá hòa.'),
    part('Đẳng điệu ISODATA',
         '• Nguyên lý: Lặp cập nhật ngưỡng bằng trung bình cộng của hai giá trị trung bình hai lớp μ₁ và μ₂.\n'
         '• Đặc điểm: Cần cho trước ngưỡng khởi tạo t₀, quy ước làm tròn và điều kiện dừng; phù hợp khi hai cụm mức xám tách biệt tương đối cân đối.'),
    part('Đối xứng nền',
         '• Nguyên lý: Tìm đỉnh nền cao nhất maxp và mức phân vị tích lũy a ứng với p%, rồi lấy đối xứng T = 2·maxp − a.\n'
         '• Đặc điểm: Cần cho trước tỷ lệ p% và quy ước chọn phân vị rời rạc; phù hợp khi ảnh có một đỉnh nền chiếm ưu thế áp đảo và phân bố nền đối xứng quanh đỉnh.'),
    part('Tam giác',
         '• Nguyên lý: Chọn mức xám có khoảng cách vuông góc lớn nhất tới đường thẳng nối đỉnh cao nhất với chân đuôi dài của histogram.\n'
         '• Đặc điểm: Không cần tham số khởi tạo hay tỷ lệ p%; phù hợp khi biểu đồ có một đỉnh trội lệch về một phía kèm đuôi dài che khuất đỉnh yếu của đối tượng.')),
'restoration': answer('Tăng cường, khôi phục và lọc nhiễu',3,'cảm nhận|mô hình suy giảm|miền không gian',
    part('Tăng cường và khôi phục',
         '• Tăng cường ảnh (Image Enhancement): Biến đổi ảnh để làm nổi bật chi tiết hoặc dễ quan sát hơn theo cảm nhận chủ quan của người xem (như đổi sáng, cân bằng histogram).\n'
         '• Khôi phục ảnh (Image Restoration): Ước lượng và tái tạo lại ảnh gốc theo tiêu chuẩn khách quan dựa trên mô hình toán học của quá trình suy giảm và nhiễu.'),
    part('Miền không gian và miền tần số',
         '• Xử lý trong miền không gian: Tác động trực tiếp lên giá trị các điểm ảnh hoặc cửa sổ lân cận trên lưới ảnh.\n'
         '• Xử lý trong miền tần số: Biến đổi ảnh sang miền tần số (như Fourier/DCT), lọc trên các hệ số tần số rồi biến đổi ngược về miền không gian.'),
    part('Trung bình số học và hình học',
         '• Trung bình số học: Thay tâm bằng tổng các điểm trong cửa sổ chia cho số phần tử; giúp làm trơn nhiễu Gaussian nhưng làm mờ biên.\n'
         '• Trung bình hình học: Lấy căn bậc mn của tích mn điểm trong cửa sổ; khử nhiễu Gaussian tương đương trung bình số học nhưng làm mất chi tiết ít hơn (nhược điểm: bằng 0 nếu trong cửa sổ có một điểm bằng 0).'),
    part('Trung bình điều hòa và phản điều hòa',
         '• Trung bình điều hòa: Khử tốt nhiễu muối (xung sáng) và nhiễu Gaussian, nhưng không xử lý được nhiễu tiêu (điểm bằng 0).\n'
         '• Trung bình phản điều hòa bậc Q: Khi Q > 0 giúp loại nhiễu tiêu (xung tối); khi Q < 0 giúp loại nhiễu muối (xung sáng); không thể khử đồng thời cả muối lẫn tiêu trong cùng một lần lọc.'),
    part('Trung vị, min và max',
         '• Lọc trung vị: Thay tâm bằng phần tử đứng giữa dãy sắp xếp trong cửa sổ; khử rất hiệu quả nhiễu muối tiêu (nhiễu xung hai cực) mà vẫn giữ biên sắc nét.\n'
         '• Lọc Min: Chọn giá trị nhỏ nhất trong cửa sổ để loại bỏ các điểm nhiễu sáng (nhiễu muối).\n'
         '• Lọc Max: Chọn giá trị lớn nhất trong cửa sổ để loại bỏ các điểm nhiễu tối (nhiễu tiêu).'),
    part('Điểm giữa và trung bình cắt tỉa',
         '• Lọc điểm giữa (Midpoint): Lấy trung bình cộng của max và min trong cửa sổ (max + min)/2; phù hợp nhất với nhiễu phân bố gọn như nhiễu Gaussian hoặc nhiễu đều.\n'
         '• Lọc trung bình cắt tỉa alpha (Alpha-trimmed mean): Sắp xếp cửa sổ, loại bỏ d/2 giá trị nhỏ nhất và d/2 giá trị lớn nhất rồi lấy trung bình cộng phần còn lại; hiệu quả cao khi ảnh bị hỗn hợp cả nhiễu muối tiêu lẫn nhiễu Gaussian.')),
'cmyk': answer('CMY, RGB và vai trò mực đen K',4,'phối màu trừ|phối màu cộng|mực đen',
    part('Khác nhau giữa CMY và RGB',
         '• RGB là mô hình phối màu cộng dùng ba ánh sáng cơ bản Đỏ, Lục, Lam cho các thiết bị phát sáng (màn hình, máy chiếu).\n'
         '• CMY là mô hình phối màu trừ dùng ba màu mực Cyan, Magenta, Yellow hấp thụ ánh sáng trắng trên bề mặt phản xạ (in ấn).\n'
         '• Ba màu C, M, Y lý tưởng lần lượt là phần bù của R, G, B.'),
    part('Vì sao thêm K',
         '• Trong thực tế, ba loại mực C, M, Y không tinh khiết lý tưởng nên khi trộn đều cả ba không tạo ra màu đen tuyền mà chỉ ra màu nâu sẫm/xám đục.\n'
         '• Bổ sung mực đen K (Key/Black) giúp tạo sắc đen sâu và sắc nét cho chữ/đường nét, tiết kiệm lượng mực màu đắt tiền và tránh làm giấy in bị ướt nhòe do chồng quá nhiều lớp mực.')),
'color-tf': answer('Nhận định về màu và halftone',4,'phối màu trừ|vector|cường độ trung bình',
    part('(a) Sai — CMY là phối màu trừ',
         '• Nhận định SAI: Hệ màu CMY hoạt động theo nguyên lý phối màu trừ (mực hấp thụ bớt các thành phần ánh sáng chiếu tới).\n'
         '• Hệ màu RGB mới là mô hình phối màu cộng (cộng các nguồn ánh sáng phát ra).'),
    part('(b) Sai — vector không vỡ hạt như raster',
         '• Nhận định SAI: Ảnh vector lưu đối tượng bằng công thức và tọa độ hình học nên khi phóng to sẽ được tính toán vẽ lại trơn tru.\n'
         '• Chỉ ảnh raster (lưu bằng lưới pixel cố định) mới bị lộ ô vuông và vỡ hạt khi phóng quá độ phân giải.'),
    part('(c) Đúng — mắt cảm nhận trung bình vùng nhỏ',
         '• Nhận định ĐÚNG: Khi nhìn từ khoảng cách đủ xa, mắt người có độ phân giải không gian hữu hạn nên không tách biệt từng chấm mực nhỏ.\n'
         '• Thị giác tích hợp diện tích chấm đen và nền trắng trong vùng lân cận để cảm nhận thành cường độ xám trung bình.'),
    part('(d) Sai — khuếch tán lỗi không giữ nguyên số mức xám',
         '• Nhận định SAI: Khuếch tán lỗi là kỹ thuật lượng tử hóa giảm số mức xám của ảnh (trong in đen trắng chỉ còn 2 mức là 0 và 255).\n'
         '• Kỹ thuật này chỉ truyền sai số sang điểm lân cận để bảo toàn độ sáng trung bình cục bộ, hoàn toàn không giữ nguyên số mức xám của ảnh gốc.')),
'lzw': answer('Nguyên lý LZW và so sánh với Huffman',6,'từ điển thích nghi|chuỗi lặp|đồng bộ',
    part('Ý tưởng cơ bản',
         '• LZW (Lempel–Ziv–Welch) là thuật toán nén không tổn thất dựa trên từ điển thích nghi được xây dựng động ngay trong quá trình quét dữ liệu.\n'
         '• Bộ mã hóa tìm chuỗi dài nhất w đã có trong từ điển, xuất mã của w, đồng thời thêm chuỗi mới w + c (với c là ký hiệu kế tiếp) vào mục từ điển mới.\n'
         '• Bộ giải mã khởi tạo cùng từ điển gốc và tự động tái tạo lại chính xác các mục từ điển mới theo luồng mã nhận được.'),
    part('Vấn đề và cách xử lý',
         '• Tràn từ điển: Khi dữ liệu dài, số mục từ điển tăng liên tục làm tốn bộ nhớ và tăng độ dài từ mã; xử lý bằng cách giới hạn kích thước từ điển tối đa, sau đó đóng băng từ điển hoặc phát mã xóa (CLEAR) để khởi tạo lại.\n'
         '• Nở dữ liệu trên ảnh nhỏ/ít lặp: Khi chuỗi quá ngắn hoặc ngẫu nhiên, từ mã dài hơn ký hiệu gốc khiến dữ liệu sau nén phình ra.\n'
         '• Đồng bộ giải mã: Hai phía mã hóa và giải mã phải thống nhất cùng từ điển gốc, quy tắc cấp mã và thời điểm thay đổi độ dài bit từ mã.'),
    part('So sánh với Huffman',
         '• LZW mã hóa các chuỗi ký hiệu độ dài thay đổi thành từ mã cố định (hoặc tăng theo bậc), không cần thống kê trước tần suất và không phải truyền bảng từ điển kèm theo.\n'
         '• Huffman tĩnh mã hóa từng ký hiệu/khối độc lập dựa trên xác suất xuất hiện, cần thống kê tần suất trước và bên nhận phải biết bảng mã/cây Huffman để giải mã.')),
'redundancy': answer('Dữ liệu, thông tin và dư thừa',6,'dư thừa mã hóa|tương quan|tâm lý thị giác',
    part('Dữ liệu và thông tin',
         '• Thông tin là nội dung, ý nghĩa cần truyền đạt; dữ liệu là phương tiện (số lượng bit, ký hiệu) dùng để biểu diễn lượng thông tin đó.\n'
         '• Cùng một lượng thông tin có thể được biểu diễn bằng nhiều lượng dữ liệu khác nhau; phần dữ liệu vượt quá mức cần thiết gọi là dư thừa dữ liệu.'),
    part('Tỷ lệ nén và dư thừa tương đối',
         '• Gọi n₁ là tổng số bit trước khi nén và n₂ là tổng số bit sau khi nén (tính trên cùng đơn vị).\n'
         '• Tỷ lệ nén CR cho biết dữ liệu giảm đi bao nhiêu lần; dư thừa tương đối RD cho biết tỷ lệ phần dữ liệu dư thừa đã được loại bỏ:',
         r'C_R=n_1/n_2,\quad R_D=1-1/C_R=1-n_2/n_1'),
    part('Ba kiểu dư thừa',
         '• Dư thừa mã hóa (Coding redundancy): Xảy ra khi dùng từ mã độ dài cố định chưa tối ưu theo xác suất xuất hiện của ký hiệu; khắc phục bằng mã hóa độ dài thay đổi như Huffman.\n'
         '• Dư thừa giữa các điểm ảnh (Interpixel redundancy): Do các pixel lân cận trong ảnh có tính tương quan không gian cao hoặc lặp lại; khai thác bằng RLC, LZW, DPCM hoặc biến đổi DCT.\n'
         '• Dư thừa tâm lý thị giác (Psychovisual redundancy): Là những chi tiết thông tin mà mắt người ít nhạy cảm (như thành phần tần số cao); loại bỏ bằng bước lượng tử hóa có tổn thất trong JPEG.')),
'huffman': answer('Mã hóa Huffman',6,'hai trọng số nhỏ nhất|tiền tố|khối',
    part('Nguyên lý và các bước',
         '• Nguyên lý: Gán từ mã nhị phân ngắn cho các ký hiệu có tần suất (xác suất) xuất hiện lớn và từ mã dài cho các ký hiệu ít xuất hiện.\n'
         '• Các bước: (1) Thống kê tần suất các ký hiệu; (2) Lặp lại việc ghép hai nút có tần suất nhỏ nhất thành nút cha mới mang tổng hai tần suất cho đến khi còn 1 nút gốc; (3) Gán nhánh 0 và 1 trên cây để đọc từ mã từ gốc xuống từng lá; (4) Thay mỗi ký hiệu bằng từ mã tương ứng.'),
    part('Giải mã tức thời',
         '• Mã Huffman là bộ mã tiền tố (prefix code): không có bất kỳ từ mã nào lại là phần đầu (tiền tố) của một từ mã khác.\n'
         '• Khi giải mã, bộ đọc duyệt từng bit từ trái sang phải theo nhánh cây từ gốc; hễ chạm tới nút lá là xác định duy nhất một ký hiệu và quay lại gốc ngay mà không cần ký tự phân cách.'),
    part('Vì sao chia khối ảnh nhị phân',
         '• Ảnh nhị phân chỉ có 2 mức {0, 1}; nếu mã hóa từng pixel đơn lẻ thì mỗi ký hiệu vẫn phải dùng tối thiểu 1 bit nên không thể nén được (L = 1 bit/pixel).\n'
         '• Khi gom thành các khối (ví dụ khối 2×2 gồm 16 mẫu khối 4 bit), tần suất xuất hiện của các mẫu khối sẽ chênh lệch mạnh (các khối đồng nhất 0000, 1111 xuất hiện nhiều hơn), giúp mã Huffman giảm số bit trung bình xuống dưới 4 bit/khối.'),
    part('Hai nhược điểm',
         '• Phải thống kê tần suất trước (quét dữ liệu hai lượt với Huffman tĩnh) và phải lưu trữ hoặc gửi kèm bảng mã/cây Huffman cho phía giải mã.\n'
         '• Vì các từ mã có độ dài biến đổi, chỉ cần 1 bit bị lỗi trên đường truyền sẽ làm lệch ranh giới tách từ mã, gây lan truyền lỗi và mất đồng bộ hàng loạt ký hiệu phía sau.')),
'compression': answer('Nén không tổn thất và có tổn thất',6,'phục hồi chính xác|lượng tử hóa|sai số',
    part('Nén không tổn thất',
         '• Khái niệm: Sau khi giải nén, ảnh khôi phục giống hệt ảnh gốc ban đầu tại mọi điểm ảnh (sai số bằng 0).\n'
         '• Phương pháp tiêu biểu: RLC, Huffman, LZW; tỷ lệ nén thông thường đạt mức vừa phải (khoảng 2 đến 10 lần theo tài liệu bài giảng); dùng cho ảnh y tế, bản vẽ kỹ thuật, tài liệu lưu trữ.'),
    part('Nén có tổn thất',
         '• Khái niệm: Chấp nhận loại bỏ vĩnh viễn một phần thông tin ít quan trọng đối với thị giác (thông qua bước lượng tử hóa) để đạt tỷ lệ nén rất cao.\n'
         '• Phương pháp tiêu biểu: Chuẩn JPEG biến đổi DCT kết hợp lượng tử hóa; phù hợp cho ảnh chụp tự nhiên, truyền phát đa phương tiện trên web.'),
    part('Tiêu chí đánh giá',
         '• Đánh giá chủ quan: Dựa trên quan sát trực tiếp của mắt người về độ sắc nét, mức độ giữ chi tiết và các hiện tượng méo dạng (như hiệu ứng khối blocking).\n'
         '• Đánh giá khách quan: Đo lường định lượng độ lệch giữa ảnh gốc f(x,y) và ảnh khôi phục f̂(x,y) bằng sai số căn quân phương (e_rms) và tỷ số tín hiệu trên nhiễu (SNR_ms).'),
    part('Hai công thức khách quan',
         '• Với ảnh kích thước M×N, sai số e_rms càng nhỏ và tỷ số SNR_ms càng lớn thì ảnh khôi phục càng sát ảnh gốc (theo công thức slide, tử số của SNR_ms là năng lượng ảnh khôi phục ∑ f̂²):',
         r'e_{rms}=\sqrt{\frac1{MN}\sum_{x,y}(\hat f(x,y)-f(x,y))^2},\quad SNR_{ms}=\frac{\sum_{x,y}\hat f(x,y)^2}{\sum_{x,y}(\hat f(x,y)-f(x,y))^2}')),
'coder': answer('Mô hình mã hóa ảnh',6,'mapper|quantizer|symbol encoder',
    part('Các khối chính',
         '• Hệ thống nén ảnh tổng quát gồm bộ mã hóa (Encoder) và bộ giải mã (Decoder).\n'
         '• Bộ mã hóa nguồn gồm 3 khối nối tiếp: Bộ ánh xạ/biến đổi (Mapper) → Bộ lượng tử hóa (Quantizer) → Bộ mã hóa ký hiệu (Symbol Encoder).'),
    part('Chức năng từng khối',
         '• Mapper (Bộ ánh xạ): Biến đổi dữ liệu ảnh sang miền biểu diễn khác (như DCT, DPCM hoặc RLC) để giảm dư thừa tương quan giữa các điểm ảnh; bước này thường khả nghịch.\n'
         '• Quantizer (Bộ lượng tử hóa): Làm tròn và giảm số mức biểu diễn của đầu ra Mapper để loại bỏ dư thừa tâm lý thị giác.\n'
         '• Symbol Encoder (Bộ mã hóa ký hiệu): Gán từ mã nhị phân tối ưu (như mã Huffman) cho các ký hiệu đã lượng tử hóa để giảm dư thừa mã hóa.'),
    part('Phần không khôi phục chính xác',
         '• Khối lượng tử hóa (Quantizer) là khối duy nhất gây mất thông tin không thể đảo ngược vì ánh xạ nhiều giá trị khác nhau về cùng một mức lượng tử.\n'
         '• Do đó ở phía giải mã chỉ có hai khối là Giải mã ký hiệu (Symbol Decoder) và Ánh xạ ngược (Inverse Mapper), không có khối đảo ngược hoàn toàn phép lượng tử hóa.')),
'jpeg': answer('Quy trình JPEG ảnh xám',6,'8×8|zig-zag|DPCM|RLE',
    part('Các bước nén',
         '• Bước 1: Chia ảnh xám thành các khối không chồng lấn kích thước 8×8 (và dịch mức xám nếu chuẩn yêu cầu).\n'
         '• Bước 2: Biến đổi DCT thuận 2 chiều cho từng khối 8×8 để thu được 64 hệ số tần số T(u,v).\n'
         '• Bước 3: Lượng tử hóa từng hệ số bằng bảng bước lượng tử Q(u,v): T′(u,v) = round(T(u,v)/Q(u,v)).\n'
         '• Bước 4: Quét chéo zig-zag ma trận 8×8 thành vector 1×64; mã hóa hệ số DC bằng vi sai DPCM, 63 hệ số AC bằng RLE rồi mã hóa entropy (Huffman).'),
    part('Lý do dùng khối 8×8',
         '• Kích thước 8×8 đủ nhỏ để các điểm ảnh trong khối có độ tương quan không gian cao và giảm độ phức tạp tính toán của phép biến đổi DCT.\n'
         '• Đồng thời 8×8 cũng đủ lớn để DCT tập trung năng lượng hiệu quả (tuy nhiên việc xử lý độc lập từng khối 8×8 sẽ gây hiệu ứng ô vuông blocking khi nén ở tỷ lệ quá cao).'),
    part('Quét zig-zag',
         '• Quét zig-zag sắp xếp 64 hệ số của khối 8×8 theo thứ tự tần số tăng dần từ góc trên–trái (0,0) xuống góc dưới–phải (7,7).\n'
         '• Vì các hệ số tần số cao sau lượng tử hóa hầu hết bằng 0, quét zig-zag gom các số 0 này thành những chuỗi 0 liên tiếp dài ở cuối vector để nén RLE và kết thúc sớm bằng mã EOB (0,0).'),
    part('DC dùng DPCM, AC dùng RLE',
         '• Hệ số DC đại diện cho độ sáng trung bình của cả khối 8×8; giữa các khối kề nhau độ sáng trung bình rất gần nhau nên mã hóa hiệu DPCM (d_i = DC_i − DC_{i−1}) giúp giảm nhỏ biên độ giá trị cần truyền.\n'
         '• 63 hệ số AC sau lượng tử hóa có đặc trưng chứa rất nhiều giá trị 0 nằm xen kẽ và kéo dài ở cuối, nên dùng mã hóa loạt dài RLE theo cặp (số lượng số 0 đứng trước, giá trị khác 0) đạt hiệu quả nén cao nhất.')),
'compression-tf': answer('Nhận định về nén ảnh',6,'entropy|từ điển|lượng tử hóa',
    part('(a) Sai — không luôn bằng entropy',
         '• Nhận định SAI: Độ dài từ mã trung bình L của mã Huffman nhị phân chỉ thỏa mãn bất đẳng thức H ≤ L < H + 1.\n'
         '• L chỉ bằng đúng entropy H khi xác suất của mọi ký hiệu nguồn đều có dạng lũy thừa nguyên âm của 2 (p_i = 2^{−k_i}).'),
    part('(b) Sai — LZW tự tái tạo từ điển',
         '• Nhận định SAI: Trong thuật toán LZW, hai phía chỉ cần thống nhất bộ từ điển cơ sở ban đầu.\n'
         '• Phía giải mã tự động xây dựng lại toàn bộ các mục từ điển mở rộng ngay từ chuỗi từ mã nhận được mà không cần bên gửi truyền bảng từ điển đi kèm.'),
    part('(c) Sai về mặt lý thuyết — DCT khả nghịch',
         '• Nhận định SAI về mặt lý thuyết: Phép biến đổi DCT là phép biến đổi trực giao có phép biến đổi ngược chính xác nên tự nó không loại bỏ thông tin.\n'
         '• Bước gây mất thông tin chủ yếu trong JPEG là bước lượng tử hóa các hệ số DCT (tính toán DCT thực tế chỉ có sai số làm tròn dấu chấm động rất nhỏ).'),
    part('(d) Đúng trong ngữ cảnh đang xét',
         '• Nhận định ĐÚNG: DCT tương đương với việc mở rộng ảnh đối xứng chẵn nên giảm hiện tượng gián đoạn ở biên khối tốt hơn mở rộng tuần hoàn của DFT.\n'
         '• Tuy nhiên, vì JPEG lượng tử hóa thô từng khối 8×8 hoàn toàn độc lập với nhau, khi nén mạnh vẫn xuất hiện sự chênh lệch mức xám ở ranh giới giữa các khối (hiệu ứng blocking).'),
    part('(e) Đúng với bảng lượng tử JPEG thường dùng',
         '• Nhận định ĐÚNG: Mắt người nhạy cảm với sự thay đổi độ sáng tần số thấp hơn là các chi tiết biến thiên tần số cao.\n'
         '• Do đó bảng lượng tử chuẩn của JPEG thiết kế các bước lượng tử Q(u,v) ở vùng tần số cao lớn hơn nhiều so với vùng tần số thấp để ép phần lớn hệ số cao tần về 0.')),
'morphology': answer('Hình thái học, phần tử cấu trúc, fit và hit',7,'hình dạng|phần tử cấu trúc|fit|hit',
    part('Hình thái học và SE',
         '• Xử lý ảnh hình thái học tập trung phân tích và biến đổi hình dạng, cấu trúc hình học của đối tượng (thường áp dụng trên ảnh nhị phân sau phân vùng để lọc nhiễu, tách biên, lấp lỗ, trích thành phần liên thông).\n'
         '• Phần tử cấu trúc (Structuring Element — SE) là một mặt nạ mẫu kích thước nhỏ có hình dạng xác định, gồm các ô hoạt động (giá trị 1) và một điểm gốc tọa độ (thường đặt tại tâm) dùng để trượt và dò cấu trúc trên ảnh.'),
    part('Fit và hit',
         '• Điều kiện Fit (vừa khớp): Khi đặt gốc của SE tại điểm p trên ảnh, SE được gọi là fit với đối tượng nếu TẤT CẢ các ô có giá trị 1 của SE đều trùng với điểm ảnh có giá trị 1.\n'
         '• Điều kiện Hit (chạm): SE được gọi là hit đối tượng tại điểm p nếu có ÍT NHẤT MỘT ô có giá trị 1 của SE trùng với điểm ảnh có giá trị 1.'),
    part('Quan hệ giữa fit và hit',
         '• Với mọi phần tử cấu trúc SE khác rỗng (có ít nhất một ô bằng 1): nếu SE đã thỏa điều kiện Fit tại p thì chắc chắn thỏa điều kiện Hit tại p (Fit ⇒ Hit).\n'
         '• Chiều ngược lại không đúng (Hit ⇏ Fit): SE có thể chạm đối tượng tại một vài ô nhưng các ô 1 còn lại của SE vẫn rơi vào vùng nền 0.')),
'erode-dilate': answer('Co và giãn ảnh nhị phân',7,'fit|hit|gốc SE|phản xạ',
    part('Công thức theo quy ước fit/hit của bộ bài',
         '• Gọi B là tập hợp các độ lệch tọa độ có giá trị 1 trong phần tử cấu trúc SE tính từ tâm.\n'
         '• Phép co (Erosion) giữ điểm p bằng 1 khi SE thỏa mãn điều kiện Fit tại p (phép AND trên toàn bộ B); phép giãn (Dilation) theo quy ước dò Hit trực tiếp bằng B gán p bằng 1 khi SE thỏa mãn điều kiện Hit tại p (phép OR trên B):',
         r'g_{co}(p)=\bigwedge_{b\in B}f(p+b),\quad g_{hit}(p)=\bigvee_{b\in B}f(p+b)'),
    part('Phân biệt với giãn tập hợp chuẩn',
         '• Định nghĩa phép giãn tập hợp chuẩn A ⊕ B dùng phép dịch f(p − b), tương đương với việc lấy đối xứng (phản xạ) phần tử cấu trúc B qua gốc tọa độ thành B̂ trước khi dò điều kiện Hit.\n'
         '• Nếu SE đối xứng qua tâm (B̂ = B) thì hai cách hoàn toàn trùng nhau; nếu SE bất đối xứng thì kết quả giãn chuẩn và dò Hit trực tiếp bằng B sẽ khác nhau (ngoài biên ảnh quy ước bằng 0):',
         r'g_{std}(p)=\bigvee_{b\in B}f(p-b)'),
    part('Tác dụng và ứng dụng',
         '• Phép co (Erosion): Làm co nhỏ kích thước đối tượng, xóa các điểm nhiễu trắng nhỏ lẻ, cắt đứt các cầu nối mảnh và dùng để trích biên trong.\n'
         '• Phép giãn (Dilation): Làm phình to đối tượng, lấp các lỗ thủng và khe nứt nhỏ, hàn gắn các đoạn đứt gãy gần nhau và làm bước lan trong thuật toán làm đầy vùng.'),
    part('Ảnh hưởng của SE',
         '• Kích thước SE càng lớn thì mức độ bào mòn (khi co) hoặc mở rộng (khi giãn) càng mạnh.\n'
         '• Hình dạng, hướng của SE và vị trí đặt gốc tọa độ quyết định trực tiếp hướng co/giãn và loại cấu trúc hình học nào bị xóa hoặc được nối liền.')),
'open-close': answer('Phép mở và phép đóng',7,'co rồi giãn|giãn rồi co|bao hàm',
    part('Định nghĩa',
         '• Phép mở (Opening) A ∘ B là thực hiện phép co ảnh A bằng phần tử cấu trúc B trước, sau đó lấy kết quả đem giãn với cùng phần tử cấu trúc B.\n'
         '• Phép đóng (Closing) A • B là thực hiện phép giãn ảnh A bằng B trước, sau đó lấy kết quả đem co lại với cùng phần tử cấu trúc B:',
         r'A\circ B=(A\ominus B)\oplus B,\quad A\bullet B=(A\oplus B)\ominus B'),
    part('Tác dụng',
         '• Phép mở: Làm trơn đường bao đối tượng từ phía ngoài, cắt đứt các eo/cầu nối hẹp và xóa bỏ toàn bộ các chi tiết nhô hoặc hạt nhiễu nhỏ hơn kích thước SE.\n'
         '• Phép đóng: Làm trơn đường bao từ phía trong, bắc cầu nối liền các khe hẹp, hàn các vết đứt nhỏ và lấp đầy các lỗ thủng nhỏ hơn SE.'),
    part('Vì sao mở không phục hồi ảnh gốc',
         '• Phép co và phép giãn không phải là hai phép toán ngược của nhau trên mọi cấu trúc ảnh.\n'
         '• Khi bước co đầu tiên đã xóa hoàn toàn một chi tiết nhỏ hơn SE (biến vùng đó thành toàn 0), bước giãn kế tiếp không còn điểm hạt giống nào tại đó để khôi phục lại chi tiết đã mất.'),
    part('Bao hàm và lũy đẳng',
         '• Tính bao hàm: Phép mở là phép thu hẹp tập hợp (A ∘ B ⊆ A), còn phép đóng là phép mở rộng tập hợp (A ⊆ A • B).\n'
         '• Tính lũy đẳng (Idempotence): Khi đã mở (hoặc đóng) ảnh một lần với SE B, việc tiếp tục áp dụng phép mở (hoặc đóng) thêm nhiều lần nữa với cùng SE B sẽ không làm thay đổi kết quả:',
         r'A\circ B\subseteq A\subseteq A\bullet B,\quad (A\circ B)\circ B=A\circ B,\quad (A\bullet B)\bullet B=A\bullet B')),
'clean': answer('Làm sạch ảnh nhị phân bằng mở và đóng',7,'mở|đóng|kích thước SE',
    part('Cách xử lý muối và tiêu',
         '• Dùng phép mở (A ∘ B) để xóa các chấm nhiễu trắng lẻ loi nằm trên nền đen (nhiễu muối bên ngoài đối tượng).\n'
         '• Dùng phép đóng (A • B) để lấp kín các lỗ thủng đen nhỏ nằm bên trong vùng đối tượng trắng (nhiễu tiêu bên trong đối tượng).\n'
         '• Kết hợp nối tiếp phép mở và phép đóng (lọc mở–đóng hoặc đóng–mở) để làm sạch đồng thời cả hai loại nhiễu.'),
    part('Chọn SE và thứ tự',
         '• Kích thước SE phải lớn hơn kích thước hạt nhiễu/lỗ thủng cần xóa, nhưng phải nhỏ hơn các chi tiết cấu trúc thật của đối tượng cần giữ lại (SE quá lớn sẽ xóa mất đối tượng hoặc làm dính các vật thể rời nhau).\n'
         '• Phép mở và phép đóng không có tính giao hoán nên đổi thứ tự (mở trước đóng sau so với đóng trước mở sau) có thể cho kết quả khác nhau; nếu nền có nhiều chấm nhiễu muối thì nên mở trước rồi đóng sau để tránh bước giãn của phép đóng kết dính các hạt nhiễu thành cụm lớn.')),
'boundary': answer('Tách biên bằng hình thái và MATLAB',7,'ảnh gốc trừ ảnh co|độ dày biên|đệm 0',
    part('Công thức và ý nghĩa',
         '• Phép co A ⊖ B bóc đi lớp điểm ảnh ngoài cùng của đối tượng A, chỉ giữ lại phần lõi bên trong.\n'
         '• Lấy hiệu tập hợp của ảnh gốc A trừ đi ảnh co A ⊖ B (tương đương giao A với phần bù của A ⊖ B) sẽ giữ lại đúng lớp vỏ biên trong β(A) của đối tượng:',
         r'\beta(A)=A\setminus(A\ominus B)=A\cap(A\ominus B)^c'),
    part('Ảnh hưởng của SE',
         '• Kích thước SE càng lớn thì lớp vỏ bị bào mòn khi co càng sâu, làm đường biên β(A) thu được càng dày.\n'
         '• Hình dạng của SE quyết định tính liên thông của biên: SE vuông 3×3 (8 láng giềng) tạo đường biên dày hơn và khép kín 4-liên thông ở các góc, trong khi SE chữ thập (4 láng giềng) tạo biên mảnh hơn (8-liên thông).'),
    part('Các lệnh MATLAB',
         '• Để khớp với quy ước ngoài khung ảnh bằng 0 của bài tập, ta đệm thêm một viền 0 quanh ảnh trước khi gọi hàm co `imerode`, sau đó cắt lại kích thước gốc và lấy `A & ~E`:',
         blocks=[dict(type='code',language='MATLAB',code="A = logical(A);\nB = strel('square', 3);\nAp = padarray(A, [1 1], 0, 'both');\nEp = imerode(Ap, B);\nE = Ep(2:end-1, 2:end-1);\nbeta = A & ~E;")])),
'fill': answer('Thuật toán làm đầy vùng',7,'hạt giống|giao phần bù|ổn định',
    part('Khởi tạo và công thức',
         '• Gọi A là ảnh chứa đường biên khép kín của đối tượng, Aᶜ là phần bù của A (các điểm không phải biên).\n'
         '• Khởi tạo tập X₀ chỉ gồm điểm hạt giống nằm bên trong vùng kín; ở mỗi bước lặp k, giãn tập X_{k−1} bằng phần tử cấu trúc B rồi lấy giao với Aᶜ:',
         r'X_k=(X_{k-1}\oplus B)\cap A^c'),
    part('Điều kiện dừng và kết quả',
         '• Quá trình lặp dừng lại ở bước k khi tập điểm không còn mở rộng thêm: X_k = X_{k−1}.\n'
         '• Khi dừng, hợp tập vùng trong X_k với đường biên A ban đầu để thu được đối tượng đã tô đầy hoàn chỉnh:',
         r'X_k=X_{k-1}\ \Rightarrow\ A_{filled}=A\cup X_k'),
    part('Vì sao phải giao với Aᶜ',
         '• Phép giãn không điều kiện sẽ làm hạt giống lan tỏa mãi ra toàn bộ khung ảnh.\n'
         '• Phép giao với phần bù Aᶜ đóng vai trò bức tường chắn: loại bỏ mọi điểm chạm vào đường biên A sau mỗi lần giãn, ép vết lan chỉ được phép phát triển trong lòng vùng kín.'),
    part('Chọn SE và hạn chế',
         '• Phải chọn SE chữ thập (lan 4 hướng ngang–dọc) khi đường biên A chỉ liên thông 8 (tiếp xúc chéo ở góc); nếu dùng SE vuông 3×3 (lan 8 hướng), vết lan sẽ lọt qua khe chéo ở góc biên để tràn ra nền ngoài.\n'
         '• Hạn chế: Thuật toán đòi hỏi phải biết trước tọa độ hạt giống nằm đúng bên trong từng vùng cần tô và đường biên bao quanh phải hoàn toàn khép kín.')),
'component': answer('Trích xuất thành phần liên thông',7,'giao A|4 hướng|8 hướng',
    part('Công thức và điều kiện dừng',
         '• Chọn điểm hạt giống ban đầu X₀ là một điểm ảnh thuộc đối tượng A (X₀ ⊆ A).\n'
         '• Lặp lại phép giãn X_{k−1} bằng SE B rồi lấy giao trực tiếp với chính ảnh đối tượng A cho tới khi hội tụ X_k = X_{k−1}:',
         r'X_k=(X_{k-1}\oplus B)\cap A'),
    part('So sánh với làm đầy vùng',
         '• Giống nhau: Cả hai đều xuất phát từ điểm hạt giống X₀, lặp lại phép giãn có điều kiện với SE B và dừng khi X_k = X_{k−1}.\n'
         '• Khác nhau: Trích thành phần liên thông lấy giao với chính tập đối tượng A (để chỉ lan trên các điểm bằng 1 của đối tượng), trong khi làm đầy vùng lấy giao với phần bù Aᶜ (để lan trong lỗ rỗng mức 0 rồi cuối cùng mới hợp với biên A).'),
    part('SE và ứng dụng',
         '• Dùng SE chữ thập 3×3 khi xét thành phần liên thông 4 (chỉ nối ngang–dọc); dùng SE vuông 3×3 khi xét thành phần liên thông 8 (cho phép nối cả theo đường chéo).\n'
         '• Ứng dụng: Dùng để tách riêng từng vật thể trong ảnh nhị phân, đếm số lượng đối tượng, đo diện tích hoặc phân tích hình dạng từng vật thể.')),
'morph-tf': answer('Nhận định về hình thái học',7,'phản xạ SE|lũy đẳng|đối ngẫu',
    part('(a) Sai — co và giãn không luôn đảo ngược',
         '• Nhận định SAI: Phép co có thể xóa sạch các đối tượng hoặc chi tiết nhỏ hơn phần tử cấu trúc SE.\n'
         '• Phép giãn thực hiện ngay sau đó (tức phép mở A ∘ B) không thể tái tạo lại các chi tiết đã bị xóa mất hoàn toàn ở bước co.'),
    part('(b) Đúng khi gốc SE là điểm 1',
         '• Nhận định ĐÚNG: Khi gốc tọa độ của SE có giá trị bằng 1, điều kiện Fit của phép co bắt buộc điểm tâm phải thuộc A nên A ⊖ B ⊆ A.\n'
         '• Tương tự, tại mọi điểm thuộc A phép giãn chuẩn luôn chứa chính điểm gốc đó nên A ⊆ A ⊕ B:',
         r'A\ominus B\subseteq A\subseteq A\oplus B'),
    part('(c) Sai — mở có tính lũy đẳng',
         '• Nhận định SAI: Phép mở hình thái học có tính chất lũy đẳng (idempotent): (A ∘ B) ∘ B = A ∘ B.\n'
         '• Sau khi mở lần thứ nhất, mọi cấu trúc còn lại đều đã chứa lọt SE B nên mở tiếp lần thứ hai với cùng SE B vẫn cho kết quả giữ nguyên.'),
    part('(d) Đúng — đóng có thể nối khe hẹp',
         '• Nhận định ĐÚNG: Trong phép đóng A • B = (A ⊕ B) ⊖ B, bước giãn đầu tiên làm hai bờ của khe hẹp phình ra và chạm nhau.\n'
         '• Khi hai bờ đã nối liền thành khối đủ rộng, bước co kế tiếp không tách chúng ra lại nữa nên khe hẹp được lấp kín.'),
    part('(e) Sai — cần phân biệt B và B phản xạ',
         '• Nhận định SAI: Dò Hit trực tiếp bằng B tính theo công thức ∨ f(p + b), trong khi định nghĩa giãn tập hợp chuẩn dùng ∨ f(p − b), tức dò Hit bằng phần tử cấu trúc phản xạ B̂.\n'
         '• Khi phần tử cấu trúc B không đối xứng qua gốc tọa độ (B̂ ≠ B), hai cách tính này cho hai ma trận kết quả khác nhau.'),
    part('(f) Đúng — đối ngẫu co và giãn',
         '• Nhận định ĐÚNG: Phép co và phép giãn có tính chất đối ngẫu qua phép lấy phần bù.\n'
         '• Co đối tượng A bằng B hoàn toàn tương đương với việc lấy phần bù của phép giãn nền Aᶜ bằng phần tử cấu trúc phản xạ B̂:',
         r'(A\ominus B)^c=A^c\oplus\hat B'),
    part('(g) Đúng với SE lan chuẩn trên miền ảnh đang xét',
         '• Nhận định ĐÚNG: Nếu bỏ phép giao với Aᶜ, công thức lặp trở thành phép giãn tự do X_k = X_{k−1} ⊕ B.\n'
         '• Với SE chữ thập hoặc vuông 3×3 có tâm bằng 1, hạt giống sẽ lan xuyên qua đường biên A và sau hữu hạn bước sẽ phủ kín toàn bộ miền khung ảnh liên thông.')),
})

# Complete responses to the additional clauses of individual source questions.
POINT_TRANSFORMS=part('Ba biến đổi mức xám cơ bản',
    '• Âm bản (Negative) s = L − 1 − r: đảo ngược mức sáng–tối, giúp làm rõ chi tiết sáng nằm trên nền tối.\n'
    '• Logarithm s = c·ln(1 + r): mở rộng dải mức xám tối và nén dải mức xám sáng.\n'
    '• Lũy thừa (hiệu chỉnh gamma) s = c·r^γ: với dữ liệu chuẩn hóa trong [0, 1], khi γ < 1 làm tăng sáng vùng tối, khi γ > 1 làm ảnh tối đi (c là hằng số tỷ lệ).',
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
