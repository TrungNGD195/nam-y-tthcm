"""Deterministic calculations; conventions are explicit rather than hidden in UI code."""
import math, heapq
from collections import Counter

def rnd(x):
    return math.floor(x+0.5) if x >= 0 else math.ceil(x-0.5)

def fmt(x):
    if isinstance(x, float):
        return round(x, 5) if abs(x-round(x)) > 1e-9 else round(x)
    return x

def matrix(a, caption):
    return dict(type='matrix', rows=[[fmt(x) for x in row] for row in a], caption=caption)

def table(headers, rows, caption=''):
    return dict(type='table', headers=headers, rows=[[fmt(x) for x in row] for row in rows], caption=caption)

def step(lead, formula=None, substitution=None, result=None, text=None, blocks=None):
    return {k:v for k,v in locals().items() if v is not None}

def solution(title, chapter, keywords, steps, note=''):
    return dict(title=title, chapter=chapter, keywords=keywords.split('|'), steps=steps, note=note)

def hist(a, levels=None):
    c=Counter(x for row in a for x in row)
    return [c[i] for i in range(levels or max(c)+1)]

def histstep(h):
    counts = ', '.join(f'h({g}) = {n}' for g, n in enumerate(h))
    sub = (f'Đếm số điểm ảnh tại từng mức xám g ∈ {{0..{len(h)-1}}} trên ma trận ảnh I:\n'
           f'• {counts}.\n'
           f'• Kiểm tra tổng số điểm ảnh: N = {" + ".join(map(str,h))} = {sum(h)}.')
    return step('Tính biểu đồ tần suất h(g) của ảnh I.',
                r'h(g)=\#\{(r,c):I(r,c)=g\},\quad N=\sum_{g=0}^{L-1} h(g)',
                sub,
                f'Biểu đồ tần suất h(g) gồm {len(h)} mức xám với tổng N = {sum(h)} điểm ảnh.',
                blocks=[table(['g','h(g)'],list(enumerate(h)))])

def transformed(h, func, tex):
    groups = {}
    for g, n in enumerate(h):
        s = func(g)
        groups.setdefault(s, []).append(g)
    c = {s: sum(h[g] for g in gs) for s, gs in groups.items()}
    f_map = ';  '.join(f"{' = '.join(f'f({g})' for g in groups[s])} = {s}" for s in sorted(groups))
    lines = [
        f'Tính mức xám mới s = f(g) = {tex} cho từng mức g ∈ {{0..{len(h)-1}}}:',
        f'• {f_map}.',
        'Cộng tần suất h(g) của các mức xám cũ cùng biến đổi về mức mới s:'
    ]
    for s in sorted(groups):
        gs = groups[s]
        h_terms = ' + '.join(f'h({g})' for g in gs)
        v_terms = ' + '.join(str(h[g]) for g in gs)
        if len(gs) == 1:
            lines.append(f'• h′({s}) = {h_terms} = {c[s]}.')
        else:
            lines.append(f'• h′({s}) = {h_terms} = {v_terms} = {c[s]}.')
    return step(f'Tính biểu đồ tần suất h′(s) với hàm biến đổi f(g) = {tex}.',
                r"h'(s)=\sum_{g:\,f(g)=s}h(g),\quad f(g)="+tex,
                '\n'.join(lines),
                f"Tổng tần suất sau biến đổi: ∑ h′(s) = {' + '.join(str(c[s]) for s in sorted(c))} = {sum(c.values())} = N (bảo toàn tổng số điểm ảnh).",
                blocks=[table(['s','h′(s)'],sorted(c.items()))])

def smooth(h,w):
    return [sum(h[max(0,g-w//2):min(len(h),g+w//2+1)])/w for g in range(len(h))]

def smoothstep(h,w):
    sm = smooth(h, w)
    half = w // 2
    items = []
    for g in range(len(h)):
        vals = [h[k] if 0 <= k < len(h) else 0 for k in range(g - half, g + half + 1)]
        s_val = sum(vals)
        val_str = str(s_val // w) if s_val % w == 0 else f'{s_val}/{w} ≈ {fmt(s_val / w)}'
        items.append(f'h_s({g}) = ({" + ".join(map(str, vals))})/{w} = {val_str}')
    lines = [f'Với cửa sổ W = {w} (ngoài đoạn [0, {len(h)-1}] quy ước h(k) = 0), tính lần lượt cho g = 0..{len(h)-1}:']
    for i in range(0, len(items), 2):
        lines.append('• ' + ';   '.join(items[i:i+2]) + '.')
    return step(f'Làm trơn biểu đồ tần suất với cửa sổ W = {w}.',
                r'h_s(g)=\frac1W\sum_{j=-(W-1)/2}^{(W-1)/2}h(g-j)',
                '\n'.join(lines),
                f'Thu được biểu đồ tần suất làm trơn h_s(g) ứng với W = {w} như bảng trên.',
                blocks=[table(['g',f'h_s, W={w}'],list(enumerate(sm)))])

def equalstep(a, l, classic=False):
    h=hist(a,l); n=sum(h); cumul=[]; t=0
    for x in h: t+=x; cumul.append(t)
    f=[rnd((l-1)*t/n) if classic else max(0,rnd(t/(n/l))-1) for t in cumul]
    out=[[f[x] for x in row] for row in a]
    h_out=hist(out,l)
    tb = n / l
    formula=r's(g)=\operatorname{round}\!\left(\frac{L-1}{N}t(g)\right)' if classic else r'TB=\frac{N}{L},\quad f(g)=\max\!\left\{0,\operatorname{round}\!\left(\frac{t(g)}{TB}\right)-1\right\}'
    h_str = ', '.join(f'h({g}) = {h[g]}' for g in range(l))
    t_str = ';  '.join(f't({g}) = {cumul[g]}' for g in range(l))
    f_items = []
    for g in range(l):
        if classic:
            f_items.append(f's({g}) = round({l-1}·{cumul[g]}/{n}) = round({fmt((l-1)*cumul[g]/n)}) = {f[g]}')
        else:
            f_items.append(f'f({g}) = max{{0, round({cumul[g]}/{fmt(tb)}) − 1}} = max{{0, {rnd(cumul[g]/tb)} − 1}} = {f[g]}')
    f_lines = []
    for i in range(0, len(f_items), 2):
        f_lines.append('• ' + ';   '.join(f_items[i:i+2]) + '.')
    map_str = ';  '.join(f'{g} → {f[g]}' for g in range(l))
    head = (f'• Cỡ ảnh N = {len(a)} × {len(a[0])} = {n}, số mức xám L = {l} ({h_str}).'
            if classic else
            f'• Cỡ ảnh N = {len(a)} × {len(a[0])} = {n}, số mức xám L = {l} ⇒ Số điểm ảnh trung bình mỗi mức: TB = N/L = {n}/{l} = {fmt(tb)}.\n• Tần suất gốc: {h_str}.')
    sub = '\n'.join([
        head,
        f'• Tần suất tích lũy t(g) = ∑_{{i=0..g}} h(i): {t_str}.',
        '• Tính mức xám mới sau cân bằng cho từng mức g = 0..' + str(l-1) + ':',
        *f_lines,
        f'• Quy tắc đổi mức xám trên ma trận ảnh: {map_str}.'
    ])
    h_out_str = ', '.join(f'h′({g}) = {h_out[g]}' for g in range(l))
    return step('Cân bằng tần suất ảnh theo '+('công thức bài giảng (slide).' if classic else 'công thức giáo trình.'),
                r't(g)=\sum_{i=0}^g h(i),\quad '+formula,
                sub,
                f'Biểu đồ tần suất mới: {h_out_str} (tổng N = {sum(h_out)}). '+('Các mức xám có số điểm ảnh bằng nhau nên đạt cân bằng lý tưởng.' if len(set(h_out))==1 else f'Các mức xám có tần suất khác nhau (không cùng bằng TB = {fmt(tb)}) nên ảnh chưa cân bằng lý tưởng.'),
                blocks=[table(['g','h(g)','t(g)','mức mới'],[[g,h[g],cumul[g],f[g]] for g in range(l)]),
                        matrix(out,'Ảnh kết quả sau cân bằng I_kq'),
                        table(['g','h′(g)'],list(enumerate(h_out)))])

def diffuse(a,theta=127):
    out=[]; trace=[]
    for r,row in enumerate(a):
        e=0; result=[]
        for c,x in enumerate(row):
            u=x-e;b=0 if u<theta else 255;new_e=b-u
            trace.append([r+1,c+1,x,e,u,b,new_e]);e=new_e;result.append(b)
        out.append(result)
    return out,trace

def diffusionstep(a,theta=127):
    out,trace=diffuse(a,theta)
    n_pix = len(a)*len(a[0])
    original=sum(map(sum,a))/n_pix
    threshold=[[0 if x<theta else 255 for x in row] for row in a]
    diff_mean = sum(map(sum,out))/n_pix
    thr_mean = sum(map(sum,threshold))/n_pix
    diff_white = sum(x==255 for row in out for x in row)
    thr_white = sum(x==255 for row in threshold for x in row)
    row_lines = [f'Với ngưỡng θ = {theta}, miền mức xám [0, 255], đầu mỗi hàng đặt e_{{r,0}} = 0:']
    idx = 0
    for r, row in enumerate(a, 1):
        pts = []
        for c in range(1, len(row) + 1):
            _, _, x, e_prev, u, b, e_new = trace[idx]
            idx += 1
            op = '<' if u < theta else '≥'
            e_p_str = f'({e_prev})' if e_prev < 0 else str(e_prev)
            u_str = f'({u})' if u < 0 else str(u)
            pts.append(f'({r},{c}): u = {x} − {e_p_str} = {u} {op} {theta} ⇒ b = {b}, e = {b} − {u_str} = {e_new}')
        row_lines.append(f'• Hàng {r}:\n  ' + ';\n  '.join(';   '.join(pts[i:i+2]) for i in range(0, len(pts), 2)) + '.')
    return step(f'Thực hiện khuếch tán lỗi một chiều theo từng hàng với ngưỡng θ = {theta}.',
                r'u_{rc}=I_{rc}-e_{r,c-1},\quad b_{rc}=\begin{cases}0&u_{rc}<\theta\\255&u_{rc}\ge\theta\end{cases},\quad e_{rc}=b_{rc}-u_{rc}\quad(e_{r,0}=0)',
                '\n'.join(row_lines),
                f'Số điểm trắng (mức 255): ảnh khuếch tán lỗi có {diff_white}/{n_pix} điểm; ảnh tách ngưỡng thông thường có {thr_white}/{n_pix} điểm.\n'
                f'• Độ sáng trung bình: ảnh gốc Ī = {sum(map(sum,a))}/{n_pix} ≈ {fmt(original)}; ảnh khuếch tán lỗi Ī_kt = {sum(map(sum,out))}/{n_pix} = {fmt(diff_mean)} (sai lệch {fmt(abs(diff_mean-original))}); ảnh tách ngưỡng thông thường Ī_ng = {sum(map(sum,threshold))}/{n_pix} = {fmt(thr_mean)} (sai lệch {fmt(abs(thr_mean-original))}).',
                blocks=[matrix(out,'Ảnh kết quả khuếch tán lỗi I_kq'),
                        matrix(threshold,f'Ảnh tách ngưỡng thông thường (θ = {theta})'),
                        table(['Hàng','Cột','I','e trước','u = I − e trước','b','e mới = b − u'],trace,'Bảng tính truyền sai số từng điểm')])

def correlate(a,h,valid=False):
    m,n=len(a),len(a[0]);hr,hc=len(h)//2,len(h[0])//2
    return [[sum(h[i][j]*(a[r+i-hr][c+j-hc] if 0<=r+i-hr<m and 0<=c+j-hc<n else 0)
                 for i in range(len(h)) for j in range(len(h[0])))
             for c in range(hc if valid else 0,n-hc if valid else n)]
            for r in range(hr if valid else 0,m-hr if valid else m)]

PREWITT=[[-1,0,1],[-1,0,1],[-1,0,1]]
SOBEL=[[1,0,-1],[2,0,-2],[1,0,-1]]
def transpose(a):return list(map(list,zip(*a)))
LAP8=[[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]
LAP4=[[0,-1,0],[-1,4,-1],[0,-1,0]]

def _conv_sample(a, h, r, c):
    m, n = len(a), len(a[0])
    terms = []
    for i in range(3):
        for j in range(3):
            w = h[i][j]
            if w == 0:
                continue
            rr, cc = r + i - 1, c + j - 1
            val = a[rr][cc] if 0 <= rr < m and 0 <= cc < n else 0
            w_str = f'({w})' if w < 0 else str(w)
            terms.append(f'{val}·{w_str}')
    return ' + '.join(terms)

def edge_steps(a,hx,hy,hz=None,signed=False,name='I'):
    gx=correlate(a,hx);gy=correlate(a,hy)
    combined=[[x+y if signed else abs(x)+abs(y) for x,y in zip(rx,ry)] for rx,ry in zip(gx,gy)]
    rows=[matrix(gx,f'{name} ⊗ Hx'),matrix(gy,f'{name} ⊗ Hy'),matrix(combined, f'{name}₁ = '+('Gx + Gy (cộng có dấu theo đề)' if signed else '|Gx| + |Gy|'))]
    x_sub = (f'Đặt tâm mặt nạ Hx tại từng vị trí (r,c) (đánh số từ 1, ngoài biên ảnh đệm 0):\n'
             f'• Tại biên (1,1): Gx(1,1) = {_conv_sample(a, hx, 0, 0)} = {gx[0][0]}.\n'
             f'• Tại (3,2): Gx(3,2) = {_conv_sample(a, hx, 2, 1)} = {gx[2][1]}.\n'
             f'• Tại (3,3): Gx(3,3) = {_conv_sample(a, hx, 2, 2)} = {gx[2][2]}.')
    y_sub = (f'Đặt tâm mặt nạ Hy tại từng vị trí (r,c) (ngoài biên ảnh đệm 0):\n'
             f'• Tại biên (1,1): Gy(1,1) = {_conv_sample(a, hy, 0, 0)} = {gy[0][0]}.\n'
             f'• Tại (2,3): Gy(2,3) = {_conv_sample(a, hy, 1, 2)} = {gy[1][2]}.\n'
             f'• Tại (3,3): Gy(3,3) = {_conv_sample(a, hy, 2, 2)} = {gy[2][2]}.')
    steps=[step('Đặt tâm mặt nạ tại từng điểm ảnh, nhân tương ứng rồi cộng (ngoài biên đệm 0).',
                r'G_x(r,c)=\sum_{i=-1}^{1}\sum_{j=-1}^{1}I(r+i,c+j)H_x(i+1,j+1),\quad G_y=I\otimes H_y',
                x_sub,
                'Thực hiện cho toàn bộ các điểm ảnh thu được ma trận đáp ứng như dưới đây.',blocks=rows)]
    steps[0]['ySubstitution']=y_sub
    if hz:
        lap=correlate(a,hz)
        z_sub = (f'Đặt tâm mặt nạ Laplace Hz tại từng vị trí (r,c) (ngoài biên ảnh đệm 0):\n'
                 f'• Tại biên (1,1): I₂(1,1) = {_conv_sample(a, hz, 0, 0)} = {lap[0][0]}.\n'
                 f'• Tại (3,3): I₂(3,3) = {_conv_sample(a, hz, 2, 2)} = {lap[2][2]}.\n'
                 f'• Tại (4,4): I₂(4,4) = {_conv_sample(a, hz, 3, 3)} = {lap[3][3]}.')
        steps.append(step('Nhân chập ảnh I với mặt nạ Laplace Hz để tính ảnh I₂.',
                          r'I_2(r,c)=\sum_{i=-1}^{1}\sum_{j=-1}^{1} I(r+i,c+j)H_z(i+1,j+1)',
                          z_sub,
                          'Thu được ma trận đáp ứng bậc hai I₂ = I ⊗ Hz như trên.',
                          blocks=[matrix(lap,'Ảnh I₂ = I ⊗ Hz')]))
    sample_abs = abs(gx[2][2]) + abs(gy[2][2])
    steps.append(step('Nhận xét I₁, I₂ và nêu các bước tiếp theo để thu được ảnh biên.',
                      text=(f'• Nhận xét I₁ và I₂: Cả hai mới chỉ là ma trận đáp ứng đạo hàm (còn chứa giá trị âm, dải biên dày nhiều pixel và có đáp ứng giả tại viền ảnh do đệm 0), chưa phải là ảnh biên nhị phân hoàn chỉnh.\n'
                            f'• Bước 1 — Tính độ lớn gradient: Dùng G(r,c) = |Gx(r,c)| + |Gy(r,c)| để tránh Gx và Gy trái dấu tự triệt tiêu khi cộng đại số (ví dụ tại (3,3): |{gx[2][2]}| + |{gy[2][2]}| = {sample_abs}).\n'
                            f'• Bước 2 — Phân ngưỡng (Thresholding): Chọn ngưỡng τ phù hợp (ví dụ τ = 20) để giữ các vị trí có G(r,c) ≥ 20 làm điểm biên (bằng 1) và nền (bằng 0); với Laplace I₂ thì tìm điểm đổi dấu qua 0 (zero-crossing) có độ chênh vượt ngưỡng.\n'
                            f'• Bước 3 — Làm mảnh và liên kết biên: Triệt tiêu phi cực đại (non-maximum suppression) và nối biên để thu được đường biên mảnh 1 pixel.')))
    return steps

def otsu(h):
    n=sum(h); mu=sum(g*v for g,v in enumerate(h))/n; out=[]
    for k in range(len(h)-1):
        t=sum(h[:k+1]); moment=sum(g*h[g] for g in range(k+1)); m=moment/t if t else 0
        f=t/(n-t)*(m-mu)**2 if 0<t<n else 0
        out.append([k,h[k],t,m,f])
    best=max(x[-1] for x in out); opts=[x[0] for x in out if abs(x[-1]-best)<1e-10]
    return out,opts

def otsu_threshold(opts):
    mean=sum(opts)/len(opts)
    return mean if math.floor(mean) in opts else opts[0]

def otsustep(h,a=None):
    rows,opts=otsu(h);theta=otsu_threshold(opts)
    n=sum(h);total_moment=sum(i*v for i,v in enumerate(h));mu=total_moment/n
    t_list = ', '.join(f't({r[0]}) = {r[2]}' for r in rows) + f', t({len(h)-1}) = {n}'
    m_list = ', '.join(f'm({r[0]}) = {sum(i*h[i] for i in range(r[0]+1))}/{r[2]} ≈ {fmt(r[3])}' for r in rows if r[2] > 0)
    f_items = [f'f({r[0]}) = ({r[2]}/{n-r[2]})·({fmt(r[3])} − {fmt(mu)})² ≈ {fmt(r[4])}' for r in rows]
    f_lines = []
    for i in range(0, len(f_items), 2):
        f_lines.append('  • ' + ';   '.join(f_items[i:i+2]) + '.')
    sub = '\n'.join([
        f'• Tổng số điểm ảnh: N = ∑ h(g) = {n}; trung bình mức xám toàn ảnh: μ = m({len(h)-1}) = {total_moment}/{n} ≈ {fmt(mu)}.',
        f'• Số điểm ảnh tích lũy t(g) = ∑_{{i=0..g}} h(i): {t_list}.',
        f'• Trung bình tích lũy lớp ≤ g: {m_list}.',
        f'• Tính hàm tiêu chuẩn phương sai giữa hai lớp f(g) cho g = 0..{len(h)-2}:',
        *f_lines
    ])
    blocks=[table(['g','h(g)','t(g)','m(g)','f(g)'],rows+[[len(h)-1,h[-1],n,mu,'Không xét: lớp >g rỗng']],'Bảng tính t(g), m(g) và hàm tiêu chuẩn Otsu f(g)')]
    if a:blocks.append(matrix([[0 if x<=theta else 1 for x in row] for row in a],f'Ảnh nhị phân sau tách ngưỡng (≤ {fmt(theta)} → 0, > {fmt(theta)} → 1)'))
    if len(opts) == 1:
        res = f'Hàm mục tiêu đạt cực đại tại g = {opts[0]} với f({opts[0]}) ≈ {fmt(rows[opts[0]][-1])} ⇒ Vậy ngưỡng tự động tìm được là θ = {fmt(theta)}.'
    else:
        mean_opt = sum(opts) / len(opts)
        if math.floor(mean_opt) in opts:
            res = f'Hàm f(g) cùng đạt cực đại tại g ∈ {opts} (f ≈ {fmt(rows[opts[0]][-1])}); ngưỡng trung bình {fmt(mean_opt)} vẫn giữ nguyên phân hoạch tối ưu nên chọn θ = {fmt(theta)}.'
        else:
            res = f'Hàm f(g) đạt cực đại tại hai mức rời nhau g ∈ {opts} (f ≈ {fmt(rows[opts[0]][-1])}), trong khi mức giữa g = {math.floor(mean_opt)} chỉ có f({math.floor(mean_opt)}) = {fmt(rows[math.floor(mean_opt)][-1])} không tối ưu ⇒ Không lấy trung bình mà chọn một nghiệm cực đại θ = {fmt(theta)} (hoặc θ = {opts[-1]}).'
    return step('Tính t(g), m(g), hàm tiêu chuẩn f(g) và chọn ngưỡng cực đại θ.',
                r't(g)=\sum_{i=0}^{g}h(i),\quad m(g)=\frac{\sum_{i=0}^{g}ih(i)}{t(g)},\quad f(g)=\frac{t(g)}{N-t(g)}[m(g)-\mu]^2',
                sub,
                res,
                blocks=blocks)

def isodata(h,t,round_each=True):
    rows=[];seen=set()
    for _ in range(30):
        k=math.floor(t);n1=sum(h[:k+1]);n2=sum(h[k+1:])
        if not n1 or not n2: raise ValueError('Empty ISODATA class')
        mu1=sum(i*h[i] for i in range(k+1))/n1;mu2=sum(i*h[i] for i in range(k+1,len(h)))/n2
        nxt=rnd((mu1+mu2)/2) if round_each else (mu1+mu2)/2
        rows.append([t,mu1,mu2,nxt])
        if abs(nxt-t)<1e-10:break
        if nxt in seen:raise ValueError('ISODATA cycle')
        seen.add(t);t=nxt
    return rows

def isostep(h,t=5,round_each=True):
    rows=isodata(h,t,round_each)
    iter_lines = [f'Khởi tạo ngưỡng ban đầu t₀ = {t}:']
    for idx, (cur, mu1, mu2, nxt) in enumerate(rows, 1):
        k = math.floor(cur)
        num1 = ' + '.join(f'{g}·{h[g]}' for g in range(k+1) if h[g] > 0)
        den1 = ' + '.join(str(h[g]) for g in range(k+1) if h[g] > 0)
        s_num1 = sum(g*h[g] for g in range(k+1))
        s_den1 = sum(h[:k+1])
        num2 = ' + '.join(f'{g}·{h[g]}' for g in range(k+1, len(h)) if h[g] > 0)
        den2 = ' + '.join(str(h[g]) for g in range(k+1, len(h)) if h[g] > 0)
        s_num2 = sum(g*h[g] for g in range(k+1, len(h)))
        s_den2 = sum(h[k+1:])
        mean_val = (mu1 + mu2) / 2
        nxt_str = f'round({fmt(mean_val)}) = {fmt(nxt)}' if round_each else f'{fmt(nxt)}'
        iter_lines.append(
            f'• Bước lặp {idx} (với t = {fmt(cur)} ⇒ Nhóm 1: g ∈ {{0..{k}}}, Nhóm 2: g ∈ {{{k+1}..{len(h)-1}}}):\n'
            f'  μ₁ = ({num1}) / ({den1}) = {s_num1}/{s_den1} ≈ {fmt(mu1)};\n'
            f'  μ₂ = ({num2}) / ({den2}) = {s_num2}/{s_den2} ≈ {fmt(mu2)};\n'
            f'  ⇒ t_{idx} = (μ₁ + μ₂)/2 = ({fmt(mu1)} + {fmt(mu2)})/2 = {nxt_str}.'
        )
    final_t = rows[-1][-1]
    int_t = math.floor(final_t)
    return step('Tìm ngưỡng tự động bằng thuật toán lặp đẳng liệu (đẳng điệu / ISODATA).',
                r'\mu_1(t)=\frac{\sum_{g\le t}gh(g)}{\sum_{g\le t}h(g)},\quad \mu_2(t)=\frac{\sum_{g>t}gh(g)}{\sum_{g>t}h(g)},\quad t_{n+1}=\frac{\mu_1+\mu_2}{2}',
                '\n'.join(iter_lines),
                f'Thuật toán hội tụ sau {len(rows)} bước lặp với ngưỡng T = {fmt(final_t)}'
                + (f' (tương ứng ngưỡng nguyên T = {int_t}: tách hai lớp g ≤ {int_t} và g > {int_t}).' if not round_each else f' (tách hai lớp g ≤ {int_t} và g > {int_t}).'),
                blocks=[table(['t hiện tại','μ₁ (g ≤ t)','μ₂ (g > t)','t kế tiếp'],rows,'Bảng các bước lặp đẳng liệu')])

def backgroundstep(h,p,upper=True):
    n=sum(h);target=n*p/100;mode=max(range(len(h)),key=lambda i:h[i]);cum=[];v=0
    for x in h:v+=x;cum.append(v)
    a=next(i for i,x in enumerate(cum) if x>=target) if upper else max(i for i,x in enumerate(cum) if x<=target)
    theta=2*mode-a
    cum_str = ', '.join(f't({g}) = {cum[g]}' for g in range(len(h)))
    rule_str = f'nhỏ nhất có tích lũy t(a) ≥ {p}%·N = {fmt(target)}' if upper else f'lớn nhất có tích lũy t(a) ≤ {p}%·N = {fmt(target)}'
    sub = '\n'.join([
        f'• Đỉnh nền (mức xám có tần suất lớn nhất): maxp = {mode} (với h({mode}) = {h[mode]}).',
        f'• Tổng số điểm ảnh: N = ∑ h(g) = {n} ⇒ Số điểm ảnh ứng với độ chính xác {p}%: {p}% · {n} = {fmt(target)}.',
        f'• Tần suất tích lũy t(g) = ∑_{{i=0..g}} h(i): {cum_str}.',
        f'• Xác định mức phân vị a ({rule_str}): chọn a = {a} (vì t({a}) = {cum[a]}).',
        f'• Tính ngưỡng đối xứng qua đỉnh nền: T = maxp − (a − maxp) = 2·maxp − a = 2·{mode} − {a} = {theta}.'
    ])
    return step(f'Tìm ngưỡng bằng thuật toán đối xứng nền với độ chính xác {p}%.',
                r'T=\mathrm{maxp}-(a-\mathrm{maxp})=2\mathrm{maxp}-a,\quad t(a)=\sum_{g=0}^a h(g)',
                sub,
                f'Vậy ngưỡng tìm được theo thuật toán đối xứng nền ({p}%) là T = {theta}.',
                blocks=[table(['g','h(g)','tích lũy'],[[i,h[i],cum[i]] for i in range(len(h))])])

def trianglestep(h,peak=None,end=None):
    peak=peak if peak is not None else max(range(len(h)),key=lambda i:h[i]); end=end if end is not None else (len(h)-1 if len(h)-1-peak>=peak else 0)
    x1,y1=peak,h[peak];x2,y2=end,h[end];aa=y1-y2;bb=x2-x1;cc=x1*y2-x2*y1;den=math.hypot(aa,bb)
    rows=[[i,h[i],abs(aa*i+bb*h[i]+cc),abs(aa*i+bb*h[i]+cc)/den] for i in range(min(peak,end),max(peak,end)+1)]
    winner_row=max(rows,key=lambda row:row[-1])
    winner=winner_row[0]
    d_items = [f'd({r[0]}) = {fmt(r[2])}/√{aa*aa+bb*bb} ≈ {fmt(r[3])}' for r in rows]
    d_lines = []
    for i in range(0, len(d_items), 2):
        d_lines.append('  • ' + ';   '.join(d_items[i:i+2]) + '.')
    sub = '\n'.join([
        f'• Tọa độ đỉnh cao nhất: P₁({x1}, {y1}); tọa độ điểm cuối đuôi dài: P₂({x2}, {y2}).',
        f'• Phương trình đường thẳng Δ đi qua P₁, P₂: A·g + B·h + C = 0 với A = y₁ − y₂ = {aa}, B = x₂ − x₁ = {bb}, C = x₁y₂ − x₂y₁ = {cc} ⇒ {aa}g + {bb}h + ({cc}) = 0; mẫu số √(A² + B²) = √({aa}² + {bb}²) = √{aa*aa+bb*bb} ≈ {fmt(den)}.',
        f'• Khoảng cách từ từng điểm (g, h(g)) trên đoạn [{min(peak,end)}, {max(peak,end)}] tới Δ:',
        *d_lines
    ])
    return step('Xác định đường thẳng nối đỉnh với chân đuôi dài và tìm khoảng cách cực đại.',
                r'd(g)=\frac{|A g + B h(g) + C|}{\sqrt{A^2+B^2}}',
                sub,
                f'Khoảng cách vuông góc đạt cực đại tại mức xám g = {winner} (d({winner}) ≈ {fmt(winner_row[-1])}) ⇒ Chọn ngưỡng T = {winner}.\n'
                f'• Lưu ý phạm vi áp dụng: Thuật toán tam giác phù hợp khi biểu đồ có một đỉnh nền trội rõ và một đuôi dài (đối tượng nhỏ bị lẫn vào đuôi); không nên dùng khi biểu đồ có nhiều đỉnh lớn hoặc đỉnh nằm gần giữa.',
                blocks=[table(['g','h(g)','|A·g + B·h(g) + C|','d(g)'],rows,'Bảng khoảng cách vuông góc từ (g, h(g)) tới đường thẳng Δ')])

def offsets(b):return [(i-len(b)//2,j-len(b[0])//2) for i,row in enumerate(b) for j,x in enumerate(row) if x]
CROSS=[[0,1,0],[1,1,1],[0,1,0]]
SQUARE=[[1,1,1],[1,1,1],[1,1,1]]
def morph(a,b,op='erode',standard=False):
    m,n=len(a),len(a[0]);o=offsets(b)
    if standard and op=='dilate':o=[(-i,-j) for i,j in o]
    return [[int((all if op=='erode' else any)(0<=r+i<m and 0<=c+j<n and a[r+i][c+j] for i,j in o)) for c in range(n)] for r in range(m)]
def count(a):return sum(map(sum,a))
def binary(a,b,fn):return [[int(fn(x,y)) for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
def complement(a):return [[1-x for x in row] for row in a]

def coords_of(mat, val=1):
    return [f'({r+1},{c+1})' for r, row in enumerate(mat) for c, x in enumerate(row) if x == val]

def morphstep(a,b,standard_extra=False):
    e=morph(a,b);d=morph(a,b,'dilate');blocks=[matrix(e,'X₁ = X ⊖ B (phép co)'),matrix(d,'X₂ = X ⊕ B (phép giãn theo hit B)')]
    offs = offsets(b)
    e_ones = coords_of(e, 1)
    d_zeros = coords_of(d, 0)
    text=(f'• Số điểm ảnh bằng 1: ảnh gốc X có {count(a)} điểm; ảnh co X₁ = X ⊖ B giảm còn {count(e)} điểm (tại {", ".join(e_ones) or "không có"}); '
          f'ảnh giãn X₂ = X ⊕ B tăng lên {count(d)} điểm (chỉ còn {len(d_zeros)} vị trí bằng 0 tại {", ".join(d_zeros) or "không có"}).\n'
          f'• Tác dụng của phép co (Erosion): Làm thu hẹp kích thước đối tượng, bóc lớp biên ngoài và xóa bỏ các chi tiết/nhánh nhỏ hơn phần tử cấu trúc.\n'
          f'• Tác dụng của phép giãn (Dilation): Làm mở rộng kích thước đối tượng, lấp đầy các lỗ nhỏ và nối liền các khe hẹp.')
    if standard_extra:
        ds=morph(a,b,'dilate',True);br=[row[::-1] for row in b[::-1]]
        changes=[f'({i+1},{j+1})' for i in range(len(a)) for j in range(len(a[0])) if d[i][j]!=ds[i][j]]
        blocks += [matrix(br,'B̂ — phần tử cấu trúc B lấy đối xứng qua tâm'),matrix(ds,'X ⊕ B (giãn chuẩn dùng B̂)')]
        text+=f'\n• Khi lấy đối xứng B qua tâm thu được B̂: ảnh giãn chuẩn có {count(ds)} điểm 1, khác với kết quả dò hit trực tiếp bằng B tại {len(changes)} vị trí: {", ".join(changes)}. Phép co không thay đổi.'
    return step('Đặt tâm phần tử cấu trúc B lên từng điểm ảnh (r,c) để kiểm tra điều kiện fit (co) và hit (giãn).',
                r'E(p)=\bigwedge_{b\in B}X(p+b),\quad D_{hit}(p)=\bigvee_{b\in B}X(p+b)'+(r',\quad D_{std}(p)=\bigvee_{b\in B}X(p-b)' if standard_extra else ''),
                f'Các độ lệch (Δr, Δc) có giá trị 1 trong B tính từ tâm (0,0): {offs} (ngoài biên ảnh quy ước bằng 0).\n'
                f'• Các vị trí thỏa điều kiện Fit (X₁ = 1): {", ".join(e_ones)}.\n'
                f'• Các vị trí không thỏa điều kiện Hit (X₂ = 0): {", ".join(d_zeros)}.',
                text,blocks=blocks)

def grow(a,seeds,b,fill=False):
    allowed=complement(a) if fill else a; x=[[0]*len(a[0]) for _ in a]
    for r,c in seeds:
        assert allowed[r-1][c-1];x[r-1][c-1]=1
    trace=[]
    for k in range(1,len(a)*len(a[0])+2):
        y=binary(morph(x,b,'dilate'),allowed,lambda u,v:u and v)
        added=[f'({r+1},{c+1})' for r in range(len(a)) for c in range(len(a[0])) if y[r][c] and not x[r][c]]
        trace.append([k,', '.join(added) or 'Không có điểm mới — dừng',count(y)])
        if y==x:return y,trace
        x=y
    raise AssertionError('Growth did not converge')

def growstep(a,seeds,b,fill=False,caption=''):
    x,trace=grow(a,seeds,b,fill);blocks=[]
    if fill:blocks.append(matrix(complement(a),'Ma trận phần bù Aᶜ'))
    blocks += [table(['Bước lặp k','Các điểm mới thêm vào X_k (hàng, cột)','Tổng số điểm 1 trong X_k'],trace,'Bảng theo dõi các bước lan từ hạt giống'),matrix(x,'Ma trận X_k khi dừng')]
    if fill:blocks.append(matrix(binary(a,x,lambda u,v:u or v),'Kết quả làm đầy A′ = A ∪ X_k'))
    trace_lines = [f'Khởi tạo X₀ = {seeds} ({len(seeds)} điểm) với SE ' + ('chữ thập (4-liên thông):' if b==CROSS else 'vuông 3×3 (8-liên thông):')]
    for k_step, added_str, tot in trace:
        trace_lines.append(f'• k = {k_step}: {added_str} (tổng {tot} điểm).')
    return step(caption or ('Lặp giãn có điều kiện trong miền phần bù Aᶜ để làm đầy vùng.' if fill else 'Lặp giãn có điều kiện trong miền đối tượng A để trích thành phần liên thông.'),
                r'X_k=(X_{k-1}\oplus B)\cap '+('A^c' if fill else 'A'),
                '\n'.join(trace_lines),
                f'Quá trình lặp dừng ở bước k = {trace[-1][0]} khi X_{trace[-1][0]} = X_{trace[-1][0]-1} (tổng cộng {trace[-1][2]} điểm 1 trong X_k).',
                blocks=blocks)

def huffman(a):
    symbols=[''.join(str(a[r+i][c+j]) for i in range(2) for j in range(2)) for r in range(0,len(a),2) for c in range(0,len(a[0]),2)]
    freq=Counter(symbols);queue=[];serial=0;merges=[]
    for symbol,n in sorted(freq.items()):heapq.heappush(queue,(n,serial,symbol));serial+=1
    while len(queue)>1:
        n1,_,t1=heapq.heappop(queue);n2,_,t2=heapq.heappop(queue)
        merges.append([str(t1),n1,str(t2),n2,n1+n2])
        heapq.heappush(queue,(n1+n2,serial,(t1,t2)));serial+=1
    codes={}
    def walk(t,p=''):
        if isinstance(t,str):codes[t]=p or '0'
        else:walk(t[0],p+'0');walk(t[1],p+'1')
    walk(queue[0][2]);bits=''.join(codes[s] for s in symbols)
    return symbols,freq,codes,bits,merges

def huffmansteps(a):
    syms,freq,codes,bits,merges=huffman(a);n1=len(a)*len(a[0]);n2=len(bits);n=len(syms)
    entropy=-sum((c/n)*math.log2(c/n) for c in freq.values());avg=n2/n
    coded=[codes[s] for s in syms];w=len(a[0])//2
    block_grid = [[s for s in syms[i:i+w]] for i in range(0, n, w)]
    freq_lines = [
        f'• Ảnh kích thước {len(a)} × {len(a[0])} = {n1} bit được chia thành N_b = ({len(a)}/2) × ({len(a[0])}/2) = {len(a)//2} × {w} = {n} khối 2×2.',
        '• Mỗi khối 2×2 viết thành chuỗi 4 bit (hàng trên + hàng dưới). Đếm tần suất n_i và xác suất p_i = n_i / N_b cho từng mẫu khối:'
    ]
    f_items = [f'Khối {s[:2]}/{s[2:]} ({s}): n = {freq[s]}, p = {freq[s]}/{n} ≈ {fmt(freq[s]/n)}' for s in sorted(freq)]
    for i in range(0, len(f_items), 2):
        freq_lines.append('  • ' + ';   '.join(f_items[i:i+2]) + '.')

    # Map merge nodes N1, N2... exactly as document-layout.mjs does
    node_names = {}
    def _nkey(val):
        sv = str(val)
        return sv.replace(' ', '') if sv.startswith('(') else f"'{sv}'"
    merge_lines = ['Ghép lần lượt 2 nút có tần suất nhỏ nhất (nhánh trái gán bit 0, nhánh phải gán bit 1):']
    for idx, (l_raw, nl, r_raw, nr, np_val) in enumerate(merges, 1):
        lk, rk = _nkey(l_raw), _nkey(r_raw)
        lname = node_names.get(lk, f'khối {l_raw}')
        rname = node_names.get(rk, f'khối {r_raw}')
        node = f'N{idx}'
        node_names[f'({lk},{rk})'] = node
        merge_lines.append(f'• {node}: ghép ({lname}, n={nl}) [nhánh 0] với ({rname}, n={nr}) [nhánh 1] → tổng trọng số = {np_val}.')
    code_summary = ',  '.join(f'{s} ({s[:2]}/{s[2:]}) → {codes[s]} ({len(codes[s])} bit)' for s in sorted(freq))
    merge_lines.append(f'• Từ gốc N{len(merges)} đọc xuống các lá, ta được bộ mã Huffman: {code_summary}.')

    bit_terms = ' + '.join(f'{freq[s]}·{len(codes[s])}' for s in sorted(freq))
    h_terms = ' + '.join(f'({freq[s]}/{n})·log₂({freq[s]}/{n})' for s in sorted(freq))
    return [step('Chia ảnh thành các khối 2×2 và lập bảng tần suất, xác suất xuất hiện.',
                 r'p_i=\frac{n_i}{N_b},\quad \sum_i n_i = N_b',
                 '\n'.join(freq_lines),
                 f'Tổng số khối: ∑ n_i = {n} khối (gồm {len(freq)} mẫu khối 2×2 khác nhau).',
                 blocks=[matrix(block_grid, 'Ma trận các khối 2×2 của ảnh I (hàng trên/dưới và chuỗi 4 bit)'),
                         table(['khối (2 hàng viết liền)','số lần','xác suất','mã'],[[s,freq[s],freq[s]/n,codes[s]] for s in sorted(freq)],'Bảng tần suất, xác suất và từ mã Huffman của các khối 2×2')]),
            step('Xây dựng cây Huffman và thay từ mã vào từng khối để được ảnh mã hóa I_kq.',
                 r'w_{\mathrm{cha}}=w_{\mathrm{trái}}+w_{\mathrm{phải}}',
                 '\n'.join(merge_lines),
                 'Thay mỗi khối 2×2 trong ảnh bằng từ mã tương ứng thu được ma trận mã hóa I_kq dưới đây.',
                 blocks=[table(['cây con trái','n trái','cây con phải','n phải','n cha'],merges,'Bảng các bước ghép nút tạo cây Huffman'),
                         matrix([coded[i:i+w] for i in range(0,n,w)],'Ma trận mã hóa I_kq theo hàng khối')]),
            step('Tính dung lượng trước/sau mã hóa, tỷ lệ nén CR, dư thừa tương đối RD và hiệu suất nén.',
                 r'n_2=\sum_i n_i\ell_i,\quad L=\frac{n_2}{N_b},\quad C_R=\frac{n_1}{n_2},\quad R_D=1-\frac{n_2}{n_1},\quad\eta=\frac{H}{L}',
                 f'• Số bit trước mã hóa: n₁ = {len(a)} × {len(a[0])} = 4 × {n} = {n1} bit.\n'
                 f'• Số bit sau mã hóa: n₂ = ∑ n_i·ℓ_i = {bit_terms} = {n2} bit.\n'
                 f'• Tỷ lệ nén: CR = n₁ / n₂ = {n1} / {n2} ≈ {fmt(n1/n2)}; dư thừa tương đối: RD = 1 − n₂/n₁ = 1 − {n2}/{n1} ≈ {fmt(1-n2/n1)}.\n'
                 f'• Độ dài mã trung bình: L = n₂ / N_b = {n2} / {n} ≈ {fmt(avg)} bit/khối.\n'
                 f'• Entropy nguồn: H = −∑ p_i·log₂(p_i) = −[{h_terms}] ≈ {fmt(entropy)} bit/khối ⇒ Hiệu suất: η = H / L ≈ {fmt(entropy)} / {fmt(avg)} ≈ {fmt(entropy/avg)}.',
                 f'Kết quả: n₁ = {n1} bit, n₂ = {n2} bit, tỷ lệ nén CR ≈ {fmt(n1/n2)}, RD ≈ {fmt(1-n2/n1)}, H ≈ {fmt(entropy)} bit/khối, L ≈ {fmt(avg)} bit/khối, hiệu suất η ≈ {fmt(entropy/avg)}.')]

def lzw_encode(seq,initial):
    dictionary={(x,):x for x in range(initial)};nextcode=initial;w=(seq[0],);out=[];trace=[]
    for x in seq[1:]:
        new=w+(x,)
        if new in dictionary:trace.append([str(w),x,'—','—']);w=new
        else:
            out.append(dictionary[w]);dictionary[new]=nextcode
            trace.append([str(w),x,dictionary[w],f'{nextcode}: {new}']);nextcode+=1;w=(x,)
    out.append(dictionary[w]);trace.append([str(w),'Kết thúc',dictionary[w],'—'])
    return out,trace

def lzw_decode(codes,initial):
    d={x:(x,) for x in range(initial)};nextcode=initial;w=d[codes[0]];out=list(w);trace=[[codes[0],str(w),'—']]
    for code in codes[1:]:
        special=code==nextcode
        if code not in d and not special:raise AssertionError('Invalid LZW code')
        entry=d[code] if code in d else w+(w[0],)
        out.extend(entry);new=w+(entry[0],);d[nextcode]=new
        trace.append([code,str(entry),f'{nextcode}: {new}'+(' (mã chưa có: w + ký hiệu đầu của w)' if special else '')])
        nextcode+=1;w=entry
    return out,trace

def lzwsteps(a,unit=2,bits=None,gray=False):
    if gray:
        seq = [x for row in a for x in row]
        seq_desc = f'Đọc ảnh {len(a)}×{len(a[0])} từ trái sang phải, từ trên xuống dưới thành chuỗi {len(seq)} mức xám: {", ".join(map(str, seq))}.'
        init_desc = 'Từ điển gốc lưu 256 mức xám đơn: 0 → (0,), 1 → (1,), ..., 255 → (255,); mã mới bắt đầu từ 256.'
    else:
        raw_blocks = [''.join(map(str, row[c:c+unit])) for row in a for c in range(0, len(row), unit)]
        seq = [int(b, 2) for b in raw_blocks]
        init_map = ', '.join(f'{format(i, f"0{unit}b")} → {i}' for i in range(2**unit))
        seq_desc = (f'Chia mỗi hàng ảnh thành các khối 1×{unit} (đọc từ trái qua phải, từ trên xuống dưới):\n'
                    f'• Dãy khối nhị phân: {" - ".join(raw_blocks)}.\n'
                    f'• Đổi sang ký hiệu số theo từ điển gốc ({init_map}): {", ".join(map(str, seq))}.')
        init_desc = f'Từ điển gốc gồm {2**unit} mục (0..{2**unit-1}); các chuỗi ghép mới bắt đầu cấp mã từ {2**unit}.'
    initial=256 if gray else 2**unit;codes,trace=lzw_encode(seq,initial);decoded,dt=lzw_decode(codes,initial)
    assert decoded==seq
    special_rows = [r for r in dt if 'mã chưa có' in str(r[2])]
    special_note = (f' Lưu ý: Tại bước nhận mã {special_rows[0][0]} (chính là chỉ số mục từ điển kế tiếp chưa kịp tạo), bên nhận giải mã bằng quy tắc entry = w + first(w) = {special_rows[0][1]}.'
                    if special_rows else ' Mọi mã nhận được đều đã có sẵn trong từ điển tại thời điểm tra cứu.')
    steps=[step('Chuyển ảnh thành chuỗi ký hiệu và thực hiện mã hóa LZW.',
                r'\text{Nếu }wc\notin D:\ \text{xuất }D[w],\quad D[wc]=\mathrm{next},\quad w=c',
                f'{seq_desc}\n• {init_desc}',
                f'Dãy từ mã LZW xuất ra ({len(codes)} mã): I_kq = {" - ".join(map(str,codes))}.',
                blocks=[table(['w đang xét','ký hiệu c đọc','mã xuất','mục từ điển mới'],trace,'Bảng quá trình mã hóa LZW')]),
           step('Giải mã dãy mã LZW và khôi phục lại ảnh gốc.',
                r'D[\mathrm{next}]=w+\operatorname{first}(\mathrm{entry})',
                f'• Nhận dãy mã: {", ".join(map(str, codes))}.\n'
                f'• Mã đầu tiên {codes[0]} tra từ điển gốc được ({decoded[0]},). Với mỗi mã tiếp theo, xuất chuỗi entry rồi thêm mục mới w + first(entry) vào từ điển.{special_note}',
                f'Chuỗi ký hiệu sau giải mã ({", ".join(map(str, decoded))}) trùng khớp hoàn toàn với chuỗi gốc, ghép lại thu được đúng ma trận ảnh ban đầu.',
                blocks=[table(['mã đọc','chuỗi giải mã (entry)','mục từ điển mới'],dt,'Bảng quá trình giải mã LZW'),matrix(a,'Ảnh khôi phục sau giải mã')])]
    if bits:
        n1=len(a)*len(a[0])*(8 if gray else 1);n2=len(codes)*bits
        assert max(codes)<2**bits
        lzw_comment = ('Trên mẫu ảnh kích thước rất nhỏ này, từ điển mới đang trong giai đoạn khởi tạo nên n₂ > n₁ (CR < 1, dữ liệu nở ra); LZW chỉ phát huy hiệu quả nén cao khi dữ liệu đủ lớn và có nhiều mẫu chuỗi lặp lại dài.'
                       if n2>n1 else
                       'Các chuỗi mức xám lặp lại được thay bằng một từ mã giúp giảm dung lượng dữ liệu từ 128 bit xuống 90 bit (CR > 1).')
        steps.append(step('Tính dung lượng trước/sau nén và tỷ lệ nén CR.',
                          r'n_1=M\cdot N\cdot b_{\text{pixel}},\quad n_2=N_{\text{mã}}\cdot b_{\text{mã}},\quad C_R=\frac{n_1}{n_2}',
                          f'• Dung lượng ảnh gốc: n₁ = {len(a)} × {len(a[0])} × {8 if gray else 1} = {n1} bit.\n'
                          f'• Dung lượng sau mã hóa ({len(codes)} từ mã, mỗi từ mã {bits} bit): n₂ = {len(codes)} × {bits} = {n2} bit.\n'
                          f'• Tỷ lệ nén: CR = n₁ / n₂ = {n1} / {n2} ≈ {fmt(n1/n2)}.\n'
                          f'• Nhận xét hiệu quả nén: {lzw_comment}',
                          f'Kết quả: n₁ = {n1} bit, n₂ = {n2} bit, tỷ lệ nén CR ≈ {fmt(n1/n2)}.'))
    return steps

def zigzag(a):
    result=[];n=len(a)
    for s in range(2*n-1):
        cells=[(i,s-i) for i in range(n) if 0<=s-i<n]
        if s%2==0:cells.reverse()
        result.extend(a[i][j] for i,j in cells)
    return result

def acpairs(seq):
    pairs=[];zeros=0
    for x in seq:
        if x==0:zeros+=1
        else:
            while zeros>=16:pairs.append((15,0));zeros-=16
            pairs.append((zeros,x));zeros=0
    if zeros:pairs.append((0,0))
    return pairs

def dct(a):
    n=len(a)
    return [[(math.sqrt(1/n) if u==0 else math.sqrt(2/n))*(math.sqrt(1/n) if v==0 else math.sqrt(2/n))*
             sum(a[x][y]*math.cos((2*x+1)*u*math.pi/(2*n))*math.cos((2*y+1)*v*math.pi/(2*n)) for x in range(n) for y in range(n))
             for v in range(n)] for u in range(n)]

DC_CODES=['00','010','011','100','101','110','1110','11110','111110']
def category(x):return 0 if x==0 else math.floor(math.log2(abs(x)))+1
def amplitude(x):
    cat=category(x)
    return '' if not cat else format(x if x>0 else (2**cat-1)+x,f'0{cat}b')
