"""Teaching presentation: explicit source subparts and local symbol/method notes.

Numerical tables and matrices come from exercises/calculations, not a second answer key.
"""
from copy import deepcopy
import math


GUIDES={
 'hist':('g ∈ {0, …, L−1} là mức xám; h(g) là số điểm ảnh có mức xám g; N là tổng số điểm ảnh của ảnh I.',
         'Đếm số lần xuất hiện của từng mức xám g trong ma trận ảnh I để lập bảng ngang h(g), kiểm tra ∑ h(g) = N.'),
 'transform':('g là mức xám gốc; s = f(g) là mức xám sau biến đổi; h(g) và h′(s) là tần suất trước và sau biến đổi.',
              'Tính giá trị mới s = f(g) cho từng mức xám g rồi cộng tần suất h(g) của mọi mức cũ có cùng giá trị s.'),
 'smooth':('h(g) là tần suất gốc; h_s(g) là tần suất sau làm trơn; W là độ rộng cửa sổ (số lẻ); ngoài miền mức xám lấy h(k) = 0.',
           'Đặt cửa sổ rộng W tâm tại g, cộng W tần suất lân cận trong cửa sổ rồi chia đều cho W đối với từng mức g.'),
 'equal':('h(i) là tần suất mức i; t(g) là tần suất tích lũy đến mức g; N là cỡ ảnh; L là số mức xám; TB = N/L là tần suất trung bình mỗi mức.',
          'Tính tích lũy t(g) = ∑_{i≤g} h(i), thay vào công thức tìm mức xám mới cho từng g rồi ánh xạ lại ma trận ảnh và lập h′(g).'),
 'ideal':('h′(g), h′(g′) là tần suất của hai mức xám bất kỳ sau cân bằng; N là tổng điểm ảnh; L là số mức xám; TB = N/L.',
          'So sánh tần suất các mức xám sau cân bằng h′(g): ảnh chỉ đạt cân bằng lý tưởng khi mọi mức từ 0 đến L−1 đều có đúng TB điểm ảnh.'),
 'diffuse':('I_{rc} là mức xám gốc; e_{r,c−1} là sai số truyền từ điểm liền trước cùng hàng; u_{rc} là mức xám sau bù sai số; θ là ngưỡng; b_{rc} ∈ {0, 255} là đầu ra; e_{rc} là sai số truyền tiếp.',
            'Đặt sai số đầu mỗi hàng e_{r,0} = 0. Tại mỗi điểm ảnh từ trái sang phải, tính u = I − e_{trước}, so sánh u với θ để gán b ∈ {0, 255} rồi tính e_{mới} = b − u truyền sang điểm kế tiếp.'),
 'huff-prob':('n_i là số lần xuất hiện mẫu khối thứ i; N_b là tổng số khối 2×2 của ảnh; p_i = n_i / N_b là xác suất của mẫu khối i.',
              'Chia ảnh thành các khối 2×2 không chồng lấn, đọc từng khối từ trái sang phải, trên xuống dưới để đếm tần suất n_i và tính p_i = n_i / N_b.'),
 'huff-tree':('w_trái, w_phải là tần suất (trọng số) của hai nút con; w_cha là trọng số nút cha mới tạo thành sau khi ghép.',
              'Lặp lại việc ghép hai nút có tần suất nhỏ nhất thành nút cha mới cho tới khi thành một gốc duy nhất; gán nhánh trái = 0, nhánh phải = 1 để đọc từ mã cho từng khối.'),
 'huff-rate':('n₁, n₂ là tổng số bit trước và sau mã hóa; n_i và ℓ_i là tần suất và độ dài từ mã khối i; N_b là tổng số khối; CR là tỷ lệ nén; RD là dư thừa tương đối; H là entropy; L là độ dài mã trung bình; η là hiệu suất.',
              'Tính n₂ = ∑ n_i ℓ_i, suy ra tỷ lệ nén CR = n₁/n₂ và dư thừa RD = 1 − n₂/n₁; tính L = n₂/N_b và entropy H = −∑ p_i log₂ p_i (cùng đơn vị bit/khối) để suy ra hiệu suất η = H/L.'),
 'morph':('X (hoặc A) là ảnh nhị phân; B là tập các độ lệch có giá trị 1 trong phần tử cấu trúc tính từ tâm; E là ảnh co; D là ảnh giãn; ∧ là phép AND (Fit), ∨ là phép OR (Hit).',
          'Đặt tâm B tại điểm p = (r,c): phép co gán 1 khi mọi ô 1 của B đều trùng điểm 1 của ảnh (Fit); phép giãn gán 1 khi có ít nhất một ô 1 của B trùng điểm 1 của ảnh (Hit); ngoài khung ảnh lấy bằng 0.'),
 'edge':('I là ảnh đầu vào; (r,c) là tọa độ tâm mặt nạ; i, j ∈ {−1, 0, 1} là độ lệch hàng/cột; H_x, H_y, H_z là mặt nạ 3×3; G_x, G_y, I₂ là các đáp ứng nhân chập.',
         'Đặt tâm mặt nạ 3×3 tại từng điểm ảnh (r,c) (ngoài biên ảnh đệm 0), nhân từng điểm ảnh trong cửa sổ với trọng số cùng vị trí của mặt nạ rồi cộng 9 tích lại.'),
 'otsu':('h(i) là tần suất mức i; N là tổng số điểm ảnh; t(g) và m(g) là số điểm ảnh và trung bình mức xám của lớp ≤ g; μ = m(G−1) là trung bình toàn ảnh; f(g) là hàm tiêu chuẩn phương sai giữa hai lớp.',
         'Tính tổng N và trung bình toàn ảnh μ; với từng mức g ∈ {0, …, G−2} tính tích lũy t(g), trung bình lớp m(g) và tiêu chuẩn f(g), sau đó chọn ngưỡng θ làm f(g) đạt cực đại.'),
 'iso':('h(g) là tần suất mức xám g; t là ngưỡng phân chia hiện tại; μ₁(t) và μ₂(t) là trung bình mức xám có trọng số của hai nhóm g ≤ t và g > t; t_{n+1} là ngưỡng cập nhật.',
        'Ở mỗi bước lặp, chia các mức xám thành hai nhóm g ≤ t và g > t, tính trung bình có trọng số μ₁, μ₂ của từng nhóm rồi cập nhật ngưỡng mới t_{n+1} = (μ₁ + μ₂)/2 cho đến khi hội tụ.'),
 'background':('N là tổng số điểm ảnh; h(g) là tần suất mức g; maxp là mức xám tại đỉnh nền (h(g) lớn nhất); t(a) là tần suất tích lũy đến mức a; T là ngưỡng đối xứng nền.',
               'Tìm đỉnh nền maxp, tính ngưỡng số điểm ảnh p%·N và cộng dồn t(g) để xác định mức phân vị a theo quy ước của đề, từ đó suy ra ngưỡng đối xứng T = 2·maxp − a.'),
 'triangle':('(g, h(g)) là tọa độ điểm trên biểu đồ tần suất; A, B, C là hệ số phương trình đường thẳng Δ nối đỉnh cao nhất với chân đuôi dài; d(g) là khoảng cách vuông góc từ (g, h(g)) tới Δ.',
             'Viết phương trình đường thẳng Δ: A·g + B·h + C = 0 qua đỉnh và điểm cuối đuôi dài, tính khoảng cách vuông góc d(g) cho từng mức g giữa hai đầu mút rồi chọn ngưỡng T có d(g) lớn nhất.'),
 'lzw-encode':('D là từ điển ánh xạ chuỗi ký hiệu sang mã số; w là chuỗi đang tích lũy; c là ký hiệu kế tiếp vừa đọc; wc là chuỗi nối w với c; next là mã số từ điển mới tiếp theo.',
               'Đọc lần lượt từng ký hiệu c: nếu chuỗi nối wc đã có trong từ điển D thì gán w = wc; nếu chưa có thì xuất mã D[w], thêm mục mới D[wc] = next vào từ điển rồi đặt lại w = c.'),
 'lzw-decode':('D là từ điển phía giải mã; w là chuỗi vừa giải mã ở bước ngay trước; entry là chuỗi giải mã của mã hiện tại; first(entry) là ký hiệu đầu tiên của entry; next là mã số mục từ điển mới.',
               'Tra mã đầu tiên trong từ điển gốc để xuất w. Với mỗi mã tiếp theo, tra chuỗi entry (nếu mã bằng đúng next chưa có thì lấy entry = w + first(w)), xuất entry, thêm mục mới D[next] = w + first(entry) rồi cập nhật w = entry.'),
 'rate':('n₁ là tổng số bit dữ liệu trước khi mã hóa; n₂ là tổng số bit sau khi mã hóa; CR = n₁ / n₂ là tỷ lệ nén; M, N là kích thước ảnh; b_pixel và b_mã là số bit cho mỗi điểm ảnh và mỗi từ mã.',
         'Tính dung lượng gốc n₁ và dung lượng sau mã hóa n₂ theo cùng đơn vị (bit hoặc ký tự), sau đó lấy tỷ số CR = n₁ / n₂ (CR > 1 là nén giảm dung lượng, CR < 1 là dữ liệu nở ra).'),
 'point':('r ∈ [0, 255] là mức xám điểm ảnh đầu vào; s ∈ [0, 255] là mức xám đầu ra sau biến đổi; γ là số mũ gamma; ln là logarithm tự nhiên.',
          'Thay trực tiếp mức xám gốc r của từng điểm ảnh trên ma trận I vào hàm biến đổi s = f(r), làm tròn về số nguyên gần nhất và giới hạn kết quả trong đoạn [0, 255].'),
 'weighted':('I là ảnh đầu vào; (r,c) là tọa độ tâm cửa sổ 3×3; w(i,j) là trọng số mặt nạ lọc tại độ lệch (i,j); g_TB và g_TS là giá trị điểm ảnh sau lọc trung bình và lọc trọng số.',
             'Đặt tâm cửa sổ 3×3 lên vị trí cần tính, nhân từng điểm ảnh trong cửa sổ với trọng số tương ứng rồi chia cho tổng trọng số (chia 9 với lọc trung bình, chia 16 với lọc trọng số).'),
 'median':('W là tập 9 giá trị mức xám trong cửa sổ 3×3 quanh tâm đang xét; g_med là đầu ra lọc trung vị; g_avg là đầu ra lọc trung bình cộng.',
           'Lấy 9 điểm ảnh trong cửa sổ 3×3 từ ảnh gốc: với lọc trung vị thì sắp xếp tăng dần rồi chọn phần tử đứng giữa (thứ 5); với lọc trung bình thì cộng cả 9 giá trị rồi chia cho 9.'),
 'knear':('p là tọa độ điểm tâm; I(p) là mức xám tại tâm; K là tập k = 3 điểm trong cửa sổ 3×3 có mức xám gần I(p) nhất (kể cả tâm); AV_k là trung bình của k điểm đó; θ là ngưỡng.',
          'Tại mỗi điểm trong, tìm k = 3 giá trị trong cửa sổ 3×3 có khoảng cách |I(q) − I(p)| nhỏ nhất, tính trung bình AV₃ rồi so sánh |I(p) − AV₃| với ngưỡng θ (chỉ thay tâm bằng AV₃ khi độ lệch > θ).'),
 'seven':('x_1, …, x_9 là 9 mẫu mức xám trong cửa sổ 3×3; x_(1) ≤ … ≤ x_(9) là dãy đã sắp xếp tăng dần; x̄, G, M, P, A_{d=2} lần lượt là kết quả của các bộ lọc.',
          'Sắp xếp 9 giá trị trong cửa sổ theo thứ tự tăng dần để xác định min, max, trung vị x_(5) và trung bình cắt tỉa alpha (bỏ d/2 phần tử ở mỗi đầu), đồng thời tính tổng/9 và căn bậc 9 của tích.'),
 'cmy':('R, G, B ∈ [0, 255] là giá trị 3 kênh màu Đỏ, Lục, Lam 8 bit; C, M, Y ∈ [0, 1] là lượng mực Cyan, Magenta, Yellow đã chuẩn hóa.',
        'Chia từng thành phần R, G, B cho 255 để chuẩn hóa về đoạn [0, 1], sau đó lấy phần bù C = 1 − R/255, M = 1 − G/255, Y = 1 − B/255 và so sánh tìm kênh có giá trị lớn nhất.'),
 'openclose':('A (hoặc X) là ảnh nhị phân; B, B₁, B₂ là các phần tử cấu trúc; ⊖ là phép co; ⊕ là phép giãn; ∘ là phép mở; • là phép đóng; ⊆ là quan hệ tập con.',
              'Phép mở A ∘ B thực hiện co ảnh A bằng B trước rồi giãn kết quả bằng B; phép đóng A • B thực hiện giãn ảnh A bằng B trước rồi co kết quả bằng B.'),
 'boundary':('A là ảnh nhị phân đối tượng; s (hoặc B_i) là phần tử cấu trúc; E = A ⊖ s là ảnh co; Eᶜ = 1 − E là ảnh phần bù; β(A) là biên trong của đối tượng.',
             'Co ảnh A bằng phần tử cấu trúc để thu được phần lõi E, sau đó lấy hiệu tập hợp β(A) = A \\ E = A ∩ Eᶜ (giữ lại các điểm bằng 1 thuộc A nhưng bị mất đi trong E).'),
 'grow':('A là ảnh biên (hoặc ảnh đối tượng); Aᶜ là phần bù của A; B là phần tử cấu trúc điều khiển hướng lan; X₀ là tập điểm hạt giống; X_k là tập điểm ở bước lặp thứ k.',
         'Khởi tạo X₀ tại tọa độ hạt giống; ở mỗi bước k, giãn X_{k−1} bằng B rồi lấy giao (AND) với Aᶜ (khi làm đầy vùng) hoặc với A (khi trích thành phần liên thông) cho tới khi X_k = X_{k−1}.'),
 'outside':('X_{nền ngoài} là tập toàn bộ các điểm nền bên ngoài lan được từ góc ảnh; A_{đầy} là ảnh kết quả sau khi tô đầy tất cả các vùng kín bên trong; dấu c ký hiệu phép lấy phần bù.',
            'Cho lan từ hạt giống ở nền ngoài với điều kiện giao Aᶜ để thu được toàn bộ miền nền ngoài X_{nền ngoài}, sau đó đảo bit (lấy phần bù) để thu được toàn bộ các đối tượng đã làm đầy.'),
 'rlc':('n₁, n₂ là dung lượng dữ liệu trước và sau mã hóa RLC; N_run, N_cặp là số loạt chạy; CR = n₁ / n₂ là tỷ lệ nén.',
        'Quét dữ liệu tuần tự để gom các phần tử liên tiếp thành từng loạt theo đúng quy ước của từng câu, nhân số loạt với số bit (hoặc số ký tự) của mỗi loạt để tìm n₂ và tính CR = n₁ / n₂.'),
 'dct8':('P(x,y) là mức xám tại hàng x, cột y (x, y ∈ {0..7}); u, v ∈ {0..7} là chỉ số tần số dọc và ngang; T(u,v) là hệ số DCT; C(0) = 1/√2 và C(k>0) = 1.',
         'Thay tọa độ tần số (u,v) cần tính vào công thức DCT 2 chiều 8×8, nhóm các hàng và cột có giá trị mức xám giống nhau để rút gọn tổng lượng giác cos.'),
 'dc-recover':('T(0,0) là hệ số DC của khối 8×8; P(x,y) và P̂(x,y) là mức xám gốc và mức xám khôi phục; e_rms là sai số căn quân phương trên 64 điểm ảnh.',
               'Khi đặt mọi hệ số AC bằng 0, công thức DCT ngược rút gọn thành P̂(x,y) = T(0,0)/8 tại mọi điểm ảnh; tính hiệu P − P̂ tại 64 điểm để suy ra sai số e_rms.'),
 'quant':('T(u,v) (hoặc I_DCT) là hệ số DCT trước lượng tử; Q(u,v) là bước lượng tử tại cùng vị trí (u,v); T′(u,v) (hoặc I_Q) là hệ số nguyên sau lượng tử hóa.',
          'Thực hiện chia từng phần tử T(u,v) cho bước lượng tử Q(u,v) ở cùng tọa độ (u,v) rồi làm tròn về số nguyên gần nhất.'),
 'ac':('skip (hoặc RUN) là số lượng hệ số AC bằng 0 liên tiếp đứng ngay trước một hệ số AC khác 0; value là giá trị hệ số AC khác 0 đó; EOB = (0,0) là mã kết thúc khối.',
       'Bỏ qua hệ số DC ở đầu vector zig-zag; duyệt 63 hệ số AC theo thứ tự quét, mỗi khi gặp hệ số khác 0 thì ghi cặp (số lượng số 0 đứng liền trước, giá trị hệ số), phần đuôi toàn 0 ghi (0,0).'),
 'dequant':('T′ (hoặc I_Q) là ma trận hệ số sau lượng tử; Q là bảng bước lượng tử; T″ (hoặc Î_DCT) là hệ số DCT khôi phục; ⊙ là phép nhân từng phần tử cùng vị trí; SSE là tổng bình phương sai số; e_rms là sai số căn quân phương.',
            'Nhân từng phần tử T′(u,v) với Q(u,v) cùng vị trí để giải lượng tử, sau đó tính tổng bình phương độ lệch SSE = ∑ (T − T″)² và lấy e_rms = √(SSE / 64).'),
 'dpcm':('DC_i và DC_{i−1} là hệ số DC của khối hiện tại và khối liền trước (DC₀ = 0); d_i là hiệu DPCM; CAT là category (số bit biểu diễn biên độ của d_i).',
         'Tính hiệu d_i = DC_i − DC_{i−1}, xác định CAT = ⌊log₂|d_i|⌋ + 1 (với d_i = 0 thì CAT = 0), tra từ mã Huffman của CAT rồi cộng thêm CAT bit biên độ.'),
 'dpcm-inverse':('d_i là giá trị hiệu DPCM nhận được ở khối thứ i; DC_{i−1} là hệ số DC đã khôi phục của khối trước (DC₀ = 0); DC_i là hệ số DC khôi phục của khối hiện tại.',
                 'Bắt đầu từ DC₀ = 0, cộng dồn lần lượt DC_i = DC_{i−1} + d_i từ khối đầu tiên đến khối cuối cùng để khôi phục toàn bộ dãy hệ số DC.'),
 'dct2':('I là khối ảnh 2×2; T là ma trận biến đổi DCT 2 điểm chuẩn trực giao; Tᵀ là ma trận chuyển vị của T; I_DCT là ma trận hệ số DCT 2×2.',
         'Thực hiện nhân ma trận theo đúng thứ tự I_DCT = T · I · Tᵀ (nhân T với I trước, sau đó nhân kết quả thu được với Tᵀ).'),
 'dc-bits':('DC là hệ số (0,0) của khối hiện tại; DC_{i−1} là hệ số DC khối trước; d là hiệu DPCM; CAT là category của d; Huff(CAT) là mã Huffman của CAT; amplitude(d) là chuỗi bit biên độ.',
            'Tính hiệu d = DC − DC_{i−1}, tìm CAT, tra mã Huffman của CAT và nối với chuỗi bit biên độ (nếu d > 0 viết nhị phân của d; nếu d < 0 lấy đảo bit bù 1 của |d| trong CAT bit).'),
 'ac-bits':('RUN là số hệ số 0 đứng trước hệ số AC khác 0; value là giá trị hệ số AC đó; CAT là category của |value|; Huff(RUN/CAT) là từ mã Huffman tra bảng.',
            'Lập các cặp (RUN, value) cho các hệ số AC khác 0, xác định CAT của từng value, tra bảng mã Huffman cho cặp (RUN/CAT) rồi nối với bit biên độ của value.'),
 'inverse2':('T và Tᵀ là ma trận DCT 2×2 và chuyển vị của nó; Î_DCT = I_Q ⊙ Q là ma trận hệ số sau giải lượng tử; I′ là khối ảnh 2×2 khôi phục; e_rms là sai số căn quân phương.',
             'Nhân ma trận I′ = Tᵀ · Î_DCT · T để biến đổi DCT ngược về miền không gian, sau đó lấy hiệu I(r,c) − I′(r,c) trên 4 điểm ảnh để tính e_rms = √(∑(I − I′)² / 4).'),
 'rms':('f(x,y) và f̂(x,y) là mức xám tại điểm (x,y) của ảnh gốc và ảnh sau giải nén; SSE là tổng bình phương sai số trên toàn ảnh; e_rms là sai số căn quân phương.',
        'Tính độ lệch f̂(x,y) − f(x,y) tại từng điểm ảnh, bình phương rồi cộng toàn bộ 16 vị trí để được SSE, sau đó chia cho 16 và lấy căn bậc hai.'),
 'snr':('f̂(x,y) là ảnh khôi phục; f(x,y) là ảnh gốc; ∑ f̂(x,y)² là tổng năng lượng ảnh khôi phục; SSE = ∑ (f̂ − f)² là tổng năng lượng sai số; SNR_ms và SNR_dB là tỷ số tín hiệu trên nhiễu.',
        'Tính tổng bình phương tất cả các điểm ảnh khôi phục ∑ f̂² làm tử số, chia cho SSE đã tính ở câu (a) để có SNR_ms rồi đổi sang đơn vị decibel bằng công thức 10·log₁₀(SNR_ms).'),
 'prefix':('Chuỗi bit nhận được là dãy nối tiếp các từ mã Huffman; mã tiền tố đảm bảo mỗi đường đi từ gốc cây xuống lá xác định duy nhất một ký hiệu khối 2×2.',
           'Duyệt từng bit từ trái sang phải, đối chiếu với bảng mã tiền tố: hễ khớp trọn một từ mã thì xuất ký hiệu khối 2×2 tương ứng và bắt đầu tách từ mã mới từ bit kế tiếp.'),
}


def family(s):
    f=s.get('formula','');lead=s['lead']
    if "h'(g)=h'(g')" in f:return 'ideal'
    if 'u_{rc}=I_{rc}' in f or 'u=I-e_' in f:return 'diffuse'
    if 'm(g)=' in f and 'f(g)=' in f:return 'otsu'
    tests=[('hist',r'h(g)=\#'),('transform',"h'(s)="),('smooth','h_s(g)='),('equal','t(g)=\\sum'),
      ('diffuse','u=I-e_'),('huff-prob','p_i='),('huff-tree','w_{'),('huff-rate','n_2=\\sum'),('huff-rate','H=-\\sum'),('huff-rate','N_1='),
      ('morph','E(p)='),('morph','E_2(p)='),('morph','D_{hit}(p)='),('morph','D_{std}(p)='),('morph','D(p)='),('morph',r'\hat B'),
      ('edge','G_x(r,c)='),('edge','G_y(r,c)='),('edge','I_2(r,c)='),('edge','I_1='),('edge','I_1(r,c)='),
      ('iso',r'\mu_1(t)'),('background','T=\\mathrm{maxp}'),('background','T=2'),('triangle','d(g)='),
      ('lzw-decode',r'D[\mathrm{next}]'),('point','s='),('weighted','g_{\\mathrm{TB}}'),('weighted','g(r,c)='),
      ('weighted','g_{\\text{dệm }0}'),('weighted','g_{\\text{dem }0}'),('weighted','g_{\\text{đệm }0}'),('weighted','g_0('),
      ('median','g_{med}'),('median','g_{avg}'),('knear','AV_k='),('seven',r'\begin{gathered}\bar x'),
      ('cmy',r'\begin{bmatrix}C'),('cmy','R_n='),('openclose','B_1'),('openclose',r'A\circ'),
      ('openclose',r'A\bullet'),('openclose','(A\\circ'),('openclose','O='),('boundary','E=A'),('boundary','E^c(r,c)='),
      ('boundary',r'\beta(A)='),('boundary',r'\beta_1(A)='),('boundary',r'\beta_i'),
      ('grow','X_k='),('grow',"A'=A\\cup X_k"),('grow',"A'=X_k\\cup A"),('outside','A_{'),('dct8','T(u,v)='),('dc-recover',r'\hat P'),
      ('quant',r'T^{\prime}(u,v)'),('quant','I_Q(u,v)='),('quant','I_Q='),
      ('ac',r'\mathrm{RLE}'),('ac',r'\mathrm{pair}'),('dequant',r'T^{\prime\prime}'),('dequant',r'\widehat I_{DCT}'),
      ('dpcm','d_i='),('dpcm-inverse','DC_i='),('dct2','I_{DCT}='),('dc-bits','d=DC'),('ac-bits',r'\mathrm{bits}_{AC}'),
      ('inverse2',r'I^{\prime}='),('rms','SSE='),('rms','e_{rms}='),('snr','SNR_{ms}='),
      ('equal','p(r_k)='),('otsu','t(g)='),('rate',r'b=\lceil')]
    if 'wc' in f and r'\notin' in f:return 'lzw-encode'
    if 'Từ mã' in f or 'Tu ma' in f or 'Đọc từng bit' in f or 'Doc tung bit' in f:return 'prefix'
    for name,prefix in tests:
        if f.startswith(prefix):return name
    if 'N_{run}' in f or 'N_{cặp}' in f or 'số ký tự' in f:return 'rlc'
    if f.startswith('n_1=') or f.startswith('C_R='):return 'rate'
    if f:raise AssertionError('Missing symbol/method guide: '+lead+' '+f)
    return None


def annotate(s):
    if s.get('symbols') and s.get('method'):
        s.pop('_guide',None);return s
    name=s.pop('_guide',None) or family(s)
    if name:
        s.setdefault('symbols',GUIDES[name][0]);s.setdefault('method',GUIDES[name][1])
        if s.get('formula','').startswith('p(r_k)='):
            s['symbols']='r_k ∈ {0..7} là mức xám thứ k; n_k là số điểm ảnh ở mức r_k; p(r_k) = n_k/1024 là xác suất; CDF(k) là xác suất tích lũy đến mức k; s_k ∈ {0..7} là mức xám mới sau cân bằng.'
    else:
        s.setdefault('method',s.get('text') or s.get('result') or s['lead'])
    return s


def take(s,**changes):
    result=deepcopy(s)
    for k,v in changes.items():
        if v is None:result.pop(k,None)
        else:result[k]=v
    return result


def label(steps,section):
    return [dict(s,section=section) for s in steps]


def plain(lead,text,**kw):return dict(lead=lead,text=text,**kw)


def ideal(s):
    h_out_block = s['blocks'][-1]
    h_vals = [r[1] for r in h_out_block['rows']]
    n_tot = sum(h_vals)
    l_cnt = len(h_vals)
    tb = n_tot // l_cnt
    h_pairs = ', '.join(f'h′({r[0]}) = {r[1]}' for r in h_out_block['rows'])
    return dict(
        lead='Nêu định nghĩa cân bằng lý tưởng và kiểm tra biểu đồ tần suất sau cân bằng.',
        formula=r"h'(g)=h'(g')=\frac{N}{L}=TB\quad(\forall g,g'\in\{0,\dots,L-1\})",
        substitution=f'• Theo định nghĩa, ảnh {l_cnt} mức xám (N = {n_tot}) đạt cân bằng lý tưởng khi mọi mức xám đều có đúng TB = {n_tot}/{l_cnt} = {tb} điểm ảnh.\n'
                     f'• Từ kết quả câu (a), tần suất thực tế của ảnh sau cân bằng là: {h_pairs}.',
        result=f'Do các mức xám sau cân bằng không có số điểm ảnh bằng nhau (ví dụ h′(0) = {h_vals[0]} ≠ TB = {tb}, có mức tần suất bằng 0 và mức lên tới {max(h_vals)}), nên ảnh thu được chưa phải là ảnh cân bằng lý tưởng.',
        _guide='ideal'
    )


def edge_parts(s):
    """One directional response per step; the last operation combines the two."""
    blocks=s['blocks'];gx,gy,out=[b['rows'] for b in blocks]
    signed = 'cộng có dấu' in blocks[2]['caption']
    comb_formula = 'I_1(r,c)=G_x(r,c)+G_y(r,c)' if signed else r'I_1(r,c)=|G_x(r,c)|+|G_y(r,c)|'
    if signed:
        comb_sub = (f'Cộng đại số từng cặp phần tử cùng tọa độ của hai ma trận đáp ứng Gx và Gy:\n'
                    f'• Tại biên (1,1): I₁(1,1) = ({gx[0][0]}) + ({gy[0][0]}) = {out[0][0]}.\n'
                    f'• Tại (3,2): I₁(3,2) = ({gx[2][1]}) + ({gy[2][1]}) = {out[2][1]}.\n'
                    f'• Tại (3,3): I₁(3,3) = ({gx[2][2]}) + ({gy[2][2]}) = {out[2][2]}.')
    else:
        comb_sub = (f'Lấy tổng trị tuyệt đối từng cặp phần tử cùng tọa độ |Gx(r,c)| + |Gy(r,c)|:\n'
                    f'• Tại biên (1,1): I₁(1,1) = |{gx[0][0]}| + |{gy[0][0]}| = {out[0][0]}.\n'
                    f'• Tại (3,2): I₁(3,2) = |{gx[2][1]}| + |{gy[2][1]}| = {out[2][1]}.\n'
                    f'• Tại (3,3): I₁(3,3) = |{gx[2][2]}| + |{gy[2][2]}| = {out[2][2]}.')
    return [take(s,lead='Tính đáp ứng nhân chập theo hướng ngang Gx = I ⊗ Hx.',
                 formula=s['formula'].split(r'\quad')[0].rstrip(','),blocks=[blocks[0]],
                 result='Thu được ma trận đáp ứng theo hướng ngang I ⊗ Hx như trên.',ySubstitution=None),
      take(s,lead='Tính đáp ứng nhân chập theo hướng dọc Gy = I ⊗ Hy.',
           formula=s['formula'].split(r'\quad')[0].rstrip(',').replace('G_x','G_y').replace('H_x','H_y'),_guide='edge',
           substitution=s['ySubstitution'],blocks=[blocks[1]],
           result='Thu được ma trận đáp ứng theo hướng dọc I ⊗ Hy như trên.',ySubstitution=None),
      dict(lead='Tổng hợp hai đáp ứng Gx và Gy theo đúng yêu cầu đề bài.',
           formula=comb_formula,
           substitution=comb_sub,
           symbols='Gx(r,c) và Gy(r,c) là hai đáp ứng đạo hàm vừa tính tại điểm (r,c); I₁(r,c) là giá trị điểm ảnh tổng hợp.',
           method='Ghép từng cặp phần tử ở cùng vị trí (r,c) của hai ma trận: cộng đại số có dấu khi đề yêu cầu cộng hai đáp ứng, hoặc cộng hai trị tuyệt đối khi đề yêu cầu độ lớn gradient.',
           result='Thu được ma trận tổng hợp đáp ứng đạo hàm bậc nhất như trên.',
           blocks=[blocks[2]])]


def morph_parts(s):
    b=s['blocks'];e,d=b[0]['rows'],b[1]['rows']
    e_ones = [f'({r+1},{c+1})' for r, row in enumerate(e) for c, x in enumerate(row) if x == 1]
    d_zeros = [f'({r+1},{c+1})' for r, row in enumerate(d) for c, x in enumerate(row) if x == 0]
    offs_line = s['substitution'].splitlines()[0]
    co=take(s,lead='Tính ảnh co X₁ = X ⊖ B theo điều kiện Fit.',
        formula=r'E(p)=\bigwedge_{b\in B}X(p+b)',
        substitution=f'{offs_line}\n'
                     f'• Tại các điểm viền như (1,1): cửa sổ B có ô rơi ra ngoài biên ảnh (quy ước bằng 0) nên không thỏa điều kiện Fit ⇒ X₁(1,1) = 0.\n'
                     f'• Chỉ những tâm (r,c) mà mọi ô bằng 1 của B đều nằm trên điểm 1 của X mới nhận giá trị 1 ({len(e_ones)} vị trí): {", ".join(e_ones)}.',
        blocks=b[:1],
        result=f'Thu được ma trận ảnh co X₁ = X ⊖ B gồm {len(e_ones)} điểm ảnh bằng 1 như trên.',
        _guide='morph')
    di=take(s,lead='Tính ảnh giãn X₂ = X ⊕ B theo điều kiện Hit.',
        formula=r'D_{hit}(p)=\bigvee_{b\in B}X(p+b)',
        substitution=f'{offs_line}\n'
                     f'• Tại mỗi tâm (r,c), chỉ cần ít nhất một ô bằng 1 của B chạm vào điểm 1 của X thì X₂(r,c) = 1 (ví dụ tại (1,1) có X₂(1,1) = {d[0][0]}).\n'
                     f'• Chỉ có {len(d_zeros)} vị trí mà toàn bộ các ô hoạt động của B đều rơi vào điểm 0 là nhận giá trị X₂ = 0: {", ".join(d_zeros)}.',
        blocks=b[1:2],
        result=f'Thu được ma trận ảnh giãn X₂ = X ⊕ B gồm {64 - len(d_zeros)} điểm ảnh bằng 1 (và {len(d_zeros)} điểm bằng 0) như trên.',
        _guide='morph')
    extra=[]
    if len(b)>2:
        ds = b[3]['rows']
        changes = [f'({r+1},{c+1})' for r in range(len(d)) for c in range(len(d[0])) if d[r][c] != ds[r][c]]
        extra=[take(s,lead='Lấy đối xứng phần tử cấu trúc B̂ và tính phép giãn theo định nghĩa tập hợp chuẩn.',
          formula=r'\hat B(u,v)=B(-u,-v),\quad D_{std}(p)=\bigvee_{b\in B}X(p-b)=\bigvee_{u\in\hat B}X(p+u)',
          blocks=b[2:],
          substitution=f'• Phần tử cấu trúc B không đối xứng qua tâm; khi lấy đối xứng B qua tâm (quay 180°) ta được ma trận B̂ bên dưới.\n'
                       f'• Dò điều kiện Hit bằng B̂ trên ảnh X thu được ma trận giãn chuẩn (gồm {sum(sum(r) for r in ds)} điểm 1).\n'
                       f'• Đối chiếu với kết quả câu trước: ảnh giãn chuẩn khác với dò Hit trực tiếp bằng B tại {len(changes)} vị trí: {", ".join(changes)}. Phép co X ⊖ B vẫn giữ nguyên điều kiện (B)_p ⊆ X nên không bị ảnh hưởng.',
          result=f'Khi B bất đối xứng, phép giãn chuẩn dùng B̂ khác với dò Hit trực tiếp tại {len(changes)} điểm: {", ".join(changes)}; phép co không thay đổi.',
          _guide='morph')]
    return [co,di,*extra]


def diffuse_parts(s, ident=''):
    b=s['blocks']
    # Put trace table b[2] FIRST, and resulting matrix b[0] SECOND so the reader follows calculation -> output!
    a=take(s,blocks=[b[2],b[0]],
           result='Từ bảng tính truyền sai số từng điểm theo từng hàng ở trên, ta thu được ma trận ảnh kết quả sau khuếch tán lỗi I_kq gồm hai mức 0 và 255.')
    extra_row2 = ''
    if ident in ['uyen-4-T3', 'uyen-4-T4']:
        extra_row2 = ('\n• Nhận xét riêng cho dòng có toàn bộ điểm ảnh gốc bằng 90 (với ngưỡng θ = 100 ở bài 4.T4; lưu ý ở đề 4.T3 câu b ghi nhầm chú thích dòng 2 toàn 90 của 4.T4): '
                      'Khi tách ngưỡng thông thường vì 90 < θ nên cả dòng bị gán toàn bộ thành [0, 0, 0, 0, 0] làm mất hoàn toàn độ sáng; '
                      'ngược lại khi khuếch tán lỗi, điểm đầu ra 0 tạo sai số âm e = −90 bù sang điểm thứ hai làm u = 90 − (−90) = 180 ≥ θ ⇒ bật lên 255, tạo dãy xen kẽ [0, 255, 0, 255, 0] giúp tái tạo chính xác sắc độ xám trung bình của dòng.')
    comp=dict(
        lead='Mục đích của khuếch tán lỗi và so sánh với ảnh tách ngưỡng thông thường.',
        formula=r'\bar I=\frac1N\sum_{r,c}I(r,c)',
        symbols='I(r,c) là mức xám tại điểm (r,c); N là tổng số điểm ảnh; Ī là độ sáng trung bình trên toàn ảnh (điểm đen = 0, điểm trắng = 255).',
        method='Tách ngưỡng trực tiếp từng điểm ảnh của ảnh gốc với cùng ngưỡng θ (không truyền sai số), đếm số điểm trắng (255) và tính độ sáng trung bình Ī của hai ảnh nhị phân để đối chiếu với ảnh gốc.',
        substitution='• Mục đích của khuếch tán lỗi: Biểu diễn ảnh đa mức xám (0..255) sang ảnh nhị phân chỉ có hai mức (0 và 255) phục vụ in ấn hoặc hiển thị hai mức mà vẫn giữ được cảm nhận chi tiết và sắc độ xám.\n'
                     '• Ưu điểm hơn tách ngưỡng thông thường: Nhờ cộng dồn sai số lượng tử hóa sang các điểm ảnh kế tiếp, mật độ điểm trắng và độ sáng trung bình trên từng vùng lân cận cũng như toàn ảnh được bảo toàn sát với ảnh gốc hơn.\n'
                     '• ' + s['result'] + extra_row2,
        result='Ảnh khuếch tán lỗi phân bố mật độ điểm trắng (255) hợp lý hơn và giữ độ sáng trung bình toàn ảnh sát với ảnh gốc hơn so với tách ngưỡng thông thường.',
        blocks=[b[1]]
    )
    return [a,comp]


def organize(ident,original):
    s=deepcopy(original);groups=[]
    def add(section,*steps):groups.extend(label(steps,section))
    # Source labels are curated explicitly rather than guessed from text/OCR.
    if ident in ['bank-3-1','bank-3-2','uyen-3-T1','bank-3-3','uyen-5-T6']:
        add('Câu (a) — Biểu đồ tần suất',s[0]);add('Câu (b) — Biến đổi/làm trơn histogram',*s[1:3])
        if ident=='uyen-5-T6':add('Câu (c) — Đếm và nhận xét các đỉnh',s[3])
    elif ident in ['bank-3-4','bank-3-5','uyen-3-T3']:
        add('Câu (a) — Cân bằng theo giáo trình',s[0]);add('Câu (b) — Cân bằng lý tưởng',ideal(s[0]))
        if len(s)>1:add('Câu (c) — Công thức slide và so sánh',*s[1:])
    elif ident in ['bank-3-6','bank-3-7','uyen-4-T2','uyen-4-T3','uyen-4-T4']:
        a,b=diffuse_parts(s[0],ident);add('Câu (a) — Thực hiện khuếch tán lỗi',a);add('Câu (b) — Mục đích và so sánh',b)
    elif ident in ['bank-4-1','bank-4-2','uyen-5-T1','uyen-5-T2']:
        add('Câu (a) — Hai đáp ứng và ảnh I₁',*edge_parts(s[0]));add('Câu (b) — Đáp ứng Laplace I₂',s[1]);add('Câu (c) — Từ đáp ứng đến ảnh biên',s[2])
    elif ident in ['bank-4-3','bank-4-4','uyen-5-T3']:
        add('Câu (a) — Xử lý ảnh thứ nhất',*edge_parts(s[0]));add('Câu (b) — Xử lý ảnh thứ hai',*edge_parts(s[2]));add('Câu (c) — So sánh hai ảnh',s[4])
    elif ident in ['bank-4-5','bank-4-6','uyen-3-T10']:
        add('Câu (a) — Tìm ngưỡng và tách ảnh',*s)
        add('Câu (b) — Khi có nhiều ngưỡng cực đại',plain('Giải thích trường hợp có nhiều ngưỡng đạt cực đại và cách xử lý.',
          '• Khả năng xuất hiện nhiều ngưỡng: Có thể tìm được nhiều ngưỡng khi hàm tiêu chuẩn phương sai giữa hai lớp f(g) cùng đạt giá trị cực đại lớn nhất tại nhiều mức xám g₁, g₂, …, g_k khác nhau (thường gặp khi giữa hai cụm mức xám có các mức tần suất bằng 0 hoặc biểu đồ có tính đối xứng).\n'
          '• Bước 1 xử lý: Liệt kê đầy đủ tập các nghiệm cùng đạt cực đại {g₁, …, g_k}.\n'
          '• Trường hợp lấy được trung bình: Nếu các ngưỡng cực đại đứng liền nhau (cùng tần suất tích lũy t(g) nên tạo cùng một phân hoạch ảnh nhị phân), hoặc nếu ngưỡng trung bình θ̄ = (g₁ + … + g_k)/k vẫn đạt giá trị cực đại f(⌊θ̄⌋) = f_max thì chọn ngưỡng trung bình θ̄.\n'
          '• Trường hợp không lấy trung bình: Nếu ngưỡng trung bình rơi vào một mức xám ở giữa có f(g) < f_max (như hai cực đại rời nhau bị ngăn bởi thung lũng), tuyệt đối không lấy trung bình mà phải chọn một trong các mức xám thực sự đạt cực đại f_max và nêu rõ quy ước chọn.'))
    elif ident in ['bank-4-7','bank-4-8','bank-4-8-bs']:
        add('Câu (a) — Đẳng điệu cho ảnh I',s[0]);add('Câu (b) — Đối xứng nền cho ảnh I′',s[1]);add('Câu (c) — Đánh giá và chọn phương pháp',*s[2:])
    elif ident=='bank-4-9':
        add('Câu (a) — Mã hóa và giải mã',*s);add('Câu (b) — Ý tưởng, hạn chế và xử lý',plain('Nêu ý tưởng cơ bản, hạn chế và giải pháp của thuật toán mã hóa LZW.',
          '• Ý tưởng cơ bản của LZW: Xây dựng từ điển thích nghi (adaptive dictionary) ngay trong quá trình đọc dữ liệu để thay thế các chuỗi ký hiệu lặp lại bằng một mã số mục lục ngắn hơn.\n'
          '• Không cần truyền từ điển: Bộ giải mã ở phía nhận tự động xây dựng lại chính xác cùng bộ từ điển đó từ luồng mã nhận được, nên bên gửi không cần truyền bảng từ điển kèm theo dữ liệu.\n'
          '• Hạn chế tràn bộ từ điển và cách giải quyết: Khi dữ liệu dài, số lượng chuỗi mới tăng liên tục làm đầy bộ nhớ từ điển và đòi hỏi từ mã dài hơn; giải quyết bằng cách giới hạn kích thước từ điển tối đa (ví dụ 4096 mục với mã 12 bit), sau đó đóng băng từ điển (ngừng thêm mục mới), phát mã xóa (CLEAR) để khởi tạo lại từ đầu, hoặc xóa mục ít dùng nhất (LRU).\n'
          '• Hạn chế nở dữ liệu trên ảnh nhỏ/ít lặp: Khi dữ liệu quá ngắn hoặc ngẫu nhiên, các chuỗi lặp chưa kịp xuất hiện mà mỗi từ mã lại dùng nhiều bit hơn ký hiệu gốc nên dung lượng sau mã hóa có thể lớn hơn ban đầu.'))
    elif ident=='uyen-3-T5':
        for title,indices in [('a',[0]),('b',[1]),('c',[2]),('d',[3]),('e',[4,5]),('f',[6,7])]:
            add(f'Câu ({title}) — '+{'a':'Tăng sáng','b':'Giảm sáng','c':'Âm bản','d':'Logarithm','e':'Hai giá trị gamma','f':'Kéo giãn và nhận xét'}[title],*[s[i] for i in indices])
    elif ident=='uyen-3-T6':
        add('Câu (a) — Tính tại tâm (2,2)',take(s[0],blocks=None))
        m_mat, w_mat = s[0]['blocks'][0]['rows'], s[0]['blocks'][1]['rows']
        A_t6 = [[10,12,11,13,12],[11,40,42,41,12],[10,43,60,45,11],[12,44,46,47,13],[11,10,12,11,12]]
        b_lines = ['Dịch tâm cửa sổ 3×3 qua 9 vị trí điểm trong (r, c ∈ {1, 2, 3}, đánh chỉ số từ 0):']
        for r in range(1, 4):
            for c in range(1, 4):
                win = [A_t6[r+i][c+j] for i in range(-1, 2) for j in range(-1, 2)]
                s_tb = sum(win)
                s_ts = (win[0]+2*win[1]+win[2]+2*win[3]+4*win[4]+2*win[5]+win[6]+2*win[7]+win[8])
                b_lines.append(f'• Tâm ({r},{c}) [mức gốc = {A_t6[r][c]}]: g_TB = {s_tb}/9 ≈ {m_mat[r-1][c-1]};   g_TS = {s_ts}/16 = {w_mat[r-1][c-1]}.')
        add('Câu (b) — Kết quả tại chín điểm trong',take(s[0],lead='Tính giá trị lọc trung bình và lọc trọng số tại toàn bộ 9 điểm trong (hàng 1..3, cột 1..3).',
            substitution='\n'.join(b_lines),
            result='Thu được hai ma trận kết quả 3×3 của bộ lọc trung bình và bộ lọc trọng số tại 9 điểm trong như trên.',
            blocks=s[0]['blocks']))
        add('Câu (c) — Hai cách xử lý góc',s[1])
    elif ident=='uyen-3-T7':
        b=s[0]['blocks']
        A_t7 = [[50,50,52,51,50],[50,51,255,52,51],[52,0,53,53,52],[51,52,53,255,53],[50,51,52,53,53]]
        med_lines = ['Với mỗi điểm trong (r, c ∈ {1, 2, 3}, đếm từ 0), sắp xếp 9 mẫu trong cửa sổ 3×3 tăng dần và chọn phần tử đứng thứ 5 (trung vị):']
        avg_lines = ['Với mỗi điểm trong (r, c ∈ {1, 2, 3}, đếm từ 0), lấy tổng 9 mẫu trong cửa sổ 3×3 chia cho 9:']
        for r in range(1, 4):
            for c in range(1, 4):
                win = [A_t7[r+i][c+j] for i in range(-1, 2) for j in range(-1, 2)]
                sw = sorted(win)
                med_lines.append(f'• Tâm ({r},{c}): dãy sắp xếp {sw} ⇒ trung vị (phần tử thứ 5) = {sw[4]}.')
                avg_lines.append(f'• Tâm ({r},{c}): ({" + ".join(map(str, win))}) / 9 = {sum(win)} / 9 ≈ {b[2]["rows"][r-1][c-1]}.')
        add('Câu (a) — Lọc trung vị',take(s[0],lead='Sắp xếp 9 điểm ảnh trong từng cửa sổ 3×3 và lấy phần tử trung vị (thứ 5).',
            formula=r'g_{med}(r,c)=\operatorname{median}\big\{I(r+i,c+j)\big\}_{i,j\in\{-1,0,1\}}',
            substitution='\n'.join(med_lines),
            blocks=[b[1]],text=None,result='Thu được ma trận 3×3 sau lọc trung vị: cả ba xung nhiễu (0 và hai điểm 255) đều bị triệt tiêu hoàn toàn.'))
        add('Câu (b) — Lọc trung bình',take(s[0],lead='Tính trung bình cộng 9 điểm ảnh trong từng cửa sổ 3×3.',
            formula=r'g_{avg}(r,c)=\frac19\sum_{i=-1}^1\sum_{j=-1}^1 I(r+i,c+j)',
            substitution='\n'.join(avg_lines),
            blocks=[b[2]],text=None,result='Thu được ma trận 3×3 sau lọc trung bình như trên.',_guide='median'))
        add('Câu (c) — Đối chiếu ảnh gốc và chọn bộ lọc',plain('So sánh hai kết quả lọc với 9 điểm trong của ảnh gốc và giải thích cách chọn bộ lọc.',s[0]['result'],blocks=[b[0]]))
    elif ident=='uyen-3-T9':
        add('Câu (a) — Tính bảy bộ lọc',take(s[0],text=None,result='Tổng hợp giá trị đầu ra của cả 7 bộ lọc không gian được trình bày trong bảng trên.'))
        add('Câu (b) — Nhận diện nhiễu và chọn bộ lọc',plain('Xác định loại nhiễu trong cửa sổ và đánh giá mức độ phù hợp của từng bộ lọc.',s[0].get('text') or s[0].get('result','')))
    elif ident in ['uyen-3-T11','uyen-5-T5']:
        add('Câu (a) — Đẳng điệu ảnh A',s[0]);add('Câu (b) — Đối xứng nền ảnh B',s[1]);add('Câu (c) — Đổi chéo và nhận xét',*s[2:])
    elif ident=='uyen-5-T4':
        add('Câu (a) — Ngưỡng ảnh đã cho',s[0])
        b_step = deepcopy(s[1])
        b_step['lead'] = 'Áp dụng thuật toán Otsu cho biểu đồ đối xứng có nhiều cực đại và nêu nguyên tắc xử lý.'
        b_step['substitution'] += (
            '\n• Nguyên tắc khi có nhiều ngưỡng cực đại: Chỉ được lấy trung bình cộng các ngưỡng cực đại nếu mức trung bình đó vẫn giữ nguyên phân hoạch tối ưu (đạt cùng giá trị f_max).\n'
            '• Phân tích cực đại trên biểu đồ h(g) = [7, 2, 2, 1, 11, 11, 1, 2, 2, 7] (N = 46, μ = 4,5): Hàm f(g) đạt cực đại tại hai mức rời nhau là g = 3 và g = 5 với f(3) = f(5) = 200/21 ≈ 9,52381.\n'
            '• Phân tích tại mức trung bình g = (3 + 5)/2 = 4: Có t(4) = 23 = N/2 và m(4) = 4,5 = μ nên f(4) = 0 (thấp nhất, hoàn toàn không tối ưu vì hai đỉnh lớn 11 tại g = 4 và g = 5 bị cắt đôi làm hai lớp có cùng trung bình 4,5).'
        )
        b_step['result'] = 'Hàm f(g) đạt cực đại tại hai mức rời nhau g = 3 và g = 5 (f ≈ 9,52381), trong khi mức giữa g = 4 có f(4) = 0 không tối ưu ⇒ Tuyệt đối không lấy trung bình mà chọn một nghiệm cực đại θ = 3 (hoặc θ = 5).'
        add('Câu (b) — Ví dụ nhiều ngưỡng cực đại',b_step)
    elif ident in ['bank-3-10','bank-3-11','uyen-7-T1','uyen-7-T2']:
        parts=morph_parts(s[0]);prefix='Câu (a)' if ident.startswith('uyen') else 'Phép tính'
        add(prefix+' — '+('Co và giãn ảnh' if ident.startswith('uyen') else 'Co ảnh'),parts[0])
        add(prefix+' — '+('Co và giãn ảnh' if ident.startswith('uyen') else 'Giãn ảnh'),parts[1])
        if len(parts)>2:add(('Câu (b)' if ident=='uyen-7-T2' else 'Đối chiếu quy ước')+' — SE phản xạ và giãn chuẩn',*parts[2:])
        elif ident=='uyen-7-T1':add('Câu (b) — Số điểm 1 và tác dụng',plain('Đếm số điểm ảnh bằng 1 của X, X₁, X₂ và nhận xét tác dụng hình thái.',s[0]['result']))
    elif ident=='uyen-7-T3':
        parts=morph_parts(s[0])
        add('Câu (a) — Co với hai SE',
            take(parts[0], lead='Tính ảnh co X ⊖ B₁ với phần tử cấu trúc chữ thập B₁.'),
            take(s[1],lead='Tính ảnh co X ⊖ B₂ với phần tử cấu trúc vuông B₂ (3×3).',
                 formula=r'E_2(p)=\bigwedge_{b\in B_2}X(p+b)',_guide='morph',text=None,
                 result='Thu được ma trận ảnh co X ⊖ B₂ gồm 4 điểm ảnh bằng 1 tại (3,4), (4,4), (4,5), (5,5).'))
        add('Câu (b) — Giãn với SE chữ thập',take(parts[1], lead='Tính ảnh giãn X ⊕ B₁ với phần tử cấu trúc chữ thập B₁.'))
        add('Câu (c) — So sánh và chứng minh bao hàm',take(s[1],lead='So sánh số điểm 1 của X ⊖ B₁ với X ⊖ B₂ và chứng minh tính chất bao hàm.',blocks=None))
    elif ident in ['uyen-7-T4','uyen-7-T5']:
        b=s[0]['blocks'];opening=ident.endswith('T4')
        first_ones = [f'({r+1},{c+1})' for r, row in enumerate(b[0]['rows']) for c, x in enumerate(row) if x == 1]
        second_ones = [f'({r+1},{c+1})' for r, row in enumerate(b[1]['rows']) for c, x in enumerate(row) if x == 1]
        add('Câu (a) — '+('Co' if opening else 'Giãn')+' trung gian',
            take(s[0],lead='Thực hiện phép '+('co E = A ⊖ B' if opening else 'giãn D = A ⊕ B')+' trên ảnh gốc A.',
                 blocks=[b[0]],
                 formula=r'E(p)=\bigwedge_{b\in B}A(p+b)' if opening else r'D(p)=\bigvee_{b\in B}A(p+b)',
                 substitution=s[0]['substitution'].splitlines()[0],
                 result=f'Thu được ma trận {"A ⊖ B" if opening else "A ⊕ B"} gồm {len(first_ones)} điểm ảnh bằng 1.',
                 _guide='morph'))
        add('Câu (b) — '+('Mở' if opening else 'Đóng')+' ảnh',
            take(s[0],lead='Thực hiện phép '+('giãn trên ảnh co để được ảnh mở A ∘ B = (A ⊖ B) ⊕ B.' if opening else 'co trên ảnh giãn để được ảnh đóng A • B = (A ⊕ B) ⊖ B.'),
                 blocks=[b[1]],
                 substitution=s[0]['substitution'].splitlines()[1],
                 result=f'Thu được ma trận ảnh {"mở A ∘ B" if opening else "đóng A • B"} gồm {len(second_ones)} điểm ảnh bằng 1.'))
        add('Câu (c) — Giải thích các chi tiết thay đổi',plain('Đối chiếu ảnh đầu vào A với ảnh kết quả và giải thích theo nguyên lý hình thái.',s[0]['result']))
    elif ident=='uyen-7-T6':
        b=s[0]['blocks']
        add('Câu (a) — Tính mở và đóng',
            take(s[0],lead='Tính ảnh mở A ∘ B = (A ⊖ B) ⊕ B và ảnh đóng A • B = (A ⊕ B) ⊖ B với SE vuông 3×3.',
                 blocks=b,
                 substitution='\n'.join(s[0]['substitution'].splitlines()[:2]),
                 result='Thu được ma trận ảnh mở O = A ∘ B (12 điểm 1) và ảnh đóng C = A • B (24 điểm 1) như trên.'))
        add('Câu (b) — Kiểm tra bao hàm',
            plain('Kiểm tra trực tiếp quan hệ bao hàm A ∘ B ⊆ A ⊆ A • B trên từng điểm ảnh.',
                  '• Số lượng điểm ảnh bằng 1 trên ba ma trận: ảnh mở O = A ∘ B có 12 điểm 1, ảnh gốc A có 21 điểm 1 và ảnh đóng C = A • B có 24 điểm 1.\n'
                  '• Kiểm tra A ∘ B ⊆ A: Toàn bộ 12 điểm bằng 1 của ảnh mở A ∘ B (khối chữ nhật hàng 3..6, cột 5..7) đều là điểm bằng 1 trong ảnh gốc A.\n'
                  '• Kiểm tra A ⊆ A • B: Toàn bộ 21 điểm bằng 1 của ảnh gốc A đều vẫn giữ giá trị 1 trong ảnh đóng A • B (ảnh đóng chỉ bổ sung thêm 3 điểm 1 tại lỗ (4,4) và hai góc lõm (2,5), (2,6)).\n'
                  '• Kết luận: Quan hệ bao hàm A ∘ B ⊆ A ⊆ A • B được nghiệm đúng hoàn toàn trên kết quả tính được.'))
        add('Câu (c) — Lặp lại và tính lũy đẳng',
            take(s[0],lead='Tính (A ∘ B) ∘ B và (A • B) • B, so sánh với câu (a) và rút ra tính chất.',
                 formula=r'(A\circ B)\circ B=A\circ B,\quad (A\bullet B)\bullet B=A\bullet B',
                 _guide='openclose',blocks=[b[1],b[2]],
                 substitution='• Mở lần 2 trên O = A ∘ B (khối đặc 4×3 ở hàng 3..6, cột 5..7): khi co O bằng SE 3×3 thu được đúng 2 điểm (4,6), (5,6); giãn lại bằng SE 3×3 thu được lại chính khối 4×3 ban đầu ⇒ (A ∘ B) ∘ B = A ∘ B.\n'
                              '• Đóng lần 2 trên C = A • B: giãn C bằng SE 3×3 rồi co lại vẫn thu được đúng 24 điểm 1 của C ⇒ (A • B) • B = A • B.',
                 result='Kết quả áp dụng phép mở hoặc phép đóng lần thứ hai với cùng phần tử cấu trúc B không làm ảnh thay đổi so với lần thứ nhất. Đây là tính chất lũy đẳng (idempotence) của phép mở và phép đóng.',text=None))
        add('Câu (d) — Vì sao mất phần bên trái',plain('Giải thích nguyên nhân toàn bộ phần bên trái (cột 2..4) bị xóa sau phép mở dù rộng đúng 3 điểm ảnh.',s[0]['result']))
    elif ident=='uyen-7-T7':
        e_ones_t7 = [f'({r+1},{c+1})' for r, row in enumerate(s[0]['blocks'][0]['rows']) for c, x in enumerate(row) if x == 1]
        for letter,title,formula,block in [('a','Ảnh co E',r'E=A\ominus s',s[0]['blocks'][0]),('b','Phần bù Eᶜ',r'E^c(r,c)=1-E(r,c)',s[0]['blocks'][1]),('c','Biên trong và số điểm',r'\beta(A)=A\cap E^c',s[0]['blocks'][2])]:
            explanation={
              'a':f'Đặt tâm cửa sổ vuông s (3×3) lên từng điểm của ảnh A (6×10, ngoài biên ảnh coi bằng 0):\n'
                  f'• Mọi điểm nằm ở hàng 1, hàng 6, cột 1, cột 10 hoặc kề các ô 0 của A đều có ít nhất một ô trong cửa sổ 3×3 bằng 0 nên E(r,c) = 0.\n'
                  f'• Chỉ có {len(e_ones_t7)} điểm lõi bên trong có toàn bộ 9 ô lân cận 3×3 đều bằng 1 nên nhận E(r,c) = 1: {", ".join(e_ones_t7)}.',
              'b':f'Đảo giá trị nhị phân 0 ↔ 1 tại từng điểm của ma trận E (kích thước 6×10 = 60 điểm):\n'
                  f'• 8 vị trí có E(r,c) = 1 (tại {", ".join(e_ones_t7)}) đổi thành Eᶜ(r,c) = 0.\n'
                  f'• 52 vị trí còn lại có E(r,c) = 0 đổi thành Eᶜ(r,c) = 1.',
              'c':s[0]['substitution']}[letter]
            method={'a':'Đặt tâm s vuông 3×3 lên từng điểm (r,c), gán E(r,c) = 1 khi cả 9 điểm trong cửa sổ 3×3 đều thuộc A.',
                    'b':'Giữ nguyên kích thước khung ảnh 6×10 của E, thay mỗi phần tử 0 bằng 1 và mỗi phần tử 1 bằng 0 theo công thức Eᶜ = 1 − E.',
                    'c':'Thực hiện phép giao (AND từng điểm ảnh) giữa ảnh gốc A và phần bù Eᶜ để giữ lại các điểm thuộc A nhưng không thuộc lõi E.'}[letter]
            symbols={'a':'A là ảnh nhị phân đối tượng (6×10, gồm 52 điểm 1); s là phần tử cấu trúc vuông 3×3; ⊖ là phép co; E là ảnh co.',
              'b':'E là ma trận ảnh co vừa tính ở câu (a); Eᶜ là ma trận phần bù của E trong khung ảnh 6×10.',
              'c':'A là ảnh gốc (52 điểm 1); Eᶜ là phần bù của ảnh co; β(A) = A − (A ⊖ s) = A ∩ Eᶜ là ảnh biên trong của đối tượng.'}[letter]
            res_map = {
              'a': f'Thu được ma trận ảnh co E = A ⊖ s gồm {len(e_ones_t7)} điểm ảnh bằng 1 như trên.',
              'b': f'Thu được ma trận phần bù Eᶜ gồm {60 - len(e_ones_t7)} điểm bằng 1 và {len(e_ones_t7)} điểm bằng 0 như trên.',
              'c': s[0].get('result')
            }[letter]
            add(f'Câu ({letter}) — {title}',take(s[0],lead={'a':'Tính ảnh co E = A ⊖ s với phần tử cấu trúc vuông 3×3.','b':'Tính ma trận phần bù Eᶜ của ảnh co E.','c':'Tính biên trong β(A) = A − (A ⊖ s) = Eᶜ AND A và đếm số điểm biên.'}[letter],formula=formula,symbols=symbols,substitution=explanation,method=method,blocks=[block],_guide='boundary',result=res_map))
    elif ident=='uyen-7-T8':
        add('Câu (a) — Hai đường biên',take(s[0], result='Thu được hai ma trận đường biên β₁(A) (13 điểm 1) và β₂(A) (11 điểm 1) như trên.'))
        add('Câu (b) — Khác biệt và liên thông',plain('Chỉ ra các vị trí khác nhau giữa β₁(A), β₂(A) và xác định tính liên thông 4 / liên thông 8.',s[0]['result']))
    elif ident=='uyen-7-T9':
        a=take(s[0],blocks=s[0]['blocks'][:-1]);add('Câu (a) — Lặp lan hạt giống',a)
        add('Câu (b) — Hợp với đường biên',take(s[0],lead='Lấy hợp (OR) của tập vùng trong X_k khi dừng với đường biên A để được ảnh làm đầy A′.',
            formula=r"A'=X_k\cup A",blocks=s[0]['blocks'][-1:],
            substitution='Thực hiện phép hợp (OR từng điểm ảnh) giữa tập điểm bên trong X₄ (9 điểm 1) vừa tìm được ở câu (a) với ảnh đường biên A ban đầu (14 điểm 1).',
            result='Thu được ảnh đối tượng đã làm đầy A′ = X₄ ∪ A gồm 14 + 9 = 23 điểm ảnh bằng 1 như trên.',_guide='grow'))
        add('Câu (c) — Thay SE và chỉ ra chỗ rò',*s[1:])
    elif ident=='uyen-7-T10':
        add('Câu (a) — Hai hạt giống',s[0])
        b_step = deepcopy(s[1])
        b_step['substitution'] += (
            '\n• Phạm vi được tô khi X₀ = {(3,3)}: Quá trình lặp dừng ở k = 2 và chỉ làm đầy được duy nhất vùng kín bên trái (4 điểm bên trong, hợp với biên thành 28 điểm 1), còn vùng kín bên phải hoàn toàn không được tô.\n'
            '• Số điểm hạt giống tối thiểu: Vì mỗi hạt giống chỉ lan được trong miền liên thông chứa nó, nếu ảnh có m vùng khép kín tách rời nhau thì phải chọn ít nhất m điểm bắt đầu X₀ (mỗi vùng kín ít nhất 1 hạt giống).'
        )
        b_step['result'] = 'Khi X₀ chỉ có 1 điểm (3,3), chỉ vùng kín bên trái được làm đầy; tổng quát với m vùng khép kín tách rời cần tối thiểu m điểm hạt giống.'
        add('Câu (b) — Một hạt giống',b_step)
        add('Câu (c) — Nền ngoài và cách tô toàn bộ',*s[2:])
    elif ident=='uyen-7-T11':
        s_b = deepcopy(s[1])
        s_b['substitution'] += '\n• Giải thích sự khác nhau so với câu (a): Tại góc (3,2) và (4,3), hai điểm ảnh bằng 1 chỉ tiếp xúc chéo với nhau (8-liên thông nhưng không 4-liên thông); khi dùng B vuông 3×3 (8 hướng) ở câu (a) vết lan đi qua được cặp điểm chéo (3,2) → (4,3) để lấy trọn 5 điểm, còn khi dùng B chữ thập (4 hướng) ở câu (b) vết lan bị chặn lại tại (3,2) nên chỉ trích được 3 điểm {(2,2), (2,3), (3,2)}.'
        for l,title,v in zip('abcd',['SE vuông, hạt (2,2)','SE chữ thập','Hạt (2,7)','Đếm thành phần'],[s[0], s_b, s[2], s[3]]):add(f'Câu ({l}) — {title}',v)
    elif ident in ['bank-3-8','bank-3-9']:
        rows = s[0]['blocks'][1]['rows']; nb = sum(r[1] for r in rows); n1 = 4*nb; n2 = sum(r[1]*len(r[3]) for r in rows)
        freq_tbl = deepcopy(s[0]['blocks'][1]); freq_tbl['headers'] = ['khối (2 hàng viết liền)','số lần','xác suất']; freq_tbl['rows'] = [r[:3] for r in rows]
        freq_tbl['caption'] = 'Bảng tần suất và xác suất các khối 2×2'
        add('Phần 1 — Chia khối 2×2 và lập bảng tần suất', take(s[0], blocks=[s[0]['blocks'][0], freq_tbl]))
        add('Phần 2 — Cây Huffman, bảng mã và ma trận mã hóa I_kq', take(s[1], blocks=[s[1]['blocks'][0], s[0]['blocks'][1], s[1]['blocks'][1]]))
        bit_terms = ' + '.join(f'{r[1]}·{len(r[3])}' for r in rows)
        add('Phần 3 — Tính dung lượng bit và tỷ lệ nén CR', take(s[2],
            lead='Tính số bit trước mã hóa N₁, số bit sau mã hóa N₂ và tỷ lệ nén CR.',
            formula=r'N_1=M\cdot N,\quad N_2=\sum_i n_i\ell_i,\quad C_R=\frac{N_1}{N_2}',
            substitution=f'• Số bit trước khi mã hóa: N₁ = 6 × 20 = 4 × {nb} = {n1} bit.\n'
                         f'• Số bit sau khi mã hóa: N₂ = ∑ n_i · ℓ_i = {bit_terms} = {n2} bit.\n'
                         f'• Tỷ lệ nén: CR = N₁ / N₂ = {n1} / {n2} ≈ {n1/n2:.5f} (làm tròn 2 chữ số thập phân: CR ≈ {n1/n2:.2f}).',
            result=f'Vậy số bit trước mã hóa là N₁ = {n1} bit, số bit sau mã hóa là N₂ = {n2} bit và tỷ lệ nén đạt CR = {n1}/{n2} ≈ {n1/n2:.2f}.'))
    elif ident=='uyen-3-T2':
        add('Phần 1 — Làm trơn biểu đồ tần suất với W = 3 và W = 5', s[0], s[1])
        add('Phần 2 — So sánh kết quả giữa W = 3 và W = 5', s[2])
    else:return finish_other(ident,s)
    return [annotate(v) for v in groups]


def finish_other(ident,s):
    # Compression has many source subparts; keep each numerical result with its own question.
    g=[]
    def add(title,*steps):g.extend(label(steps,title))
    if ident=='uyen-6-T1':
        rows=s[0]['blocks'][1]['rows'];nb=sum(r[1] for r in rows);n1=4*nb;n2=sum(r[1]*len(r[3]) for r in rows)
        entropy=-sum((r[1]/nb)*math.log2(r[1]/nb) for r in rows);avg=n2/nb
        freq=deepcopy(s[0]['blocks'][1]);freq['headers']=freq['headers'][:3];freq['rows']=[r[:3] for r in rows]
        freq['caption']='Bảng tần suất và xác suất các khối 2×2'
        add('Câu (a) — Tần suất khối',take(s[0],formula=r'p_i=\frac{n_i}{N_b},\quad \sum_i n_i=N_b',blocks=[s[0]['blocks'][0],freq]))
        add('Câu (b) — Cây và bảng mã',take(s[1],
            lead='Xây dựng cây Huffman và lập bảng từ mã cho các khối 2×2.',
            result='Từ bảng ghép nút cây Huffman (nhánh trái = 0, nhánh phải = 1), ta thu được bảng từ mã Huffman tối ưu cho 8 mẫu khối 2×2 như trên.',
            blocks=[s[1]['blocks'][0],s[0]['blocks'][1]]))
        add('Câu (c) — Ma trận mã',plain('Thay từng khối 2×2 trong ảnh bằng từ mã Huffman tương ứng để viết ma trận mã hóa I_kq.',
          '• Quy tắc ánh xạ: Mỗi phần tử tại hàng r, cột c (r ∈ {1..3}, c ∈ {1..10}) của ma trận I_kq là chuỗi bit từ mã Huffman của khối 2×2 tại đúng vị trí đó trong ảnh gốc I.\n'
          '• Đối chiếu với bảng mã ở câu (b): Khối 0000 thay bằng "0", khối 0011 thay bằng "100", khối 1111 thay bằng "111", ..., thu được ma trận mã hóa 3×10 dưới đây.',
          method='Đối chiếu từng khối 2×2 trên ma trận chia khối ở câu (a) với bảng mã Huffman ở câu (b) để ghi từ mã vào đúng tọa độ khối (ví dụ khối '+str(rows[0][0])+' thay bằng từ mã "'+str(rows[0][3])+'").',
          blocks=s[1]['blocks'][1:]))
        bit_terms = ' + '.join(f'{r[1]}·{len(r[3])}' for r in rows)
        add('Câu (d) — Số bit và tỷ lệ nén',take(s[2],
          lead='Tính số bit trước mã hóa n₁, số bit sau mã hóa n₂, tỷ lệ nén CR và dư thừa tương đối RD.',
          formula=r'n_2=\sum_i n_i\ell_i,\quad C_R=\frac{n_1}{n_2},\quad R_D=1-\frac{n_2}{n_1}',
          substitution=f'• Số bit trước khi mã hóa: n₁ = 6 × 20 = 4 × {nb} = {n1} bit.\n'
                       f'• Số bit sau khi mã hóa: n₂ = ∑ n_i · ℓ_i = {bit_terms} = {n2} bit.\n'
                       f'• Tỷ lệ nén: CR = n₁ / n₂ = {n1} / {n2} ≈ {n1/n2:.5f}.\n'
                       f'• Dư thừa dữ liệu tương đối: RD = 1 − 1/CR = 1 − {n2}/{n1} = {n1-n2}/{n1} ≈ {1-n2/n1:.5f}.',
          result=f'Kết quả: n₁ = {n1} bit; n₂ = {n2} bit; tỷ lệ nén CR = {n1}/{n2} ≈ {n1/n2:.5f}; dư thừa tương đối RD = {n1-n2}/{n1} ≈ {1-n2/n1:.5f}.'))
        h_terms = ' + '.join(f'({r[1]}/{nb})·log₂({r[1]}/{nb})' for r in rows)
        add('Câu (e) — Entropy và hiệu suất',take(s[2],
          lead='Tính entropy H, độ dài mã trung bình L và hiệu suất mã hóa η = H / L.',
          formula=r'H=-\sum_i p_i\log_2p_i,\quad L=\frac{n_2}{N_b},\quad\eta=\frac{H}{L}',
          substitution=f'• Entropy nguồn khối 2×2: H = −∑ p_i · log₂(p_i) = −[{h_terms}] ≈ {entropy:.5f} bit/khối.\n'
                       f'• Độ dài từ mã trung bình: L = ∑ p_i · ℓ_i = n₂ / N_b = {n2} / {nb} ≈ {avg:.5f} bit/khối.\n'
                       f'• Hiệu suất của bộ mã Huffman: η = H / L ≈ {entropy:.5f} / {avg:.5f} ≈ {entropy/avg:.5f} (tức {100*entropy/avg:.2f}%).',
          result=f'Kết quả: H ≈ {entropy:.5f} bit/khối; L = {n2}/{nb} ≈ {avg:.5f} bit/khối; hiệu suất η = H/L ≈ {entropy/avg:.5f} ({100*entropy/avg:.2f}%).',
          _guide='huff-rate'))
    elif ident=='uyen-6-T2':
        rows=s[0]['blocks'][1]['rows'];m=len(rows);nb=sum(r[1] for r in rows);fixed=math.ceil(math.log2(m));n1=nb*4;n2_huff=sum(r[1]*len(r[3]) for r in rows);n2=nb*fixed
        freq_tbl = deepcopy(s[0]['blocks'][1]); freq_tbl['headers'] = ['khối (2 hàng viết liền)','số lần','xác suất']; freq_tbl['rows'] = [r[:3] for r in rows]
        bit_terms = ' + '.join(f'{r[1]}·{len(r[3])}' for r in rows)
        add('Câu (a) — Mã hóa Huffman và tỷ lệ nén',
            take(s[0], blocks=[s[0]['blocks'][0], freq_tbl]),
            take(s[1], blocks=[s[1]['blocks'][0], s[0]['blocks'][1], s[1]['blocks'][1]]),
            take(s[2], lead='Tính số bit trước/sau mã hóa và tỷ lệ nén CR của mã Huffman.',
                 formula=r'n_1=4N_b,\quad n_2=\sum_i n_i\ell_i,\quad C_R=\frac{n_1}{n_2}',
                 substitution=f'• Số bit trước mã hóa: n₁ = 6 × 16 = 4 × {nb} = {n1} bit.\n'
                              f'• Số bit sau mã hóa Huffman: n₂ = ∑ n_i · ℓ_i = {bit_terms} = {n2_huff} bit.\n'
                              f'• Tỷ lệ nén: CR = n₁ / n₂ = {n1} / {n2_huff} ≈ {n1/n2_huff:.5f}.',
                 result=f'Mã hóa Huffman sử dụng n₂ = {n2_huff} bit (so với n₁ = {n1} bit ban đầu), đạt tỷ lệ nén CR = {n1}/{n2_huff} ≈ {n1/n2_huff:.5f}.'))
        add('Câu (b) — Đổi nhánh hoặc hòa tần suất',plain('Giải thích ảnh hưởng của việc hoán đổi hai ký hiệu cùng tần suất (n = 4) hoặc đảo nhãn nhánh 0/1.',
            '• Bộ từ mã cụ thể có thay đổi: Khi đổi thứ tự ghép giữa hai mẫu khối có cùng tần suất n = 4 (như khối 0101 và khối 1101) hoặc đảo nhãn nhánh trái/phải (0 ↔ 1) tại một nút, các từ mã nhị phân gán cho từng khối và chuỗi bit mã hóa cụ thể sẽ thay đổi.\n'
            f'• Tổng số bit sau mã hóa n₂ = {n2_huff} bit và tỷ lệ nén CR hoàn toàn KHÔNG thay đổi: Hai ký hiệu có cùng tần suất n_i = 4 khi hoán đổi vị trí chỉ đổi chỗ giữa hai lá có độ sâu (hoặc đóng góp tổng n_i·ℓ_i) tương đương trên cây tối ưu.\n'
            f'• Bảo toàn độ dài mã: Việc đảo nhãn 0 ↔ 1 ở bất kỳ nút nào trên cây không làm thay đổi độ dài ℓ_i của các từ mã nên tổng số bit n₂ = ∑ n_i·ℓ_i luôn giữ nguyên giá trị tối ưu {n2_huff} bit.'))
        add('Câu (c) — Mã độ dài cố định',dict(
          lead='Tính số bit mỗi khối, dung lượng n₂ và tỷ lệ nén CR khi dùng mã độ dài cố định rồi so sánh.',
          formula=r'b=\lceil\log_2 M\rceil,\quad n_{2,\text{cố định}}=N_b\cdot b,\quad C_R=\frac{n_1}{n_{2,\text{cố định}}}',
          symbols='M là số mẫu khối 2×2 khác nhau xuất hiện trong ảnh; b là số bit cố định cho mỗi khối; N_b là tổng số khối 2×2; n₁, n₂ là tổng số bit trước và sau mã hóa.',
          method='Tìm số nguyên nhỏ nhất b thỏa 2^b ≥ M (tức b = ⌈log₂ M⌉), nhân b với tổng số khối N_b để có n₂ rồi tính CR = n₁/n₂ và đối chiếu với câu (a).',
          substitution=f'• Ảnh có M = {m} mẫu khối 2×2 khác nhau ⇒ Mỗi khối cần ít nhất: b = ⌈log₂({m})⌉ = {fixed} bit/khối (vì 2² = 4 < {m} ≤ 2³ = 8).\n'
                       f'• Tổng số bit sau mã hóa cố định: n₂ = N_b × b = {nb} × {fixed} = {n2} bit.\n'
                       f'• Tỷ lệ nén của mã cố định: CR = n₁ / n₂ = {n1} / {n2} = {n1/n2:.5f}.\n'
                       f'• So sánh với mã Huffman ở câu (a): Mã cố định gán đều {fixed} bit cho mọi khối nên tốn {n2} bit, trong khi mã Huffman gán từ mã ngắn (2 bit) cho hai khối xuất hiện nhiều nhất (1111 và 1000) nên chỉ tốn {n2_huff} bit (tiết kiệm được {n2 - n2_huff} bit).',
          result=f'Mã độ dài cố định cần b = {fixed} bit/khối, n₂ = {n2} bit, CR ≈ {n1/n2:.5f} (kém hiệu quả hơn mã Huffman có n₂ = {n2_huff} bit, CR ≈ {n1/n2_huff:.5f}).'))
    elif ident=='uyen-6-T3':
        add('Câu (a) — Tính tiền tố',plain('Chứng minh bảng mã đã cho là mã tiền tố và giải thích khả năng giải mã tức thời.',
            '• Xét 5 từ mã trong bảng: A = "0", B = "10", C = "110", D = "1110", E = "1111".\n'
            '• Từ mã của A ("0") bắt đầu bằng bit 0, trong khi cả 4 từ mã B, C, D, E đều bắt đầu bằng bit 1 ⇒ "0" không là tiền tố của bất kỳ từ mã nào khác.\n'
            '• Từ mã của B ("10") có bit thứ hai là 0, trong khi C, D, E đều có hai bit đầu là "11" ⇒ "10" không là tiền tố của C, D, E.\n'
            '• Từ mã của C ("110") có bit thứ ba là 0, trong khi D và E đều có ba bit đầu là "111" ⇒ "110" không là tiền tố của D, E; hai từ mã D ("1110") và E ("1111") cùng dài 4 bit và khác nhau ở bit cuối ⇒ Vậy đây là bộ mã tiền tố (prefix code).\n'
            '• Khả năng giải mã tức thời: Vì không có từ mã nào là phần đầu của từ mã khác (mỗi từ mã ứng với một nút lá riêng biệt trên cây nhị phân), khi đọc từng bit từ trái sang phải, hễ chuỗi bit khớp với một từ mã thì bộ giải mã xuất ngay ký hiệu đó mà không cần đọc thử các bit tiếp theo.'))
        add('Câu (b) — Giải mã và dựng ảnh',s[0]);add('Câu (c) — Tỷ lệ nén',s[1]);add('Câu (d) — Đảo bit và nhận xét',s[2])
    elif ident=='uyen-6-T4':
        add('Câu (a) — Mã hóa và giải mã',*s[:2]);add('Câu (b) — Số bit và tỷ lệ nén',s[2])
        add('Câu (c) — Ý tưởng và hạn chế',plain('Nêu ý tưởng cơ bản của mã hóa LZW, vấn đề phát sinh và cách giải quyết.',
            '• Ý tưởng cơ bản của LZW: Là phương pháp nén từ điển thích nghi — tự động ghi nhớ các chuỗi ký hiệu vừa gặp vào từ điển với mã số mới để khi gặp lại chuỗi đó sẽ thay thế cả chuỗi bằng một mã số duy nhất.\n'
            '• Tự tái tạo từ điển ở phía nhận: Bộ giải mã tự dựng lại đúng từ điển đó theo cùng quy tắc từ luồng mã nhận được nên không cần truyền bảng từ điển trên đường truyền.\n'
            '• Vấn đề tràn bộ nhớ từ điển và cách giải quyết: Khi nén dữ liệu lớn, số mục từ điển tăng liên tục gây đầy bộ nhớ hoặc làm tăng số bit mỗi từ mã; giải quyết bằng cách giới hạn kích thước từ điển tối đa (ví dụ 2¹² = 4096 mục), khi đầy thì đóng băng từ điển hoặc phát mã xóa (CLEAR) để khởi tạo lại.\n'
            '• Vấn đề gặp mã chưa có trong từ điển khi giải mã (dạng chuỗi KwKwK): Khi mã nhận được bằng đúng chỉ số mục từ điển kế tiếp sắp tạo, bộ giải mã khôi phục chính xác bằng quy tắc chuẩn entry = w + first(w).'))
    elif ident=='uyen-6-T7':
        encoded,decoded=s[0]['result'].split(' Giải mã ',1)
        add('Câu (a) — Loạt 0 trước bit 1',take(s[0],result=encoded),plain('Giải mã chuỗi mã RLC 0110 0000 1100 0011 0001 1001 theo cùng quy ước.',
          '• Đổi từng từ mã 4 bit sang số nguyên thập phân chỉ số lượng bit 0 liên tiếp:\n'
          '  0110₂ = 6;   0000₂ = 0;   1100₂ = 12;   0011₂ = 3;   0001₂ = 1;   1001₂ = 9.\n'
          '• Theo quy ước của đề, 5 nhóm đầu tiên mỗi nhóm biểu diễn k bit 0 đứng trước một bit 1, còn nhóm thứ 6 (1001₂ = 9) là đoạn bit 0 nằm ở cuối chuỗi:\n'
          '  (6 bit 0 + "1") + (0 bit 0 + "1") + (12 bit 0 + "1") + (3 bit 0 + "1") + (1 bit 0 + "1") + (9 bit 0 cuối).\n'
          '• Kết quả giải mã ' + decoded,
          method='Đổi mỗi nhóm 4 bit thành số thập phân k; viết k bit 0 theo sau bởi một bit 1 cho tất cả các nhóm trừ nhóm cuối cùng (nhóm cuối chỉ viết k bit 0 tận cùng).'))
        add('Câu (b) — Ký tự và số lần lặp',s[1]);add('Câu (c) — Cặp giá trị–độ dài',s[2])
    elif ident=='uyen-6-T8':
        add('Câu (a) — Hệ số DC T(0,0)',take(s[0],
            lead='Tính hệ số một chiều (DC) T(0,0) của khối ảnh P(x,y) 8×8.',
            substitution=s[0]['substitution'].splitlines()[0] + '\n' + s[0]['substitution'].splitlines()[1],
            result='Vậy hệ số DC của khối ảnh là T(0,0) = 560.'))
        add('Câu (b) — Ba hệ số T(0,v)',take(s[0],
            lead='Tính các hệ số tần số ngang T(0,1), T(0,2) và T(0,3).',
            substitution='\n'.join(s[0]['substitution'].splitlines()[2:]) + '\n' + s[0]['result'].split(' Các hàng')[0],
            result='Kết quả: T(0,1) ≈ −289,96424;  T(0,2) = 0;  T(0,3) ≈ 101,82151.'))
        add('Câu (c) — Các hệ số bằng 0',plain('Giải thích vì sao T(u,v) = 0 với mọi u ≥ 1 và T(0,v) = 0 với mọi v chẵn khác 0.',
            '• Đặc trưng của khối ảnh P(x,y): Cả 8 hàng của P đều giống hệt nhau nên P(x,y) = P(0,y) chỉ phụ thuộc vào chỉ số cột y mà không phụ thuộc vào chỉ số hàng x.\n'
            '• Vì sao T(u,v) = 0 với mọi u ≥ 1: Khi tách tổng kép theo x và theo y, ta có T(u,v) = (1/4)C(u)C(v) · [∑_{y=0..7} P(0,y)cos((2y+1)vπ/16)] · [∑_{x=0..7} cos((2x+1)uπ/16)]; do tính trực giao của hàm cơ sở cosin rời rạc, với mọi u ∈ {1..7} tổng theo x luôn bằng ∑_{x=0..7} cos((2x+1)uπ/16) = 0 ⇒ T(u,v) = 0.\n'
            '• Vì sao T(0,v) = 0 với mọi v chẵn khác 0 (v ∈ {2, 4, 6}): Trên nửa trái y ∈ {0..3} (P = 30 không đổi) và nửa phải y ∈ {4..7} (P = 110 không đổi), khi v chẵn dương thì các hạng tử cos((2y+1)vπ/16) đối xứng trái dấu và tự triệt tiêu từng cặp (y = 0 với y = 3, y = 1 với y = 2; tương tự y = 4 với y = 7, y = 5 với y = 6) làm cả hai tổng 4 cột đầu và 4 cột sau đều bằng 0 ⇒ T(0,v) = 0.'))
        add('Câu (d) — Khôi phục chỉ bằng DC',s[1])
    elif ident=='uyen-6-T9':
        add('Câu (a) — Lượng tử hóa',take(s[0],result='Thu được ma trận hệ số sau lượng tử hóa T′(u,v) kích thước 8×8 như trên.'))
        add('Câu (b) — Đếm hệ số khác 0',plain('Đếm số lượng hệ số khác 0 trên ma trận T′(u,v) sau lượng tử hóa.',
            '• Tổng số hệ số của khối 8×8: 8 × 8 = 64 hệ số.\n'
            '• Số lượng hệ số khác 0 sau lượng tử hóa: Còn 18 hệ số khác 0 (gồm 1 hệ số DC là T′(0,0) = 27 và 17 hệ số AC tập trung ở góc tần số thấp phía trên–trái).\n'
            '• Số lượng hệ số bằng 0: Toàn bộ 64 − 18 = 46 hệ số AC ở vùng tần số cao đều bị làm tròn về 0.',
            method='Duyệt toàn bộ 64 phần tử của ma trận T′(u,v) ở câu (a) sau khi đã làm tròn về số nguyên để đếm tổng số vị trí có giá trị khác 0 (bao gồm cả hệ số DC và các hệ số AC).'))
        add('Câu (c) — Vector zig-zag',take(s[1],
            lead='Quét ma trận T′(u,v) theo đường chéo zig-zag thành vector 1×64.',
            formula=None,blocks=None,
            substitution=s[1]['substitution'].splitlines()[0] + '\n' + s[1]['substitution'].splitlines()[1],
            result='Vector 1×64 sau khi quét zig-zag có phần tử đầu tiên là DC = 27, có 19 hệ số AC khác 0 nằm trong 28 vị trí đầu và 44 vị trí cuối cùng liên tiếp đều bằng 0.',
            method='Bắt đầu từ góc trên–trái (0,0), duyệt lần lượt theo các đường chéo phụ u + v = const với chiều đi lên và đi xuống luân phiên cho tới góc dưới–phải (7,7).'))
        add('Câu (d) — RLE các AC',take(s[1],
            lead='Mã hóa loạt dài (RLE) cho 63 hệ số AC thành các cặp (skip, value).',
            substitution='Duyệt 63 hệ số AC (từ phần tử thứ 2 đến phần tử thứ 64 của vector zig-zag ở câu c), đếm số lượng số 0 (skip) đứng ngay trước mỗi hệ số khác 0 (value) và kết thúc dãy 44 số 0 cuối bằng EOB = (0, 0).'))
        add('Câu (e) — Giải lượng tử và sai số',s[2])
    elif ident=='uyen-6-T10':
        add('Câu (a) — Dãy DPCM',take(s[0],
            lead='Tính dãy các giá trị hiệu mã hóa DPCM cho 8 hệ số DC liên tiếp.',
            formula=r'd_i=DC_i-DC_{i-1}\quad(DC_0=0)',
            substitution='Với hệ số DC của 8 khối là [58, 61, 67, 64, 72, 72, 69, 53] và quy ước DC₀ = 0:\n'
                         '• d₁ = 58 − 0 = 58;   d₂ = 61 − 58 = 3;   d₃ = 67 − 61 = 6;   d₄ = 64 − 67 = −3;\n'
                         '• d₅ = 72 − 64 = 8;   d₆ = 72 − 72 = 0;   d₇ = 69 − 72 = −3;   d₈ = 53 − 69 = −16.',
            blocks=None,result='Vậy dãy giá trị mã hóa DPCM của 8 khối là: 58, 3, 6, −3, 8, 0, −3, −16.'))
        add('Câu (b) — CAT, bit biên độ và tổng bit',s[0])
        add('Câu (c) — Khôi phục DC',take(s[1],
            result=f'Vậy dãy 8 giá trị DC khôi phục được là: {s[1]["result"].split(". ")[0].split(": ")[1]}.'))
        add('Câu (d) — Vì sao DPCM giảm bit',plain('Giải thích vì sao mã hóa vi sai DPCM giúp giảm số bit so với mã hóa trực tiếp từng hệ số DC.',
            '• Hệ số DC của mỗi khối 8×8 tỉ lệ thuận với độ sáng trung bình của khối đó (T(0,0) = 8·Ī), nên bản thân giá trị DC_i thường khá lớn (trong bài đều từ 53 đến 72, ứng với CAT = 6 hoặc CAT = 7, tốn 10..12 bit cho mỗi khối nếu mã hóa trực tiếp).\n'
            '• Giữa các khối 8×8 nằm kề nhau trong một bức ảnh tự nhiên, độ sáng trung bình thường biến thiên chậm (tương quan không gian cao) nên hiệu số d_i = DC_i − DC_{i−1} có độ lớn |d_i| nhỏ hơn rất nhiều (trong bài các hiệu từ khối 2 đến khối 8 chỉ nằm trong khoảng 0 đến 16, ứng với CAT từ 0 đến 5, chỉ tốn 2..8 bit/khối), nhờ đó giảm đáng kể tổng số bit cần truyền.'))
        add('Câu (e) — Mã hóa và giải mã AC',s[2])
    elif ident=='uyen-6-T11':
        add('Câu (a) — DCT',s[0])
        add('Câu (b) — Lượng tử hóa',take(s[1],result='Thu được ma trận hệ số sau lượng tử hóa I_Q = [[11, 0], [−2, 1]] như trên.'))
        add('Câu (c) — Zig-zag',plain('Quét ma trận I_Q theo thứ tự zig-zag thành vector 1×4.',
            '• Thứ tự quét đường chéo zig-zag trên khối 2×2 I_Q = [[11, 0], [−2, 1]]: đi qua (0,0) = 11 → (0,1) = 0 → (1,0) = −2 → (1,1) = 1.\n'
            '• Kết quả vector 1×4: [11, 0, −2, 1] (trong đó phần tử đầu tiên 11 là hệ số DC, ba phần tử sau [0, −2, 1] là các hệ số AC).',
            method='Đọc 4 phần tử của ma trận I_Q (2×2) lần lượt theo đúng thứ tự quét chéo zig-zag: (0,0) → (0,1) → (1,0) → (1,1).'))
        add('Câu (d) — Mã DC',s[2])
        add('Câu (e) — Mã AC và EOB',take(s[3],
            result='Chuỗi bit của các hệ số AC là: 1101101 + 001 = 1101101001 (10 bit). Không cần gửi mã EOB (1010) vì hệ số AC cuối cùng ở vị trí (1,1) bằng 1 ≠ 0 (đã hết khối 2×2).'))
        add('Câu (f) — Chuỗi bit toàn khối',plain('Ghép chuỗi bit DC và chuỗi bit AC để viết toàn bộ chuỗi bit của khối 2×2.',
            '• Chuỗi bit mã hóa hệ số DC (từ câu d): 01101 (5 bit).\n'
            '• Chuỗi bit mã hóa các hệ số AC (từ câu e): 1101101001 (10 bit).\n'
            '• Nối bit DC theo sau bởi bit AC, toàn bộ chuỗi bit của khối ảnh 2×2 là: 011011101101001 (tổng cộng 15 bit, so với ảnh gốc 2×2×8 = 32 bit).',
            method='Ghép nối tiếp chuỗi bit của hệ số DC ở câu (d) với chuỗi bit của các hệ số AC ở câu (e) theo đúng thứ tự truyền trong chuẩn JPEG.'))
        dequant,restored,original=s[4]['blocks'];q=s[1]['blocks'][0]['rows'];dq=dequant['rows'];rec=restored['rows'];origin=original['rows']
        add('Câu (g) — Giải nén và RMS',
          dict(lead='Giải lượng tử hóa để khôi phục ma trận hệ số DCT xấp xỉ Î_DCT = I_Q ⊙ Q.',
               formula=r'\widehat I_{DCT}(u,v)=I_Q(u,v)\cdot Q(u,v)',
               symbols='I_Q là ma trận hệ số lượng tử hóa ở câu (b); Q là bảng bước lượng tử 2×2 đề cho; ⊙ là phép nhân từng phần tử cùng vị trí; Î_DCT là ma trận hệ số DCT sau giải lượng tử.',
               method='Nhân từng phần tử I_Q(u,v) với bước lượng tử Q(u,v) ở cùng hàng u, cột v (nhân từng ô, không phải nhân hai ma trận).',
               substitution=f'Nhân từng ô tương ứng của I_Q = [[11, 0], [−2, 1]] với Q = [[2, 10], [3, 2]]:\n'
                            f'• Î_DCT(0,0) = 11 · 2 = {dq[0][0]};   Î_DCT(0,1) = 0 · 10 = {dq[0][1]} (so với I_DCT(0,1) gốc = 4);\n'
                            f'• Î_DCT(1,0) = (−2) · 3 = {dq[1][0]};   Î_DCT(1,1) = 1 · 2 = {dq[1][1]}.',
               result='Thu được ma trận hệ số DCT khôi phục Î_DCT = [[22, 0], [−6, 2]].',
               blocks=[dequant]),
          take(s[4],lead='Thực hiện biến đổi DCT ngược I′ = Tᵀ · Î_DCT · T để khôi phục khối ảnh 2×2.',
               formula=r"I'=T^T\,\widehat I_{DCT}\,T",
               symbols='T = Tᵀ = (1/√2)·[[1, 1], [1, −1]] là ma trận DCT 2 điểm; Î_DCT là ma trận hệ số vừa giải lượng tử; I′ là khối ảnh 2×2 sau giải nén.',
               method='Nhân ma trận Tᵀ với Î_DCT trước, sau đó nhân kết quả với T và rút gọn hệ số (1/√2)·(1/√2) = 1/2.',
               substitution=f'Với Tᵀ = T = (1/√2)·[[1, 1], [1, −1]]:\n'
                            f'• Bước 1: [[1, 1], [1, −1]] · [[22, 0], [−6, 2]] = [[22−6, 0+2], [22−(−6), 0−2]] = [[16, 2], [28, −2]].\n'
                            f'• Bước 2: Nhân tiếp với [[1, 1], [1, −1]] rồi chia 2:\n'
                            f'  I′(0,0) = (16 + 2)/2 = {rec[0][0]};   I′(0,1) = (16 − 2)/2 = {rec[0][1]};\n'
                            f'  I′(1,0) = (28 + (−2))/2 = {rec[1][0]};   I′(1,1) = (28 − (−2))/2 = {rec[1][1]}.',
               result='Thu được khối ảnh khôi phục sau giải nén I′ = [[9, 7], [13, 15]].',
               blocks=[restored]),
          dict(lead='Tính sai số căn quân phương e_rms giữa khối ảnh khôi phục I′ và khối ảnh gốc I.',
               formula=r'e_{rms}=\sqrt{\frac14\sum_{r=0}^1\sum_{c=0}^1\big(I(r,c)-I^{\prime}(r,c)\big)^2}',
               symbols='I(r,c) là mức xám ảnh gốc; I′(r,c) là mức xám ảnh khôi phục; e_rms là sai số căn quân phương trên 4 điểm ảnh của khối 2×2.',
               method='Tính độ lệch I(r,c) − I′(r,c) tại cả 4 vị trí, bình phương rồi cộng lại, chia cho 4 và lấy căn bậc hai.',
               substitution='Độ lệch tại 4 điểm ảnh giữa I = [[11, 5], [15, 13]] và I′ = [[9, 7], [13, 15]]:\n• '
                            + ';   '.join(f'({r},{c}): {origin[r][c]} − {rec[r][c]} = {origin[r][c]-rec[r][c]}' for r in range(2) for c in range(2)) + '.',
               result='Vậy sai số căn quân phương là: e_rms = √[(' + ' + '.join(f'({origin[r][c]-rec[r][c]})²' for r in range(2) for c in range(2)) + ')/4] = √(16/4) = √4 = ' + str(round(math.sqrt(sum((origin[r][c]-rec[r][c])**2 for r in range(2) for c in range(2))/4),5)) + '.',
               blocks=[original]))
    elif ident=='uyen-6-T12':
        for l,title,v in zip('abc',['Sai số RMS','Tỷ số SNR','Chất lượng và tỷ lệ nén'],s):add(f'Câu ({l}) — {title}',v)
    else:add('Bài giải',*s)
    return [annotate(v) for v in g]


def apply(solutions):
    for ident,value in solutions.items():value['steps']=organize(ident,value['steps'])
