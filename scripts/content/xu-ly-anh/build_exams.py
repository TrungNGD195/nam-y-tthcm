import heapq
import json
import math
import os
import shutil
from decimal import Decimal, ROUND_HALF_UP
import numpy as np


def round_half_up(x):
    return int(Decimal(str(round(float(x), 8))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC_DIR = os.path.join(ROOT, 'materials', 'xu-ly-anh', 'Dethi')
ORIG_OUT = os.path.join(ROOT, 'public', 'subjects', 'xu-ly-anh', 'exams', 'orig')
OUT_JSON = os.path.join(ROOT, 'src', 'subjects', 'xu-ly-anh', 'exams.json')
os.makedirs(ORIG_OUT, exist_ok=True)


def conv2d_zero(img, kernel):
    H, W = img.shape
    kh, kw = kernel.shape
    ph, pw = kh // 2, kw // 2
    padded = np.pad(img, ((ph, ph), (pw, pw)), mode='constant', constant_values=0)
    out = np.zeros((H, W), dtype=int)
    for r in range(H):
        for c in range(W):
            out[r, c] = int(np.sum(padded[r:r+kh, c:c+kw] * kernel))
    return out


def hist_eq_textbook(img, L):
    H, W = img.shape
    N = H * W
    tb = N / L
    h = [int(np.sum(img == g)) for g in range(L)]
    t = []
    acc = 0
    for c in h:
        acc += c
        t.append(acc)
    f_gt = [max(0, round_half_up(ti / tb) - 1) for ti in t]
    f_sl = [round_half_up((L - 1) * ti / N) for ti in t]
    img_gt = np.vectorize(lambda g: f_gt[g])(img)
    h_gt = [int(np.sum(img_gt == g)) for g in range(L)]
    return h, t, tb, f_gt, f_sl, img_gt, h_gt


def otsu_from_hist(h):
    L = len(h)
    N = sum(h)
    mu_T = sum(g * h[g] for g in range(L)) / N
    rows = []
    best_s2 = -1.0
    best_ts = []
    for t in range(L - 1):
        w0 = sum(h[:t+1]) / N
        w1 = 1.0 - w0
        if w0 == 0 or w1 == 0:
            s2 = 0.0
            m0 = 0.0
            m1 = 0.0
        else:
            m0 = sum(g * h[g] for g in range(t+1)) / (w0 * N)
            m1 = sum(g * h[g] for g in range(t+1, L)) / (w1 * N)
            s2 = w0 * w1 * (m0 - m1) ** 2
        rows.append((t, w0, w1, m0, m1, s2))
        if s2 > best_s2 + 1e-9:
            best_s2 = s2
            best_ts = [t]
        elif abs(s2 - best_s2) <= 1e-9:
            best_ts.append(t)
    return N, mu_T, rows, best_ts, best_s2


def isodata_from_hist(h, t0=None):
    L = len(h)
    if t0 is None:
        nz = [g for g in range(L) if h[g] > 0]
        t = (nz[0] + nz[-1]) / 2.0
    else:
        t = float(t0)
    iters = []
    for k in range(1, 20):
        n1 = sum(h[g] for g in range(L) if g <= t)
        n2 = sum(h[g] for g in range(L) if g > t)
        m1 = sum(g * h[g] for g in range(L) if g <= t) / n1 if n1 else 0.0
        m2 = sum(g * h[g] for g in range(L) if g > t) / n2 if n2 else 0.0
        t_next = (m1 + m2) / 2.0
        iters.append((k, t, m1, m2, t_next))
        if abs(t_next - t) < 1e-6:
            break
        t = t_next
    return iters


def error_diffusion_1d(img, T=121, lo=0, hi=255):
    H, W = img.shape
    out = np.zeros((H, W), dtype=int)
    trace = []
    for r in range(H):
        err = 0.0
        row_t = []
        for c in range(W):
            val = img[r, c] + err
            q = hi if val >= T else lo
            err = val - q
            out[r, c] = q
            row_t.append((int(img[r, c]), round(val, 1), q, round(err, 1)))
        trace.append(row_t)
    return out, trace


def morph_erode(X, B):
    H, W = X.shape
    kh, kw = B.shape
    ph, pw = kh // 2, kw // 2
    padded = np.pad(X, ((ph, ph), (pw, pw)), mode='constant', constant_values=0)
    out = np.zeros((H, W), dtype=int)
    for r in range(H):
        for c in range(W):
            win = padded[r:r+kh, c:c+kw]
            if np.all(win[B == 1] == 1):
                out[r, c] = 1
    return out


def morph_dilate(X, B, reflect=True):
    H, W = X.shape
    B_use = B[::-1, ::-1] if reflect else B
    kh, kw = B_use.shape
    ph, pw = kh // 2, kw // 2
    padded = np.pad(X, ((ph, ph), (pw, pw)), mode='constant', constant_values=0)
    out = np.zeros((H, W), dtype=int)
    for r in range(H):
        for c in range(W):
            win = padded[r:r+kh, c:c+kw]
            if np.any(win[B_use == 1] == 1):
                out[r, c] = 1
    return out


def lzw_encode_decode(symbols, base_dict):
    # base_dict: dict[str, int]
    enc_dict = dict(base_dict)
    next_code = max(enc_dict.values()) + 1
    w = ''
    enc_steps = []
    codes = []
    for sym in symbols:
        wk = (w + '|' + sym) if w else sym
        if wk in enc_dict:
            w = wk
        else:
            out_code = enc_dict[w]
            codes.append(out_code)
            enc_dict[wk] = next_code
            enc_steps.append((w, sym, str(out_code), f'{next_code} = {wk}'))
            next_code += 1
            w = sym
    if w:
        out_code = enc_dict[w]
        codes.append(out_code)
        enc_steps.append((w, 'EOF', str(out_code), '—'))

    # Decode
    dec_dict = {v: k for k, v in base_dict.items()}
    next_dec = max(dec_dict.keys()) + 1
    dec_steps = []
    decoded_syms = []
    prev = dec_dict[codes[0]]
    decoded_syms.extend(prev.split('|'))
    dec_steps.append((str(codes[0]), prev, '—'))
    for c in codes[1:]:
        if c in dec_dict:
            entry = dec_dict[c]
        else:
            first_tok = prev.split('|')[0]
            entry = prev + '|' + first_tok
        decoded_syms.extend(entry.split('|'))
        first_e = entry.split('|')[0]
        dec_dict[next_dec] = prev + '|' + first_e
        dec_steps.append((str(c), entry, f'{next_dec} = {prev}|{first_e}'))
        next_dec += 1
        prev = entry
    assert decoded_syms == list(symbols), 'LZW round-trip mismatch!'
    return codes, enc_steps, dec_steps


def huffman_encode(symbols):
    freq = {}
    for s in symbols:
        freq[s] = freq.get(s, 0) + 1
    # Tie-break deterministically by symbol name
    heap = [(cnt, idx, sym, None, None) for idx, (sym, cnt) in enumerate(sorted(freq.items()))]
    heapq.heapify(heap)
    uid = len(heap)
    while len(heap) > 1:
        c1, _, s1, l1, r1 = heapq.heappop(heap)
        c2, _, s2, l2, r2 = heapq.heappop(heap)
        heapq.heappush(heap, (c1 + c2, uid, f'({s1}+{s2})', (s1, l1, r1), (s2, l2, r2)))
        uid += 1
    root = heap[0]
    codes = {}
    def walk(node, prefix):
        name, left, right = node
        if left is None and right is None:
            codes[name] = prefix or '0'
            return
        walk(left, prefix + '0')
        walk(right, prefix + '1')
    walk((root[2], root[3], root[4]), '')
    total_bits = sum(freq[s] * len(codes[s]) for s in freq)
    return freq, codes, total_bits


def filter_3x3_zero(img, mode):
    H, W = img.shape
    padded = np.pad(img, ((1, 1), (1, 1)), mode='constant', constant_values=0)
    out = np.zeros((H, W), dtype=int)
    for r in range(H):
        for c in range(W):
            win = padded[r:r+3, c:c+3].flatten()
            if mode == 'min':
                out[r, c] = int(np.min(win))
            elif mode == 'max':
                out[r, c] = int(np.max(win))
            elif mode == 'median':
                out[r, c] = int(np.median(win))
            elif mode == 'mean':
                out[r, c] = round_half_up(float(np.mean(win)))
    return out


def isodata_from_freq(freq_pairs, t0=None):
    # freq_pairs: sorted list of (level, count)
    if t0 is None:
        t = (freq_pairs[0][0] + freq_pairs[-1][0]) / 2.0
    else:
        t = float(t0)
    iters = []
    for k in range(1, 25):
        n1 = sum(c for g, c in freq_pairs if g <= t)
        n2 = sum(c for g, c in freq_pairs if g > t)
        m1 = sum(g * c for g, c in freq_pairs if g <= t) / n1 if n1 else 0.0
        m2 = sum(g * c for g, c in freq_pairs if g > t) / n2 if n2 else 0.0
        t_next = (m1 + m2) / 2.0
        iters.append((k, t, m1, m2, t_next))
        if abs(t_next - t) < 1e-6:
            break
        t = t_next
    return iters


def mat_block(M, caption=''):
    return {'type': 'matrix', 'caption': caption, 'rows': [[int(v) if isinstance(v, (int, np.integer)) else round(float(v), 2) for v in row] for row in M]}


def copy_orig(src_name, dest_name):
    shutil.copy2(os.path.join(SRC_DIR, src_name), os.path.join(ORIG_OUT, dest_name))
    return f'subjects/xu-ly-anh/exams/orig/{dest_name}'


def main():
    exams = []

    # ==================== ĐỀ 01: HK1 2019–2020 (Đề 01, KTĐT 1) ====================
    img_d1 = [copy_orig('8422005c-6d50-4eb3-b6eb-5d3e38bbe53e.jpg', 'de-01-p1.jpg')]
    I1 = np.array([
        [9, 8, 6, 4, 2, 0],
        [8, 9, 7, 5, 3, 1],
        [6, 7, 9, 8, 6, 4],
        [4, 5, 8, 9, 7, 5],
        [2, 3, 6, 7, 8, 9],
        [0, 1, 4, 5, 8, 9],
    ])
    sub_I1 = I1[:4, :4]
    def pw_trans(r):
        if r <= 3:
            return round_half_up(0.3 * r)
        if r <= 6:
            return round_half_up(2.4 * r - 6.2)
        return round_half_up(0.27 * r + 6.57)
    I1_trans = np.vectorize(pw_trans)(sub_I1)
    Hx1 = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    Hy1 = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    Ix1 = conv2d_zero(I1, Hx1)
    Iy1 = conv2d_zero(I1, Hy1)
    I2_1 = np.abs(Ix1)
    I3_1 = np.abs(Iy1)
    I4_1 = np.round(np.sqrt(Ix1.astype(float)**2 + Iy1.astype(float)**2), 2)
    I5_1 = I2_1 + I3_1

    exams.append({
        'id': 'de-01',
        'number': 1,
        'title': 'Đề 01 — HK1 2019–2020 (Đề số 01 · Khoa KTĐT 1)',
        'term': 'Học kỳ I, Năm học 2019 – 2020',
        'duration': '90 phút',
        'summary': 'Phép đóng/tô vùng khuyết · Khuếch tán lỗi 1D/2D · Biến đổi mức xám từng đoạn · Dò biên Sobel (Iₓ, Iᵧ, |Iₓ|, |Iᵧ|, √(Iₓ²+Iᵧ²), |Iₓ|+|Iᵧ|)',
        'origImages': img_d1,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Loại bỏ 3 lỗ khuyết trắng tròn nhỏ trên mặt nạ chi tiết đen',
                'parts': [
                    {
                        'heading': 'Đề xuất phương pháp xử lý ảnh loại bỏ phần khuyết',
                        'text': (
                            '• **Cách 1 — Phép đóng hình thái học (Closing):** Xem vùng chi tiết đen là đối tượng `1` (hoặc lấy phần bù nhị phân). Áp dụng phép đóng $A \\bullet B = (A \\oplus B) \\ominus B$ với phần tử cấu trúc $B$ dạng đĩa tròn (disk) có đường kính lớn hơn đường kính các lỗ khuyết nhỏ nhưng nhỏ hơn kích thước chi tiết. Phép giãn trước sẽ lấp kín 3 lỗ nhỏ, phép co sau khôi phục lại kích thước và đường biên ngoài của chi tiết.\n'
                            '• **Cách 2 — Thuật toán làm đầy vùng (Region Filling):** Đặt hạt giống $X_0$ bên trong các lỗ kín rồi lặp $X_k = (X_{k-1} \\oplus B) \\cap A^c$ cho đến khi hội tụ $X_k = X_{k-1}$, sau đó hợp $A \\cup X_k$ (hoặc tô từ nền ngoài rồi lấy phần bù).\n'
                            '• **Cách 3 — Lọc trung vị (Median filter):** Áp dụng cửa sổ lọc lớn hơn diện tích lỗ khuyết (ít giữ biên sắc nét bằng phép đóng/tô vùng).'
                        ),
                    },
                ],
            },
            {
                'num': 2, 'points': 2, 'title': 'Khuếch tán lỗi 1 chiều: lý do, nhược điểm và cách cải thiện',
                'parts': [
                    {
                        'heading': 'Lý do sử dụng, nhược điểm và cách khắc phục',
                        'text': (
                            '• **Lý do sử dụng:** Máy in đen trắng chỉ có 2 mức mực (đen/trắng). Nếu chỉ tách ngưỡng cứng sẽ làm mất chuyển sắc và tạo mảng bệt. Khuếch tán lỗi 1 chiều truyền sai số lượng tử $e = f - q$ sang điểm ảnh kế tiếp trên cùng dòng để bảo toàn độ sáng trung bình cục bộ.\n'
                            '• **Nhược điểm của khuếch tán lỗi 1 chiều:** Sai số chỉ dồn theo 1 phương (ngang) nên dễ sinh sọc/vệt sọc ngang giả (banding) và làm lệch biên theo chiều quét.\n'
                            '• **Cách cải thiện:** Dùng **khuếch tán lỗi 2 chiều** (như mặt nạ **Floyd–Steinberg**: truyền sai số sang phải $\\frac{7}{16}$, dưới-trái $\\frac{3}{16}$, dưới $\\frac{5}{16}$, dưới-phải $\\frac{1}{16}$), phân tán sai số đều cả 2 chiều ngang–dọc, khử sọc giả và cho ảnh mượt tự nhiên hơn.'
                        ),
                    },
                ],
            },
            {
                'num': 3, 'points': 3, 'title': 'Biến đổi mức xám từng đoạn trên vùng 4×4 góc trên trái',
                'parts': [
                    {
                        'heading': 'a) Tính vùng ảnh kết quả I₁ (4×4)',
                        'text': (
                            'Bảng ánh xạ từng mức xám $r \\in \\{0..9\\}$ (với $r=3$: $0{,}3(3)=0{,}9 \\to 1$ và $2{,}4(3)-6{,}2=1{,}0 \\to 1$, liên tục khớp nhau):\n'
                            '• $r \\le 3$: $0\\to 0,\\; 1\\to 0,\\; 2\\to 1,\\; 3\\to 1$.\n'
                            '• $3 \\le r \\le 6$: $4\\to \\text{round}(3{,}4)=3,\\; 5\\to \\text{round}(5{,}8)=6,\\; 6\\to \\text{round}(8{,}2)=8$.\n'
                            '• $r > 6$: $7\\to \\text{round}(8{,}46)=8,\\; 8\\to \\text{round}(8{,}73)=9,\\; 9\\to \\text{round}(9{,}00)=9$.'
                        ),
                        'blocks': [mat_block(sub_I1, 'Vùng 4×4 gốc của I'), mat_block(I1_trans, 'Vùng ảnh kết quả I₁')],
                    },
                    {
                        'heading': 'b) Tên kỹ thuật và khi nào sử dụng',
                        'text': (
                            '• **Tên kỹ thuật:** Kéo giãn độ tương phản tuyến tính từng đoạn (*Piecewise-Linear Contrast Stretching*).\n'
                            '• **Khi nào nên dùng:** Khi các chi tiết quan trọng tập trung chủ yếu ở dải mức xám trung gian (ở đây là $[3, 6]$ có hệ số góc lớn $2{,}4$), cần kéo rộng dải này để tăng tương phản rõ rệt trong khi nén bớt hai vùng quá tối $[0, 3]$ và quá sáng $[7, 9]$.'
                        ),
                    },
                ],
            },
            {
                'num': 4, 'points': 4, 'title': 'Nhân chập dò biên Sobel với ảnh I (6×6)',
                'parts': [
                    {
                        'heading': 'a) Tính Iₓ = I ⊗ Hₓ và Iᵧ = I ⊗ Hᵧ (đặt tâm, đệm biên 0)',
                        'text': 'Thực hiện nhân chập (tương quan đặt tâm không lật mặt nạ, ngoài biên đệm 0) ảnh $I$ với $H_x$ (dò biên ngang) và $H_y$ (dò biên dọc):',
                        'blocks': [mat_block(Ix1, 'Ma trận Iₓ'), mat_block(Iy1, 'Ma trận Iᵧ')],
                    },
                    {
                        'heading': 'b) Tính I₂ = |Iₓ|, I₃ = |Iᵧ|, I₄ = √(Iₓ² + Iᵧ²), I₅ = |Iₓ| + |Iᵧ|',
                        'blocks': [
                            mat_block(I2_1, 'I₂ = |Iₓ|'),
                            mat_block(I3_1, 'I₃ = |Iᵧ|'),
                            mat_block(I4_1, 'I₄ = √(Iₓ² + Iᵧ²)'),
                            mat_block(I5_1, 'I₅ = |Iₓ| + |Iᵧ|'),
                        ],
                    },
                    {
                        'heading': 'c) & d) Nhận xét đặc điểm các ảnh và đánh giá chọn Hₓ, Hᵧ',
                        'text': (
                            '• **Nhận xét các ảnh ở câu (b):** Ảnh $I$ có dải sáng lớn (giá trị `8, 9`) chạy dọc đường chéo chính và tối dần về hai góc trên-phải, dưới-trái. $I_2 = |I_x|$ làm nổi rõ thành phần biến thiên dọc (biên ngang), $I_3 = |I_y|$ làm nổi thành phần biến thiên ngang (biên dọc). $I_4$ (chuẩn Euclid) cho độ lớn gradient chính xác đẳng hướng theo mọi phương, còn $I_5 = |I_x|+|I_y|$ là xấp xỉ nhanh hơn (không cần bình phương, khai căn) nhưng có biên độ lớn hơn $I_4$ tại vùng biên chéo.\n'
                            '• **Đánh giá chọn mặt nạ $H_x, H_y$:** Đây là cặp mặt nạ **Sobel** (trọng số giữa bằng 2), vừa lấy đạo hàm bậc nhất vừa làm trơn kiểu Gaussian theo phương vuông góc nên khử nhiễu tốt hơn Prewitt; rất phù hợp để phát hiện dải biên chéo trên ảnh $I$ (sau khi lấy độ lớn $I_4$ hoặc $I_5$ và đặt ngưỡng thích hợp; lưu ý viền ngoài có đáp ứng lớn do đệm biên `0`).'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 02: HK2 2019–2020 (Đề số 02, D17 CNTT) ====================
    img_d2 = [copy_orig('71899b3c-ee2b-4ab4-924d-27c7b260a301.jpg', 'de-02-p1.jpg')]
    I2_vals = [7,7,3,3,5,1, 6,4,8,6,8,2, 3,3,7,3,2,1, 0,3,0,4,4,2, 7,0,6,6,9,4, 4,0,4,8,1]
    h2 = [I2_vals.count(r) for r in range(10)]
    I2_tr = [abs(r - 3) for r in I2_vals]
    h2_tr = [I2_tr.count(s) for s in range(7)]
    I1_d2 = np.array([
        [0,2,3,4,3,2,0],
        [2,1,7,5,7,1,2],
        [3,7,8,6,8,7,3],
        [4,5,6,9,6,5,4],
        [3,7,8,6,8,7,3],
        [2,1,7,5,7,1,2],
        [0,2,3,4,3,2,0],
    ])
    h_otsu2 = [int(np.sum(I1_d2 == g)) for g in range(10)]
    N_o2, mu_o2, rows_o2, best_t_o2, best_s2_o2 = otsu_from_hist(h_otsu2)

    exams.append({
        'id': 'de-02',
        'number': 2,
        'title': 'Đề 02 — HK2 2019–2020 (Đề số 02 · D17 CNTT)',
        'term': 'Lần 1 Học kỳ 2, Năm học 2019 – 2020',
        'duration': '90 phút',
        'summary': 'Hệ màu HSV/HSL · Tách cây tứ phân & tách–hợp vùng · Lược đồ xám & f(r)=|r-3| · Tìm ngưỡng tự động Otsu (7×7)',
        'origImages': img_d2,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Hệ màu HSV, HSL và ý nghĩa từng thành phần',
                'parts': [{
                    'heading': 'Lý do phát triển và ý nghĩa H, S, V, L',
                    'text': (
                        '• **Lý do phát triển:** Hệ RGB thuận tiện cho phần cứng hiển thị nhưng không trực quan với cách cảm nhận màu của mắt người (khó chỉnh riêng độ sáng hay độ đậm nhạt mà không làm đổi sắc màu). HSV/HSL tách riêng thành phần màu sắc và cường độ sáng.\n'
                        '• **H (Hue — Sắc màu):** Loại màu cơ bản theo góc trên vòng tròn màu ($0^\\circ$–$360^\\circ$: đỏ, vàng, lục, lam…).\n'
                        '• **S (Saturation — Độ bão hòa):** Độ tinh khiết/đậm nhạt của màu ($0\\%$ là xám, $100\\%$ là màu tinh khiết).\n'
                        '• **V (Value — Độ sáng) / L (Lightness — Độ chói):** Mức độ sáng–tối của màu (ở HSV: $V=1$ là sáng nhất; ở HSL: $L=0$ là đen, $L=0{,}5$ là màu thuần, $L=1$ là trắng).'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Kỹ thuật tách cây tứ phân, hợp và tách–hợp vùng',
                'parts': [{
                    'heading': 'Ý tưởng chung và yếu tố đánh giá tính chính xác/thống nhất',
                    'text': (
                        '• **Ý tưởng tách (Quadtree Split):** Kiểm tra vị từ đồng nhất $P(R)$ trên toàn ảnh; nếu chưa đồng nhất thì chia thành 4 vùng con bằng nhau (cây tứ phân) và lặp đệ quy cho đến khi mọi vùng đều thỏa mãn $P(R) = \\text{True}$ hoặc đạt kích thước tối thiểu.\n'
                        '• **Hợp vùng (Merge):** Gộp hai vùng kề nhau $R_i, R_j$ nếu $P(R_i \\cup R_j) = \\text{True}$ để loại bỏ các đường chia giả do lưới tứ phân.\n'
                        '• **Yếu tố quyết định tính chính xác và thống nhất:** Chính là **tiêu chuẩn/vị từ đồng nhất $P(R)$** (ví dụ: độ lệch chuẩn mức xám $\\sigma_R \\le T$ hoặc hiệu $\\max - \\min \\le T$) cùng **ngưỡng đồng nhất** và kích thước khối nhỏ nhất.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Lược đồ tần suất h(r) và biến đổi f(r) = |r - 3|',
                'parts': [
                    {
                        'heading': 'a) Lược đồ tần suất h(r) của ảnh I',
                        'text': 'Lưu ý: hàng cuối trong đề in có 5 phần tử (`4, 0, 4, 8, 1`) nên tổng số điểm ảnh ghi trên đề là $N = 35$. Đếm tần suất từng mức $r \\in \\{0..9\\}$:',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Lược đồ tần suất h(r) của ảnh I (N = 35)',
                            'headers': ['r'] + [str(g) for g in range(10)],
                            'rows': [['h(r)'] + [str(c) for c in h2]],
                        }],
                    },
                    {
                        'heading': 'b) Lược đồ tần suất sau biến đổi s = f(r) = |r - 3|',
                        'text': (
                            'Cộng dồn tần suất các mức $r$ có cùng ảnh $s = |r - 3|$:\n'
                            f'• $s=0 \\leftarrow r=3$ (${h2[3]}$); $s=1 \\leftarrow r\\in\\{{2,4\\}}$ (${h2[2]}+{h2[4]}={h2[2]+h2[4]}$); $s=2 \\leftarrow r\\in\\{{1,5\\}}$ (${h2[1]}+{h2[5]}={h2[1]+h2[5]}$); '
                            f'$s=3 \\leftarrow r\\in\\{{0,6\\}}$ (${h2[0]}+{h2[6]}={h2[0]+h2[6]}$); $s=4 \\leftarrow r=7$ (${h2[7]}$); $s=5 \\leftarrow r=8$ (${h2[8]}$); $s=6 \\leftarrow r=9$ (${h2[9]}$).'
                        ),
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Lược đồ tần suất h\'(s) sau biến đổi s = |r - 3| (∑h\'(s) = 35)',
                            'headers': ['s'] + [str(g) for g in range(7)],
                            'rows': [['h\'(s)'] + [str(c) for c in h2_tr]],
                        }],
                    },
                ],
            },
            {
                'num': 4, 'points': 4, 'title': 'Tìm ngưỡng tự động Otsu cho ảnh I₁ (7×7, 10 mức xám)',
                'parts': [
                    {
                        'heading': 'a) Thực hiện thuật toán Otsu (N = 49)',
                        'text': f'Lược đồ xám của $I_1$: $h(0..9) = {h_otsu2}$, tổng $N = {N_o2}$, trung bình toàn ảnh $\\mu_T = {mu_o2:.4f}$. Tính phương sai giữa hai lớp $\\sigma_B^2(t) = w_0(t)w_1(t)(\\mu_0(t)-\\mu_1(t))^2$ cho từng ngưỡng $t = 0..8$:',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Bảng tính phương sai giữa hai lớp theo Otsu với ảnh I₁ (N = 49)',
                            'headers': ['$t$', '$w_0(t)$', '$w_1(t)$', '$\\mu_0(t)$', '$\\mu_1(t)$', '$\\sigma_B^2(t)$'],
                            'rows': [[str(t), f'{w0:.4f}', f'{w1:.4f}', f'{m0:.4f}', f'{m1:.4f}', f'{s2:.4f}'] for t, w0, w1, m0, m1, s2 in rows_o2],
                        }],
                        'formula': rf't^* = \arg\max_t \sigma_B^2(t) = {best_t_o2[0]} \quad (\sigma_{{B,\max}}^2 \approx {best_s2_o2:.4f})',
                    },
                    {
                        'heading': 'b) Trường hợp có nhiều ngưỡng đạt cực đại và cách xử lý',
                        'text': (
                            '• **Có thể xảy ra:** Khi nhiều giá trị $t$ liên tiếp (ví dụ vùng thung lũng có $h(t)=0$) hoặc phân bố đối xứng cùng đạt giá trị cực đại $\\sigma_B^2(t)$ bằng nhau.\n'
                            '• **Cách xử lý:** Lấy **trung bình cộng** của tất cả các ngưỡng $t$ cùng đạt cực đại $\\sigma_B^2$ (theo đúng định nghĩa gốc của Otsu).'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 03: HK2 2019–2020 (Đề số 03, D17 CNTT) ====================
    img_d3 = [copy_orig('33674bb1-487f-4e45-b56b-40c56ebd7a30.jpg', 'de-03-p1.jpg')]
    I3_ed = np.array([
        [191, 152, 148, 93, 95, 139],
        [137, 101, 220, 212, 129, 220],
        [177, 89, 93, 132, 3, 74],
    ])
    out_ed3, trace_ed3 = error_diffusion_1d(I3_ed, T=121)
    I1_d3 = np.array([
        [0,0,0,1,0,1],
        [1,0,0,1,1,1],
        [0,0,0,0,1,0],
        [1,0,0,0,1,1],
        [1,0,0,0,0,1],
        [0,0,1,0,0,1],
        [1,0,0,1,0,1],
        [0,1,1,0,1,0],
        [1,0,0,0,0,0],
    ])
    # Extract 3x1 column blocks reading left-to-right, top-to-bottom of 3-row bands
    syms_d3 = []
    for br in range(0, 9, 3):
        for c in range(6):
            syms_d3.append(''.join(str(I1_d3[br+k, c]) for k in range(3)))
    base3 = {f'{i:03b}': i for i in range(8)}
    codes_d3, enc_d3, _ = lzw_encode_decode(syms_d3, base3)

    exams.append({
        'id': 'de-03',
        'number': 3,
        'title': 'Đề 03 — HK2 2019–2020 (Đề số 03 · D17 CNTT)',
        'term': 'Lần 1 Học kỳ 2, Năm học 2019 – 2020',
        'duration': '90 phút',
        'summary': 'Cân bằng tần suất · Tách biên Canny · Khuếch tán lỗi 1D (T=121) · Mã hóa LZW khối 3×1 (9×6)',
        'origImages': img_d3,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Cân bằng tần suất (lược đồ xám) và mục đích',
                'parts': [{
                    'heading': 'Khái niệm và lý do cần cân bằng tần suất',
                    'text': (
                        '• **Khái niệm:** Cân bằng tần suất (Histogram Equalization) là phép biến đổi mức xám điểm sao cho lược đồ xám của ảnh kết quả phân bố đồng đều hơn trên toàn dải $[0, L-1]$.\n'
                        '• **Lý do cần thực hiện:** Khi ảnh bị quá tối, quá sáng hoặc tương phản kém (mức xám co cụm hẹp), cân bằng tần suất giúp giãn rộng dải động, tách rõ chi tiết và tăng độ tương phản tự động.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Kỹ thuật tách biên Canny và bước quan trọng nhất',
                'parts': [{
                    'heading': 'Năm bước thuật toán Canny và bước then chốt',
                    'text': (
                        '• **5 bước của Canny:** (1) Lọc làm trơn Gaussian khử nhiễu; (2) Tính độ lớn và hướng Gradient (Sobel); (3) Triệt tiêu cực đại không cục bộ (Non-Maximum Suppression — làm mảnh biên về độ rộng 1 pixel); (4) Phân ngưỡng kép ($T_{\\text{high}}, T_{\\text{low}}$) phân loại biên mạnh / biên yếu; (5) Liên kết biên theo trễ (Hysteresis — chỉ giữ biên yếu nối với biên mạnh).\n'
                        '• **Bước quan trọng nhất:** **Bước 3 (Non-Maximum Suppression)** tạo đường biên mảnh sắc nét đúng tâm 1 pixel và **Bước 4–5 (Ngưỡng kép + Hysteresis)** giúp giảm tối đa biên giả do nhiễu mà vẫn giữ biên thật liên tục không bị đứt đoạn.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Khuếch tán lỗi 1 chiều với ngưỡng T = 121 (ảnh 3×6)',
                'parts': [
                    {
                        'heading': 'a) Tính từng dòng (đặt lại sai số e = 0 ở đầu mỗi dòng)',
                        'text': (
                            'Lưu ý: trên đề in, giữa `139` và `137` in dấu phẩy `,` thay cho `;` (thiếu dấu ngắt hàng vì hàng cuối có 6 phần tử và tổng $N=18$ ứng với ma trận $3\\times 6$).\n'
                            'Quy tắc tại mỗi pixel: $v = I(r,c) + e$; nếu $v \\ge 121 \\Rightarrow q = 255$, ngược lại $q = 0$; cập nhật $e = v - q$.\n'
                            + '\n'.join(
                                f'• **Hàng {r+1}:** ' + '; '.join(f'$v={int(v)}\\to q={q}\\;(e={int(er)})$' for _, v, q, er in trace_ed3[r])
                                for r in range(3)
                            )
                        ),
                        'blocks': [mat_block(out_ed3, 'Ảnh kết quả sau khuếch tán lỗi 1D (T = 121)')],
                    },
                    {
                        'heading': 'b) Mục đích và ưu điểm so với tách ngưỡng thông thường',
                        'text': 'Khuếch tán lỗi dùng để hiển thị/in ảnh đa cấp xám trên thiết bị nhị phân (2 mức đen–trắng). So với tách ngưỡng cứng (gây bệt mảng, mất chi tiết vùng trung gian), khuếch tán lỗi bảo toàn được độ sáng trung bình cục bộ nên mắt người nhìn từ xa vẫn cảm nhận được các sắc độ chuyển xám mượt mà.',
                    },
                ],
            },
            {
                'num': 4, 'points': 4, 'title': 'Mã hóa LZW ảnh nhị phân I₁ (9×6) theo khối 3×1',
                'parts': [
                    {
                        'heading': 'a) Chuỗi 18 khối 3×1 và bảng mã hóa LZW',
                        'text': f'Đọc từng dải 3 hàng từ trái sang phải, trên xuống dưới, thu được 18 đơn vị mã hóa: `{", ".join(syms_d3)}`.\n**Dãy mã đầu ra:** `{", ".join(str(c) for c in codes_d3)}` (gồm {len(codes_d3)} mã).',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Quá trình mã hóa LZW (từ điển gốc 000→0 .. 111→7, thêm mới từ 8)',
                            'headers': ['Bước', 'Chuỗi hiện tại w', 'Ký hiệu tiếp k', 'Mã xuất', 'Thêm vào từ điển'],
                            'rows': [[str(i+1), w.replace('|', ' '), k, out_c, added.replace('|', ' ')] for i, (w, k, out_c, added) in enumerate(enc_d3)],
                        }],
                    },
                    {
                        'heading': 'b) Ý tưởng, hạn chế và cách khắc phục LZW',
                        'text': (
                            '• **Ý tưởng:** Xây dựng từ điển động các chuỗi ký hiệu lặp lại ngay trong lúc nén và thay cả chuỗi bằng một chỉ số từ điển duy nhất; không cần biết trước tần suất và không phải gửi kèm từ điển.\n'
                            '• **Hạn chế & khắc phục:** (1) Từ điển phình to quá giới hạn bộ nhớ → khắc phục bằng cách đóng băng từ điển, xóa/reset từ điển khi đầy hoặc loại mục ít dùng (LRU); (2) Không nén tốt nếu dữ liệu ít lặp; (3) Trường hợp đặc biệt `KwKwK` khi giải mã gặp mã vừa tạo → xử lý bằng quy ước `entry = w + first(w)`.'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 04: HK2 2019–2020 (Đề số 04, D17 CNTT) ====================
    img_d4 = [copy_orig('e087a19b-e024-40bd-8439-ad608e1608a8.jpg', 'de-04-p1.jpg')]
    I4_morph = np.array([
        [0,0,0,0,0,0,0,0],
        [0,1,1,1,0,1,1,0],
        [0,1,1,1,1,1,1,0],
        [0,1,0,1,1,1,0,0],
        [0,1,1,1,1,0,0,0],
        [0,1,1,1,0,1,1,0],
        [0,1,1,1,0,1,1,0],
        [0,0,0,0,0,0,0,0],
    ])
    B4 = np.array([[0,1,0],[1,1,1],[0,1,0]])
    I4_erode = morph_erode(I4_morph, B4)
    I4_open = morph_dilate(I4_erode, B4, reflect=True)

    I3_d4 = np.array([
        [1,0,0,0,1,1,1],
        [0,1,0,1,1,0,1],
        [1,1,1,1,0,0,0],
        [0,0,1,1,0,1,1],
        [1,0,0,1,1,0,0],
        [0,1,1,0,1,1,0],
        [0,0,0,1,1,0,1],
        [0,1,1,0,1,1,1],
        [1,0,0,1,0,1,0],
    ])
    syms_d4 = []
    for br in range(0, 9, 3):
        for c in range(7):
            syms_d4.append(''.join(str(I3_d4[br+k, c]) for k in range(3)))
    freq_d4, huff_d4, bits_d4 = huffman_encode(syms_d4)
    orig_bits_d4 = I3_d4.size * 8  # 63 pixels × 1 Byte = 504 bits
    cr_d4 = orig_bits_d4 / bits_d4

    exams.append({
        'id': 'de-04',
        'number': 4,
        'title': 'Đề 04 — HK2 2019–2020 (Đề số 04 · D17 CNTT)',
        'term': 'Lần 1 Học kỳ 2, Năm học 2019 – 2020',
        'duration': '90 phút',
        'summary': 'Mô hình nhiễu & biên/nhiễu · Vector vs Raster · Co & Giãn (Phép mở) với SE chữ thập · Mã hóa Huffman khối 3×1',
        'origImages': img_d4,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Mô hình nhiễu và phân biệt biên với nhiễu',
                'parts': [{
                    'heading': 'Khái niệm mô hình nhiễu & cách phân biệt biên và nhiễu',
                    'text': (
                        '• **Mô hình nhiễu:** Biểu diễn toán học quá trình ảnh gốc $f(x,y)$ bị suy biến bởi hàm làm mờ $h$ và nhiễu cộng $n(x,y)$: $g(x,y) = h(x,y)*f(x,y) + n(x,y)$. Cần dùng mô hình nhiễu để phân tích nguồn suy giảm và thiết kế bộ lọc khôi phục phù hợp.\n'
                        '• **Phân biệt biên và nhiễu:** Cả hai đều có biến thiên mức xám lớn; tuy nhiên **biên** có tính liên tục, liên kết thành đường/vùng có hướng rõ ràng, còn **nhiễu** thường xuất hiện ngẫu nhiên, cô lập, không tạo cấu trúc liên tục.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Mô hình lưu trữ Vector vs Raster',
                'parts': [{
                    'heading': 'Khái niệm, so sánh và lý do vẫn dùng Raster',
                    'text': (
                        '• **Mô hình vector:** Biểu diễn ảnh bằng các đối tượng hình học (điểm, đường, đa giác, đường cong) lưu dưới dạng tọa độ và phương trình toán học.\n'
                        '• **Khác với raster:** Raster lưu lưới điểm ảnh (pixel) cố định nên phóng to bị vỡ hạt/răng cưa; vector tính lại hình học khi co giãn nên luôn sắc nét và dung lượng nhỏ với hình vẽ kỹ thuật/logo.\n'
                        '• **Lý do chưa thay thế hoàn toàn raster:** Cảm biến máy ảnh thu nhận trực tiếp ảnh tự nhiên dưới dạng lưới pixel; ảnh chụp có màu sắc, ánh sáng và kết cấu quá phức tạp nên biểu diễn bằng phương trình vector rất khó và làm mất chi tiết thực.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Co ảnh I₁ = I ⊖ B và giãn I₂ = I₁ ⊕ B với SE chữ thập',
                'parts': [{
                    'heading': 'Kết quả phép co I₁ và phép giãn I₂ (phép mở I ∘ B)',
                    'text': 'Lưu ý: hàng 4 trên bản in đề ghi 7 số (`0,1,0,1,1,1,0`) đã bổ sung 0 cuối để đủ 8 cột như 7 hàng còn lại. Với SE chữ thập $B$ đối xứng ($\\hat{B}=B$): điểm $(r,c)$ thuộc $I_1$ khi chính nó và 4 lân cận 4-liên thông đều bằng 1; điểm thuộc $I_2$ khi có ít nhất một điểm 1 của $I_1$ trùng với $B$.',
                    'blocks': [mat_block(I4_erode, 'Ảnh sau phép co I₁ = I ⊖ B'), mat_block(I4_open, 'Ảnh sau phép giãn I₂ = I₁ ⊕ B')],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Mã hóa Huffman cho ảnh I₃ theo khối 3×1 & tính tỷ số nén',
                'parts': [
                    {
                        'heading': 'a) Bảng tần suất và từ mã Huffman (21 khối 3×1)',
                        'text': 'Lưu ý: hàng 5 và hàng 6 trên đề in ghi 6 số, bổ sung 0 cuối để đủ 7 cột như 7 hàng còn lại ($9\\times 7 = 63$ pixel, chia thành 21 khối $3\\times 1$).',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Bảng tần suất và bộ từ mã Huffman cho 21 khối 3×1',
                            'headers': ['Khối 3×1', 'Tần suất', 'Từ mã Huffman', 'Độ dài (bit)', 'Tổng bit'],
                            'rows': [[s, str(freq_d4[s]), huff_d4[s], str(len(huff_d4[s])), str(freq_d4[s]*len(huff_d4[s]))] for s in sorted(freq_d4, key=lambda x: (-freq_d4[x], x))],
                        }],
                    },
                    {
                        'heading': 'b) Dung lượng sau mã hóa và tỷ số nén',
                        'text': f'Tổng số bit sau mã hóa Huffman: $n_2 = {bits_d4}\\text{{ bit}} \\approx {bits_d4/8:.2f}\\text{{ Byte}}$. Ảnh gốc $9\\times 7 = 63$ pixel, mỗi pixel 1 Byte (8 bit) $\\Rightarrow n_1 = 63 \\times 8 = {orig_bits_d4}\\text{{ bit}}$.',
                        'formula': rf'C_R = \frac{{n_1}}{{n_2}} = \frac{{{orig_bits_d4}}}{{{bits_d4}}} \approx {cr_d4:.2f}',
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 05: HK1 2020–2021 (Đề số 3, D17ĐT) ====================
    img_d5 = [copy_orig('357e3c91-7db6-445e-9185-aa606e4e6ca6.jpg', 'de-05-p1.jpg')]
    I5 = np.array([
        [3,4,9,5,9,8],
        [0,1,3,4,0,7],
        [6,4,3,4,0,2],
        [2,3,5,6,2,4],
        [5,6,6,5,6,9],
        [3,0,1,3,4,7],
    ])
    h5, t5, tb5, fgt5, fsl5, I5_eq, h5_eq = hist_eq_textbook(I5, 10)
    Hx5 = np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
    Hy5 = np.array([[-1,-1,-1],[0,0,0],[1,1,1]])
    Ix5 = conv2d_zero(I5, Hx5)
    Iy5 = conv2d_zero(I5, Hy5)
    H5 = Ix5 + Iy5
    I5_bin = (I5 > 4).astype(int)
    syms_d5 = []
    for br in range(0, 6, 3):
        for c in range(6):
            syms_d5.append(''.join(str(I5_bin[br+k, c]) for k in range(3)))
    codes_d5, enc_d5, dec_d5 = lzw_encode_decode(syms_d5, base3)

    exams.append({
        'id': 'de-05',
        'number': 5,
        'title': 'Đề 05 — HK1 2020–2021 (Đề số 3 · D17ĐT)',
        'term': 'Học kỳ I, Năm học 2020 – 2021',
        'duration': '90 phút',
        'summary': 'Phép giãn vs Phép co · Cân bằng lược đồ xám (6×6) · Nhân chập Prewitt · Phân ngưỡng >4 & LZW (3×1)',
        'origImages': img_d5,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Bổ sung phần thiếu đối tượng dùng phép co hay giãn?',
                'parts': [{
                    'heading': 'Phép giãn hình (Dilation) và tác dụng của phép co hình (Erosion)',
                    'text': (
                        '• Để **bổ sung phần thiếu / lấp lỗ khuyết nhỏ / nối đứt gãy** của đối tượng, dùng **phép giãn hình (Dilation)**: khi đặt tâm SE tại pixel nền mà SE chạm (hit) vào đối tượng thì pixel đó được đổi thành `1`, giúp mở rộng và lấp đầy phần khuyết.\n'
                        '• **Tác dụng phép co hình (Erosion):** Thu hẹp kích thước đối tượng, xóa các điểm nhiễu trắng lẻ loi (nhiễu muối) và cắt đứt các cầu nối mảnh giữa hai vật thể.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Vẽ và cân bằng lược đồ xám ảnh I (6×6, L = 10)',
                'parts': [{
                    'heading': 'a) & b) Bảng tần suất h(g), cân bằng theo giáo trình (TB = 36/10 = 3,6) và ảnh I*',
                    'text': f'Mục đích cân bằng: trải đều mật độ mức xám trên $[0, 9]$ để tăng tương phản. Áp dụng công thức giáo trình $f(g) = \\max\\{{0, \\operatorname{{round}}(t(g)/3{{,}}6) - 1\\}}$ (Slide: $s(g)=\\operatorname{{round}}(9\\cdot t(g)/36) = {fsl5}$):',
                    'blocks': [
                        {
                            'type': 'table',
                            'caption': 'Bảng cân bằng lược đồ xám ảnh I (N = 36, L = 10)',
                            'headers': ['g'] + [str(g) for g in range(10)],
                            'rows': [
                                ['h(g)'] + [str(v) for v in h5],
                                ['t(g)'] + [str(v) for v in t5],
                                ['f(g) (GT)'] + [str(v) for v in fgt5],
                                ['h*(g)'] + [str(v) for v in h5_eq],
                            ],
                        },
                        mat_block(I5_eq, 'Ảnh I* sau cân bằng lược đồ xám'),
                    ],
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Phát hiện biên bằng đạo hàm & nhân chập Prewitt H = Iₓ + Iᵧ',
                'parts': [
                    {
                        'heading': 'a) Nguyên lý và ba loại mặt nạ dò biên',
                        'text': 'Tại biên, mức xám biến thiên đột ngột nên độ lớn đạo hàm bậc nhất (Gradient) đạt cực đại cục bộ. Ba mặt nạ đạo hàm bậc nhất tiêu biểu: **Prewitt** (trọng số 1–1–1), **Sobel** (1–2–1) và **Frei–Chen** ($1$–$\\sqrt{2}$–$1$).',
                    },
                    {
                        'heading': 'b) & c) Kết quả nhân chập Prewitt và đánh giá ảnh H',
                        'text': '**Ảnh H chưa phải ảnh biên nhị phân chuẩn** vì $H = I_x + I_y$ còn chứa giá trị âm, hai thành phần trái dấu có thể triệt tiêu nhau tại biên chéo, biên còn dày và có nhiễu viền do đệm 0. Cần tính độ lớn không âm $G = |I_x| + |I_y|$ (hoặc $\\sqrt{I_x^2 + I_y^2}$), sau đó đặt ngưỡng, làm mảnh và liên kết biên.',
                        'blocks': [mat_block(Ix5, 'Iₓ = I ⊗ Hₓ'), mat_block(Iy5, 'Iᵧ = I ⊗ Hᵧ'), mat_block(H5, 'H = Iₓ + Iᵧ')],
                    },
                ],
            },
            {
                'num': 4, 'points': 4, 'title': 'Phân ngưỡng I₂ (I > 4) và mã hóa – giải mã LZW theo khối 3×1',
                'parts': [
                    {
                        'heading': 'a) Ảnh nhị phân I₂ sau phân ngưỡng I(i,j) > 4',
                        'blocks': [mat_block(I5_bin, 'Ảnh nhị phân I₂ (6×6)')],
                    },
                    {
                        'heading': 'b) Mã hóa và giải mã LZW theo khối 3×1 (12 khối)',
                        'text': f'Chuỗi 12 khối $3\\times 1$: `{", ".join(syms_d5)}`.\n**Dãy mã LZW:** `{", ".join(str(c) for c in codes_d5)}`.',
                        'blocks': [
                            {
                                'type': 'table',
                                'caption': 'Bảng mã hóa LZW (từ điển gốc 0..7, thêm mới từ 8)',
                                'headers': ['Bước', 'w', 'k', 'Mã xuất', 'Thêm từ điển'],
                                'rows': [[str(i+1), w.replace('|',' '), k, oc, ad.replace('|',' ')] for i,(w,k,oc,ad) in enumerate(enc_d5)],
                            },
                            {
                                'type': 'table',
                                'caption': 'Bảng giải mã LZW khôi phục nguyên vẹn 12 khối của I₂',
                                'headers': ['Bước', 'Mã đọc', 'Chuỗi giải mã', 'Thêm từ điển'],
                                'rows': [[str(i+1), c, ent.replace('|',' '), ad.replace('|',' ')] for i,(c,ent,ad) in enumerate(dec_d5)],
                            },
                        ],
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 06: HK1 2020–2021 (Đề số 4, D17ĐT) ====================
    img_d6 = [copy_orig('f201d4a5-e959-4dba-a1bd-a9a3b5511310.jpg', 'de-06-p1.jpg')]
    I6 = np.array([
        [1,4,7,5,9,0],
        [0,1,3,4,10,7],
        [10,4,8,5,0,8],
        [1,3,4,8,2,4],
        [5,7,6,3,6,9],
        [3,0,4,3,4,7],
    ])
    h6, t6, tb6, fgt6, fsl6, I6_eq, h6_eq = hist_eq_textbook(I6, 11)
    Hx6 = np.array([[1,0,-1],[2,0,-2],[1,0,-1]])
    Hy6 = np.array([[1,2,1],[0,0,0],[-1,-2,-1]])
    Ix6 = conv2d_zero(I6, Hx6)
    Iy6 = conv2d_zero(I6, Hy6)
    H6 = Ix6 + Iy6
    I6_bin = (I6 > 5).astype(int)
    syms_d6 = []
    for r in range(6):
        for bc in range(0, 6, 3):
            syms_d6.append(''.join(str(I6_bin[r, bc+k]) for k in range(3)))
    codes_d6, enc_d6, dec_d6 = lzw_encode_decode(syms_d6, base3)

    exams.append({
        'id': 'de-06',
        'number': 6,
        'title': 'Đề 06 — HK1 2020–2021 (Đề số 4 · D17ĐT)',
        'term': 'Học kỳ I, Năm học 2020 – 2021',
        'duration': '90 phút',
        'summary': 'Phép mở hình thái · Cân bằng lược đồ xám (L=11) · Nhân chập Sobel · Phân ngưỡng >5 & LZW (1×3)',
        'origImages': img_d6,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Khái niệm và tác dụng phép mở ảnh f bởi SE s',
                'parts': [{
                    'heading': 'Định nghĩa và công dụng của phép mở (Opening)',
                    'text': (
                        '• **Khái niệm:** Phép mở ảnh $f$ bởi phần tử cấu trúc $s$ được định nghĩa là phép co trước rồi giãn sau cùng một phần tử cấu trúc: $f \\circ s = (f \\ominus s) \\oplus s$.\n'
                        '• **Tác dụng:** Làm trơn đường biên ngoài của đối tượng, loại bỏ các điểm nhiễu sáng lẻ loi nhỏ hơn SE (nhiễu muối), xóa các gai lồi mảnh và tách hai đối tượng dính nhau qua cầu nối hẹp mà vẫn bảo toàn gần như nguyên vẹn kích thước vật thể chính.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Vẽ và cân bằng lược đồ xám ảnh I (6×6, mức xám 0..10)',
                'parts': [{
                    'heading': 'a) & b) Lược đồ h(g) và cân bằng với L = 11 (TB = 36/11 ≈ 3,273)',
                    'text': f'Ảnh $I$ chứa mức xám lớn nhất là `10` nên số mức $L = 11$ ($0..10$). Công thức giáo trình $f(g) = \\max\\{{0, \\operatorname{{round}}(t(g)/3{{,}}273)-1\\}}$ (Slide: $s(g) = \\operatorname{{round}}(10\\cdot t(g)/36) = {fsl6}$):',
                    'blocks': [
                        {
                            'type': 'table',
                            'caption': 'Bảng cân bằng lược đồ xám ảnh I (N = 36, L = 11)',
                            'headers': ['g'] + [str(g) for g in range(11)],
                            'rows': [
                                ['h(g)'] + [str(v) for v in h6],
                                ['t(g)'] + [str(v) for v in t6],
                                ['f(g) (GT)'] + [str(v) for v in fgt6],
                                ['h*(g)'] + [str(v) for v in h6_eq],
                            ],
                        },
                        mat_block(I6_eq, 'Ảnh I* sau cân bằng lược đồ xám'),
                    ],
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Phát hiện biên bằng đạo hàm & nhân chập Sobel H = Iₓ + Iᵧ',
                'parts': [{
                    'heading': 'a), b) & c) Ma trận Iₓ, Iᵧ, H = Iₓ + Iᵧ và nhận xét',
                    'text': 'Nguyên lý đạo hàm bậc nhất (cực đại cục bộ gradient tại biên) với 3 mặt nạ Prewitt, Sobel, Frei–Chen. **Ảnh H chưa là ảnh biên** do có giá trị âm, nguy cơ triệt tiêu khi cộng đại số và biên còn dày; cần lấy độ lớn $G = |I_x|+|I_y|$ (hoặc $\\sqrt{I_x^2+I_y^2}$), phân ngưỡng và làm mảnh.',
                    'blocks': [mat_block(Ix6, 'Iₓ = I ⊗ Hₓ'), mat_block(Iy6, 'Iᵧ = I ⊗ Hᵧ'), mat_block(H6, 'H = Iₓ + Iᵧ')],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Phân ngưỡng I₂ (I > 5) và mã hóa – giải mã LZW theo khối 1×3',
                'parts': [
                    {
                        'heading': 'a) Ảnh nhị phân I₂ sau phân ngưỡng I(i,j) > 5',
                        'blocks': [mat_block(I6_bin, 'Ảnh nhị phân I₂ (6×6)')],
                    },
                    {
                        'heading': 'b) Mã hóa và giải mã LZW theo khối 1×3 (12 khối)',
                        'text': f'Chuỗi 12 khối ngang $1\\times 3$: `{", ".join(syms_d6)}`.\n**Dãy mã LZW:** `{", ".join(str(c) for c in codes_d6)}`.',
                        'blocks': [
                            {
                                'type': 'table',
                                'caption': 'Bảng mã hóa LZW (từ điển gốc 0..7, thêm mới từ 8)',
                                'headers': ['Bước', 'w', 'k', 'Mã xuất', 'Thêm từ điển'],
                                'rows': [[str(i+1), w.replace('|',' '), k, oc, ad.replace('|',' ')] for i,(w,k,oc,ad) in enumerate(enc_d6)],
                            },
                            {
                                'type': 'table',
                                'caption': 'Bảng giải mã LZW khôi phục nguyên vẹn 12 khối của I₂',
                                'headers': ['Bước', 'Mã đọc', 'Chuỗi giải mã', 'Thêm từ điển'],
                                'rows': [[str(i+1), c, ent.replace('|',' '), ad.replace('|',' ')] for i,(c,ent,ad) in enumerate(dec_d6)],
                            },
                        ],
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 07: HK1 2023–2024 (Đề số 2, B20) ====================
    img_d7 = [
        copy_orig('8a8c35cb-c7b5-4e91-b42f-f053f3339304.jpg', 'de-07-p1.jpg'),
        copy_orig('54072d62-8c7f-4847-8da2-af6270c5cdf2.jpg', 'de-07-p2.jpg'),
    ]
    I7_c3 = np.array([
        [1,2,1,3,2,1],
        [4,4,3,2,4,0],
        [6,9,2,3,2,1],
        [6,2,0,5,3,2],
        [3,4,1,5,1,5],
        [5,6,8,9,3,6],
    ])
    h7 = [int(np.sum(I7_c3 == g)) for g in range(10)]
    I7_p = np.abs(3 * I7_c3 - 6)
    vals7_p = sorted(set(int(v) for v in I7_p.flatten()))
    h7_p = [(v, int(np.sum(I7_p == v))) for v in vals7_p]

    I7_c4 = np.array([
        [2,2,2,2,2,2,2],
        [2,2,2,2,2,2,2],
        [2,2,15,15,15,2,2],
        [2,2,18,17,16,2,2],
        [2,2,15,19,15,2,2],
        [2,2,2,2,2,2,2],
        [2,2,2,2,2,2,2],
    ])
    Ix7 = conv2d_zero(I7_c4, Hx6)
    Iy7 = conv2d_zero(I7_c4, Hy6)
    I7_1 = Ix7 + Iy7
    Hz7 = np.array([[0,-1,0],[-1,4,-1],[0,-1,0]])
    I7_2 = conv2d_zero(I7_c4, Hz7)

    exams.append({
        'id': 'de-07',
        'number': 7,
        'title': 'Đề 07 — HK1 2023–2024 (Đề số 2 · B20)',
        'term': 'Học kỳ I, Năm học 2023 – 2024',
        'duration': '90 phút',
        'summary': 'Biên & nhiễu · Thuật toán ISODATA · Biểu đồ tần suất I\'=|3I-6δ| · Nhân chập Sobel I₁ & Laplacian I₂ (7×7)',
        'origImages': img_d7,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Khái niệm biên, nhiễu và cách phân biệt',
                'parts': [{
                    'heading': 'Biên, nhiễu và dấu hiệu phân biệt',
                    'text': (
                        '• **Biên:** Tập hợp các điểm ảnh nơi mức xám thay đổi đột ngột, đánh dấu ranh giới giữa hai vùng đồng nhất khác nhau.\n'
                        '• **Nhiễu:** Sai lệch ngẫu nhiên của giá trị điểm ảnh so với tín hiệu thực do cảm biến hoặc truyền dẫn.\n'
                        '• **Phân biệt:** Biên có cấu trúc liên tục kéo dài thành đường/chu vi theo một hướng xác định; nhiễu thường cô lập, phân bố ngẫu nhiên, không tạo nét liên kết và giảm mạnh sau khi lọc làm trơn.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Thuật toán lặp ISODATA tìm ngưỡng toàn cục',
                'parts': [{
                    'heading': 'Các bước thuật toán ISODATA',
                    'text': (
                        '1. Chọn ngưỡng khởi tạo $T_0$ (thường lấy trung bình mức xám toàn ảnh hoặc trung điểm $(g_{\\min}+g_{\\max})/2$).\n'
                        '2. Phân ảnh thành hai nhóm theo ngưỡng $T_k$: $G_1 = \\{g \\le T_k\\}$ và $G_2 = \\{g > T_k\\}$.\n'
                        '3. Tính mức xám trung bình $\\mu_1$ của $G_1$ và $\\mu_2$ của $G_2$.\n'
                        '4. Cập nhật ngưỡng mới: $T_{k+1} = \\frac{\\mu_1 + \\mu_2}{2}$.\n'
                        '5. Lặp lại bước 2–4 cho đến khi hội tụ $|T_{k+1} - T_k| \\le \\varepsilon$ (hoặc $T_{k+1} = T_k$).'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Biểu đồ tần suất h(g) và h\'(g) với I\' = |3I - 6δ|',
                'parts': [{
                    'heading': 'a) & b) Biểu đồ tần suất h(g) của I và h\'(s) của I\' = |3I - 6δ|',
                    'text': 'Ánh xạ $s = |3g - 6|$: $0\\to 6$, $1\\to 3$, $2\\to 0$, $3\\to 3$, $4\\to 6$, $5\\to 9$, $6\\to 12$, $7\\to 15$, $8\\to 18$, $9\\to 21$. Cộng dồn các mức cùng $s$ (ví dụ $s=3 \\leftarrow g\\in\\{1,3\\}$; $s=6 \\leftarrow g\\in\\{0,4\\}$):',
                    'blocks': [
                        {
                            'type': 'table',
                            'caption': 'Biểu đồ tần suất h(g) của ảnh I (N = 36)',
                            'headers': ['g'] + [str(g) for g in range(10)],
                            'rows': [['h(g)'] + [str(c) for c in h7]],
                        },
                        {
                            'type': 'table',
                            'caption': 'Biểu đồ tần suất h\'(s) của ảnh I\' = |3I - 6δ| (chỉ liệt kê mức có tần suất > 0)',
                            'headers': ['s'] + [str(v) for v, _ in h7_p],
                            'rows': [['h\'(s)'] + [str(c) for _, c in h7_p]],
                        },
                        mat_block(I7_p, 'Ảnh kết quả I\' = |3I - 6δ|'),
                    ],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Nhân chập ảnh I (7×7) với Sobel (Hₓ, Hᵧ) và Laplacian (H_z)',
                'parts': [
                    {
                        'heading': 'a) Tính Iₓ, Iᵧ và I₁ = Iₓ + Iᵧ (đặt tâm, đệm biên 0)',
                        'blocks': [mat_block(Ix7, 'Iₓ = I ⊗ Hₓ'), mat_block(Iy7, 'Iᵧ = I ⊗ Hᵧ'), mat_block(I7_1, 'I₁ = Iₓ + Iᵧ')],
                    },
                    {
                        'heading': 'b) Tính I₂ = I ⊗ H_z (mặt nạ Laplacian 4-lân cận)',
                        'blocks': [mat_block(I7_2, 'I₂ = I ⊗ H_z')],
                    },
                    {
                        'heading': 'c) Ý nghĩa của I₁ và I₂',
                        'text': (
                            '• **$I_1 = I_x + I_y$ (Gradient bậc 1 — Sobel):** Phát hiện hướng và tốc độ thay đổi mức xám theo hai phương dọc–ngang quanh vùng vật thể sáng $3\\times 3$ ở giữa ảnh (tại vùng nền đồng nhất bằng 2 đáp ứng bằng 0; biên ảnh có giá trị khác 0 do đệm biên 0). Tuy nhiên để làm ảnh biên chuẩn cần dùng $|I_x|+|I_y|$ thay vì tổng đại số.\n'
                            '• **$I_2 = I \\otimes H_z$ (Đạo hàm bậc 2 — Laplacian):** Nhạy đẳng hướng theo mọi phương, làm nổi bật rất mạnh đường viền chuyển tiếp (đổi dấu qua 0 — zero-crossing — giữa mặt trong dương và mặt ngoài âm của khối vuông $3\\times 3$) cũng như điểm cực đại cục bộ `19`, nhưng nhạy nhiễu hơn đạo hàm bậc 1.'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 08: HK1 2023–2024 (Đề số 5, B20) ====================
    img_d8 = [
        copy_orig('4ef5e00f-82b1-4543-9675-9b888438e47f.jpg', 'de-08-p1.jpg'),
        copy_orig('e8d5faca-ec51-4138-961e-1920152110ed.jpg', 'de-08-p2.jpg'),
    ]
    # 30 blocks of 2x2 read from the 6x20 grid in 4ef5e00f...jpg
    blocks_d8 = [
        '0000','1001','1111','1111','1100','1010','1111','1110','1010','1111',
        '1001','1001','1110','1100','1010','0101','1110','0011','1111','0000',
        '1111','1111','1111','1110','1111','1001','0011','1001','0000','0000',
    ]
    freq_d8, huff_d8, bits_d8 = huffman_encode(blocks_d8)
    h_d8 = [20, 40, 30, 50, 70, 60, 120, 250, 100, 20]
    iso_d8 = isodata_from_hist(h_d8, t0=4.5)
    N_o8, mu_o8, rows_o8, best_t_o8, best_s2_o8 = otsu_from_hist(h_d8)

    exams.append({
        'id': 'de-08',
        'number': 8,
        'title': 'Đề 08 — HK1 2023–2024 (Đề số 5 · B20)',
        'term': 'Học kỳ I, Năm học 2023 – 2024',
        'duration': '90 phút',
        'summary': 'Nhận dạng/phân loại ảnh · Cây tứ phân · Huffman khối 2×2 (30 khối) · Tìm ngưỡng ISODATA & Otsu',
        'origImages': img_d8,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Khái niệm nhận dạng/phân loại ảnh và ứng dụng',
                'parts': [{
                    'heading': 'Khái niệm và các ứng dụng điển hình',
                    'text': (
                        '• **Khái niệm:** Nhận dạng/phân loại ảnh là quá trình trích chọn đặc trưng từ ảnh (hoặc đối tượng đã phân vùng) rồi gán nhãn cho đối tượng vào một trong các lớp đã biết trước (hoặc nhóm tương đồng).\n'
                        '• **Ứng dụng điển hình:** Nhận dạng chữ viết/biển số xe (OCR), nhận diện khuôn mặt & vân tay, chẩn đoán ảnh y tế (X-quang, MRI), kiểm tra lỗi sản phẩm công nghiệp (AOI), xe tự hành phát hiện biển báo và người đi bộ.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Thuật toán phân vùng cây tứ phân & ví dụ minh họa',
                'parts': [{
                    'heading': 'Thuật toán và ví dụ minh họa ảnh 4×4',
                    'text': (
                        '• **Thuật toán:** Bắt đầu từ toàn ảnh làm nút gốc. Kiểm tra tiêu chuẩn đồng nhất $P(R)$ (ví dụ $\\max(R) - \\min(R) \\le 1$). Nếu không thỏa, chia $R$ thành 4 góc phần tư (NW, NE, SW, SE) làm 4 nút con và lặp đệ quy tới khi mọi vùng lá đồng nhất hoặc kích thước $1\\times 1$. Sau đó gộp các vùng kề nhau cùng đồng nhất.\n'
                        '• **Ví dụ minh họa:** Xét ảnh $4\\times 4$ gồm 3 góc phần tư (NW, SW, SE) toàn mức `1` và góc NE chứa `[[1, 9], [9, 9]]`. Gốc không đồng nhất → chia 4 vùng $2\\times 2$: NW, SW, SE đồng nhất (dừng); riêng NE không đồng nhất → chia tiếp thành 4 pixel $1\\times 1$ (đồng nhất, dừng). Cuối cùng hợp các vùng giá trị `1` kề nhau.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Mã hóa Huffman ảnh nhị phân chia khối 2×2 (30 khối)',
                'parts': [{
                    'heading': 'Bảng tần suất và từ mã Huffman (quy ước đọc khối 2×2 theo hàng: trái-trên, phải-trên, trái-dưới, phải-dưới)',
                    'text': f'Tổng cộng có $3 \\times 10 = 30$ khối $2\\times 2$ thuộc {len(freq_d8)} ký hiệu phân biệt. Tổng số bit sau nén: $n_2 = {bits_d8}\\text{{ bit}}$ (so với ảnh gốc $30 \\times 4 = 120\\text{{ bit}}$ nhị phân, độ dài trung bình $L = {bits_d8/30:.3f}\\text{{ bit/khối}}$).',
                    'blocks': [{
                        'type': 'table',
                        'caption': 'Bảng tần suất và bộ từ mã Huffman cho 30 khối 2×2',
                        'headers': ['Khối 2×2', 'Tần suất', 'Từ mã Huffman', 'Độ dài (bit)', 'Tổng bit'],
                        'rows': [[s, str(freq_d8[s]), huff_d8[s], str(len(huff_d8[s])), str(freq_d8[s]*len(huff_d8[s]))] for s in sorted(freq_d8, key=lambda x: (-freq_d8[x], x))],
                    }],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Tìm ngưỡng bằng ISODATA và Otsu từ biểu đồ tần suất (N = 760)',
                'parts': [
                    {
                        'heading': 'a) Thuật toán lặp ISODATA (khởi tạo T₀ = (0 + 9)/2 = 4,5)',
                        'text': f'Lặp cập nhật $T_{{k+1}} = (\\mu_1 + \\mu_2)/2$ cho đến khi hội tụ tại $T^* \\approx {iso_d8[-1][4]:.4f}$ (chọn ngưỡng nguyên $T = {int(iso_d8[-1][4])}$, tức nhóm 1: $\\{{0..{int(iso_d8[-1][4])}\\}}$, nhóm 2: $\\{{{int(iso_d8[-1][4])+1}..9\\}}$):',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Các bước lặp ISODATA',
                            'headers': ['Vòng $k$', '$T_k$', '$\\mu_1\\;(g \\le T_k)$', '$\\mu_2\\;(g > T_k)$', '$T_{k+1} = (\\mu_1+\\mu_2)/2$'],
                            'rows': [[str(k), f'{tk:.4f}', f'{m1:.4f}', f'{m2:.4f}', f'{tn:.4f}'] for k, tk, m1, m2, tn in iso_d8],
                        }],
                    },
                    {
                        'heading': 'b) Thuật toán Otsu ($N = 760,\\; \\mu_T = 5{,}8684$)',
                        'blocks': [{
                            'type': 'table',
                            'caption': 'Bảng tính phương sai giữa hai lớp theo Otsu',
                            'headers': ['$t$', '$w_0(t)$', '$w_1(t)$', '$\\mu_0(t)$', '$\\mu_1(t)$', '$\\sigma_B^2(t)$'],
                            'rows': [[str(t), f'{w0:.4f}', f'{w1:.4f}', f'{m0:.4f}', f'{m1:.4f}', f'{s2:.4f}'] for t, w0, w1, m0, m1, s2 in rows_o8],
                        }],
                        'formula': rf't_{{\text{{Otsu}}}}^* = {best_t_o8[0]} \quad (\sigma_{{B,\max}}^2 \approx {best_s2_o8:.4f})',
                    },
                    {
                        'heading': 'c) Đánh giá các ngưỡng tìm được',
                        'text': (
                            f'• Biểu đồ tần suất có 2 đỉnh rõ rệt: cụm tối quanh $g=4$ ($h=70$) và cụm sáng áp đảo quanh $g=7$ ($h=250$), ngăn cách bởi thung lũng nông tại $g=5$ ($h=60$).\n'
                            f'• Cả ISODATA ($T \\approx {iso_d8[-1][4]:.2f} \\Rightarrow$ tách tại mức `4`) và Otsu ($t^* = {best_t_o8[0]}$) đều hội tụ về cùng ngưỡng nguyên tối ưu $t^* = {best_t_o8[0]}$, tách gọn cụm sáng mạnh $\\{{{best_t_o8[0]+1}..9\\}}$ khỏi cụm tối $\\{{0..{best_t_o8[0]}\\}}$ ngay tại vùng chuyển tiếp giữa hai đỉnh.'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 09: HK1 2023–2024 (Đề số 6, B20) ====================
    img_d9 = [
        copy_orig('8ab7024b-8895-49f6-bf80-b3ef2c311c6e.jpg', 'de-09-p1.jpg'),
        copy_orig('520664e3-f0ed-47b3-ae2a-6d2442354de3.jpg', 'de-09-p2.jpg'),
    ]
    X9 = np.array([
        [1,1,1,0,0,1,0,1],
        [1,1,0,0,0,1,1,0],
        [0,1,1,0,1,1,1,1],
        [1,1,0,1,1,1,1,1],
        [1,0,1,1,1,1,0,0],
        [1,0,0,1,0,1,1,1],
        [1,0,1,1,1,0,1,0],
        [0,0,0,0,1,1,1,0],
    ])
    B9 = np.array([[1,0,0],[0,1,0],[1,0,0]])
    X9_erode = morph_erode(X9, B9)
    X9_dilate_std = morph_dilate(X9, B9, reflect=True)
    X9_dilate_hit = morph_dilate(X9, B9, reflect=False)

    I9_lzw = np.array([
        [0,0,0,0,1,1,0,0],
        [1,1,1,0,0,1,1,1],
        [1,1,0,0,1,1,0,1],
        [0,1,1,1,1,0,1,0],
    ])
    syms_d9 = []
    for r in range(4):
        for bc in range(0, 8, 2):
            syms_d9.append(f'{I9_lzw[r, bc]}{I9_lzw[r, bc+1]}')
    base9 = {'00': 0, '01': 1, '10': 2, '11': 3}
    codes_d9, enc_d9, dec_d9 = lzw_encode_decode(syms_d9, base9)

    exams.append({
        'id': 'de-09',
        'number': 9,
        'title': 'Đề 09 — HK1 2023–2024 (Đề số 6 · B20)',
        'term': 'Học kỳ I, Năm học 2023 – 2024',
        'duration': '90 phút',
        'summary': 'Lọc trung vị · Nén & giải nén Huffman · Co & Giãn SE bất đối xứng (8×8) · Mã hóa & giải mã LZW khối 1×2',
        'origImages': img_d9,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Nguyên lý lọc trung vị và ví dụ minh họa',
                'parts': [{
                    'heading': 'Nguyên lý hoạt động và ví dụ 3×3',
                    'text': (
                        '• **Nguyên lý:** Tại mỗi điểm ảnh $(x,y)$, lấy toàn bộ mức xám trong cửa sổ lân cận (ví dụ $3\\times 3$ gồm 9 giá trị), sắp xếp tăng dần rồi chọn **giá trị đứng giữa (trung vị)** thay cho điểm tâm. Lọc trung vị là lọc phi tuyến, khử cực tốt **nhiễu muối tiêu (nhiễu xung)** mà vẫn giữ sắc nét biên ảnh.\n'
                        '• **Ví dụ:** Cửa sổ $3\\times 3$ có giá trị `[10, 12, 11, 12, 255, 11, 10, 12, 13]` (điểm tâm `255` là nhiễu muối). Sắp xếp: `10, 10, 11, 11, 12, 12, 12, 13, 255` → trung vị là **12** (loại bỏ hoàn toàn điểm nhiễu `255`).'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Nén ảnh là gì? Quy trình mã hóa và giải nén Huffman',
                'parts': [{
                    'heading': 'Khái niệm, thuật toán mã hóa – giải nén & ví dụ',
                    'text': (
                        '• **Nén ảnh:** Quá trình giảm số bit cần thiết để lưu trữ/truyền tải ảnh bằng cách loại bỏ dư thừa mã hóa, dư thừa không gian và dư thừa thị giác.\n'
                        '• **Mã hóa Huffman:** (1) Thống kê xác suất/tần suất từng ký hiệu; (2) Gộp lặp 2 nút có tần suất nhỏ nhất thành nút cha cho tới khi còn 1 cây duy nhất; (3) Gán nhánh `0`/`1` từ gốc xuống lá để thu bộ từ mã tiền tố (ký hiệu xuất hiện nhiều có mã ngắn).\n'
                        '• **Giải nén Huffman:** Đọc luồng bit từ trái sang phải, đi từ gốc cây Huffman (nhánh `0`/`1`), gặp nút lá thì xuất ký hiệu tương ứng và quay lại gốc (giải mã tức thời, không mơ hồ).\n'
                        '• **Ví dụ:** 3 ký hiệu `A(0,6), B(0,3), C(0,1)` → gộp `B+C=0,4`, gộp `A+(BC)=1,0` → mã `A=0, B=10, C=11`. Chuỗi bit `01011` giải mã ngay ra `ABC`.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Co (X₁) và Giãn (X₂) ảnh X (8×8) với SE bất đối xứng B',
                'parts': [{
                    'heading': 'Phép co X₁ = X ⊖ B và phép giãn X₂ = X ⊕ B',
                    'text': 'Vì $B = [[1,0,0],[0,1,0],[1,0,0]]$ **không đối xứng tâm**, các điểm `1` của $B$ nằm tại $(-1,-1), (0,0), (+1,-1)$. Khi co ($X \\ominus B$), kiểm tra fit trực tiếp $B$ tại $(r,c)$. Khi giãn chuẩn ($X \\oplus B = \\{z \\mid (\\hat{B})_z \\cap X \\ne \\emptyset\\}$), dùng phản xạ tâm $\\hat{B} = [[0,0,1],[0,1,0],[0,0,1]]$ (ghi kèm $X_{2,\\text{hit}}$ nếu giáo trình dùng quy ước dò hit trực tiếp không lật $B$).',
                    'blocks': [
                        mat_block(X9_erode, 'Ảnh co X₁ = X ⊖ B'),
                        mat_block(X9_dilate_std, 'Ảnh giãn chuẩn X₂ = X ⊕ B (dùng B̂)'),
                        mat_block(X9_dilate_hit, 'Tham chiếu giãn kiểu hit trực tiếp (không lật B)'),
                    ],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Mã hóa và giải mã LZW ảnh I (4×8) theo khối 1×2',
                'parts': [
                    {
                        'heading': 'a) Mã hóa và giải mã LZW (16 khối 1×2, từ điển gốc 00→0 .. 11→3)',
                        'text': f'Chuỗi 16 khối $1\\times 2$: `{", ".join(syms_d9)}`.\n**Dãy mã đầu ra:** `{", ".join(str(c) for c in codes_d9)}` (gồm {len(codes_d9)} mã).',
                        'blocks': [
                            {
                                'type': 'table',
                                'caption': 'Bảng mã hóa LZW (thêm mới từ mã 4)',
                                'headers': ['Bước', 'w', 'k', 'Mã xuất', 'Thêm từ điển'],
                                'rows': [[str(i+1), w.replace('|',' '), k, oc, ad.replace('|',' ')] for i,(w,k,oc,ad) in enumerate(enc_d9)],
                            },
                            {
                                'type': 'table',
                                'caption': 'Bảng giải mã LZW khôi phục nguyên vẹn 16 khối của I',
                                'headers': ['Bước', 'Mã đọc', 'Chuỗi giải mã', 'Thêm từ điển'],
                                'rows': [[str(i+1), c, ent.replace('|',' '), ad.replace('|',' ')] for i,(c,ent,ad) in enumerate(dec_d9)],
                            },
                        ],
                    },
                    {
                        'heading': 'b) Ý tưởng, hạn chế và cách khắc phục LZW',
                        'text': 'LZW xây dựng từ điển động các mẫu lặp lại mà không cần biết trước tần suất và không cần gửi kèm bảng mã. Hạn chế chính là từ điển tăng kích thước nhanh khi nén dữ liệu lớn và ngoại lệ giải mã `KwKwK`; khắc phục bằng giới hạn/xóa từ điển khi đầy (hoặc LRU) và quy ước `entry = w + first(w)` khi gặp mã chưa có.',
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 10: HK1 2025–2026 (Đề số 3, B22DCCN/B22DCDT) ====================
    img_d10 = [
        copy_orig(os.path.join('2025-2026', 'Đề 03.jpg'), 'de-10-p1.jpg'),
        copy_orig(os.path.join('2025-2026', 'Đề 03.2.jpg'), 'de-10-p2.jpg'),
    ]
    I10_huff_mat = np.array([
        [0,0, 0,1, 1,0, 0,0, 1,0, 1,0, 1,1, 0,0, 1,0, 1,0],
        [1,1, 0,1, 1,0, 1,1, 1,0, 1,0, 1,1, 0,0, 1,0, 1,0],
        [0,1, 1,1, 1,1, 0,0, 1,1, 0,0, 1,1, 1,1, 0,0, 1,1],
        [0,1, 1,1, 0,0, 0,0, 1,1, 1,1, 1,1, 0,0, 1,1, 0,0],
        [1,1, 1,1, 1,1, 0,0, 0,0, 1,1, 1,1, 1,1, 0,0, 0,0],
        [0,0, 0,0, 0,0, 1,1, 1,1, 0,0, 1,1, 1,1, 1,1, 1,1],
    ])
    blocks_d10 = []
    for br in range(0, 6, 2):
        for bc in range(0, 20, 2):
            blocks_d10.append(
                f'{I10_huff_mat[br, bc]}{I10_huff_mat[br, bc+1]}{I10_huff_mat[br+1, bc]}{I10_huff_mat[br+1, bc+1]}'
            )
    freq_d10, huff_d10, bits_d10 = huffman_encode(blocks_d10)

    I10_c4 = np.array([
        [10,10,10,10,10,10,10,10],
        [10,10,10,10,10,10,10,10],
        [10,10,60,60,60,10,10,10],
        [10,10,60,80,80,60,60,10],
        [10,10,60,60,60,60,60,10],
        [10,10,10,10,10,10,10,10],
    ])
    Gx10 = np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
    Gy10 = np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
    Ix10 = conv2d_zero(I10_c4, Gx10)
    Iy10 = conv2d_zero(I10_c4, Gy10)
    Ig10_l1 = np.abs(Ix10) + np.abs(Iy10)
    Ig10_l2 = np.round(np.sqrt(Ix10.astype(float)**2 + Iy10.astype(float)**2), 1)

    exams.append({
        'id': 'de-10',
        'number': 10,
        'title': 'Đề 10 — HK1 2025–2026 (Đề số 3 · B22)',
        'term': 'Học kỳ I, Năm học 2025 – 2026',
        'duration': '90 phút',
        'summary': 'Đạo đức AI nhận diện khuôn mặt (CLO2) · Đạo hàm & mặt nạ (-1 1) · Huffman khối 2×2 (30 khối) · Sobel Gₓ, Gᵧ & I_G (6×8)',
        'origImages': img_d10,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Đạo đức khi dùng AI suy đoán giới tính, cảm xúc, thu nhập từ khuôn mặt (CLO2)',
                'parts': [{
                    'heading': 'Đánh giá và phân tích theo các khía cạnh đạo đức AI',
                    'text': (
                        '• **Quan điểm chung:** Việc dùng mô hình AI suy đoán giới tính, cảm xúc hay đặc biệt là **thu nhập** từ khuôn mặt là **không phù hợp về mặt đạo đức** (tiềm ẩn rủi ro xã hội nghiêm trọng), không nên triển khai cho các quyết định ảnh hưởng quyền lợi con người.\n'
                        '• **Thiếu cơ sở khoa học:** Thu nhập và trạng thái tâm lý bên trong không có mối liên hệ nhân quả trực tiếp, phổ quát với đặc điểm khuôn mặt; biểu cảm còn phụ thuộc mạnh vào văn hóa, ngữ cảnh và tình huống (dễ rơi vào ngụy khoa học).\n'
                        '• **Thiên lệch và phân biệt đối xử (Bias):** Dữ liệu huấn luyện mất cân bằng theo giới tính, màu da, độ tuổi dễ tạo dự đoán sai lệch, củng cố định kiến xã hội và gây bất công trong tuyển dụng, tín dụng, bảo hiểm.\n'
                        '• **Quyền riêng tư & sự đồng ý (Privacy & Consent):** Phân tích khuôn mặt là thu thập dữ liệu sinh trắc học nhạy cảm; nếu tự động gán nhãn mà không có sự đồng ý minh bạch của cá nhân là xâm phạm quyền riêng tư và quyền tự quyết.\n'
                        '• **Minh bạch & trách nhiệm giải trình:** Mô hình "hộp đen" khó giải thích căn cứ dự đoán; khi xảy ra sai sót khó quy trách nhiệm. Chỉ nên hạn chế trong nghiên cứu khoa học có đồng ý rõ ràng và đánh giá tác động đạo đức.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Nguyên lý phát hiện biên bằng đạo hàm & ý nghĩa ma trận (-1  1)',
                'parts': [{
                    'heading': 'Nguyên lý đạo hàm và ý nghĩa mặt nạ [-1  1]',
                    'text': (
                        '• **Nguyên lý phát hiện biên bằng đạo hàm:** Biên là ranh giới giữa hai vùng có mức xám thay đổi đột ngột. Khi lấy đạo hàm mức xám theo không gian, tại vùng đồng nhất đạo hàm xấp xỉ $0$, còn tại điểm biên **độ lớn đạo hàm bậc nhất (Gradient) đạt cực đại cục bộ** và **đạo hàm bậc hai (Laplacian) đổi dấu qua 0 (zero-crossing)**.\n'
                        '• **Ý nghĩa của ma trận** $[-1 \\quad 1]$**:** Đây là mặt nạ sai phân bậc nhất theo phương ngang (trục $x$), tính hiệu mức xám giữa hai điểm ảnh kề nhau theo hàng: $I_x(r,c) = I(r, c+1) - I(r, c)$ (hoặc $I(r,c) - I(r,c-1)$ tùy gốc đặt tâm).\n'
                        '• **Tác dụng:** Phát hiện các **biên dọc** (biến thiên cường độ sáng theo chiều ngang). Giá trị bằng $0$ tại vùng phẳng; độ lớn $|I_x|$ càng lớn biên càng sắc; dấu dương ($>0$) báo chuyển từ tối sang sáng và dấu âm ($<0$) báo chuyển từ sáng sang tối.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Mã hóa Huffman ảnh nhị phân chia khối 2×2 (6×20 = 30 khối)',
                'parts': [{
                    'heading': 'Bảng tần suất và bộ từ mã Huffman (quy ước đọc từng khối 2×2 theo hàng: trái-trên, phải-trên, trái-dưới, phải-dưới)',
                    'text': f'Tổng cộng có $3 \\times 10 = 30$ khối $2\\times 2$ thuộc {len(freq_d10)} ký hiệu phân biệt. Tổng số bit sau nén: $n_2 = {bits_d10}\\text{{ bit}}$ (so với ảnh gốc nhị phân $30 \\times 4 = 120\\text{{ bit}}$, độ dài trung bình $L = {bits_d10/30:.3f}\\text{{ bit/khối}}$, tỷ số nén $C_R = 120/{bits_d10} \\approx {120/bits_d10:.2f}$).',
                    'blocks': [{
                        'type': 'table',
                        'caption': 'Bảng tần suất và từ mã Huffman cho 30 khối 2×2',
                        'headers': ['Khối 2×2', 'Tần suất', 'Từ mã Huffman', 'Độ dài (bit)', 'Tổng bit'],
                        'rows': [[s, str(freq_d10[s]), huff_d10[s], str(len(huff_d10[s])), str(freq_d10[s]*len(huff_d10[s]))] for s in sorted(freq_d10, key=lambda x: (-freq_d10[x], x))],
                    }],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Nhân chập Sobel (Gₓ, Gᵧ) trên ảnh I (6×8, đệm biên 0) và tính I_G',
                'parts': [
                    {
                        'heading': 'a) Tính Iₓ = I ⊗ Gₓ và Iᵧ = I ⊗ Gᵧ (đặt tâm, đệm biên 0)',
                        'blocks': [mat_block(Ix10, 'Iₓ = I ⊗ Gₓ'), mat_block(Iy10, 'Iᵧ = I ⊗ Gᵧ')],
                    },
                    {
                        'heading': 'b) Tính độ lớn gradient I_G và ứng dụng phát hiện biên trên ảnh I',
                        'text': (
                            'Kết hợp hai thành phần đạo hàm bằng xấp xỉ chuẩn $L_1$: $I_G = |I_x| + |I_y|$ (hoặc chuẩn Euclid $I_{G,2} = \\sqrt{I_x^2 + I_y^2}$).\n'
                            '• **Sử dụng $I_G$ phát hiện biên:** Đặt một ngưỡng $T$ phù hợp (ví dụ $T = 100$ sau khi bỏ viền ngoài cùng do đệm `0` gây đáp ứng giả `30`–`40`). Các điểm có $I_G(r,c) \\ge T$ được gán là điểm biên (`1`), còn lại là nền (`0`), tách rõ đường viền bao quanh vật thể sáng mức `60`–`80` ở giữa ảnh (các ô nền `10` có $I_G = 0$). Để biên sắc mảnh 1 pixel cần thêm bước làm mảnh (NMS) và liên kết biên.'
                        ),
                        'blocks': [
                            mat_block(Ig10_l1, 'I_G = |Iₓ| + |Iᵧ|'),
                            mat_block(Ig10_l2, 'Tham chiếu I_G = √(Iₓ² + Iᵧ²)'),
                        ],
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 11: HK1 2025–2026 (Đề số 4, B22DCCN/B22DCDT) ====================
    img_d11 = [
        copy_orig(os.path.join('2025-2026', 'Đề 04.jpg'), 'de-11-p1.jpg'),
        copy_orig(os.path.join('2025-2026', 'Đề 04.2.jpg'), 'de-11-p2.jpg'),
    ]
    I11_c3 = np.array([
        [10,12,250,15,18,20,200,22,25,28],
        [11,13,14,16,19,255,21,23,26,29],
        [12,14,16,18,220,20,23,25,28,30],
        [13,15,18,200,20,22,24,27,29,31],
        [14,17,19,21,23,25,180,28,30,32],
        [15,18,20,22,24,26,28,200,31,33],
        [16,19,21,23,25,27,29,31,220,34],
        [17,20,22,24,26,28,30,32,35,37],
    ])
    I11_min = filter_3x3_zero(I11_c3, 'min')
    I11_max = filter_3x3_zero(I11_c3, 'max')

    I11_c4 = np.array([
        [0,0,0,1,1,0,1,1],
        [1,1,0,0,1,1,0,0],
        [0,1,1,1,0,0,0,1],
        [1,0,0,1,1,1,0,0],
    ])
    syms_d11 = []
    for r in range(4):
        for bc in range(0, 8, 2):
            syms_d11.append(f'{I11_c4[r, bc]}{I11_c4[r, bc+1]}')
    codes_d11, enc_d11, dec_d11 = lzw_encode_decode(syms_d11, base9)

    exams.append({
        'id': 'de-11',
        'number': 11,
        'title': 'Đề 11 — HK1 2025–2026 (Đề số 4 · B22)',
        'term': 'Học kỳ I, Năm học 2025 – 2026',
        'duration': '90 phút',
        'summary': 'Thiên lệch (Bias) nhận diện khuôn mặt (CLO2) · Kỹ thuật nửa cường độ (Halftone) · Lọc Min & Max 3×3 (8×10) · Mã hóa & giải mã LZW khối 1×2',
        'origImages': img_d11,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Vấn đề thiên lệch (bias) trong hệ thống nhận diện hình ảnh & khuôn mặt (CLO2)',
                'parts': [{
                    'heading': 'Nguồn gốc, tác hại và hướng giảm thiểu thiên lệch (bias)',
                    'text': (
                        '• **Nguồn gốc thiên lệch:** Tập dữ liệu huấn luyện mất cân bằng về nhân khẩu học (thiếu mẫu ở một số màu da, giới tính, nhóm tuổi hoặc người khuyết tật); điều kiện thu thập/chiếu sáng không đồng đều; định kiến chủ quan trong khâu gắn nhãn.\n'
                        '• **Biểu hiện & tác hại:** Độ chính xác chênh lệch lớn giữa các nhóm người (tỷ lệ dương tính giả — nhận nhầm người — hoặc âm tính giả cao hơn hẳn ở nhóm thiểu số), dẫn tới hệ quả nghiêm trọng như bắt nhầm người trong giám sát an ninh, từ chối xác thực bất công trong dịch vụ ngân hàng/y tế và làm sâu sắc thêm phân biệt đối xử.\n'
                        '• **Biện pháp khắc phục:** Thu thập dữ liệu đa dạng và cân bằng; đánh giá mô hình phân tầng theo từng nhóm nhân khẩu học (*fairness metrics*); kiểm định độc lập, minh bạch giới hạn hệ thống và duy trì con người kiểm soát quyết định cuối cùng.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Kỹ thuật nửa cường độ (halftone) trong in ấn và ý tưởng cơ bản',
                'parts': [{
                    'heading': 'Lý do sử dụng và nguyên lý hoạt động của halftone',
                    'text': (
                        '• **Lý do dùng trong in ấn:** Máy in đen–trắng (hoặc từng kênh mực in CMYK) chỉ có thể tạo 2 trạng thái tại mỗi điểm in (có mực / không mực), không thể trực tiếp thay đổi 256 mức cường độ xám liên tục trên giấy.\n'
                        '• **Ý tưởng cơ bản:** Khai thác đặc tính **tích phân không gian (làm mờ trung bình)** của hệ thị giác người khi nhìn ở khoảng cách thông thường: biểu diễn các sắc độ xám bằng cách thay đổi **kích thước chấm mực** hoặc **mật độ phân bố các chấm đen–trắng nhỏ** trong từng vùng lân cận (nhiều chấm đen tạo cảm giác vùng tối, ít chấm đen tạo cảm giác vùng sáng). Các cách thực hiện phổ biến gồm tạo mẫu chấm (*patterning / dithering*) và **khuếch tán lỗi** (*error diffusion*).'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Áp dụng bộ lọc Min và Max kích thước 3×3 cho ảnh I (8×10, đệm biên 0)',
                'parts': [{
                    'heading': 'Kết quả bộ lọc Min và bộ lọc Max (viền ngoài đệm pixel 0)',
                    'text': 'Tại mỗi pixel $(r,c)$, xét cửa sổ $3\\times 3$ lân cận (các ô vượt khỏi biên ảnh lấy giá trị `0`). Do đệm biên `0`, toàn bộ viền ngoài cùng của ảnh sau lọc **Min** bằng `0`; lọc **Min** khử triệt để các điểm nhiễu muối sáng cực đại (`180`–`255`), trong khi lọc **Max** lại làm lan rộng mỗi điểm nhiễu sáng thành khối $3\\times 3$.',
                    'blocks': [
                        mat_block(I11_min, 'Kết quả bộ lọc Min 3×3 (đệm biên 0)'),
                        mat_block(I11_max, 'Kết quả bộ lọc Max 3×3 (đệm biên 0)'),
                    ],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Mã hóa – giải mã LZW ảnh I (4×8) theo khối 1×2 & tính chất từ điển',
                'parts': [
                    {
                        'heading': 'a) Mã hóa và giải mã LZW (16 khối 1×2, từ điển gốc 00→0 .. 11→3, thêm từ 4)',
                        'text': f'Chuỗi 16 khối $1\\times 2$: `{", ".join(syms_d11)}`.\n**Dãy mã LZW đầu ra:** `{", ".join(str(c) for c in codes_d11)}` (gồm {len(codes_d11)} mã).',
                        'blocks': [
                            {
                                'type': 'table',
                                'caption': 'Bảng mã hóa LZW (từ điển gốc 0..3, thêm mới từ 4)',
                                'headers': ['Bước', 'w', 'k', 'Mã xuất', 'Thêm từ điển'],
                                'rows': [[str(i+1), w.replace('|',' '), k, oc, ad.replace('|',' ')] for i,(w,k,oc,ad) in enumerate(enc_d11)],
                            },
                            {
                                'type': 'table',
                                'caption': 'Bảng giải mã LZW khôi phục nguyên vẹn 16 khối của ảnh I',
                                'headers': ['Bước', 'Mã đọc', 'Chuỗi giải mã', 'Thêm từ điển'],
                                'rows': [[str(i+1), c, ent.replace('|',' '), ad.replace('|',' ')] for i,(c,ent,ad) in enumerate(dec_d11)],
                            },
                        ],
                    },
                    {
                        'heading': 'b) LZW là nén không tổn thất hay có tổn thất? Vì sao cần giới hạn từ điển?',
                        'text': (
                            '• **Tính chất:** LZW là phương pháp **nén không tổn thất (lossless)** vì quá trình giải mã tái tạo lại chính xác 100% chuỗi dữ liệu gốc mà không mất thông tin.\n'
                            '• **Lý do cần giới hạn kích thước từ điển:** (1) Tránh tiêu tốn quá nhiều bộ nhớ RAM khi nén tệp/ảnh lớn; (2) Mỗi chỉ số từ điển có độ dài bit cố định (ví dụ 12 bit cho tối đa 4096 mục) — nếu từ điển tăng vô hạn, số bit biểu diễn mỗi mã tăng lên làm giảm hiệu quả nén và tăng thời gian tra cứu; (3) Khi đầy, hệ thống có thể đóng băng, xóa/reset từ điển hoặc thay thế mục ít dùng nhất (LRU) để thích nghi với dữ liệu mới.'
                        ),
                    },
                ],
            },
        ],
    })

    # ==================== ĐỀ 12: HK1 2025–2026 (Đề số 5, B22DCCN/B22DCDT — Trang 1) ====================
    img_d12 = [copy_orig(os.path.join('2025-2026', 'Đề 05.jpg'), 'de-12-p1.jpg')]
    I12_c3 = np.array([
        [10,10,30,30,50,50,70,70],
        [10,30,50,70,90,90,110,110],
        [30,50,70,90,110,130,150,150],
        [50,70,90,110,130,150,170,170],
        [70,90,110,130,150,170,190,190],
        [10,30,50,70,90,110,130,150],
    ])
    levels_d12 = sorted(set(int(v) for v in I12_c3.flatten()))
    freq_d12 = [(g, int(np.sum(I12_c3 == g))) for g in levels_d12]
    N_d12 = int(I12_c3.size)
    mu_d12 = float(np.mean(I12_c3))
    iso_d12_mid = isodata_from_freq(freq_d12, t0=(levels_d12[0] + levels_d12[-1]) / 2.0)
    iso_d12_mean = isodata_from_freq(freq_d12, t0=mu_d12)
    T_d12 = iso_d12_mid[-1][4]
    I12_bin = (I12_c3 > T_d12).astype(int)

    exams.append({
        'id': 'de-12',
        'number': 12,
        'title': 'Đề 12 — HK1 2025–2026 (Đề số 5 · B22 · Trang 1)',
        'term': 'Học kỳ I, Năm học 2025 – 2026',
        'duration': '90 phút',
        'summary': 'Image consent vs Legal use (CLO2) · Mã hóa loạt dài RLC · Phân ngưỡng đẳng liệu ISODATA (6×8) · (Nguồn chụp trang 1: Câu 1–3)',
        'origImages': img_d12,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Phân biệt "đồng ý sử dụng hình ảnh" và "sử dụng hình ảnh hợp pháp" (CLO2)',
                'parts': [{
                    'heading': 'Khác biệt giữa Image Consent và Legal Use & lý do cả hai đều quan trọng',
                    'text': (
                        '• **Đồng ý sử dụng hình ảnh (Image Consent — khía cạnh đạo đức & quyền cá nhân):** Là sự chấp thuận rõ ràng, tự nguyện và có hiểu biết (*informed consent*) của người xuất hiện trong ảnh (hoặc chủ thể sở hữu) về mục đích, phạm vi và thời hạn sử dụng ảnh.\n'
                        '• **Sử dụng hình ảnh hợp pháp (Legal Use — khía cạnh pháp lý):** Là việc thu thập, lưu trữ, công bố hoặc huấn luyện mô hình từ ảnh tuân thủ đúng luật định (bản quyền tác giả, điều khoản giấy phép, luật bảo vệ dữ liệu cá nhân, ngoại lệ hợp pháp).\n'
                        '• **Điểm khác biệt cốt lõi:** Hợp pháp không tự động đồng nghĩa với có sự đồng ý (vd ảnh đăng công khai có thể hợp pháp để xem nhưng chưa có *consent* của người trong ảnh để đưa vào tập huấn luyện AI/quảng cáo); ngược lại, có sự đồng ý của người mẫu nhưng dùng ảnh do nhiếp ảnh gia giữ bản quyền mà chưa mua phép vẫn vi phạm pháp luật.\n'
                        '• **Tại sao cả hai đều quan trọng:** Bảo đảm đồng thời cả hai vừa giúp tổ chức tránh rủi ro pháp lý/kiện tụng, vừa tôn trọng quyền riêng tư, nhân phẩm cá nhân và xây dựng niềm tin bền vững của xã hội với hệ thống AI/xử lý ảnh.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Mã hóa loạt dài RLC và trường hợp làm tăng kích thước dữ liệu',
                'parts': [{
                    'heading': 'Khái niệm RLC và tình huống gây phình dữ liệu (CR < 1)',
                    'text': (
                        '• **Khái niệm:** Mã hóa loạt dài (RLC — *Run-Length Coding*) là kỹ thuật nén **không tổn thất** thay mỗi dãy liên tiếp gồm $k$ phần tử giống nhau có giá trị $v$ bằng một cặp `(v, k)` (hoặc `(k, v)`), rất hiệu quả với ảnh có nhiều mảng phẳng đồng màu/nhị phân.\n'
                        '• **Trường hợp làm tăng kích thước dữ liệu:** Khi ảnh có nhiều chi tiết mịn, nhiễu hạt hoặc mức xám thay đổi liên tục giữa các pixel kề nhau khiến độ dài mỗi loạt lặp rất ngắn (chủ yếu $k = 1$). Khi đó mỗi pixel đơn lẻ lại phải tốn thêm bộ đếm độ dài $k$, làm dung lượng mã hóa lớn hơn cả ảnh gốc (có thể gần gấp đôi nếu mọi pixel kề nhau đều khác giá trị).'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Tìm ngưỡng toàn cục ảnh I (6×8) bằng thuật toán đẳng liệu (ISODATA)',
                'parts': [{
                    'heading': 'Lược đồ tần suất h(g), lặp ISODATA và ảnh phân ngưỡng (Lưu ý: ảnh nguồn chỉ chụp trang 1 gồm Câu 1–3, thiếu mặt sau Câu 4)',
                    'text': (
                        f'Tổng số pixel $N = 6 \\times 8 = {N_d12}$, trung bình toàn ảnh $\\mu = {mu_d12:.4f}$. '
                        f'Khởi tạo $T_0 = (g_{{\\min}} + g_{{\\max}})/2 = (10 + 190)/2 = 100$ (nếu khởi tạo bằng $T_0 = \\mu \\approx {mu_d12:.2f}$ cũng hội tụ về cùng ngưỡng $T^* \\approx {iso_d12_mean[-1][4]:.4f}$). '
                        f'Ngưỡng tối ưu tìm được: $T^* \\approx {T_d12:.4f}$ (chọn ngưỡng nguyên $T = {int(T_d12)}$, tách nhóm tối $g \\le {int(T_d12)}$ gồm $\\{{10,30,50,70,90\\}}$ và nhóm sáng $g > {int(T_d12)}$ gồm $\\{{110,130,150,170,190\\}}$).'
                    ),
                    'blocks': [
                        {
                            'type': 'table',
                            'caption': 'Biểu đồ tần suất h(g) của ảnh I (N = 48)',
                            'headers': ['$g$'] + [str(g) for g, _ in freq_d12],
                            'rows': [['$h(g)$'] + [str(c) for _, c in freq_d12]],
                        },
                        {
                            'type': 'table',
                            'caption': 'Quá trình lặp ISODATA (khởi tạo T₀ = 100)',
                            'headers': ['Vòng $k$', '$T_k$', '$\\mu_1\\;(g \\le T_k)$', '$\\mu_2\\;(g > T_k)$', '$T_{k+1} = (\\mu_1+\\mu_2)/2$'],
                            'rows': [[str(k), f'{tk:.4f}', f'{m1:.4f}', f'{m2:.4f}', f'{tn:.4f}'] for k, tk, m1, m2, tn in iso_d12_mid],
                        },
                        mat_block(I12_bin, f'Ảnh nhị phân sau tách ngưỡng T = {int(T_d12)} (1 nếu g > {int(T_d12)}, 0 nếu g ≤ {int(T_d12)})'),
                    ],
                }],
            },
        ],
    })

    # ==================== ĐỀ 13: HK1 2025–2026 (Đề số 6, B22DCCN/B22DCDT) ====================
    img_d13 = [
        copy_orig(os.path.join('2025-2026', 'Đề 06.jpg'), 'de-13-p1.jpg'),
        copy_orig(os.path.join('2025-2026', 'Đề 06.2.jpg'), 'de-13-p2.jpg'),
    ]
    I13_c3 = np.array([
        [12,15,18,20,22,25,28,30,32,35],
        [14,16,19,21,23,26,29,31,34,36],
        [15,18,20,22,25,28,30,33,35,38],
        [17,19,22,24,27,30,32,35,38,40],
        [18,21,24,26,29,32,35,38,40,42],
        [20,23,26,29,32,35,38,40,43,45],
        [22,25,28,31,34,37,40,43,45,47],
        [24,27,30,33,36,39,42,44,47,49],
    ])
    I13_mean = filter_3x3_zero(I13_c3, 'mean')
    I13_med = filter_3x3_zero(I13_c3, 'median')

    X13 = np.array([
        [0,0,1,0,0,0,0,0],
        [0,1,1,1,0,0,0,0],
        [0,0,1,0,0,0,0,0],
        [0,0,0,0,1,1,1,0],
        [0,0,0,0,0,1,0,0],
        [0,0,0,0,0,0,0,0],
    ])
    B13 = np.array([[0,1,0],[1,1,1],[0,1,0]])
    X13_erode = morph_erode(X13, B13)
    X13_open = morph_dilate(X13_erode, B13, reflect=True)
    X13_dilate = morph_dilate(X13, B13, reflect=True)
    X13_close = morph_erode(X13_dilate, B13)

    exams.append({
        'id': 'de-13',
        'number': 13,
        'title': 'Đề 13 — HK1 2025–2026 (Đề số 6 · B22)',
        'term': 'Học kỳ I, Năm học 2025 – 2026',
        'duration': '90 phút',
        'summary': 'Camera thông minh: an toàn & quyền riêng tư (CLO2) · Đạo hàm dò biên · Lọc trung bình & trung vị 3×3 (8×10) · Phép mở & đóng (6×8)',
        'origImages': img_d13,
        'questions': [
            {
                'num': 1, 'points': 1, 'title': 'Cân bằng an toàn công cộng và quyền riêng tư trên camera thông minh (CLO2)',
                'parts': [{
                    'heading': 'Các giải pháp kỹ thuật và quản trị để cân bằng an toàn – riêng tư',
                    'text': (
                        '• **Ẩn danh hóa mặc định (Privacy by Design):** Làm mờ tự động khuôn mặt, biển số xe trong luồng giám sát thông thường; xử lý tại biên (*edge AI*) chỉ trích xuất cảnh báo sự kiện bất thường (té ngã, cháy nổ, xâm nhập) thay vì lưu/truyền video thô định danh.\n'
                        '• **Giới hạn mục đích & vòng đời dữ liệu:** Chỉ lắp đặt ở khu vực công cộng hợp pháp (không xâm phạm không gian riêng tư), mã hóa dữ liệu truyền/lưu và thiết lập cơ chế tự động xóa sau thời hạn ngắn nếu không phát sinh sự cố.\n'
                        '• **Minh bạch & thông báo:** Gắn biển thông báo rõ ràng khu vực có camera thông minh, công bố chính sách thu thập, sử dụng và quyền khiếu nại của công dân.\n'
                        '• **Kiểm soát truy cập & giám sát độc lập:** Phân quyền nghiêm ngặt, lưu nhật ký truy cập (*audit log*), chỉ cho phép giải ẩn danh/truy xuất danh tính khi có sự cố an ninh thực tế và căn cứ pháp lý hợp lệ.'
                    ),
                }],
            },
            {
                'num': 2, 'points': 2, 'title': 'Nguyên lý phát hiện biên bằng đạo hàm, 3 mặt nạ nhân chập & bước tiếp theo',
                'parts': [{
                    'heading': 'Nguyên lý, ba mặt nạ nhân chập tiêu biểu và quy trình hoàn thiện biên',
                    'text': (
                        '• **Nguyên lý:** Tại biên, cường độ sáng thay đổi đột ngột nên **độ lớn đạo hàm bậc 1 (Gradient) đạt cực đại cục bộ** và **đạo hàm bậc 2 (Laplacian) đổi dấu qua 0 (zero-crossing)**.\n'
                        '• **Ba loại mặt nạ nhân chập & các bước tiếp theo để có biên rõ ràng:**\n'
                        '  1. **Prewitt** ($H_x, H_y$ trọng số `1–1–1`, đạo hàm bậc 1): Tính độ lớn gradient $G = \\sqrt{I_x^2 + I_y^2}$ (hoặc $|I_x|+|I_y|$) $\\to$ đặt ngưỡng loại nhiễu $\\to$ làm mảnh biên (NMS) và liên kết biên.\n'
                        '  2. **Sobel** ($H_x, H_y$ trọng số `1–2–1`, bậc 1 kết hợp làm trơn tốt hơn Prewitt): Tính $G$ và hướng $\\alpha = \\arctan(I_y/I_x)$ $\\to$ triệt tiêu cực đại không cục bộ (NMS) $\\to$ ngưỡng kép và liên kết theo trễ (Hysteresis như trong Canny).\n'
                        '  3. **Laplacian** ($H_4$ hoặc $H_8$, đạo hàm bậc 2 đẳng hướng): Do nhạy nhiễu mạnh nên cần lọc làm trơn Gaussian trước (tạo LoG) $\\to$ nhân chập $\\to$ dò điểm đổi dấu qua 0 (*zero-crossing*) kết hợp ngưỡng độ dốc để loại biên giả.'
                    ),
                }],
            },
            {
                'num': 3, 'points': 3, 'title': 'Áp dụng bộ lọc trung bình và trung vị 3×3 cho ảnh I (8×10, đệm biên 0)',
                'parts': [{
                    'heading': 'Kết quả lọc trung bình (làm tròn nguyên) và lọc trung vị (viền ngoài đệm 0)',
                    'text': 'Tại mỗi pixel $(r,c)$, lấy 9 giá trị trong cửa sổ $3\\times 3$ (ngoài biên lấy `0`): lọc trung bình lấy $\\operatorname{round}(\\frac{1}{9}\\sum)$, lọc trung vị sắp xếp 9 giá trị tăng dần và lấy phần tử thứ 5 ($x_{(5)}$). Ở phần bên trong ảnh (hàng 2–7, cột 2–9), ảnh tăng tuyến tính đều nên hai bộ lọc cho kết quả rất gần ảnh gốc; riêng viền ngoài bị kéo tối do đệm `0` (góc có 5 số `0` nên trung vị bằng `0`).',
                    'blocks': [
                        mat_block(I13_mean, 'Kết quả lọc trung bình 3×3 (làm tròn nguyên, đệm 0)'),
                        mat_block(I13_med, 'Kết quả lọc trung vị 3×3 (đệm 0)'),
                    ],
                }],
            },
            {
                'num': 4, 'points': 4, 'title': 'Phép mở X₁ = X ∘ B và phép đóng X₂ = X • B với ảnh X (6×8) và SE chữ thập B',
                'parts': [
                    {
                        'heading': 'a) Phép mở X₁ = (X ⊖ B) ⊕ B (co trước, giãn sau)',
                        'text': 'Với SE chữ thập $B$ đối xứng ($\\hat{B}=B$): chỉ điểm `(2,3)` (chỉ số 1-based) có đủ 4 lân cận bằng `1` nên $X \\ominus B$ chỉ còn duy nhất 1 điểm `1` tại tâm chữ thập trên-trái; giãn lại bởi $B$ khôi phục nguyên khối chữ thập và **xóa hoàn toàn cụm chữ T nhỏ ở góc dưới-phải**.',
                        'blocks': [mat_block(X13_erode, 'Bước trung gian: X ⊖ B'), mat_block(X13_open, 'Ảnh mở X₁ = X ∘ B = (X ⊖ B) ⊕ B')],
                    },
                    {
                        'heading': 'b) Phép đóng X₂ = (X ⊕ B) ⊖ B (giãn trước, co sau)',
                        'text': 'Giãn $X$ trước bởi $B$ làm phình cả hai vật thể (chạm nối ở góc chéo), sau đó co lại bởi $B$ giữ nguyên hai vật thể gốc và lấp nhẹ điểm lõm tại giao điểm nếu có.',
                        'blocks': [mat_block(X13_dilate, 'Bước trung gian: X ⊕ B'), mat_block(X13_close, 'Ảnh đóng X₂ = X • B = (X ⊕ B) ⊖ B')],
                    },
                ],
            },
        ],
    })

    payload = {
        'subjectId': 'xu-ly-anh',
        'version': '2026.12.18-xla-exams-2',
        'exams': exams,
    }
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(json.dumps({'status': 'ok', 'exams': len(exams), 'output': OUT_JSON}, indent=2))


if __name__ == '__main__':
    main()
