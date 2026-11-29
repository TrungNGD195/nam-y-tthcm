"""All 67 numerical source problems, with worked formulas and computed results."""
from calculations import *

def M(s):return [[int(x) for x in row.split()] for row in s.split('/')]
SOLUTIONS={}
def put(id,title,ch,keys,steps,note=''):
    SOLUTIONS[id]=solution(title,ch,keys,steps,note)

I=M('1 2 1 3 2 1/4 4 3 2 4 0/6 9 2 3 2 1/6 2 0 5 3 0/3 4 0 5 1 5/5 6 8 9 3 6')
H=hist(I,10)
put('bank-3-1','Histogram và |g−4|',3,'histogram|gộp mức xám',[histstep(H),transformed(H,lambda g:abs(g-4),r'|g-4|')])
put('bank-3-2','Histogram và |2g−9|',3,'histogram|gộp mức xám',[histstep(H),transformed(H,lambda g:abs(2*g-9),r'|2g-9|')])
put('bank-3-3','Làm trơn histogram W=3, W=5',3,'histogram|trung bình trượt',[histstep(H),smoothstep(H,3),smoothstep(H,5)],'Bản đáp án chi tiết thay nhầm pixel hàng 5 cột 5 từ 1 thành 0 và bỏ mức 7. Lời giải này giữ đúng ma trận của ngân hàng câu hỏi; không chép bảng đếm sai đó.')
for id,s in [('3-4','3 1 4 4 2 3/3 2 2 0 5 1/1 2 3 1 0 1/4 1 0 2 4 4/3 1 0 1 0 1/2 1 3 2 1 3'),('3-5','3 4 1 1 4 3/3 4 4 5 0 4/4 4 3 4 5 4/1 4 5 4 0 2/3 4 5 4 5 4/2 4 3 4 2 3')]:
    put('bank-'+id,'Cân bằng ảnh 6 mức xám',3,'tích lũy|TB|cân bằng lý tưởng',[equalstep(M(s),6)])
for id,s in [('3-6','1 23 156 22 45/133 13 12 12 212/12 232 127 32 21'),('3-7','11 23 156 2 45/12 133 32 12 112/12 232 127 32 128')]:
    put('bank-'+id,'Khuếch tán lỗi một chiều',4,'sai số lượng tử|đầu dòng',[diffusionstep(M(s))])

HB1=M('1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 0 0 1/1 1 0 1 1 1 1 1 1 0 1 0 1 1 1 0 1 0 0 1/1 0 1 0 1 1 1 1 1 0 0 1 1 1 0 0 0 0 0 0/0 1 0 1 1 0 0 0 1 0 0 1 1 0 1 1 1 1 0 0/1 1 1 0 1 1 1 1 1 1 1 0 0 0 0 0 0 0 1 1/0 0 0 1 1 1 1 0 1 1 0 1 1 1 0 0 0 0 1 1')
HB2=M('1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 0 0 1/1 1 0 1 1 1 1 1 0 0 1 0 1 1 1 0 1 0 0 1/1 0 1 0 1 1 1 1 1 0 0 1 1 1 0 0 1 1 0 0/0 1 0 1 1 0 0 0 1 0 0 1 1 0 1 1 1 1 0 0/1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 0 0 0 1 1/0 0 1 1 1 1 1 0 1 1 0 1 1 1 0 1 0 0 1 1')
for id,a in [('bank-3-8',HB1),('bank-3-9',HB2)]:put(id,'Huffman theo khối 2×2',6,'hai tần suất nhỏ nhất|tiền tố',huffmansteps(a))
XB=M('0 1 1 0 0 1 0 0/1 1 0 0 0 1 1 0/0 1 1 0 1 1 1 1/1 1 0 1 1 1 1 1/1 0 1 1 1 1 0 0/1 0 0 1 0 1 1 1/1 0 1 1 1 0 1 0/1 0 0 0 1 1 1 1')
put('bank-3-10','Co, giãn với SE chữ thập',7,'fit|hit',[morphstep(XB,CROSS)])
put('bank-3-11','Co, giãn với SE bất đối xứng',7,'fit|hit|phản xạ SE',[morphstep(XB,M('1 0 0/0 1 1/1 0 0'),True)],'Dùng quy ước fit/hit của slide cho kết quả chính; bổ sung riêng kết quả giãn tập hợp chuẩn vì SE không đối xứng, không tráo hai kết quả.')
IB=M('2 2 2 2 2 2 2/2 2 2 2 2 2 2/2 2 15 15 15 2 2/2 2 13 12 16 2 2/2 2 15 15 15 2 2/2 2 2 2 2 2 2/2 2 2 2 2 2 2')
for id,hx,hz in [('4-1',PREWITT,LAP8),('4-2',SOBEL,LAP4)]:
    put('bank-'+id,'Nhân chập và đáp ứng biên',5,'đặt tâm|gradient|Laplace',edge_steps(IB,hx,transpose(hx),hz,True),'Đề yêu cầu cộng hai đáp ứng: giữ phép cộng có dấu ở phần a. Để có độ lớn gradient cần |Gx|+|Gy|. Đề chỉ ghi tâm giữa, chưa nói biên: lời giải công bố đệm 0; phần trong không phụ thuộc cách đệm.')
for id,s1,s2,hx in [('4-3','5 5 5 5 5 5 5/4 5 5 5 5 5 5/3 4 5 5 5 5 5/3 3 4 5 5 5 5/3 3 3 4 4 4 4/3 3 3 3 3 3 3/3 3 3 3 3 3 3','5 5 5 5 5 5 5/14 5 5 5 5 5 5/3 14 5 5 5 5 5/3 3 14 5 5 5 5/3 3 3 14 14 14 14/3 3 3 3 3 3 3/3 3 3 3 3 3 3',PREWITT),('4-4','5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 4 4 4 4/5 4 4 3 3 3 3/4 3 3 3 3 3 3','5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 5 5 5 5/5 5 5 14 14 14 14/5 14 14 3 3 3 3/14 3 3 3 3 3 3',SOBEL)]:
    steps=edge_steps(M(s1),hx,transpose(hx),signed=True,name='I₁')+edge_steps(M(s2),hx,transpose(hx),signed=True,name='I₂')
    steps.append(step('So sánh hai ảnh kết quả I₁′ và I₂′.',
                      text=('• Trên ảnh I₁: Vùng chuyển tiếp giữa mức 5 và mức 3 có mức xám trung gian là 4 nên độ chênh mức xám nhỏ, đáp ứng đạo hàm I₁′ quanh vùng biên biến thiên êm và có biên độ nhỏ.\n'
                            '• Trên ảnh I₂: Dải chuyển tiếp được thay bằng mức xám đột biến 14 (lớn hơn hẳn cả hai miền 5 và 3), tạo ra độ dốc lớn hai phía của dải 14 làm xuất hiện các đáp ứng dương và âm biên độ lớn quanh dải đó trên I₂′.\n'
                            '• Nhận xét về nhiễu: Phép đạo hàm bậc nhất rất nhạy với các đỉnh sáng đột biến hoặc nhiễu nên cần làm trơn/khử nhiễu trước khi lấy đạo hàm.\n'
                            '• Nhận xét về tổng hợp biên: Cần dùng độ lớn |Gx| + |Gy| thay vì cộng đại số Gx + Gy để tránh hai thành phần đạo hàm trái dấu tự triệt tiêu.')))
    put('bank-'+id,'So sánh biên ảnh có dải sáng',5,'đạo hàm|nhiễu|triệt tiêu',steps)
for id,s in [('4-5','1 4 1 1 2 3 2 3/3 2 3 2 5 2 6 2/2 3 8 2 3 2 5 6/4 5 2 4 2 9 1 4/2 4 3 2 0 1 2 1/3 5 7 1 2 4 5 6'),('4-6','1 4 1 1 2 3 2 3/3 2 3 2 5 2 6 2/2 1 8 2 3 2 5 6/2 5 2 4 2 9 1 4/2 2 3 2 0 1 2 1/1 5 7 1 2 4 5 6')]:
    a=M(s);put('bank-'+id,'Tìm ngưỡng tự động',3,'phương sai giữa lớp|cực đại',[histstep(hist(a,10)),otsustep(hist(a,10),a)])
for id,ha,hb,p in [('4-7',[27,45,33,22,22,36,45,34,23,13],[2,3,4,5,7,8,12,47,10,2],88),('4-8',[13,45,33,22,22,36,47,43,32,13],[2,3,4,5,7,12,47,11,8,2],91),('4-8-bs',[20,40,30,50,70,60,120,250,100,20],[39,45,53,72,40,112,25,34,23,13],88)]:
    steps=[isostep(ha,5,False),backgroundstep(hb,p,False)]
    put('bank-'+id,'Đẳng liệu và đối xứng nền',3,'trung bình hai lớp|đối xứng nền',steps,'Giữ đúng số liệu trong ngân hàng đề. Bản đáp án gọi một bài khác là 4.8 và còn thay 250 thành 120; không dùng bảng tính đó cho dữ kiện này. Ngân hàng không nêu quy ước phân vị rời rạc: dùng mức cuối không vượt p% như cách làm đáp án; xem thêm quy ước đạt p% ở bài cô Uyên chương 5.')
    if id=='4-8-bs':
        steps.extend([backgroundstep(ha,p,False),isostep(hb,5,False),step('Đánh giá việc chọn phương pháp và chọn lại cho hai biểu đồ I, I′.',
               text='• Đánh giá lựa chọn ban đầu: Việc chọn phương pháp ở câu (a) và (b) là chưa phù hợp; nếu được chọn lại sẽ hoán đổi hai phương pháp cho nhau.\n'
                    '• Chọn lại cho biểu đồ I (dùng Đối xứng nền): Biểu đồ I có một đỉnh nền trội rất lớn tại g = 7 (h(7) = 250/760) và sườn phải đối xứng rõ, thỏa mãn điều kiện của thuật toán đối xứng nền (cho ngưỡng T = 6 tách phần đuôi đối tượng tối 0..6 khỏi đỉnh nền sáng 7..9).\n'
                    '• Chọn lại cho biểu đồ I′ (dùng Đẳng điệu / ISODATA): Biểu đồ I′ trải rộng và có hai cụm đỉnh (tại g = 3 với h = 72 và g = 5 với h = 112), không có một đỉnh nền đơn lẻ chiếm ưu thế tuyệt đối nên phù hợp với thuật toán đẳng điệu (thu được ngưỡng T ≈ 4,13, ngưỡng nguyên T = 4).')])
    else:
        steps.append(step('Đánh giá việc lựa chọn phương pháp cho hai biểu đồ I và I′.',
               text='• Đánh giá lựa chọn ban đầu: Việc chọn phương pháp như câu (a) và (b) đã hoàn toàn phù hợp; nếu được chọn lại vẫn giữ nguyên.\n'
                    f'• Với ảnh I (dùng Đẳng liệu): Biểu đồ tần suất gồm hai cụm đỉnh rõ rệt ở vùng tối (g = 1, h = 45) và vùng sáng (g = 6, h = {ha[6]}), ngăn cách bởi vùng trũng g = 3..4 (h = 22), thỏa mãn giả thiết hai lớp cân đối của thuật toán đẳng liệu (cho ngưỡng T = 4 nằm đúng thung lũng giữa hai cụm).\n'
                    f'• Với ảnh I′ (dùng Đối xứng nền): Biểu đồ tần suất có một đỉnh nền trội áp đảo (h = 47/100 tại maxp = {hb.index(47)}) và hai sườn quanh đỉnh giảm nhanh gần đối xứng, thỏa mãn giả thiết nền trội đối xứng của thuật toán đối xứng nền.'))
put('bank-4-9','Mã hóa và giải mã LZW',6,'từ điển|chuỗi lặp',lzwsteps(M('1 0 0 0 1 1 0 0/1 1 1 0 0 1 1 1/1 1 0 0 1 1 0 1/0 1 1 1 1 0 0 0')))

# Cô Uyên — chương 3
A=M('3 9 9 3 3 2/3 2 8 7 8 2/3 8 3 7 0 4/1 4 1 9 4 7/0 1 7 7 6 4/3 9 4 2 0 4')
put('uyen-3-T1','Histogram và hai phép biến đổi',3,'histogram|bảo toàn số pixel',[histstep(hist(A,10)),transformed(hist(A,10),lambda g:abs(g-5),r'|g-5|'),transformed(hist(A,10),lambda g:abs(2*g-7),r'|2g-7|')])
H=[3,7,2,9,12,6,4,0,5,8]
put('uyen-3-T2','Làm trơn biểu đồ tần suất',3,'cửa sổ|đệm 0',[smoothstep(H,3),smoothstep(H,5),step('So sánh kết quả làm trơn giữa W = 3 và W = 5.',
    text='• Mức độ làm trơn: Cửa sổ W = 5 lấy trung bình trên phạm vi 5 mức xám nên làm phẳng dao động mạnh hơn W = 3 (ví dụ đỉnh g = 4 giảm từ 12 xuống 9,0 với W = 3 và xuống 6,8 với W = 5; cực tiểu g = 2 tăng từ 2 lên 6,0 với W = 3 và lên 6,6 với W = 5).\n'
         '• Ưu điểm của W = 3: Vừa khử được dao động nhiễu cục bộ nhỏ vừa giữ rõ vị trí đỉnh và thung lũng chính.\n'
         '• Hạn chế của W = 5: Làm trơn quá mạnh trên miền chỉ có 10 mức xám nên xóa mất thung lũng tại g = 2 và làm lệch biên do đệm h = 0 ở hai đầu.')])
A=M('2 5 1 5 2 2/4 2 2 0 3 2/2 3 2 2 1 2/1 2 3 2 2 5/5 3 2 2 1 5/2 1 3 3 3 4')
put('uyen-3-T3','So sánh hai công thức cân bằng',3,'tích lũy|làm tròn',[equalstep(A,6),equalstep(A,6,True),step('So sánh hai công thức cân bằng tần suất.',
    text='• Công thức giáo trình f(g) = max{0, round(t(g)/TB) − 1} cho ánh xạ: 0 → 0, 1 → 0, 2 → 3, 3 → 4, 4 → 4, 5 → 5.\n'
         '• Công thức bài giảng s(g) = round((L − 1)·t(g)/N) cho ánh xạ: 0 → 0, 1 → 1, 2 → 3, 3 → 4, 4 → 4, 5 → 5 (khác ở mức g = 1 vì round(5·6/36) = round(0,833) = 1 trong khi max{0, round(6/6) − 1} = 0).\n'
         '• Cả hai công thức đều giữ nguyên thứ tự sáng tối và gộp các điểm ảnh có cùng mức xám cũ về cùng mức xám mới, nên biểu đồ sau cân bằng đều dàn trải hơn nhưng chưa đạt cân bằng lý tưởng.')])
H=[190,261,305,138,70,36,16,8];N=sum(H);cum=[sum(H[:i+1]) for i in range(8)];mapping=[rnd(7*x/N) for x in cum];out=Counter()
for i,n in enumerate(H):out[mapping[i]]+=n
t4_lines = [f'Tổng số điểm ảnh N = 32 × 32 = {N}, số mức xám L = 8 (L − 1 = 7). Tính lần lượt cho r_k = 0..7:']
for i in range(8):
    t4_lines.append(f'• r_{i} = {i}: p({i}) = {H[i]}/1024 ≈ {fmt(H[i]/N)};  CDF({i}) = {cum[i]}/1024 ≈ {fmt(cum[i]/N)};  s_{i} = round(7 · {cum[i]}/1024) = round({fmt(7*cum[i]/N)}) = {mapping[i]}.')
put('uyen-3-T4','Cân bằng ảnh 32×32',3,'xác suất|tích lũy',[step('Tính xác suất p(r_k), phân phối tích lũy CDF và mức xám mới s_k.',
    r'p(r_k)=\frac{n_k}{1024},\quad \mathrm{CDF}(k)=\sum_{j=0}^k p(r_j),\quad s_k=\operatorname{round}\!\left(7\sum_{j=0}^k p(r_j)\right)',
    '\n'.join(t4_lines),
    f'Ánh xạ mức xám: 0 → 1, 1 → 3, 2 → 5, 3 → 6, và 4 mức xám 4, 5, 6, 7 cùng bị gộp về mức s = 7 (với tổng tần suất h′(7) = 70 + 36 + 16 + 8 = 130).\n'
    f'• Biểu đồ tần suất sau cân bằng: h′(0) = 0, h′(1) = 190, h′(2) = 0, h′(3) = 261, h′(4) = 0, h′(5) = 305, h′(6) = 138, h′(7) = 130.',
    blocks=[table(['r_k','n_k','p(r_k)','CDF(k)','s_k'],[[i,H[i],H[i]/N,cum[i]/N,mapping[i]] for i in range(8)],'Bảng tính cân bằng histogram ảnh 32×32'),
            table(['s','h′(s)'],[[i,out[i]] for i in range(8)],'Biểu đồ tần suất sau cân bằng h′(s)')])])
A=M('20 45 90/130 180 230/10 100 250')
steps=[]
for label,formula,func in [('+60',r's=\min(255,\max(0,r+60))',lambda x:min(255,x+60)),
                           ('−60',r's=\min(255,\max(0,r-60))',lambda x:max(0,x-60)),
                           ('Âm bản',r's=255-r',lambda x:255-x),
                           ('Log',r's=\operatorname{round}\!\left(\frac{255}{\ln256}\ln(1+r)\right)',lambda x:rnd(255/math.log(256)*math.log(1+x))),
                           ('Gamma = 2',r's=\operatorname{round}\!\left(255\left(\frac{r}{255}\right)^2\right)',lambda x:rnd(255*(x/255)**2)),
                           ('Gamma = 0,5',r's=\operatorname{round}\!\left(255\left(\frac{r}{255}\right)^{0.5}\right)',lambda x:rnd(255*(x/255)**.5)),
                           ('Kéo giãn',r's=\begin{cases}0&r<50\\\operatorname{round}(255(r-50)/150)&50\le r\le200\\255&r>200\end{cases}',lambda x:rnd(min(255,max(0,255*(x-50)/150))))]:
    out_mat = [[func(x) for x in row] for row in A]
    row_calcs = []
    for r_idx, row in enumerate(A, 1):
        row_calcs.append(f'• Hàng {r_idx}: ' + ';  '.join(f'r = {x} ⇒ s = {func(x)}' for x in row) + '.')
    steps.append(step('Áp dụng toán tử điểm: '+label+'.',formula,'\n'.join(row_calcs),
                      f'Thu được ma trận ảnh kết quả 3×3 ứng với phép biến đổi ({label}) như trên.',
                      blocks=[matrix(out_mat,label)]))
steps.append(step('Nhận xét ảnh hưởng của từng toán tử điểm lên độ sáng và tương phản.',
    text='• Tăng độ sáng (+60): dịch toàn bộ mức xám lên cao làm ảnh sáng hơn; các điểm có r + 60 > 255 (như 230, 250) bị bão hòa ở 255.\n'
         '• Giảm độ sáng (−60): dịch mức xám xuống thấp làm ảnh tối đi; các điểm có r − 60 < 0 (như 10, 20, 45) bị cắt về 0.\n'
         '• Âm bản (255 − r): đảo ngược sáng–tối, giúp làm nổi bật chi tiết sáng nằm trên vùng nền tối.\n'
         '• Biến đổi Log và Gamma = 0,5 (γ < 1): mở rộng dải mức xám tối và nén dải mức xám sáng, làm ảnh sáng hơn và rõ chi tiết vùng tối.\n'
         '• Biến đổi Gamma = 2 (γ > 1): nén vùng tối và giãn vùng sáng, làm ảnh tối đi.\n'
         '• Kéo giãn tương phản đoạn [50, 200] lên [0, 255]: tăng mạnh độ tương phản cho các mức xám trung gian trong [50, 200], đồng thời đưa mọi điểm < 50 về 0 và > 200 về 255.'))
put('uyen-3-T5','Các toán tử điểm',3,'cắt miền|log|gamma',steps)
A=M('10 12 11 13 12/11 40 42 41 12/10 43 60 45 11/12 44 46 47 13/11 10 12 11 12');mean=[[1/9]*3 for _ in range(3)];weighted=[[1/16,2/16,1/16],[2/16,4/16,2/16],[1/16,2/16,1/16]]
replicate_corner=(4*A[0][0]+2*A[0][1]+2*A[1][0]+A[1][1])/9
mean_in = correlate(A,mean,True)
weight_in = correlate(A,weighted,True)
put('uyen-3-T6','Lọc trung bình và lọc trọng số',3,'cửa sổ 3×3|đệm 0|lặp rìa',[
    step('Tính giá trị lọc trung bình và lọc trọng số tại tâm (2,2) (đếm từ 0).',
         r'g_{\mathrm{TB}}(r,c)=\frac{1}{9}\sum_{i=-1}^{1}\sum_{j=-1}^{1}I(r+i,c+j),\quad g_{\mathrm{TS}}(r,c)=\frac{1}{16}\sum_{i=-1}^{1}\sum_{j=-1}^{1}w(i,j)I(r+i,c+j)',
         f'Cửa sổ 3×3 tâm (2,2) (mức xám tâm = 60) gồm 9 điểm: [40, 42, 41; 43, 60, 45; 44, 46, 47]:\n'
         f'• Lọc trung bình (hệ số 1/9): g_TB(2,2) = (40 + 42 + 41 + 43 + 60 + 45 + 44 + 46 + 47) / 9 = 398 / 9 ≈ {fmt(398/9)}.\n'
         f'• Lọc trọng số (ma trận [1 2 1; 2 4 2; 1 2 1]/16): g_TS(2,2) = (1·40 + 2·42 + 1·41 + 2·43 + 4·60 + 2·45 + 1·44 + 2·46 + 1·47) / 16 = 724 / 16 = {fmt(724/16)}.',
         f'Tại tâm (2,2): bộ lọc trung bình cho giá trị {fmt(398/9)}, bộ lọc trọng số cho giá trị {fmt(724/16)} (gần giá trị tâm 60 hơn vì tâm có trọng số lớn nhất 4/16).',
         blocks=[matrix(mean_in,'Lọc trung bình 3×3 — 9 điểm trong'),matrix(weight_in,'Lọc trọng số 3×3 — 9 điểm trong')]),
    step('Tính giá trị tại góc (0,0) với bộ lọc trung bình 3×3 theo hai cách xử lý biên.',
         r'g_{\text{đệm }0}(0,0)=\frac{I_{00}+I_{01}+I_{10}+I_{11}}9,\quad g_{\text{lặp rìa}}(0,0)=\frac{4I_{00}+2I_{01}+2I_{10}+I_{11}}9',
         f'Tại góc (0,0), 4 điểm trong ảnh nằm trong cửa sổ 3×3 là I(0,0)=10, I(0,1)=12, I(1,0)=11, I(1,1)=40:\n'
         f'• Cách 1 — Thêm điểm ảnh 0 (Zero-padding): 5 ô ngoài ảnh bằng 0 ⇒ g_0(0,0) = (0 + 0 + 0 + 0 + 10 + 12 + 0 + 11 + 40) / 9 = 73 / 9 ≈ {fmt(73/9)}.\n'
         f'• Cách 2 — Lặp lại điểm ảnh rìa (Replicate): 3 ô góc ngoài lấy I(0,0)=10, ô trên phải lấy I(0,1)=12, ô trái dưới lấy I(1,0)=11 ⇒ g_lặp(0,0) = (4·10 + 2·12 + 2·11 + 40) / 9 = 126 / 9 = {fmt(replicate_corner)}.\n'
         f'• Nhận xét đệm 0: Đưa 5 giá trị 0 vào cửa sổ nên kéo độ sáng tại (0,0) giảm mạnh xuống còn {fmt(73/9)} (gây hiệu ứng viền tối giả quanh biên ảnh).\n'
         f'• Nhận xét lặp rìa: Giữ mức xám ({fmt(replicate_corner)}) phù hợp với vùng nền thực tế (10..12) quanh góc ảnh.',
         f'Kết quả tại góc (0,0): đệm 0 cho g_0(0,0) = 73/9 ≈ {fmt(73/9)}; lặp lại điểm ảnh rìa cho g_lặp(0,0) = 126/9 = {fmt(replicate_corner)}.')])
A=M('50 50 52 51 50/50 51 255 52 51/52 0 53 53 52/51 52 53 255 53/50 51 52 53 53');med=[[sorted(A[r+i][c+j] for i in range(-1,2) for j in range(-1,2))[4] for c in range(1,4)] for r in range(1,4)];avg=correlate(A,mean,True);truth=M('51 52 52/52 53 53/52 53 54');mae=lambda a:sum(abs(a[r][c]-truth[r][c]) for r in range(3) for c in range(3))/9
put('uyen-3-T7','Lọc nhiễu muối tiêu',3,'trung vị|xung|giữ biên',[step('Thực hiện lọc trung vị và lọc trung bình trên 9 điểm trong (hàng 1..3, cột 1..3, đếm từ 0).',
    r'g_{med}=\operatorname{median}(W),\quad g_{avg}=\frac19\sum_{q\in W}I(q)',
    f'Tại điểm trong đầu (1,1), cửa sổ 3×3 có 9 mẫu [50, 50, 52, 50, 51, 255, 52, 0, 53]: trung vị = {med[0][0]}, trung bình = 563/9 ≈ {fmt(avg[0][0])}.',
    f'• Đối chiếu kết quả lọc trung vị với ảnh gốc: Cho ma trận [51, 52, 52; 52, 53, 53; 52, 53, 53], trùng khớp hoàn toàn 8/9 vị trí với ảnh gốc và chỉ lệch 1 đơn vị tại (3,3) (53 so với 54; sai số tuyệt đối trung bình MAE = 1/9 ≈ {fmt(mae(med))}).\n'
    f'• Đối chiếu kết quả lọc trung bình với ảnh gốc: Bị các xung nhiễu 0 và 255 kéo lệch mạnh ở tất cả 9 điểm (ví dụ tại (2,2) vọt lên 1031/9 ≈ 114,55556 so với 53; MAE = {fmt(mae(avg))}).\n'
    f'• Lựa chọn bộ lọc: Với nhiễu muối tiêu (nhiễu xung 0 và 255), phải chọn bộ lọc trung vị vì khi sắp xếp tăng dần, các xung cực trị 0 và 255 bị đẩy về hai đầu dãy nên phần tử đứng giữa (thứ 5) hoàn toàn không bị ảnh hưởng.',
    blocks=[matrix(truth,'9 điểm trong của ảnh gốc (không nhiễu)'),matrix(med,'Kết quả lọc trung vị 3×3'),matrix(avg,'Kết quả lọc trung bình 3×3')])])
A=M('5 5 5 4 8/4 15 4 5 8/3 6 1 6 7/4 6 6 5 2/6 2 8 7 7');rows=[];result=[]
for r in range(1,4):
    line=[]
    for c in range(1,4):
        x=A[r][c];neighbors=sorted([A[r+i][c+j] for i in range(-1,2) for j in range(-1,2)],key=lambda v:(abs(v-x),v))[:3];av=sum(neighbors)/3;y=av if abs(x-av)>2 else x
        rows.append([f'({r+1},{c+1})',x,str(neighbors),av,abs(x-av),y]);line.append(y)
    result.append(line)
t8_lines = ['Xét 9 điểm trong (hàng 2..4, cột 2..4 theo chỉ số từ 1). Tại mỗi tâm p, chọn k = 3 giá trị trong cửa sổ 3×3 gần I(p) nhất (tính cả tâm):']
for pos, x_val, nb_str, av_val, diff_val, y_val in rows:
    action = f'> 2 ⇒ Thay bằng {fmt(y_val)}' if diff_val > 2 else f'≤ 2 ⇒ Giữ nguyên {x_val}'
    t8_lines.append(f'• Tại {pos} (tâm = {x_val}): 3 giá trị gần nhất là {nb_str} ⇒ AV₃ = {fmt(av_val)}; |{x_val} − {fmt(av_val)}| = {fmt(diff_val)} {action}.')
t8_lines.append('• Nhận xét các điểm thay đổi: Chỉ có 2 điểm bị thay là (2,2) (tâm 15 là xung sáng đột biến so với lân cận 4..6 nên |15 − 5,67| = 9,33 > 2, đổi thành 17/3 ≈ 5,66667) và (3,3) (tâm 1 là xung tối đột biến nên |1 − 3,33| = 2,33 > 2, đổi thành 10/3 ≈ 3,33333).')
t8_lines.append('• Nhận xét các điểm giữ nguyên: 7 điểm trong còn lại đều nằm trong vùng nền ổn định nên có |I(p) − AV₃| ≤ 2 và được bảo toàn nguyên giá trị gốc.')
put('uyen-3-T8','Trung bình k=3 gần nhất, θ=2',3,'k gần nhất|giữ tâm|ngưỡng',[step('Tính trung bình k = 3 giá trị gần tâm nhất và so sánh độ lệch với ngưỡng θ = 2.',
    r'AV_k=\frac1k\sum_{q\in K}I(q),\quad g(p)=\begin{cases}I(p)&|I(p)-AV_k|\le\theta\\AV_k&|I(p)-AV_k|>\theta\end{cases}',
    '\n'.join(t8_lines),
    'Trong 9 điểm trong, chỉ có 2 điểm nhiễu đột biến là (2,2) và (3,3) bị thay bằng AV₃, còn 7 điểm còn lại giữ nguyên mức xám gốc.',
    blocks=[table(['Vị trí (r,c)','Tâm I(p)','3 giá trị gần nhất','AV₃','|I(p) − AV₃|','Kết quả g(p)'],rows,'Bảng tính lọc trung bình k = 3 giá trị gần nhất (θ = 2)'),
            matrix(result,'Ảnh kết quả tại 9 điểm trong')])])
values=[24,26,25,200,27,26,25,3,24];ordered=sorted(values);results=[sum(values)/9,math.prod(values)**(1/9),ordered[4],max(values),min(values),(max(values)+min(values))/2,sum(ordered[1:-1])/7]
t9_sub = '\n'.join([
    f'Sắp xếp 9 mẫu trong cửa sổ 3×3 theo thứ tự tăng dần: {ordered} (tổng ∑ x_i = {sum(values)}, điểm tâm gốc = 27):',
    f'• Trung bình số học: x̄ = ({" + ".join(map(str, ordered))}) / 9 = {sum(values)} / 9 ≈ {fmt(results[0])}.',
    f'• Trung bình hình học: G = ({" · ".join(map(str, ordered))})^(1/9) ≈ {fmt(results[1])}.',
    f'• Trung vị (phần tử thứ 5 của dãy đã sắp xếp): M = x_(5) = {results[2]}.',
    f'• Bộ lọc Max: max(x_i) = {results[3]};   Bộ lọc Min: min(x_i) = {results[4]}.',
    f'• Bộ lọc điểm giữa (Midpoint): P = (max + min) / 2 = (200 + 3) / 2 = {fmt(results[5])}.',
    f'• Bộ lọc trung bình cắt tỉa alpha (d = 2, bỏ d/2 = 1 mẫu nhỏ nhất là 3 và 1 mẫu lớn nhất là 200): A_{{d=2}} = (24 + 24 + 25 + 25 + 26 + 26 + 27) / 7 = 177 / 7 ≈ {fmt(results[6])}.'
])
put('uyen-3-T9','So sánh bảy bộ lọc',3,'muối tiêu|trung vị|alpha-trimmed',[step('Tính đầu ra của 7 bộ lọc trên cửa sổ 3×3 đã cho.',
    r'\begin{gathered}\bar x=\frac{1}{9}\sum_{i=1}^9 x_i,\quad G=\left(\prod_{i=1}^9 x_i\right)^{1/9},\quad M=\operatorname{median}(x_i)\\ A_{d=2}=\frac{1}{7}\sum_{i=2}^{8}x_{(i)},\quad P=\frac{\max(x_i)+\min(x_i)}2\end{gathered}',
    t9_sub,
    '• Loại nhiễu trong cửa sổ: Có 7 điểm nền đồng đều quanh mức 24..27 nhưng xuất hiện 1 xung tối cực tiểu (3) và 1 xung sáng cực đại (200), đây là nhiễu muối tiêu (nhiễu xung lưỡng cực).\n'
    '• Bộ lọc phù hợp nhất: Lọc trung vị (M = 25) và lọc trung bình cắt tỉa alpha với d = 2 (A = 25,28571) vì loại bỏ trực tiếp cả hai xung cực trị 3 và 200 ở hai đầu dãy, trả về mức xám sát với vùng nền thực (24..27).\n'
    '• Các bộ lọc thống kê cực trị không phù hợp: Max (200), Min (3) và Điểm giữa (101,5) bị quyết định hoàn toàn bởi hai xung nhiễu cực trị.\n'
    '• Các bộ lọc trung bình không phù hợp: Trung bình số học (42,22) bị xung 200 kéo vọt lên cao; trung bình hình học (24,85) chỉ tình cờ gần nền do hai xung 3 và 200 bù trừ nhân tính nhưng sẽ suy giảm về 0 nếu điểm nhiễu tiêu nhận giá trị 0.',
    blocks=[table(['Bộ lọc không gian','Giá trị đầu ra'],list(zip(['Trung bình số học','Trung bình hình học','Trung vị (Median)','Max','Min','Điểm giữa (Midpoint)','Alpha-trimmed (d = 2)'],results)),'Bảng tổng hợp kết quả 7 bộ lọc')])])
A=M('6 4 0 3 1 7/4 1 2 0 6 2/1 2 1 6 0 1/1 1 2 6 1 7/3 4 2 7 7 5')
put('uyen-3-T10','Tìm ngưỡng tự động và tách ảnh',3,'trung bình lớp|cực đại',[otsustep(hist(A,8),A)],'Công thức f(g) trong PDF bị dàn trang dễ đọc nhầm. Dùng công thức giáo trình trang PDF 32: t/(N−t) nhân bình phương chênh trung bình, không chia cho bình phương đó.')
HA=[30,55,40,12,6,10,35,50,28,10];HB=[8,12,20,35,80,160,90,40,15,5]
put('uyen-3-T11','Đẳng điệu và đối xứng nền 92%',3,'trung bình hai lớp|phân vị',[isostep(HA,5),backgroundstep(HB,92,False),backgroundstep(HA,92,False),isostep(HB,5),step('Nhận xét việc chọn phương pháp và kết quả khi hoán đổi.',
    text='• Với ảnh A (chọn Đẳng điệu ở câu a là đúng): Biểu đồ có hai đỉnh rõ rệt (cụm tối quanh g = 1 với h = 55 và cụm sáng quanh g = 7 với h = 50, ngăn cách bởi thung lũng g = 4 với h = 6), thỏa mãn giả thiết hai lớp cân đối và hội tụ về ngưỡng T = 4 đúng đáy thung lũng.\n'
         '• Với ảnh B (chọn Đối xứng nền ở câu b là đúng): Biểu đồ có một đỉnh nền đơn trội mạnh tại maxp = 5 (h(5) = 160/465) và hai sườn giảm dần gần đối xứng, thỏa mãn giả thiết của thuật toán đối xứng nền (cho ngưỡng T = 3).\n'
         '• Khi đổi sang dùng Đối xứng nền (92%) cho ảnh A: Đỉnh maxp = 1 nằm lệch hẳn về phía tối, mức phân vị 92% rơi vào a = 7 khiến ngưỡng đối xứng ra T = 2·1 − 7 = −5 (nằm ngoài miền mức xám [0, 9], hoàn toàn vô nghĩa).\n'
         '• Khi đổi sang dùng Đẳng điệu (t₀ = 5) cho ảnh B: Vì B chỉ có 1 đỉnh đơn tại 5, thuật toán tự chia cắt đỉnh nền thành hai nửa và hội tụ về T = 5 (cắt ngay giữa đỉnh nền thay vì tách đối tượng khỏi nền).')],'Chương 3 quy định phân vị cuối không vượt p%; khác quy ước đầu tiên đạt p% của chương 5. Kết quả được tính theo từng đề, không trộn quy ước.')
put('uyen-3-T12','Tìm ngưỡng tam giác',3,'đỉnh|đuôi dài|khoảng cách',[trianglestep([3,4,6,18,70,160,120,60,34,20,11,6,3,2])])

# Cô Uyên — chương 4
rgb=[[200,100,50],[0,255,128],[255,255,0],[34,139,34]];rows=[];cmy_lines=['Với mỗi màu, chuẩn hóa (R_n, G_n, B_n) = (R/255, G/255, B/255) rồi tính (C, M, Y) = (1 − R_n, 1 − G_n, 1 − B_n):']
for label,row in zip('abcd',rgb):
    cmy=[1-x/255 for x in row];maxi=max(cmy);inks='/'.join(k for k,v in zip(['C','M','Y'],cmy) if abs(v-maxi)<1e-8)
    rows.append([label,f'{row[0]}, {row[1]}, {row[2]}',*cmy,inks])
    cmy_lines.append(
        f'• Màu {label} (R={row[0]}, G={row[1]}, B={row[2]}): '
        f'C = 1 − {row[0]}/255 = {255-row[0]}/255 ≈ {fmt(cmy[0])};  '
        f'M = 1 − {row[1]}/255 = {255-row[1]}/255 ≈ {fmt(cmy[1])};  '
        f'Y = 1 − {row[2]}/255 = {255-row[2]}/255 ≈ {fmt(cmy[2])}  '
        f'⇒ Mực cần nhiều nhất: {inks} ({fmt(maxi)}).'
    )
put('uyen-4-T1','Đổi RGB sang CMY',4,'chuẩn hóa|phần bù',[step('Chuẩn hóa các kênh RGB 8 bit về [0, 1] rồi lấy phần bù để suy ra C, M, Y.',
    r'\begin{bmatrix}C\\M\\Y\end{bmatrix}=\begin{bmatrix}1\\1\\1\end{bmatrix}-\frac{1}{255}\begin{bmatrix}R\\G\\B\end{bmatrix}',
    '\n'.join(cmy_lines),
    'Kết luận lượng mực cần nhiều nhất: Màu a cần mực Y (Yellow ≈ 0,80392); Màu b cần mực C (Cyan = 1); Màu c cần mực Y (Yellow = 1); Màu d cần đồng thời hai mực C và Y (C = Y ≈ 0,86667).',
    blocks=[table(['Màu','(R, G, B)','C','M','Y','Mực nhiều nhất'],rows,'Bảng chuyển đổi hệ màu RGB sang CMY')])])
for id,s,theta in [('T2','20 200 90 140 60/250 35 180 70 120/15 100 230 45 160',127),('T3','8 64 190 12 99 205/143 27 5 251 33 76/220 101 60 134 18 240',127),('T4','130 125 128 40 200/90 90 90 90 90/210 15 177 63 142',100)]:
    put('uyen-4-'+id,'Khuếch tán lỗi một chiều',4,'truyền sai số|hai mức',[diffusionstep(M(s),theta)],'Câu 4.T3 phần b nói dòng 2 toàn 90 nhưng ma trận cho dòng 2 là 143,27,5,251,33,76. Giữ đúng ma trận; dòng toàn 90 nằm ở 4.T4. Không thay dữ kiện để khớp câu nhận xét.' if id=='T3' else '')

# Cô Uyên — chương 5
A=M('4 4 4 4 4 4 4/4 4 4 4 4 4 4/4 4 18 18 18 4 4/4 4 17 14 19 4 4/4 4 18 18 18 4 4/4 4 4 4 4 4 4/4 4 4 4 4 4 4')
put('uyen-5-T1','Prewitt và Laplace 8 láng giềng',5,'đặt tâm|cộng có dấu|Laplace',edge_steps(A,PREWITT,transpose(PREWITT),LAP8,True))
A=M('3 3 3 3 3 3 3/3 3 3 12 13 12 3/3 3 3 13 11 12 3/3 3 3 12 12 13 3/3 3 3 3 3 3 3/3 3 3 3 3 3 3/3 3 3 3 3 3 3')
put('uyen-5-T2','Sobel và Laplace 4 láng giềng',5,'gradient|Laplace',edge_steps(A,SOBEL,transpose(SOBEL),LAP4))
A=M('40 60 60 60 60 60/20 40 60 60 60 60/20 20 40 60 60 60/20 20 20 40 60 60/20 20 20 20 40 60/20 20 20 20 20 40');B=[row[:] for row in A];B[2][3]=90;B[4][3]=5
put('uyen-5-T3','Ảnh hưởng nhiễu lên đạo hàm',5,'gradient|khuếch đại nhiễu',edge_steps(A,PREWITT,transpose(PREWITT),name='S₁')+edge_steps(B,PREWITT,transpose(PREWITT),name='S₂')+[step('So sánh hai ảnh kết quả S₁′ và S₂′ và rút ra nhận xét.',
    text='• Phạm vi ảnh hưởng của hai điểm nhiễu: Điểm nhiễu dương tại (3,4) (tăng từ 60 lên 90, lệch +30) và điểm nhiễu âm tại (5,4) (giảm từ 20 xuống 5, lệch −15) làm biến dạng toàn bộ các cửa sổ 3×3 chứa chúng (vùng hàng 2..6, cột 3..5).\n'
         '• Xung quanh điểm nhiễu (3,4): Đáp ứng S₂′ tăng vọt (tại (2,3) tăng từ 40 lên 100; tại (3,3) từ 80 lên 110; tại (2,4) từ 0 lên 30, tạo điểm biên giả ngay trong vùng nền đồng nhất 60).\n'
         '• Xung quanh điểm nhiễu (5,4): Nhiễu âm làm suy giảm biên thật (tại (5,3) từ 80 giảm còn 50) đồng thời tạo ra các đáp ứng biên giả bằng 30 tại (5,5) và (6,4).\n'
         '• Nhận xét và cách khắc phục: Toán tử đạo hàm lấy hiệu mức xám lân cận nên khuếch đại nhiễu rất mạnh (1 điểm nhiễu làm hỏng cả lân cận 3×3); cách khắc phục chuẩn là lọc làm trơn/khử nhiễu (như lọc Gaussian hoặc lọc trung vị) trước khi tính đạo hàm.')])
A=M('3 7 3 2 5 2 3 7/1 1 2 4 8 4 1 9/9 2 7 2 7 2 2 5/0 8 7 8 1 0 2 6/8 4 5 1 1 1 6 4/7 8 2 2 7 1 1 2')
put('uyen-5-T4','Otsu và trường hợp nhiều ngưỡng',5,'phương sai giữa lớp|tập nghiệm',[otsustep(hist(A,10),A),otsustep([7,2,2,1,11,11,1,2,2,7])])
HA=[6,15,19,9,4,3,8,21,12,3];HB=[4,9,5,3,2,4,48,17,6,2]
put('uyen-5-T5','Đổi chéo hai phương pháp tìm ngưỡng',5,'đẳng điệu|đối xứng nền',[isostep(HA,2),backgroundstep(HB,95),backgroundstep(HA,90),isostep(HB,6),step('Đánh giá việc chọn phương pháp và phân tích kết quả đổi chéo.',
    text='• Với ảnh I_A (chọn Đẳng điệu ở câu a là đúng): Biểu đồ tần suất có hai đỉnh tách biệt rõ (cụm tối đỉnh tại g = 2 với h = 19 và cụm sáng đỉnh tại g = 7 với h = 21, thung lũng tại g = 4..5), thỏa mãn điều kiện của thuật toán đẳng điệu và hội tụ về ngưỡng T = 4 đúng đáy thung lũng.\n'
         '• Với ảnh I_B (chọn Đối xứng nền ở câu b là đúng): Biểu đồ có một đỉnh nền trội áp đảo tại maxp = 6 (h(6) = 48/100) và phân bố quanh đỉnh gần đối xứng, phù hợp với thuật toán đối xứng nền (cho ngưỡng T = 5 tách đuôi đối tượng 0..5 khỏi nền 6..9).\n'
         '• Khi đổi sang dùng Đối xứng nền (p = 90%) cho I_A: Đỉnh lớn nhất là maxp = 7 nhưng chỉ có h(7) = 21/100 (không phải một đỉnh nền trội đơn lẻ), dẫn tới mức phân vị a = 8 và ngưỡng T = 2·7 − 8 = 6 (cắt lệch hẳn vào trong cụm sáng 6..9).\n'
         '• Khi đổi sang dùng Đẳng điệu (t₀ = 6) cho I_B: Tuy hội tụ về T = 4 do đuôi trái 0..4 có trung bình nhỏ, nhưng về bản chất I_B không có hai cụm cân đối; vì vậy nếu chọn lại vẫn giữ nguyên Đẳng điệu cho I_A và Đối xứng nền cho I_B.')])
A=M('3 4 1 8 3 3/8 6 1 8 1 2/4 8 3 1 8 5/3 9 6 8 2 6/2 0 3 1 0 7/3 9 1 8 8 9');H=hist(A,10)
def peaks(h):
    # Strict interior local maxima; plateaus counted once if higher on both sides.
    out=[];i=1
    while i<len(h)-1:
        j=i
        while j+1<len(h) and abs(h[j+1]-h[i])<1e-9:j+=1
        if j<len(h)-1 and h[i]>h[i-1] and h[j]>h[j+1]:out.append(f'{i}' if i==j else f'{i}–{j}')
        i=j+1
    return out
put('uyen-5-T6','Làm trơn và đếm cực đại',5,'trung bình trượt|đỉnh cục bộ',[histstep(H),smoothstep(H,3),smoothstep(H,5),step('Đếm số cực đại cục bộ (đỉnh) trước và sau khi làm trơn và nhận xét.',
    text=f'• Quy tắc xác định đỉnh: Xét các điểm cực đại cục bộ trong miền trong (lớn hơn hai láng giềng ngay sát hai bên).\n'
         f'• Trước khi làm trơn h(g) = [2, 6, 3, 7, 3, 1, 3, 1, 7, 3]: Có {len(peaks(H))} đỉnh cục bộ tại g ∈ {peaks(H)} (g = 1 với h = 6; g = 3 với h = 7; g = 6 với h = 3; g = 8 với h = 7).\n'
         f'• Sau khi làm trơn với W = 3: h_s = [2,67; 3,67; 5,33; 4,33; 3,67; 2,33; 1,67; 3,67; 3,67; 3,33] (trước làm tròn: g = 2 có 16/3 và plateau g = 7..8 cùng bằng 11/3 > 5/3 và > 10/3) ⇒ giảm còn {len(peaks(smooth(H,3)))} đỉnh tại g ∈ {peaks(smooth(H,3))} (ứng với hai cụm mức xám chính của ảnh).\n'
         f'• Sau khi làm trơn với W = 5: h_s = [2,20; 4,20; 4,20; 4,00; 3,40; 3,00; 3,00; 3,00; 2,80; 2,20] (trước làm tròn: plateau g = 1..2 cùng bằng 21/5 = 4,20) ⇒ chỉ còn {len(peaks(smooth(H,5)))} đỉnh tại g ∈ {peaks(smooth(H,5))} (cửa sổ W = 5 quá rộng làm mất đỉnh thứ hai ở vùng sáng).\n'
         f'• Nhận xét: Làm trơn biểu đồ tần suất giúp loại bỏ các đỉnh nhiễu giả (như đỉnh nhỏ tại g = 6) để lộ rõ hai đỉnh chính và thung lũng giữa chúng (với W = 3), giúp chọn ngưỡng phân vùng chính xác hơn; tuy nhiên nếu chọn W quá lớn (như W = 5) sẽ làm bẹt cả hai đỉnh thật thành một khối.')])
put('uyen-5-T7','Ngưỡng tam giác từ đỉnh g=2',5,'khoảng cách vuông góc|đuôi',[trianglestep([3,10,52,24,9,5,3,2,1,1],2,9)])

# Cô Uyên — chương 6
HU1=M('0 0 1 1 0 0 1 1 1 0 0 0 0 0 0 1 0 0 1 1/0 0 1 1 0 0 1 1 0 1 0 0 0 0 0 1 0 0 0 0/0 0 0 0 0 1 0 0 1 1 0 1 0 0 1 0 1 1 1 1/0 0 0 0 1 0 0 0 0 0 0 1 0 0 0 1 1 1 1 1/0 1 1 0 0 1 1 1 0 0 0 1 1 1 0 0 1 1 1 1/0 1 0 1 0 1 1 1 1 1 0 1 1 1 0 0 1 1 1 1')
HU2=M('1 0 1 1 1 1 1 1 0 1 1 0 0 1 0 1/0 1 1 1 1 1 1 1 0 1 1 0 0 1 0 1/1 1 0 1 0 0 0 0 1 1 1 1 1 0 1 0/1 1 0 1 0 0 0 0 1 1 0 0 1 0 0 1/1 0 1 1 1 0 0 0 1 1 1 0 0 0 1 0/1 0 0 0 1 0 0 0 1 1 0 1 0 0 1 0')
put('uyen-6-T1','Huffman: mã, tỷ lệ nén và entropy',6,'tần suất khối|entropy|hiệu suất',huffmansteps(HU1))
put('uyen-6-T2','Huffman và mã cố định',6,'hòa tần suất|độ dài tối ưu',huffmansteps(HU2),'Đề nhắc ký hiệu C, D nhưng chưa gán chữ cho mẫu khối. Lời giải dùng chuỗi 4 bit nhận diện khối để tránh gán nhầm; hòa tần suất đổi mã nhưng không đổi tổng số bit tối ưu.')
DECODE_MAP={'0':'A','10':'B','110':'C','1110':'D','1111':'E'};BLOCKS={'A':M('1 1/1 1'),'B':M('0 0/0 0'),'C':M('1 0/1 0'),'D':M('0 1/1 0'),'E':M('1 1/0 0')}
def decode_prefix(bits):
    out=[];word=''
    for b in bits:
        word+=b
        if word in DECODE_MAP:out.append(DECODE_MAP[word]);word=''
    return out,word
bits='0100110001011111101001110';syms,rest=decode_prefix(bits);bad=bits[:4]+('1' if bits[4]=='0' else '0')+bits[5:];badsyms,badrest=decode_prefix(bad)
reconstructed=[]
if len(syms)==12:
    for r in range(2):
        for rr in range(2):reconstructed.append([v for s in syms[r*6:(r+1)*6] for v in BLOCKS[s][rr]])
CODE_FOR = {v: k for k, v in DECODE_MAP.items()}
seg_good = ' | '.join(f'{CODE_FOR[s]} ({s})' for s in syms)
seg_bad = ' | '.join(f'{CODE_FOR[s]} ({s})' for s in badsyms)
put('uyen-6-T3','Giải mã Huffman và ảnh hưởng lỗi bit',6,'mã tiền tố|mất đồng bộ',[
    step('Tách từng từ mã tiền tố trong chuỗi bit để giải mã dãy ký hiệu và dựng lại ảnh I (4×12).',
         r'\text{Đọc từng bit từ gốc cây}\;\longrightarrow\;\text{gặp lá: xuất ký hiệu và quay về gốc}',
         f'• Chuỗi bit nhận được ({len(bits)} bit): {bits}.\n'
         f'• Tách tuần tự từ trái sang phải theo bảng mã tiền tố:\n'
         f'  {seg_good} (phần bit dư: {rest or "không có"}).\n'
         f'• Thu được 12 ký hiệu xếp thành 2 hàng khối (mỗi hàng 6 khối 2×2):\n'
         f'  Hàng khối 1: {", ".join(syms[:6])};   Hàng khối 2: {", ".join(syms[6:])}.',
         'Giải mã được 12 ký hiệu khối 2×2 và khôi phục ma trận ảnh nhị phân I (4×12) như trên.',
         blocks=[matrix(reconstructed,'Ảnh nhị phân I (4×12) khôi phục được')]),
    step('Tính số bit trước mã hóa n₁, số bit sau mã hóa n₂ và tỷ lệ nén CR.',
         r'n_1=4\times 12,\quad n_2=\text{độ dài chuỗi bit},\quad C_R=\frac{n_1}{n_2}',
         f'• Ảnh gốc kích thước 4 × 12 điểm ảnh nhị phân (1 bit/điểm ảnh) ⇒ n₁ = 4 × 12 = 48 bit.\n'
         f'• Chuỗi mã Huffman nhận được có độ dài ⇒ n₂ = {len(bits)} bit.\n'
         f'• Tỷ lệ nén: CR = n₁ / n₂ = 48 / {len(bits)} = {fmt(48/len(bits))}.',
         f'Kết quả: n₁ = 48 bit, n₂ = {len(bits)} bit, tỷ lệ nén CR = {fmt(48/len(bits))}.'),
    step('Đảo bit thứ 5 của chuỗi nhận được, giải mã lại và nhận xét ảnh hưởng của lỗi bit.',
         text=f'• Chuỗi gốc có bit thứ 5 (đếm từ 1) là "{bits[4]}"; sau khi bị đảo thành "{bad[4]}", chuỗi lỗi là: {bad}.\n'
              f'• Giải mã lại chuỗi lỗi từ trái sang phải: {seg_bad} (dư: {badrest or "không"}).\n'
              f'• Cơ chế gây lệch ranh giới mã: Chỉ 1 bit thứ 5 bị sai đã làm từ mã thứ 4 biến đổi từ 110 (C) thành 010 → tách thành 0 (A) và 10 (B), kéo theo dịch toàn bộ ranh giới các từ mã phía sau.\n'
              f'• Nhận xét: Với bộ mã có độ dài từ mã thay đổi như Huffman, lỗi đơn bit gây ra hiện tượng lan truyền lỗi và mất đồng bộ giải mã (làm tổng số khối giải được tăng từ {len(syms)} lên {len(badsyms)} khối).')])
put('uyen-6-T4','LZW khối 1×2, từ mã 4 bit',6,'từ điển|tỷ lệ nén',lzwsteps(M('0 0 1 0 1 0 1 0/1 1 1 1 0 1 1 0/1 1 0 1 1 0 1 1/1 0 1 0 1 1 0 1'),2,4))
put('uyen-6-T5','LZW ảnh xám, từ mã 9 bit',6,'từ điển gốc 256|chuỗi lặp',lzwsteps(M('25 25 25 25/80 80 25 25/80 80 25 25/25 25 80 80'),bits=9,gray=True))
put('uyen-6-T6','LZW khối 1×3 và mã chưa có',6,'mã kế tiếp|w + first(w)',lzwsteps(M('0 0 1 0 0 1 0 0 1/1 0 1 1 0 1 1 0 1/0 1 0 0 0 0 0 1 1/1 0 1 1 0 1 0 1 0'),3,4))
binary_string='00000000010001100000000000001000001100100000000000';runs=[];zeros=0
for b in binary_string:
    if b=='0':zeros+=1
    else:runs.append(zeros);zeros=0
runs.append(zeros);assert max(runs)<16
rlcbits=' '.join(format(x,'04b') for x in runs)
received=['0110','0000','1100','0011','0001','1001'];decoded=''.join('0'*int(b,2)+('1' if i<len(received)-1 else '') for i,b in enumerate(received))
chars='KKKKKKKKKKKUEEEEEEEEEEEEEEEEEENNNNNNNDDDD'
from itertools import groupby
char_runs=[(x,len(list(group))) for x,group in groupby(chars)];encoded=''.join(f'{x}{n:02}' for x,n in char_runs)
short='1011001010110100';short_runs=[(x,len(list(g))) for x,g in groupby(short)];short_bits=' '.join(x+format(n,'03b') for x,n in short_runs)
put('uyen-6-T7','Ba quy ước RLC',6,'độ dài chạy|quy ước|nở dữ liệu',[
    step('Đếm số bit 0 liên tiếp trước mỗi bit 1 (và dãy 0 cuối chuỗi), mã hóa mỗi số bằng 4 bit.',
         r'n_2=4N_{run},\quad C_R=\frac{n_1}{n_2}',
         f'• Chuỗi gốc có n₁ = {len(binary_string)} bit, gồm 7 bit 1 chia chuỗi thành N_run = {len(runs)} đoạn bit 0 (kể cả đoạn 0 cuối):\n'
         f'  Số lượng bit 0 của từng đoạn: {runs}.\n'
         f'• Đổi từng số đếm sang nhị phân 4 bit: ' + ', '.join(f'{x} → {format(x, "04b")}' for x in runs) + f'.\n'
         f'• Chuỗi mã RLC thu được: {rlcbits} ⇒ Dung lượng sau mã: n₂ = 4 × {len(runs)} = {4*len(runs)} bit; Tỷ lệ nén: CR = {len(binary_string)} / {4*len(runs)} = {fmt(len(binary_string)/(4*len(runs)))}.',
         f'Chuỗi mã: {rlcbits} (n₁ = {len(binary_string)} bit, n₂ = {4*len(runs)} bit, CR = {fmt(len(binary_string)/(4*len(runs)))}). Giải mã chuỗi 0110 0000 1100 0011 0001 1001: đổi các nhóm 4 bit ra số lượng bit 0 là [6, 0, 12, 3, 1, 9], ghép bit 1 sau 5 nhóm đầu và giữ 9 bit 0 ở nhóm cuối ⇒ {decoded} ({len(decoded)} bit).'),
    step('Mã hóa chuỗi ký tự theo dạng "ký tự + 2 chữ số thập phân chỉ độ dài chạy".',
         r'C_R=\frac{\text{số ký tự gốc}}{\text{số ký tự sau mã}}',
         f'• Chuỗi gốc gồm n₁ = {len(chars)} ký tự, tách thành {len(char_runs)} loạt ký tự liên tiếp: '
         + ', '.join(f'{ch} lặp {cnt} lần → {ch}{cnt:02d}' for ch, cnt in char_runs) + '.\n'
         f'• Chuỗi sau mã hóa: {encoded} (gồm n₂ = {len(encoded)} ký tự) ⇒ Tỷ lệ nén: CR = {len(chars)} / {len(encoded)} = {fmt(len(chars)/len(encoded))}.\n'
         f'• Mục làm tăng chiều dài: Ký tự đơn lẻ "U" (1 ký tự) bị mã hóa thành "U01" (tốn 3 ký tự).\n'
         f'• Với chuỗi xen kẽ ABABABAB (8 ký tự, mọi loạt đều dài 1): kết quả mã hóa là A01B01A01B01A01B01A01B01 (24 ký tự, CR = 8/24 = 1/3 < 1, dữ liệu phình gấp 3 lần).',
         f'Chuỗi mã RLC: {encoded} (CR = {len(chars)}/{len(encoded)} ≈ {fmt(len(chars)/len(encoded))}).'),
    step('Mã hóa hàng ảnh 16 bit theo từng cặp (giá trị 1 bit, độ dài chạy 3 bit).',
         r'n_2=4N_{cặp},\quad C_R=\frac{16}{n_2}',
         f'• Chuỗi nhị phân n₁ = 16 bit ({short}) tách thành N_cặp = {len(short_runs)} loạt liên tiếp:\n'
         f'  ' + ',  '.join(f'({val}, {ln}) → {val}{format(ln, "03b")}' for val, ln in short_runs) + '.\n'
         f'• Chuỗi mã xuất ra: {short_bits} ⇒ Số bit sau mã hóa: n₂ = 4 × {len(short_runs)} = {4*len(short_runs)} bit.\n'
         f'• Tỷ lệ nén: CR = n₁ / n₂ = 16 / {4*len(short_runs)} = {fmt(16/(4*len(short_runs)))} < 1.\n'
         f'• Nhận xét: Mã hóa này làm tăng kích thước dữ liệu (từ 16 bit lên 48 bit) vì dữ liệu thay đổi bit 0/1 liên tục tạo tới 12 loạt ngắn (độ dài 1 hoặc 2 bit), trong khi mỗi loạt đều phải tốn cố định 4 bit để biểu diễn.',
         f'Kết quả: n₁ = 16 bit, n₂ = {4*len(short_runs)} bit, tỷ lệ nén CR = {fmt(16/(4*len(short_runs)))} < 1 (dữ liệu bị nở gấp 3 lần).')])
A=[([30]*4+[110]*4) for _ in range(8)];T=dct(A)
put('uyen-6-T8','DCT khối hai vùng sáng',6,'DC|tần số thấp|năng lượng',[
    step('Áp dụng công thức biến đổi DCT chuẩn trực giao 2 chiều cho khối ảnh 8×8.',
         r'T(u,v)=\frac14C(u)C(v)\sum_{x=0}^7\sum_{y=0}^7P(x,y)\cos\frac{(2x+1)u\pi}{16}\cos\frac{(2y+1)v\pi}{16},\quad C(0)=\frac{1}{\sqrt2},\ C(k>0)=1',
         f'• Tại u = 0, v = 0: C(0) = 1/√2, cos(0) = 1. Khối P có 32 điểm bằng 30 (4 cột trái) và 32 điểm bằng 110 (4 cột phải):\n'
         f'  T(0,0) = (1/4)·(1/√2)·(1/√2)·(32·30 + 32·110) = (1/8)·(960 + 3520) = 4480 / 8 = {fmt(T[0][0])}.\n'
         f'• Với u = 0, v > 0: C(0) = 1/√2, C(v) = 1, tổng theo x của 8 hàng giống nhau bằng 8 nên:\n'
         f'  T(0,v) = (1/4)·(1/√2)·1·8·∑_{{y=0..7}} P(0,y)cos((2y+1)vπ/16) = √2 · [30·∑_{{y=0..3}} cos((2y+1)vπ/16) + 110·∑_{{y=4..7}} cos((2y+1)vπ/16)].',
         f'Thay lần lượt v = 1, 2, 3:\n'
         f'• v = 1: Do cos((15−2y)π/16) = −cos((2y+1)π/16), tổng 4 cột đầu là S₁ = cos(π/16)+cos(3π/16)+cos(5π/16)+cos(7π/16) ≈ 2,56292 và 4 cột sau là −S₁ ⇒ T(0,1) = √2·(30 − 110)·S₁ = −80√2·S₁ ≈ {fmt(T[0][1])}.\n'
         f'• v = 2: Tổng 4 cột đầu là cos(2π/16)+cos(6π/16)+cos(10π/16)+cos(14π/16) = 0 và 4 cột sau cũng bằng 0 ⇒ T(0,2) = {fmt(T[0][2])}.\n'
         f'• v = 3: Tương tự S₃ = cos(3π/16)+cos(9π/16)+cos(15π/16)+cos(21π/16) ≈ −0,89998 ⇒ T(0,3) = −80√2·S₃ ≈ {fmt(T[0][3])}. Các hàng P giống hệt nhau nên với mọi u ≥ 1, P(x,y) chỉ phụ thuộc y mà ∑_{{x=0..7}} cos((2x+1)uπ/16) = 0, suy ra T(u,v) = 0 với mọi u ≥ 1. Với u = 0 và v chẵn ≠ 0, trên mỗi nửa 4 cột (y=0..3 và y=4..7) các giá trị cos đối xứng triệt tiêu nhau từng cặp nên T(0,v) = 0.'),
    step('Khôi phục khối ảnh chỉ từ hệ số DC T(0,0) và tính sai số căn quân phương e_rms.',
         r'\hat P(x,y)=\frac{1}{4}C(0)C(0)T(0,0)=\frac{T(0,0)}{8},\quad e_{rms}=\sqrt{\frac1{64}\sum_{x=0}^7\sum_{y=0}^7\big(P(x,y)-\hat P(x,y)\big)^2}',
         f'• Khi chỉ giữ T(0,0) = 560 và đặt mọi hệ số AC bằng 0, mọi điểm ảnh khôi phục đều bằng:\n'
         f'  P̂(x,y) = T(0,0) / 8 = 560 / 8 = 70 (đúng bằng độ sáng trung bình (30 + 110)/2 = 70 của cả khối).\n'
         f'• Sai lệch tại 32 điểm nửa trái là |30 − 70| = 40; tại 32 điểm nửa phải là |110 − 70| = 40 ⇒ e_rms = √[(32·40² + 32·40²) / 64] = √(40²) = 40.\n'
         f'• Nhận xét tính tập trung năng lượng: Biến đổi DCT dồn phần lớn năng lượng của khối ảnh vào hệ số DC (T(0,0) = 560) và một vài hệ số AC tần số thấp đầu tiên (T(0,1) ≈ −289,96, T(0,3) ≈ 101,82), giúp nén ảnh hiệu quả bằng cách lượng tử hóa thô các hệ số tần số cao.',
         'Kết quả: Mỗi điểm ảnh khôi phục bằng 70 và sai số căn quân phương là e_rms = 40.')])
JT=M('425 51 33 -42 -25 14 -17 -6/85 -58 37 11 12 14 14 -7/38 29 -12 11 -14 10 10 9/29 16 -25 -12 -18 -15 13 5/15 16 7 17 -16 -7 -12 -6/-16 -15 17 13 -11 -8 -12 9/-15 14 -10 7 9 -10 -10 9/7 15 -14 -8 -8 -11 -10 -9')
JQ=M('16 11 10 16 24 40 51 61/12 12 14 19 26 58 60 55/14 13 16 24 40 57 69 56/14 17 22 29 51 87 80 62/18 22 37 56 68 109 103 77/24 35 55 64 81 104 113 92/49 64 78 87 103 121 120 101/72 92 95 98 112 100 103 99')
JOUT=[[rnd(x/q) for x,q in zip(rt,rq)] for rt,rq in zip(JT,JQ)];ZZ=zigzag(JOUT);JERR=sum((JT[i][j]-JOUT[i][j]*JQ[i][j])**2 for i in range(8) for j in range(8))
nz_positions = [f'T′({r},{c}) = round({JT[r][c]}/{JQ[r][c]}) = {JOUT[r][c]}' for r in range(8) for c in range(8) if JOUT[r][c] != 0]
put('uyen-6-T9','Lượng tử hóa, zig-zag và RLE JPEG',6,'lượng tử hóa|zig-zag|sai số',[
    step('Chia từng hệ số DCT T(u,v) cho bước lượng tử Q(u,v) tương ứng và làm tròn tới số nguyên gần nhất.',
         r'T^{\prime}(u,v)=\operatorname{round}\!\left(\frac{T(u,v)}{Q(u,v)}\right)',
         'Tính T′(u,v) = round(T(u,v)/Q(u,v)) cho toàn bộ 64 vị trí (các hệ số ở vùng tần số cao có |T(u,v)| < Q(u,v)/2 đều làm tròn về 0). Các vị trí khác 0 gồm:\n• '
         + ';\n• '.join(',  '.join(nz_positions[i:i+3]) for i in range(0, len(nz_positions), 3)) + '.',
         f'Sau lượng tử hóa, ma trận T′ chỉ còn {sum(x!=0 for row in JOUT for x in row)} hệ số khác 0 (gồm 1 hệ số DC là T′(0,0) = 27 và {sum(x!=0 for row in JOUT for x in row)-1} hệ số AC ở góc tần số thấp trên–trái), toàn bộ {64-sum(x!=0 for row in JOUT for x in row)} hệ số còn lại đều bằng 0.',
         blocks=[matrix(JOUT,'Ma trận hệ số sau lượng tử hóa T′(u,v)')]),
    step('Quét zig-zag ma trận T′ thành vector 1×64 và mã hóa loạt dài (RLE) cho 63 hệ số AC.',
         r'\mathrm{RLE}_{AC}=(\mathrm{skip},\mathrm{value}),\quad \mathrm{EOB}=(0,0)',
         f'• Vector 1×64 theo thứ tự quét chéo zig-zag (từ (0,0) đến (7,7)):\n  {ZZ}.\n'
         f'• Tách hệ số DC = {ZZ[0]} ở đầu; với 63 hệ số AC tiếp theo, đếm số lượng số 0 (skip) đứng ngay trước mỗi hệ số khác 0 (value):',
         f'Dãy các cặp RLE của hệ số AC: {acpairs(ZZ[1:])}. Trong đó cặp cuối (0, 0) là mã EOB (End of Block) báo hiệu toàn bộ các hệ số AC từ vị trí đó đến hết khối 8×8 đều bằng 0.',
         blocks=[table(['Thứ tự AC khác 0 / EOB','Số hệ số 0 đứng trước (skip)','Giá trị hệ số (value)','Cặp RLE (skip, value)'],
                       [[idx+1, p[0], p[1] if p!=(0,0) else 'Đuôi toàn 0', f'({p[0]}, {p[1]})' + (' [EOB]' if p==(0,0) else '')] for idx, p in enumerate(acpairs(ZZ[1:]))],
                       'Bảng mã hóa RLE các hệ số AC')]),
    step('Giải lượng tử hóa T″ = T′ ⊙ Q và tính tổng bình phương sai số SSE cùng sai số căn quân phương e_rms.',
         r'T^{\prime\prime}(u,v)=T^{\prime}(u,v)\cdot Q(u,v),\quad SSE=\sum_{u=0}^7\sum_{v=0}^7\big(T(u,v)-T^{\prime\prime}(u,v)\big)^2,\quad e_{rms}=\sqrt{\frac{SSE}{64}}',
         f'• Tại hệ số DC (0,0): T″(0,0) = T′(0,0)·Q(0,0) = {JOUT[0][0]} · 16 = {JOUT[0][0]*16} (so với T(0,0) = 425, sai lệch 425 − 432 = −7).\n'
         f'• Tại hệ số AC (0,1): T″(0,1) = T′(0,1)·Q(0,1) = {JOUT[0][1]} · 11 = {JOUT[0][1]*11} (so với T(0,1) = 51, sai lệch 51 − 55 = −4).\n'
         f'• Cộng bình phương sai lệch (T(u,v) − T″(u,v))² trên toàn bộ 64 hệ số của khối 8×8: SSE = ∑ (T − T″)² = {JERR}.\n'
         f'• Nhờ tính bảo toàn năng lượng (Parseval) của biến đổi DCT trực giao: e_rms = √(SSE / 64) = √({JERR} / 64) ≈ {fmt(math.sqrt(JERR/64))}.',
         f'Kết quả: T″(0,0) = 432 (lệch −7 so với 425), T″(0,1) = 55 (lệch −4 so với 51); tổng bình phương sai số toàn khối SSE = {JERR} và sai số căn quân phương e_rms = √({JERR}/64) ≈ {fmt(math.sqrt(JERR/64))}.')])
DC=[58,61,67,64,72,72,69,53];diff=[DC[0]]+[DC[i]-DC[i-1] for i in range(1,len(DC))];dcrows=[[i+1,DC[i],0 if i==0 else DC[i-1],x,category(x),DC_CODES[category(x)],amplitude(x) or '—',len(DC_CODES[category(x)])+category(x)] for i,x in enumerate(diff)];decdiff=[40,-3,5,0,-12,6,-1,2];decdc=[sum(decdiff[:i+1]) for i in range(len(decdiff))];AC=[0,0,-2,0,0,0,0,1,3,0,0,0,0,0,0,-1,0,2]+[0]*45
dpcm_lines = ['Với quy ước DC₀ = 0 cho khối trước khối đầu tiên, tính hiệu d_i = DC_i − DC_{i−1}:']
for i, d_val in enumerate(diff):
    prev = 0 if i == 0 else DC[i-1]
    cat_v = category(d_val)
    amp_v = amplitude(d_val)
    dpcm_lines.append(f'• Khối {i+1}: d_{i+1} = {DC[i]} − {prev} = {d_val} ⇒ CAT = {cat_v}, mã Huffman(CAT) = {DC_CODES[cat_v]}, bit biên độ = "{amp_v}" ({cat_v} bit) ⇒ Tổng = {len(DC_CODES[cat_v])+cat_v} bit.')
dec_lines = ['Với DC₀ = 0, cộng dồn DC_i = DC_{i−1} + d_i cho dãy nhận được [40, −3, 5, 0, −12, 6, −1, 2]:']
for i, d_val in enumerate(decdiff):
    prev = 0 if i == 0 else decdc[i-1]
    dec_lines.append(f'• DC_{i+1} = {prev} + ({d_val}) = {decdc[i]}.')
put('uyen-6-T10','DPCM hệ số DC và RLE hệ số AC',6,'hiệu DC|category|EOB',[
    step('Tính dãy hiệu DPCM, xác định Category (CAT), từ mã Huffman, bit biên độ và tổng số bit DC.',
         r'd_i=DC_i-DC_{i-1}\ (DC_0=0),\quad CAT=\begin{cases}0&d_i=0\\\lfloor\log_2|d_i|\rfloor+1&d_i\ne0\end{cases}',
         '\n'.join(dpcm_lines),
         f'Dãy DPCM của 8 khối: {diff}. Tổng số bit dùng để mã hóa DC cho cả 8 khối: ' + ' + '.join(str(r[-1]) for r in dcrows) + f' = {sum(row[-1] for row in dcrows)} bit.',
         blocks=[table(['Khối i','DC_i','DC_{i−1}','DPCM d_i','CAT','Mã Huffman(CAT)','Bit biên độ','Tổng số bit'],dcrows,'Bảng mã hóa DPCM và Huffman cho 8 hệ số DC')]),
    step('Khôi phục dãy hệ số DC từ dãy DPCM nhận được.',
         r'DC_i=DC_{i-1}+d_i\quad(DC_0=0)',
         '\n'.join(dec_lines),
         f'Dãy hệ số DC khôi phục được: {decdc}. Lý do DPCM giúp giảm số bit: Hệ số DC biểu thị độ sáng trung bình của từng khối 8×8; các khối kề nhau trong ảnh thường có độ sáng trung bình rất gần nhau nên hiệu d_i = DC_i − DC_{{i−1}} có biên độ nhỏ hơn nhiều so với bản thân DC_i, nhờ đó rơi vào các Category (CAT) thấp tốn ít bit biên độ và có từ mã Huffman ngắn hơn.'),
    step('Mã hóa và giải mã RLE cho vector 63 hệ số AC.',
         r'\mathrm{pair}=(\mathrm{skip},\mathrm{value}),\quad \mathrm{EOB}=(0,0)',
         '• Chiều mã hóa RLE vector 1×63 đề cho: Trước −2 (vị trí AC thứ 3) có 2 số 0 ⇒ (2, −2); trước 1 (AC thứ 8) có 4 số 0 ⇒ (4, 1); ngay sau 1 là 3 (0 số 0) ⇒ (0, 3); trước −1 (AC thứ 16) có 6 số 0 ⇒ (6, −1); trước 2 (AC thứ 18) có 1 số 0 ⇒ (1, 2); 45 hệ số AC còn lại đến cuối khối bằng 0 ⇒ EOB = (0, 0).\n'
         '• Chiều giải mã từ dãy cặp (0, 5), (1, −3), (3, 2), (0, −1), (0, 0) (trong vector 1×64, chỉ số 0 là DC, các hệ số AC đánh chỉ số từ 1 đến 63):\n'
         '  • (0, 5): 0 số 0 rồi đến 5 ⇒ AC tại chỉ số 1 bằng 5.\n'
         '  • (1, −3): 1 số 0 (chỉ số 2 = 0) rồi đến −3 ⇒ AC tại chỉ số 3 bằng −3.\n'
         '  • (3, 2): 3 số 0 (chỉ số 4, 5, 6 = 0) rồi đến 2 ⇒ AC tại chỉ số 7 bằng 2.\n'
         '  • (0, −1): 0 số 0 rồi đến −1 ⇒ AC tại chỉ số 8 bằng −1.\n'
         '  • (0, 0) [EOB]: toàn bộ các hệ số AC từ chỉ số 9 đến 63 đều bằng 0.',
         f'Kết quả mã hóa RLE: {acpairs(AC)}; kết quả giải mã có 4 hệ số AC khác 0 tại chỉ số 1 (= 5), chỉ số 3 (= −3), chỉ số 7 (= 2), chỉ số 8 (= −1), còn lại đều bằng 0.')])
A=M('11 5/15 13');Q=M('2 10/3 2');D=dct(A);D=[[round(x,10) for x in row] for row in D];quant=[[rnd(D[i][j]/Q[i][j]) for j in range(2)] for i in range(2)];zz=zigzag(quant);delta=zz[0]-13;dcbit=DC_CODES[category(delta)]+amplitude(delta);pairs=acpairs(zz[1:]);AC_TABLE={(0,1):'00',(0,2):'01',(0,3):'100',(0,4):'1011',(0,5):'11010',(1,1):'1100',(1,2):'11011',(1,3):'1111001',(1,4):'111110110'};acbit='';acrows=[]
for run,value in pairs:
    word='1010' if (run,value)==(0,0) else AC_TABLE[(run,category(value))]+amplitude(value)
    acbit+=word;acrows.append([f'({run}, {value})',category(value),AC_TABLE[(run,category(value))],amplitude(value),word])
dequant=[[quant[i][j]*Q[i][j] for j in range(2)] for i in range(2)]
restored=[[sum((1/math.sqrt(2) if u==0 else ((1 if x==0 else -1)/math.sqrt(2)))*(1/math.sqrt(2) if v==0 else ((1 if y==0 else -1)/math.sqrt(2)))*dequant[u][v] for u in range(2) for v in range(2)) for y in range(2)] for x in range(2)];rms=math.sqrt(sum((A[i][j]-restored[i][j])**2 for i in range(2) for j in range(2))/4)
put('uyen-6-T11','Một vòng JPEG 2×2',6,'DCT|lượng tử hóa|bit biên độ',[
    step('Tính biến đổi DCT thuận 2×2: I_DCT = T · I · Tᵀ (với T = Tᵀ).',
         r'I_{DCT}=T\,I\,T^T,\quad T=\frac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}',
         'Với T = (1/√2)·[[1, 1], [1, −1]], tích hai hệ số (1/√2)·(1/√2) = 1/2:\n'
         '• Nhân bước 1: [[1, 1], [1, −1]] · [[11, 5], [15, 13]] = [[11+15, 5+13], [11−15, 5−13]] = [[26, 18], [−4, −8]].\n'
         '• Nhân bước 2 với [[1, 1], [1, −1]] rồi chia 2:\n'
         '  I_DCT(0,0) = (26 + 18)/2 = 22;   I_DCT(0,1) = (26 − 18)/2 = 4;\n'
         '  I_DCT(1,0) = (−4 − 8)/2 = −6;   I_DCT(1,1) = (−4 − (−8))/2 = 2.',
         'Thu được ma trận hệ số DCT: I_DCT = [[22, 4], [−6, 2]].',
         blocks=[matrix(D,'Ma trận hệ số I_DCT')]),
    step('Lượng tử hóa từng hệ số I_Q(u,v) = round(I_DCT(u,v) / Q(u,v)) và quét zig-zag.',
         r'I_Q(u,v)=\operatorname{round}\!\left(\frac{I_{DCT}(u,v)}{Q(u,v)}\right)',
         'Chia từng phần tử của I_DCT = [[22, 4], [−6, 2]] cho phần tử tương ứng của Q = [[2, 10], [3, 2]]:\n'
         f'• I_Q(0,0) = round(22 / 2) = {quant[0][0]};   I_Q(0,1) = round(4 / 10) = round(0,4) = {quant[0][1]};\n'
         f'• I_Q(1,0) = round(−6 / 3) = {quant[1][0]};   I_Q(1,1) = round(2 / 2) = {quant[1][1]}.',
         f'Quét zig-zag khối 2×2 theo thứ tự (0,0) → (0,1) → (1,0) → (1,1) thu được vector 1×4: {zz} (trong đó DC = {zz[0]} và 3 hệ số AC là {zz[1:]}).',
         blocks=[matrix(quant,'Ma trận sau lượng tử hóa I_Q')]),
    step('Mã hóa hệ số DC bằng hiệu DPCM, Category và bit biên độ.',
         r'd=DC-DC_{i-1},\quad\mathrm{bits}_{DC}=\mathrm{Huff}(CAT)\,\|\,\mathrm{amplitude}(d)',
         f'• Hiệu DPCM: d = DC − DC_{{i−1}} = {zz[0]} − 13 = {delta}.\n'
         f'• Độ lớn |d| = {abs(delta)} ⇒ Category: CAT = ⌊log₂({abs(delta)})⌋ + 1 = {category(delta)}; tra bảng Huffman cho CAT = {category(delta)} được từ mã "{DC_CODES[category(delta)]}".\n'
         f'• Vì d = {delta} < 0, biểu diễn bit biên độ là bù 1 (đảo từng bit) của |d| = 2 = (10)₂ trong đúng CAT = 2 bit ⇒ "{amplitude(delta)}".',
         f'Ghép từ mã Huffman của CAT và bit biên độ, chuỗi bit của hệ số DC là: {DC_CODES[category(delta)]} + {amplitude(delta)} = {dcbit} ({len(dcbit)} bit).'),
    step('Mã hóa các hệ số AC theo cặp (RUN, value) và ghép chuỗi bit toàn khối.',
         r'\mathrm{bits}_{AC}=\mathrm{Huff}(RUN/CAT)\,\|\,\mathrm{amplitude}(\mathrm{value})',
         f'Dãy 3 hệ số AC là {zz[1:]}:\n'
         f'• Hệ số AC khác 0 thứ nhất là −2, phía trước có 1 số 0 ⇒ cặp (RUN, value) = (1, −2): có CAT(|−2|) = 2, tra bảng Huffman cho (RUN/CAT) = (1/2) được "{AC_TABLE[(1,2)]}", bit biên độ của −2 là "{amplitude(-2)}" ⇒ từ mã "{AC_TABLE[(1,2)]+amplitude(-2)}".\n'
         f'• Hệ số AC tiếp theo (và cuối cùng của khối 2×2) là 1, phía trước có 0 số 0 ⇒ cặp (0, 1): có CAT(1) = 1, tra bảng cho (0/1) được "{AC_TABLE[(0,1)]}", bit biên độ của +1 là "{amplitude(1)}" ⇒ từ mã "{AC_TABLE[(0,1)]+amplitude(1)}".\n'
         f'• Vì hệ số AC cuối cùng (vị trí thứ 3) khác 0 nên đã hết khối 2×2, không còn đuôi 0 và không cần gửi mã EOB (1010).',
         f'Chuỗi bit toàn khối (DC nối tiếp AC): {dcbit} + {acbit} = {dcbit+acbit} (tổng cộng {len(dcbit+acbit)} bit: 5 bit DC và 10 bit AC). Không cần gửi EOB vì hệ số AC cuối cùng của khối 2×2 khác 0.',
         blocks=[table(['Cặp (RUN, value)','CAT','Mã Huffman(RUN/CAT)','Bit biên độ','Chuỗi bit gửi'],acrows,'Bảng mã hóa các hệ số AC')]),
    step('Giải lượng tử hóa, biến đổi DCT ngược và tính sai số căn quân phương e_rms.',
         r'\widehat I_{DCT}=I_Q\odot Q,\quad I^{\prime}=T^T\widehat I_{DCT}T,\quad e_{rms}=\sqrt{\frac14\sum_{r,c}\big(I(r,c)-I^{\prime}(r,c)\big)^2}',
         f'• Giải lượng tử: Î_DCT = I_Q ⊙ Q = [[11·2, 0·10], [−2·3, 1·2]] = {dequant}.\n'
         f'• DCT ngược I′ = Tᵀ · Î_DCT · T = {restored}.\n'
         f'• Sai số e_rms = {fmt(rms)}.',
         blocks=[matrix(dequant,'Ma trận hệ số sau giải lượng tử Î_DCT'),matrix(restored,'Ảnh khôi phục I′ sau giải nén'),matrix(A,'Ảnh gốc I ban đầu')])])
F=M('52 85 128 160/97 78 107 86/61 175 115 80/42 135 127 99');FH=M('54 82 128 161/96 82 105 86/64 175 111 82/42 134 128 94');err=sum((F[i][j]-FH[i][j])**2 for i in range(4) for j in range(4));energy=sum(x*x for row in FH for x in row)
diff_mat = [[FH[r][c] - F[r][c] for c in range(4)] for r in range(4)]
sq_terms = [f'({FH[r][c] - F[r][c]})²' for r in range(4) for c in range(4) if FH[r][c] != F[r][c]]
put('uyen-6-T12','Đánh giá RMS và SNR sau nén',6,'sai số căn quân phương|SNR|cảm nhận',[
    step('Tính tổng bình phương sai số SSE và sai số căn quân phương e_rms trên 16 điểm ảnh.',
         r'SSE=\sum_{x=0}^3\sum_{y=0}^3\big(\hat f(x,y)-f(x,y)\big)^2,\quad e_{rms}=\sqrt{\frac{SSE}{M\cdot N}}=\sqrt{\frac{SSE}{16}}',
         f'• Tính hiệu sai số e(x,y) = f̂(x,y) − f(x,y) tại từng vị trí trên lưới 4×4 (xem ma trận hiệu bên dưới).\n'
         f'• Cộng bình phương các sai lệch khác 0: SSE = {" + ".join(sq_terms)} = 4 + 9 + 1 + 1 + 16 + 4 + 9 + 16 + 4 + 1 + 1 + 25 = {err}.\n'
         f'• Sai số căn quân phương: e_rms = √({err} / 16) = √{fmt(err/16)} ≈ {fmt(math.sqrt(err/16))}.',
         f'Sai số căn quân phương giữa ảnh khôi phục và ảnh gốc là e_rms = √(91/16) ≈ {fmt(math.sqrt(err/16))}.',
         blocks=[matrix(diff_mat, 'Ma trận sai lệch e(x,y) = f̂(x,y) − f(x,y)')]),
    step('Tính tỷ số tín hiệu trên nhiễu bình phương trung bình SNR_ms (theo tỷ số và theo đơn vị dB).',
         r'SNR_{ms}=\frac{\sum_{x,y}\hat f(x,y)^2}{\sum_{x,y}\big(\hat f(x,y)-f(x,y)\big)^2},\quad SNR_{dB}=10\log_{10}(SNR_{ms})',
         f'• Tổng bình phương mức xám của ảnh khôi phục f̂ (năng lượng tín hiệu ở tử số theo công thức bài giảng trang 39):\n'
         f'  ∑ f̂(x,y)² = (54² + 82² + 128² + 161²) + (96² + 82² + 105² + 86²) + (64² + 175² + 111² + 82²) + (42² + 134² + 128² + 94²) = 51929 + 34361 + 53766 + 44956 = {energy}.\n'
         f'• Tỷ số SNR_ms: SNR_ms = {energy} / {err} ≈ {fmt(energy/err)}.\n'
         f'• Đổi sang đơn vị decibel (dB): SNR_dB = 10 · log₁₀({energy} / {err}) ≈ {fmt(10*math.log10(energy/err))} dB.',
         f'Kết quả: SNR_ms = {energy}/{err} ≈ {fmt(energy/err)} (tương ứng SNR_dB ≈ {fmt(10*math.log10(energy/err))} dB; nếu tính tử số theo năng lượng ảnh gốc ∑ f² = {sum(x*x for row in F for x in row)} thì tỷ số là {sum(x*x for row in F for x in row)}/{err} ≈ {fmt(sum(x*x for row in F for x in row)/err)}).'),
    step('Đánh giá mối quan hệ giữa tỷ lệ nén CR và chất lượng ảnh cùng vai trò của đánh giá chủ quan.',
         text='• Ảnh có CR = 12 không phải lúc nào cũng tốt hơn ảnh có CR = 6: Trong nén có tổn thất, tỷ lệ nén càng cao (CR = 12) thì lượng thông tin bị lược bỏ càng nhiều và sai số khôi phục càng lớn.\n'
              '• Lựa chọn theo ứng dụng: Việc chọn CR = 12 hay CR = 6 phụ thuộc vào mục đích sử dụng (ảnh xem nhanh trên web ưu tiên CR cao để giảm dung lượng, trong khi ảnh y tế hoặc đo đạc kỹ thuật ưu tiên CR thấp để giữ độ chính xác chi tiết).\n'
              '• Hạn chế của chỉ số khách quan: Các chỉ số e_rms và SNR_ms chỉ tính trung bình năng lượng sai số toàn cục trên mọi điểm ảnh, không phản ánh được đặc trưng cảm nhận của thị giác người.\n'
              '• Vai trò của đánh giá chủ quan: Hai ảnh có cùng e_rms nhưng ảnh có sai số phân bố đều trên nền sẽ dễ nhìn hơn nhiều so với ảnh có sai số tập trung làm hỏng biên hoặc gây hiệu ứng ô vuông (blocking), nên bắt buộc phải kết hợp đánh giá chủ quan.')])

# Cô Uyên — chương 7
XA=M('1 1 0 0 0 0 1 1/1 1 1 0 0 1 1 1/0 1 1 1 0 1 1 0/0 0 1 1 1 1 0 0/0 0 1 1 1 1 1 0/1 0 0 1 1 1 1 0/1 1 0 0 0 1 1 1/1 1 1 0 0 0 1 1')
put('uyen-7-T1','Co và giãn với chữ thập',7,'fit|hit',[morphstep(XA,CROSS)])
XA=M('0 0 1 1 0 0 1 0/0 1 1 1 0 1 1 0/1 1 0 1 1 1 0 0/1 1 1 1 0 1 1 1/0 1 1 0 1 1 1 1/0 0 1 1 1 0 1 0/1 0 1 1 1 1 1 0/1 0 0 1 0 0 1 1')
put('uyen-7-T2','SE bất đối xứng: hit và giãn chuẩn',7,'phản xạ SE|gốc ở tâm',[morphstep(XA,M('0 0 1/1 1 0/0 0 1'),True)])
XA=M('0 0 0 0 0 0 0 0/0 1 1 1 1 0 0 0/0 1 1 1 1 1 0 0/0 1 1 1 1 1 1 0/0 0 1 1 1 1 1 0/0 0 0 1 1 1 1 0/0 1 0 0 1 1 0 0/0 0 0 0 0 0 0 0')
e_cross = morph(XA, CROSS); e_sq = morph(XA, SQUARE)
put('uyen-7-T3','So sánh SE chữ thập và vuông',7,'tập con|điều kiện fit',[
    morphstep(XA,CROSS),
    step('Thực hiện phép co với phần tử cấu trúc vuông B₂ (3×3) và chứng minh tính chất bao hàm.',
         r'B_1\subseteq B_2\;\Longrightarrow\;X\ominus B_2\subseteq X\ominus B_1',
         f'• So sánh số điểm 1: Ảnh co bằng chữ thập X ⊖ B₁ có {count(e_cross)} điểm 1 (tại {", ".join(coords_of(e_cross, 1))}), lớn hơn ảnh co bằng hình vuông X ⊖ B₂ chỉ có {count(e_sq)} điểm 1 (tại {", ".join(coords_of(e_sq, 1))}; hai điểm (3,3) và (6,5) fit với B₁ nhưng thiếu góc chéo nên bị loại khi co bằng B₂).\n'
         f'• Định nghĩa phép co: X ⊖ B = {{p | (B)_p ⊆ X}} (tập các vị trí tâm p mà khi dịch B tới p thì toàn bộ B nằm trọn trong X).\n'
         f'• Chứng minh bao hàm: Vì B₁ ⊆ B₂ (cùng gốc tọa độ) nên tại mọi vị trí p ta có (B₁)_p ⊆ (B₂)_p; do đó với mọi p ∈ X ⊖ B₂, từ (B₂)_p ⊆ X suy ra (B₁)_p ⊆ (B₂)_p ⊆ X ⇒ p ∈ X ⊖ B₁.',
         f'Vậy X ⊖ B₂ ⊆ X ⊖ B₁ (phần tử cấu trúc càng lớn thì điều kiện fit càng chặt và ảnh sau khi co càng nhỏ).',
         blocks=[matrix(e_sq,'X ⊖ B₂ (co với SE vuông 3×3)')])])
def openclose(a,b):
    e=morph(a,b);d=morph(a,b,'dilate');op=morph(e,b,'dilate');cl=morph(d,b)
    return e,d,op,cl
XA=M('0 0 0 0 0 0 0 0 0 0 0/0 1 1 1 0 0 0 1 1 1 0/0 1 1 1 1 1 1 1 1 1 0/0 1 1 1 0 0 0 1 1 1 0/0 0 0 0 0 0 0 1 1 1 0/0 1 0 0 0 0 0 1 1 0 0/0 0 0 0 0 0 0 0 0 0 0');e,d,op,cl=openclose(XA,SQUARE)
put('uyen-7-T4','Mở ảnh: bỏ cầu hẹp và nhiễu',7,'co rồi giãn|cầu hẹp',[step('Thực hiện phép co A ⊖ B rồi giãn kết quả để được ảnh mở A ∘ B = (A ⊖ B) ⊕ B.',
    r'A\circ B=(A\ominus B)\oplus B',
    f'• Bước 1 — Phép co E = A ⊖ B (SE vuông 3×3): Chỉ những vị trí có đủ khối 3×3 toàn 1 mới giữ giá trị 1 ⇒ chỉ còn {count(e)} điểm 1 tại {", ".join(coords_of(e, 1))} (tâm khối trái (3,3) và hai tâm khối phải (3,9), (4,9)).\n'
    f'• Bước 2 — Phép giãn A ∘ B = E ⊕ B: Mỗi điểm 1 trong E mở rộng lại thành một khối vuông 3×3 ⇒ tạo lại khối trái 3×3 (9 điểm) và khối phải 4×3 (12 điểm), tổng cộng {count(op)} điểm 1.',
    f'• Điểm nhiễu đơn lẻ tại (6,2): Bị xóa hoàn toàn vì kích thước 1×1 nhỏ hơn SE 3×3 nên bị triệt tiêu ngay ở bước co.\n'
    f'• Dải cầu nối hẹp rộng 1 điểm ảnh ở hàng 3 (cột 5, 6, 7): Bị cắt đứt và xóa bỏ vì bề cao chỉ có 1 pixel, không chứa lọt cửa sổ 3×3 ở bước co.\n'
    f'• Hai điểm nhô lẻ ở đáy khối phải là (6,8) và (6,9) (chỉ rộng 2 cột): Không đủ bề rộng 3 cột cho SE 3×3 fit nên cũng bị cắt phẳng.\n'
    f'• Tác dụng hình thái: Phép mở làm trơn biên ngoài, cắt đứt các cầu nối mảnh và xóa toàn bộ chi tiết/nhiễu nhỏ hơn phần tử cấu trúc (tổng số điểm 1 giảm từ {count(XA)} xuống {count(op)}).',
    blocks=[matrix(e,'Ảnh co trung gian A ⊖ B'),matrix(op,'Ảnh mở A ∘ B = (A ⊖ B) ⊕ B')])])
XA=M('0 0 0 0 0 0 0 0 0 0 0/0 1 1 1 1 0 1 1 1 0 0/0 1 0 1 1 0 1 1 1 0 0/0 1 1 1 1 0 1 1 1 1 0/0 1 1 1 1 0 1 1 1 1 0/0 0 0 0 0 0 0 0 0 0 0');e,d,op,cl=openclose(XA,CROSS)
put('uyen-7-T5','Đóng ảnh: lấp lỗ và khe',7,'giãn rồi co|hình SE',[step('Thực hiện phép giãn A ⊕ B trước, sau đó co kết quả bằng cùng SE chữ thập để được ảnh đóng A • B.',
    r'A\bullet B=(A\oplus B)\ominus B',
    f'• Bước 1 — Phép giãn D = A ⊕ B (SE chữ thập): Từ {count(XA)} điểm 1 ban đầu, phép giãn mở rộng biên đối tượng ra 4 hướng thành {count(d)} điểm 1 (lấp kín lỗ (3,3) và toàn bộ khe dọc ở cột 6 trên các hàng 2..5).\n'
    f'• Bước 2 — Phép co A • B = D ⊖ B: Co ảnh D bằng SE chữ thập thu được ảnh đóng gồm {count(cl)} điểm 1 (cột 6 của ảnh đóng từ hàng 1 đến hàng 6 có giá trị: {[row[5] for row in cl]}).',
    f'• Lỗ nhỏ tại (3,3) bên trong khối trái: Được lấp đầy hoàn toàn (từ 0 thành {cl[2][2]}) vì sau bước giãn, cả (3,3) và 4 láng giềng chữ thập quanh nó đều bằng 1 nên giữ nguyên giá trị 1 sau bước co.\n'
    f'• Khe hẹp rộng 1 pixel ở cột 6 (ngăn giữa hai khối): Chỉ được lấp và nối liền ở các hàng trong (hàng 3 và hàng 4: giá trị bằng 1), còn ở hai đầu khe (hàng 2 và hàng 5) vẫn bằng 0.\n'
    f'• Nguyên nhân tại hai đầu khe (2,6) và (5,6): Ở bước giãn D = A ⊕ B, hai điểm viền ngoài (1,6) và (6,6) có cả tâm lẫn hai bên trái/phải trong A đều bằng 0 nên D(1,6) = D(6,6) = 0; khi thực hiện bước co D ⊖ B, nhánh trên của chữ thập tại (2,6) chạm D(1,6) = 0 và nhánh dưới tại (5,6) chạm D(6,6) = 0 nên hai đầu khe bị co mất, chỉ giữ lại cầu nối ở hai hàng giữa (3,6) và (4,6).',
    blocks=[matrix(d,'Ảnh giãn trung gian A ⊕ B'),matrix(cl,'Ảnh đóng A • B = (A ⊕ B) ⊖ B')])])
XA=M('0 0 0 0 0 0 0 0/0 1 1 1 0 0 1 0/0 1 1 1 1 1 1 0/0 1 1 0 1 1 1 0/0 1 1 1 1 1 1 0/0 0 0 0 1 1 1 0/0 0 0 0 0 0 0 0');e,d,op,cl=openclose(XA,SQUARE);op2=openclose(op,SQUARE)[2];cl2=openclose(cl,SQUARE)[3]
assert op2==op and cl2==cl
put('uyen-7-T6','Mở/đóng, bao hàm và lũy đẳng',7,'bao hàm|lũy đẳng|fit',[step('Tính phép mở O = A ∘ B, phép đóng C = A • B và kiểm tra các tính chất hình thái.',
    r'O=(A\ominus B)\oplus B,\quad C=(A\oplus B)\ominus B',
    f'• Phép mở O = A ∘ B: Khi co A bằng SE vuông 3×3, chỉ có duy nhất 2 vị trí tâm là (4,6) và (5,6) có đủ cửa sổ 3×3 toàn 1 ⇒ A ⊖ B có {count(e)} điểm 1. Giãn lại A ⊖ B thu được O gồm khối 4×3 bên phải ({count(op)} điểm 1: hàng 3..6, cột 5..7).\n'
    f'• Phép đóng C = A • B: Giãn A bằng SE vuông 3×3 rồi co lại thu được C gồm {count(cl)} điểm 1 (lấp đầy lỗ (4,4) và các góc lõm (2,5), (2,6), (6,2), (6,3), (6,4)).\n'
    f'• Lặp lại lần 2: (A ∘ B) ∘ B có {count(op2)} điểm 1 (bằng hệt A ∘ B); (A • B) • B có {count(cl2)} điểm 1 (bằng hệt A • B).',
    '• Cấu trúc phần bên trái (cột 2..4, hàng 2..5): Tuy có bề rộng 3 cột và chiều cao 4 hàng nhưng bên trong lại bị khuyết một lỗ bằng 0 tại vị trí (4,4).\n'
    '• Kiểm tra điều kiện Fit ở bước co A ⊖ B: Mọi cửa sổ vuông 3×3 đặt trong vùng cột 2..4 (như tâm tại (3,3) hay (4,3)) đều phủ lên điểm khuyết (4,4) = 0 nên không có bất kỳ vị trí tâm nào trong phần bên trái thỏa mãn cửa sổ 3×3 toàn 1.\n'
    '• Hệ quả sau phép mở A ∘ B: Vì toàn bộ phần bên trái đã bị triệt tiêu về 0 ngay ở bước co A ⊖ B, bước giãn kế tiếp không thể phục hồi lại và làm phần bên trái bị xóa sạch.',
    blocks=[matrix(e,'Ảnh co trung gian A ⊖ B'),matrix(op,'Ảnh mở A ∘ B = (A ∘ B) ∘ B'),matrix(cl,'Ảnh đóng A • B = (A • B) • B')])])
XA=M('1 1 1 1 0 0 1 1 1 1/1 1 1 1 0 0 1 1 1 1/1 1 1 1 1 1 1 1 1 1/1 1 1 1 1 1 1 1 1 0/1 1 1 1 1 1 1 1 1 0/0 1 1 1 1 1 1 1 0 0');e=morph(XA,SQUARE);boundary=binary(XA,e,lambda x,y:x and not y)
put('uyen-7-T7','Tách biên bằng ảnh co và phần bù',7,'biên trong|phần bù',[step('Co ảnh A, lấy phần bù Eᶜ và giao với A để trích biên trong β(A).',
    r'E=A\ominus s,\quad\beta(A)=A\setminus E=A\cap E^c',
    f'• Ảnh gốc A (6×10) có {count(XA)} điểm ảnh bằng 1.\n'
    f'• Ảnh co E = A ⊖ s (với s vuông 3×3, ngoài khung ảnh quy ước bằng 0): chỉ có {count(e)} điểm nằm hoàn toàn bên trong đối tượng thỏa mãn cửa sổ 3×3 toàn 1 là: {", ".join(coords_of(e, 1))}.\n'
    f'• Giao A với phần bù Eᶜ (tức loại bỏ {count(e)} điểm trong E khỏi A): thu được biên trong β(A) gồm {count(XA)} − {count(e)} = {count(boundary)} điểm biên.',
    f'Kết luận: Đối tượng trong ảnh A có tổng cộng {count(boundary)} điểm biên (mọi điểm thuộc A trừ 8 điểm lõi bên trong thuộc E).',
    blocks=[matrix(e,'Ảnh co E = A ⊖ s'),matrix(complement(e),'Phần bù Eᶜ = 1 − E'),matrix(boundary,'Ảnh biên trong β(A) = A ∩ Eᶜ')])])
XA=M('0 0 0 0 0 0 0/0 1 1 1 1 0 0/0 1 1 1 1 1 0/0 1 1 1 1 1 0/0 0 1 1 1 1 0/0 0 0 0 0 0 0');e1_t8=morph(XA,SQUARE);e2_t8=morph(XA,CROSS);b1=binary(XA,e1_t8,lambda x,y:x and not y);b2=binary(XA,e2_t8,lambda x,y:x and not y);changes=[f'({r+1},{c+1})' for r in range(len(XA)) for c in range(len(XA[0])) if b1[r][c]!=b2[r][c]]
put('uyen-7-T8','Biên theo SE vuông và chữ thập',7,'biên trong|liên thông',[step('Tính ảnh co và biên trong β₁(A), β₂(A) ứng với B₁ vuông 3×3 và B₂ chữ thập.',
    r'\beta_1(A)=A\setminus(A\ominus B_1),\quad \beta_2(A)=A\setminus(A\ominus B_2)',
    f'• Ảnh đối tượng A có {count(XA)} điểm 1.\n'
    f'• Với B₁ vuông 3×3: ảnh co A ⊖ B₁ chỉ giữ được {count(e1_t8)} điểm lõi tại {", ".join(coords_of(e1_t8, 1))} ⇒ Biên β₁(A) có {count(XA)} − {count(e1_t8)} = {count(b1)} điểm 1.\n'
    f'• Với B₂ chữ thập: điều kiện fit chỉ xét 4 láng giềng ngang–dọc nên giữ thêm 2 điểm góc trong là {", ".join(changes)} (A ⊖ B₂ có {count(e2_t8)} điểm tại {", ".join(coords_of(e2_t8, 1))}) ⇒ Biên β₂(A) có {count(XA)} − {count(e2_t8)} = {count(b2)} điểm 1.',
    f'• Vị trí khác nhau: Hai đường biên khác nhau tại đúng {len(changes)} điểm góc trong là {", ".join(changes)} (thuộc β₁(A) nhưng không thuộc β₂(A)).\n'
    f'• Tính liên thông của β₁(A) (dùng SE vuông 3×3, 8-láng giềng): Tạo thành đường biên khép kín 4-liên thông (và do đó cũng là 8-liên thông) vì giữ lại cả hai điểm góc nối (3,5) và (4,3).\n'
    f'• Tính liên thông của β₂(A) (dùng SE chữ thập, 4-láng giềng): Bị khuyết tại (3,5) và (4,3) nên các đoạn biên tại góc chỉ nối chéo với nhau ((2,5) nối chéo (3,6); (4,2) nối chéo (5,3)), vì vậy β₂(A) chỉ là đường biên 8-liên thông (mảnh hơn nhưng bị đứt nếu xét 4-liên thông).',
    blocks=[matrix(b1,'β₁(A) = A − (A ⊖ B₁) [SE vuông 3×3]'),matrix(b2,'β₂(A) = A − (A ⊖ B₂) [SE chữ thập]')])])
XA=M('0 0 0 0 0 0 0 0/0 0 1 1 1 0 0 0/0 1 0 0 0 1 1 0/0 1 0 0 0 0 1 0/0 1 0 1 0 0 1 0/0 0 1 1 1 1 0 0/0 0 0 0 0 0 0 0');x4,tr4=grow(XA,[(3,3)],CROSS,True);x8,tr8=grow(XA,[(3,3)],SQUARE,True)
put('uyen-7-T9','Làm đầy vùng và rò qua góc',7,'hạt giống|giao Aᶜ|4 hướng',[
    growstep(XA,[(3,3)],CROSS,True),
    growstep(XA,[(3,3)],SQUARE,True,'Thay B bằng SE vuông 3×3 (8 hướng) và thực hiện lặp X_k = (X_{k−1} ⊕ B) ∩ Aᶜ.'),
    step('Chỉ ra vị trí rò rỉ đầu tiên và giải thích nguyên nhân.',
         text='• Vị trí rò rỉ đầu tiên: Ngay ở bước lặp k = 1 khi dùng SE vuông 3×3, từ hạt giống X₀ = (3,3), phép giãn 8 hướng lan theo đường chéo trên–trái tới điểm (2,2) có A(2,2) = 0 (nên Aᶜ(2,2) = 1); do đó (2,2) được nhận vào X₁ — đây chính là điểm nền bên ngoài đầu tiên bị rò rỉ ra khỏi đường biên.\n'
              '• Nguyên nhân rò rỉ với SE vuông 3×3: Đường biên A tại góc trên–trái đi từ (3,2) lên (2,3) theo hướng chéo (biên 8-liên thông, không có điểm biên chắn tại góc (2,2)), nên SE vuông 3×3 (lan 8 hướng) xuyên thẳng qua khe chéo giữa (3,2) và (2,3) ra điểm ngoài (2,2) rồi tràn ra toàn bộ nền ngoài.\n'
              '• Đối chiếu với SE chữ thập: SE chữ thập chỉ lan theo 4 hướng ngang–dọc nên bị các điểm biên (2,3) và (3,2) chặn kín, giữ vùng tô nằm trọn bên trong đường biên.')])
XA=M('0 0 0 0 0 0 0 0 0 0 0/0 1 1 1 1 0 0 0 0 0 0/0 1 0 0 1 0 0 1 1 1 0/0 1 0 0 1 0 1 0 0 0 1/0 1 1 1 1 0 1 0 0 0 1/0 0 0 0 0 0 0 1 1 1 0/0 0 0 0 0 0 0 0 0 0 0');outside,trace=grow(XA,[(1,1)],CROSS,True);allfilled=complement(outside)
put('uyen-7-T10','Làm đầy đồng thời hai vùng',7,'mỗi vùng một hạt|nền ngoài',[
    growstep(XA,[(3,3),(4,9)],CROSS,True),
    growstep(XA,[(3,3)],CROSS,True,'Thực hiện làm đầy khi X₀ chỉ gồm 1 điểm hạt giống (3,3) ở vùng bên trái.'),
    growstep(XA,[(1,1)],CROSS,True,'Thực hiện lặp khi chọn X₀ = (1,1) nằm ở nền bên ngoài.'),
    step('Tận dụng kết quả lan nền ngoài X_k để làm đầy đồng thời mọi vùng kín bên trong.',
         r'A_{\text{đầy}}=\big(X_{\text{nền ngoài}}\big)^c',
         f'• Khi khởi tạo X₀ = (1,1) ở nền ngoài, tập X_k khi dừng (ở k = {trace[-1][0]}) chứa toàn bộ {count(outside)} điểm ảnh của miền nền bên ngoài bao quanh hai đối tượng (vì SE chữ thập không đi xuyên qua được hai đường biên kín 4-liên thông).\n'
         f'• Lấy phần bù (đảo 0 ↔ 1) của tập nền ngoài X_k trong khung 7×11: mọi điểm nền ngoài trở thành 0, còn toàn bộ các đường biên và phần lỗ bên trong của cả hai đối tượng đều trở thành 1 (gồm 77 − {count(outside)} = {count(allfilled)} điểm 1).\n'
         f'• Ưu điểm của phương pháp: Tô đầy đồng thời mọi vùng kín mà không cần biết trước số lượng vùng hay tọa độ hạt giống bên trong từng vùng (chỉ cần lan từ điểm rìa thuộc nền ngoài rồi lấy phần bù A_đầy = (X_nền ngoài)ᶜ).',
         f'Thu được ảnh A_đầy = (X_nền ngoài)ᶜ gồm {count(allfilled)} điểm 1 làm đầy đồng thời cả hai vùng kín.',
         blocks=[matrix(allfilled,'Ảnh kết quả A_đầy = (X_nền ngoài)ᶜ tô đầy cả hai vùng')])])
XA=M('0 0 0 0 0 0 0 0 0/0 1 1 0 0 0 1 1 0/0 1 0 0 0 0 0 1 0/0 0 1 1 0 0 1 1 0/0 0 0 0 0 1 0 0 0/0 1 1 0 0 1 1 0 0/0 0 0 0 0 0 0 0 0')
def components(a,b):
    remaining={(r,c) for r,row in enumerate(a) for c,x in enumerate(row) if x};countc=0
    while remaining:
        r,c=min(remaining);x,_=grow(a,[(r+1,c+1)],b);remaining -= {(r,c) for r,row in enumerate(x) for c,v in enumerate(row) if v};countc+=1
    return countc
put('uyen-7-T11','Trích thành phần liên thông 4 và 8',7,'giao A|liên thông chéo',[
    growstep(XA,[(2,2)],SQUARE),
    growstep(XA,[(2,2)],CROSS),
    growstep(XA,[(2,7)],SQUARE),
    step('Đếm tổng số thành phần liên thông của toàn ảnh A theo liên thông 8 và liên thông 4.',
         text=f'• Tổng số điểm đối tượng của ảnh A: {count(XA)} điểm ảnh bằng 1.\n'
              f'• Theo liên thông 8 (dùng SE vuông 3×3): Toàn ảnh A có {components(XA,SQUARE)} thành phần liên thông:\n'
              f'  • Thành phần 1 (nhóm trên–trái, 5 điểm): {(2,2), (2,3), (3,2), (4,3), (4,4)} (nối chéo từ (3,2) sang (4,3)).\n'
              f'  • Thành phần 2 (nhóm phải–dưới, 8 điểm): {(2,7), (2,8), (3,8), (4,7), (4,8), (5,6), (6,6), (6,7)} (nối chéo từ (4,7) sang (5,6)).\n'
              f'  • Thành phần 3 (nhóm dưới–trái, 2 điểm): {(6,2), (6,3)}.\n'
              f'• Theo liên thông 4 (dùng SE chữ thập): Toàn ảnh A có {components(XA,CROSS)} thành phần liên thông (do hai vị trí tiếp xúc chéo (3,2)–(4,3) và (4,7)–(5,6) bị tách rời):\n'
              f'  • Thành phần 1 (3 điểm): {(2,2), (2,3), (3,2)};   Thành phần 2 (2 điểm): {(4,3), (4,4)};\n'
              f'  • Thành phần 3 (5 điểm): {(2,7), (2,8), (3,8), (4,7), (4,8)};   Thành phần 4 (3 điểm): {(5,6), (6,6), (6,7)};\n'
              f'  • Thành phần 5 (2 điểm): {(6,2), (6,3)}.')])

from worked_parts import apply as apply_worked_parts
apply_worked_parts(SOLUTIONS)

# Full exercise requests restored after clarifying the scope.
for ident in ['uyen-5-T2', 'uyen-5-T3', 'uyen-5-T4', 'uyen-5-T5', 'uyen-5-T6', 'uyen-5-T7', 'uyen-3-T4', 'uyen-3-T7', 'uyen-3-T9', 'uyen-4-T3', 'uyen-4-T4', 'uyen-7-T2', 'uyen-7-T3', 'uyen-7-T4', 'uyen-7-T5', 'uyen-7-T6', 'uyen-7-T7', 'uyen-7-T8', 'uyen-6-T2', 'uyen-6-T6', 'uyen-6-T10', 'uyen-6-T11', 'uyen-6-T12']:
    SOLUTIONS[ident]['revision']=3
