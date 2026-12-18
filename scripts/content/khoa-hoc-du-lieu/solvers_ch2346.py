import math
import os
import re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

PLOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '.analysis', 'khdl', 'plots'))
os.makedirs(PLOT_DIR, exist_ok=True)


def fmt(x: float, nd: int = 4) -> str:
    s = f"{x:.{nd}f}".rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def quartiles_tukey(vals):
    s = sorted(vals)
    n = len(s)
    def med(arr):
        m = len(arr)
        return (arr[m // 2 - 1] + arr[m // 2]) / 2.0 if m % 2 == 0 else float(arr[m // 2])
    q2 = med(s)
    half = n // 2
    lower = s[:half]
    upper = s[-half:]
    q1 = med(lower)
    q3 = med(upper)
    iqr = q3 - q1
    lf = q1 - 1.5 * iqr
    uf = q3 + 1.5 * iqr
    outliers = [v for v in s if v < lf or v > uf]
    return q1, q2, q3, iqr, lf, uf, outliers


def save_boxplot(vals, title, filename):
    out = os.path.join(PLOT_DIR, filename)
    fig, ax = plt.subplots(figsize=(6.0, 2.3), dpi=160)
    ax.boxplot(vals, vert=False, widths=0.45, patch_artist=True,
               boxprops=dict(facecolor='#dbeafe', color='#1d4ed8', lw=1.4),
               medianprops=dict(color='#dc2626', lw=2),
               whiskerprops=dict(color='#334155', lw=1.3),
               capprops=dict(color='#334155', lw=1.3),
               flierprops=dict(marker='o', markerfacecolor='#ef4444', markeredgecolor='#991b1b', markersize=6))
    q1, q2, q3, iqr, lf, uf, outliers = quartiles_tukey(vals)
    ax.set_title(f"{title}  (Q1={fmt(q1,2)}, Q2={fmt(q2,2)}, Q3={fmt(q3,2)}, IQR={fmt(iqr,2)})", fontsize=9.5)
    ax.set_yticks([])
    ax.set_xlabel('Giá trị dữ liệu')
    ax.grid(True, axis='x', alpha=0.3)
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return out


def save_ch3_plots():
    # Plot 1: World population 2016-2025 (dashed + circle + grid)
    p1 = os.path.join(PLOT_DIR, 'ch3_pop_world.png')
    years1 = [2016, 2020, 2022, 2023, 2024, 2025]
    pop1 = [7.43, 7.79, 8.02, 8.09, 8.16, 8.2]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.plot(years1, pop1, marker='o', linestyle='--', color='#1d4ed8', lw=1.8)
    ax.set_xlabel('Năm')
    ax.set_ylabel('Population (tỷ người)')
    ax.set_title('Thay đổi dân số thế giới theo năm')
    ax.grid(True, alpha=0.4)
    fig.tight_layout()
    fig.savefig(p1, dpi=160)
    plt.close(fig)

    # Plot 2: Population 2010-2022 (solid + circle)
    p2 = os.path.join(PLOT_DIR, 'ch3_pop_2010.png')
    years2 = [2010, 2012, 2014, 2016, 2018, 2020, 2022]
    pop2 = [1.2, 1.35, 1.5, 1.65, 1.8, 1.95, 2.1]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.plot(years2, pop2, marker='o', linestyle='-', color='#0f766e', lw=1.8)
    ax.set_xlabel('Năm')
    ax.set_ylabel('Dân số (triệu người)')
    ax.set_title('Tăng trưởng dân số qua các năm')
    fig.tight_layout()
    fig.savefig(p2, dpi=160)
    plt.close(fig)

    # Plot 3: Electricity consumption histogram (5 bins, edgecolor, grid)
    p3 = os.path.join(PLOT_DIR, 'ch3_elec_hist.png')
    elec = [120, 130, 140, 150, 160, 170, 180, 200, 210, 220, 230, 130, 140, 145, 155, 165, 175, 185, 195, 205]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.hist(elec, bins=5, edgecolor='black', color='#60a5fa', alpha=0.85)
    ax.set_xlabel('Monthly electricity consumption (kWh)')
    ax.set_ylabel('Frequency')
    ax.set_title('Distribution of Monthly Electricity Consumption')
    ax.grid(True, alpha=0.35)
    fig.tight_layout()
    fig.savefig(p3, dpi=160)
    plt.close(fig)

    # Plot 4: Height vs Weight scatter plot (red, s=60, grid)
    p4 = os.path.join(PLOT_DIR, 'ch3_scatter_hw.png')
    height = [150, 155, 160, 165, 170, 172, 175, 178, 180, 185]
    weight = [45, 48, 52, 56, 60, 63, 65, 70, 72, 78]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.scatter(height, weight, color='red', s=60)
    ax.set_xlabel('Chiều cao (cm)')
    ax.set_ylabel('Cân nặng (kg)')
    ax.set_title('Mối quan hệ giữa chiều cao và cân nặng')
    ax.grid(True, alpha=0.4)
    fig.tight_layout()
    fig.savefig(p4, dpi=160)
    plt.close(fig)
    return p1, p2, p3, p4


def centered_cosine_cf(matrix, users, items, target_user, target_item, k=None):
    """Textbook BaiGiang p.186-188: subtract each user's mean over rated items, fill missing with 0, compute cosine."""
    means = {}
    normed = {}
    for u, row in zip(users, matrix):
        rated = [v for v in row if v is not None]
        m = sum(rated) / len(rated)
        means[u] = m
        normed[u] = [0.0 if v is None else (v - m) for v in row]

    t_idx = users.index(target_user)
    i_idx = items.index(target_item)
    u_vec = np.array(normed[target_user], dtype=float)

    sims = {}
    for u in users:
        if u == target_user:
            continue
        v_vec = np.array(normed[u], dtype=float)
        denom = float(np.linalg.norm(u_vec) * np.linalg.norm(v_vec))
        sims[u] = float(np.dot(u_vec, v_vec) / denom) if denom > 0 else 0.0

    # Candidates who rated target_item
    cands = [u for u in users if u != target_user and matrix[users.index(u)][i_idx] is not None]
    cands.sort(key=lambda u: sims[u], reverse=True)
    chosen = cands[:k] if k is not None else cands

    num = sum(sims[u] * normed[u][i_idx] for u in chosen)
    den = sum(abs(sims[u]) for u in chosen)
    pred = means[target_user] + (num / den if den > 0 else 0.0)
    return means, normed, sims, chosen, pred


def build_ch2346_items():
    theory_calc = []
    python_items = []

    # ==================== CHƯƠNG 2: CHUẨN BỊ DỮ LIỆU ====================
    outlier_theory_step = {
        'section': 'Câu (a) — Khái niệm giá trị ngoại lai & cách dùng biểu đồ hộp',
        'lead': 'Định nghĩa ngoại lai và quy tắc 1,5 × IQR của biểu đồ hộp (Giáo trình tr. 61)',
        'text': (
            '• **Giá trị ngoại lai (Outlier):** là các điểm dữ liệu (quan sát) có giá trị khác biệt rất lớn (bất thường) so với phần lớn các quan sát còn lại trong tập dữ liệu.\n'
            '• **Cách dùng biểu đồ hộp (Boxplot) phát hiện ngoại lai:**\n'
            '  1. Sắp xếp dãy dữ liệu tăng dần và tính ba điểm tứ phân vị $Q_1, Q_2, Q_3$ và khoảng tứ phân vị $\\mathrm{IQR} = Q_3 - Q_1$.\n'
            '  2. Tính hai hàng rào (cận râu): cận dưới $L = Q_1 - 1{,}5\\cdot\\mathrm{IQR}$ và cận trên $U = Q_3 + 1{,}5\\cdot\\mathrm{IQR}$.\n'
            '  3. Mọi điểm dữ liệu nằm ngoài đoạn $[L,\\; U]$ (tức $x < L$ hoặc $x > U$) đều được xác định là **giá trị ngoại lai** và vẽ bằng các chấm tròn rời ngoài hai đầu râu.'
        ),
    }

    # 2.1 (HK1 2025-2026 Câu 2): Dãy 16 số
    d16 = [1, 7, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 70, 90, 110, 150]
    q1, q2, q3, iqr, lf, uf, out16 = quartiles_tukey(d16)
    bp16 = save_boxplot(d16, 'Biểu đồ hộp dãy 16 giá trị', 'ch2_bp16.png')
    theory_calc.append({
        'key': 'ch2_box16',
        'chapter': 2,
        'title': 'Giá trị ngoại lai & biểu đồ hộp (dãy 16 số — HK1 2025–2026)',
        'prompt': (
            'Trình bày và tính toán:\n'
            'a) Thế nào là giá trị ngoại lai? Nêu cách sử dụng biểu đồ hộp phát hiện giá trị ngoại lai?\n'
            'b) Cho dãy dữ liệu: 1, 7, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 70, 90, 110, 150. Tính Q1, Q2, Q3, IQR và cho biết dữ liệu trên có giá trị ngoại lai hay không? Vẽ minh họa bằng biểu đồ hộp.'
        ),
        'keywords': ['Giá trị ngoại lai', 'Biểu đồ hộp (Boxplot)', 'Q1, Q2, Q3, IQR'],
        'steps': [
            outlier_theory_step,
            {
                'section': 'Câu (b) — Tính Q1, Q2, Q3, IQR và xác định ngoại lai',
                'lead': 'Dãy đã sắp xếp gồm n = 16 phần tử (chia đều 2 nửa 8 phần tử)',
                'text': (
                    f'• Nửa dưới (8 số): `1, 7, 22, 25, 33, 35, 37, 40` $\\Rightarrow Q_1 = (25 + 33)/2 = {fmt(q1)}$.\n'
                    f'• Trung vị $Q_2 = (40 + 41)/2 = {fmt(q2)}$.\n'
                    f'• Nửa trên (8 số): `41, 42, 45, 50, 70, 90, 110, 150` $\\Rightarrow Q_3 = (50 + 70)/2 = {fmt(q3)}$.\n'
                    f'• $\\mathrm{{IQR}} = Q_3 - Q_1 = {fmt(q3)} - {fmt(q1)} = {fmt(iqr)}$.'
                ),
                'formula': rf'L = Q_1 - 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(lf)}, \qquad U = Q_3 + 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(uf)}',
            },
            {
                'section': 'Câu (b) — Kết luận ngoại lai & biểu đồ hộp',
                'lead': 'Đối chiếu các phần tử với đoạn [-17,5; 106,5]',
                'text': f'Vì `110 > 106,5` và `150 > 106,5`, dãy dữ liệu **có 2 giá trị ngoại lai là {out16}**. Hai đầu râu không ngoại lai dừng tại `1` và `90`.',
                'blocks': [{'type': 'plot', 'path': bp16, 'caption': 'Biểu đồ hộp minh họa cho dãy 16 giá trị (chấm đỏ là 2 ngoại lai 110 và 150).'}],
            },
        ],
    })

    # 2.2 (Đề mẫu Câu 2): Dãy 12 số
    d12 = [7, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 70]
    q1, q2, q3, iqr, lf, uf, out12 = quartiles_tukey(d12)
    bp12 = save_boxplot(d12, 'Biểu đồ hộp dãy 12 giá trị', 'ch2_bp12.png')
    theory_calc.append({
        'key': 'ch2_box12',
        'chapter': 2,
        'title': 'Giá trị ngoại lai & biểu đồ hộp (dãy 12 số — Đề thi mẫu)',
        'prompt': (
            'Trình bày và tính toán:\n'
            'a) Thế nào là giá trị ngoại lai? Nêu cách sử dụng biểu đồ hộp phát hiện giá trị ngoại lai?\n'
            'b) Cho dãy dữ liệu: 7, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 70. Tính Q1, Q2, Q3, IQR và cho biết dữ liệu trên có giá trị ngoại lai hay không? Vẽ minh họa bằng biểu đồ hộp.'
        ),
        'keywords': ['Giá trị ngoại lai', 'Biểu đồ hộp (Boxplot)', 'Q1, Q2, Q3, IQR'],
        'steps': [
            outlier_theory_step,
            {
                'section': 'Câu (b) — Tính Q1, Q2, Q3, IQR và xác định ngoại lai',
                'lead': 'Dãy đã sắp xếp gồm n = 12 phần tử (chia 2 nửa 6 phần tử)',
                'text': (
                    f'• Nửa dưới (6 số): `7, 22, 25, 33, 35, 37` $\\Rightarrow Q_1 = (25 + 33)/2 = {fmt(q1)}$.\n'
                    f'• Trung vị $Q_2 = (37 + 40)/2 = {fmt(q2)}$.\n'
                    f'• Nửa trên (6 số): `40, 41, 42, 45, 50, 70` $\\Rightarrow Q_3 = (42 + 45)/2 = {fmt(q3)}$.\n'
                    f'• $\\mathrm{{IQR}} = Q_3 - Q_1 = {fmt(q3)} - {fmt(q1)} = {fmt(iqr)}$.'
                ),
                'formula': rf'L = Q_1 - 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(lf)}, \qquad U = Q_3 + 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(uf)}',
            },
            {
                'section': 'Câu (b) — Kết luận ngoại lai & biểu đồ hộp',
                'lead': 'Đối chiếu các phần tử với đoạn [7,25; 65,25]',
                'text': f'Vì `7 < 7,25` và `70 > 65,25`, dãy dữ liệu **có 2 giá trị ngoại lai là {out12}**. Hai đầu râu dừng tại `22` và `50`.',
                'blocks': [{'type': 'plot', 'path': bp12, 'caption': 'Biểu đồ hộp minh họa cho dãy 12 giá trị (2 ngoại lai 7 và 70).'}],
            },
        ],
    })

    # 2.3 (Kỳ hè 2026 Câu 1): PCA + dãy 22 số tìm ngoại lai bằng 3s
    d22 = np.array([1, 3, 4, 7, 22, 25, 32, 33, 35, 37, 40, 41, 42, 45, 50, 70, 90, 110, 112, 125, 151, 163], dtype=float)
    m22 = float(d22.mean())
    var22 = float(d22.var(ddof=1))
    s22 = math.sqrt(var22)
    lo3, hi3 = m22 - 3 * s22, m22 + 3 * s22
    out22 = [int(v) for v in d22 if v < lo3 or v > hi3]
    theory_calc.append({
        'key': 'ch2_pca_3s_kyhe',
        'chapter': 2,
        'title': 'Phân tích thành phần chính (PCA) & phát hiện ngoại lai bằng khoảng 3s',
        'prompt': (
            'a) Nêu ý tưởng và các bước thực hiện của phương pháp phân tích thành phần chính (PCA)?\n'
            'b) Cho dãy dữ liệu: 1, 3, 4, 7, 22, 25, 32, 33, 35, 37, 40, 41, 42, 45, 50, 70, 90, 110, 112, 125, 151, 163. '
            'Tính giá trị trung bình và phương sai của mẫu dữ liệu, sử dụng khoảng 3s xác định xem dữ liệu trên có giá trị ngoại lai hay không?'
        ),
        'keywords': ['PCA', 'Giảm chiều dữ liệu', 'Trung bình mẫu', 'Khoảng (x̄ - 3s, x̄ + 3s)'],
        'steps': [
            {
                'section': 'Câu (a) — Ý tưởng và các bước thực hiện PCA (Giáo trình mục 2.4)',
                'lead': 'Giảm chiều dữ liệu bằng phép chiếu trực giao giữ lại phương sai lớn nhất',
                'text': (
                    '• **Ý tưởng:** Biến đổi tuyến tính dữ liệu từ không gian $D$ chiều sang không gian mới $K$ chiều ($K < D$) gồm các trục trực giao (thành phần chính) không tương quan, sao cho phương sai dữ liệu sau chiếu (lượng thông tin giữ lại) là lớn nhất.\n'
                    '• **Các bước thực hiện:**\n'
                    '  1. Tính vector kỳ vọng $\\bar{x}$ và chuẩn hóa (tâm hóa) dữ liệu: $\\hat{X} = X - \\bar{x}$.\n'
                    '  2. Tính ma trận hiệp phương sai $S = \\frac{1}{N}\\hat{X}\\hat{X}^T$ (hoặc $\\frac{1}{N-1}\\hat{X}^T\\hat{X}$ tùy biểu diễn hàng/cột).\n'
                    '  3. Tìm các trị riêng $\\lambda_1 \\ge \\lambda_2 \\ge \\dots \\ge \\lambda_D$ và vector riêng đơn vị tương ứng $u_1, \\dots, u_D$ của $S$.\n'
                    '  4. Chọn $K$ vector riêng ứng với $K$ trị riêng lớn nhất lập ma trận chiếu $U_K$, chiếu dữ liệu: $Z = U_K^T \\hat{X}$.'
                ),
            },
            {
                'section': 'Câu (b) — Tính trung bình, phương sai mẫu và khoảng 3s',
                'lead': 'Với n = 22 quan sát, tổng ∑xᵢ = 1168',
                'text': (
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{1168}}{{22}} \\approx {m22:.4f}$.\n'
                    f'• Phương sai mẫu hiệu chỉnh: $s^2 = \\frac{{1}}{{21}}\\sum (x_i - \\bar{{x}})^2 \\approx {var22:.4f} \\Rightarrow s \\approx {s22:.4f}$.'
                ),
                'formula': rf'(\bar{{x}} - 3s;\; \bar{{x}} + 3s) = ({lo3:.4f};\; {hi3:.4f})',
            },
            {
                'section': 'Câu (b) — Kết luận ngoại lai',
                'lead': 'So sánh min = 1 và max = 163 với khoảng (-88,52; 194,70)',
                'text': (
                    f'Tất cả 22 giá trị từ `1` đến `163` đều nằm gọn trong khoảng $({lo3:.2f};\\; {hi3:.2f})$ nên **dãy dữ liệu không có giá trị ngoại lai** theo quy tắc $3s$.'
                    if not out22 else f'Các giá trị ngoại lai: {out22}.'
                ),
            },
        ],
    })

    # 2.4 (Bài 2.1): Chuỗi thời gian (-3, -1, 1, 3, 5, 7, *), nội suy tuyến tính cửa sổ 3
    theory_calc.append({
        'key': 'ch2_interp',
        'chapter': 2,
        'title': 'Nội suy tuyến tính giá trị bị thiếu trong chuỗi thời gian',
        'prompt': 'Xét chuỗi thời gian (-3, -1, 1, 3, 5, 7, *). Ở đây dấu * là một phần tử bị thiếu. Đánh giá giá trị của phần tử bị thiếu bằng phép nội suy tuyến tính trên một ô kích thước 3.',
        'keywords': ['Xử lý dữ liệu thiếu', 'Chuỗi thời gian', 'Nội suy tuyến tính'],
        'steps': [
            {
                'section': 'Xác định cửa sổ 3 điểm gần nhất',
                'lead': 'Lấy 3 quan sát liên tiếp ngay trước vị trí t = 7 là (t=4, y=3), (t=5, y=5), (t=6, y=7)',
                'text': 'Nhận thấy độ dốc (sai phân bậc nhất) trên cửa sổ kích thước 3 đều không đổi: $y_5 - y_4 = 5 - 3 = 2$ và $y_6 - y_5 = 7 - 5 = 2$.',
                'formula': r'y(t) = 2t - 5 \;\Rightarrow\; y(7) = 2(7) - 5 = 9',
            },
            {
                'section': 'Kết luận',
                'lead': 'Giá trị bị thiếu * = 9',
                'text': 'Phương trình đường thẳng khớp chính xác qua cả 3 điểm trong cửa sổ $(4,3), (5,5), (6,7)$ cho giá trị dự đoán tại vị trí bị thiếu là **9**.',
            },
        ],
    })

    # 2.5 (Bài 2.2): NER nhận diện cá nhân trong văn bản
    theory_calc.append({
        'key': 'ch2_ner',
        'chapter': 2,
        'title': 'Công nghệ nhận diện tên cá nhân trong văn bản (NER)',
        'prompt': 'Giả sử bạn có một loạt tài liệu văn bản và bạn muốn xác định tất cả các cá nhân được đề cập trong các tài liệu này. Bạn sẽ sử dụng loại công nghệ nào để đạt được mục tiêu này?',
        'keywords': ['NER', 'Named Entity Recognition', 'Xử lý ngôn ngữ tự nhiên (NLP)', 'Khai phá văn bản'],
        'steps': [
            {
                'section': 'Công nghệ phù hợp',
                'lead': 'Sử dụng Nhận diện thực thể có tên (NER — Named Entity Recognition) trong NLP',
                'text': (
                    '• **Công nghệ cốt lõi:** **Named Entity Recognition (NER)** thuộc lĩnh vực Xử lý ngôn ngữ tự nhiên (NLP) / Trích xuất thông tin (Information Extraction).\n'
                    '• **Cách hoạt động:** Phân tách từ (tokenization), gán nhãn từ loại (POS tagging) và phân loại các cụm từ thành các nhóm thực thể chuẩn như `PERSON` (tên cá nhân), `ORG` (tổ chức), `LOC` (địa điểm)... rồi lọc riêng nhãn `PERSON`.\n'
                    '• **Công cụ/thư viện thực tế:** `spaCy`, `NLTK`, `Stanford CoreNLP`, `Underthesea` / `PhoBERT` (cho tiếng Việt), hoặc các mô hình Transformer fine-tuned cho NER.'
                ),
            },
        ],
    })

    # 2.6 (Bài 2.4): Dãy 11 số, khoảng 2s và 3s
    d11 = np.array([199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371], dtype=float)
    m11, s11 = float(d11.mean()), float(d11.std(ddof=1))
    lo2_11, hi2_11 = m11 - 2 * s11, m11 + 2 * s11
    lo3_11, hi3_11 = m11 - 3 * s11, m11 + 3 * s11
    out2_11 = [int(v) for v in d11 if v < lo2_11 or v > hi2_11]
    out3_11 = [int(v) for v in d11 if v < lo3_11 or v > hi3_11]
    theory_calc.append({
        'key': 'ch2_2s3s_11',
        'chapter': 2,
        'title': 'Phát hiện bất thường bằng khoảng 2s và 3s (dãy 11 số)',
        'prompt': 'Cho dãy số liệu: 199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371. Xác định bất thường của dãy số liệu trên sử dụng khoảng (x̄ - 2s, x̄ + 2s) và khoảng (x̄ - 3s, x̄ + 3s).',
        'keywords': ['Trung bình mẫu x̄', 'Độ lệch chuẩn mẫu s', 'Khoảng 2s và 3s'],
        'steps': [
            {
                'section': 'Bước 1 — Tính x̄ và s (n = 11)',
                'lead': 'Tổng ∑xᵢ = 3003',
                'text': f'Ta có $\\bar{{x}} = \\frac{{3003}}{{11}} = {m11:.2f}$ và độ lệch chuẩn mẫu $s = \\sqrt{{\\frac{{1}}{{10}}\\sum (x_i - \\bar{{x}})^2}} \\approx {s11:.4f}$.',
                'formula': rf'\bar{{x}} = {m11:.0f}, \qquad s \approx {s11:.4f}',
            },
            {
                'section': 'Bước 2 — Kiểm tra khoảng (x̄ - 2s, x̄ + 2s)',
                'lead': 'Xác định giá trị nằm ngoài khoảng 4s',
                'text': f'Khoảng $({lo2_11:.2f};\\; {hi2_11:.2f})$. Giá trị nằm ngoài khoảng này: **{out2_11 if out2_11 else "Không có"}** (vì $371 > {hi2_11:.2f}$).',
                'formula': rf'(\bar{{x}} - 2s;\; \bar{{x}} + 2s) = ({lo2_11:.4f};\; {hi2_11:.4f})',
            },
            {
                'section': 'Bước 3 — Kiểm tra khoảng (x̄ - 3s, x̄ + 3s)',
                'lead': 'Xác định giá trị nằm ngoài khoảng 6s',
                'text': f'Khoảng $({lo3_11:.2f};\\; {hi3_11:.2f})$. Mọi phần tử từ `199` đến `371` đều thuộc khoảng này $\\Rightarrow$ **không có giá trị bất thường** theo quy tắc $3s$.',
                'formula': rf'(\bar{{x}} - 3s;\; \bar{{x}} + 3s) = ({lo3_11:.4f};\; {hi3_11:.4f})',
            },
        ],
    })

    # 2.7 (Bài 2.5): Dãy 11 số, tính Q1, Q2, Q3, IQR & Boxplot
    q1_11, q2_11, q3_11, iqr_11, lf_11, uf_11, out_bp11 = quartiles_tukey(d11.tolist())
    bp11 = save_boxplot(d11.tolist(), 'Biểu đồ hộp dãy 11 số liệu', 'ch2_bp11.png')
    theory_calc.append({
        'key': 'ch2_box11',
        'chapter': 2,
        'title': 'Tính Q1, Q2, Q3, IQR và kiểm tra ngoại lai bằng Boxplot (dãy 11 số)',
        'prompt': 'Cho dãy số liệu: 199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371. Tính Q1, Q2, Q3, IQR và cho biết có giá trị ngoại lai không?',
        'keywords': ['Tứ phân vị Q1, Q2, Q3', 'IQR', 'Biểu đồ hộp'],
        'note': 'Phần viết chương trình Python vẽ biểu đồ hộp cho bài này được trình bày tại khu Bài code Python (Chương 2 — Bài 2.2).',
        'steps': [
            {
                'section': 'Bước 1 — Tính các tứ phân vị và IQR (n = 11)',
                'lead': 'Dãy đã sắp xếp tăng dần',
                'text': (
                    f'• Trung vị $Q_2 = x_{{(6)}} = {fmt(q2_11)}$.\n'
                    f'• Nửa dưới (5 số: `199, 201, 236, 269, 271`) $\\Rightarrow Q_1 = {fmt(q1_11)}$.\n'
                    f'• Nửa trên (5 số: `283, 291, 301, 303, 371`) $\\Rightarrow Q_3 = {fmt(q3_11)}$.\n'
                    f'• $\\mathrm{{IQR}} = Q_3 - Q_1 = {fmt(q3_11)} - {fmt(q1_11)} = {fmt(iqr_11)}$.'
                ),
                'formula': rf'L = {fmt(q1_11)} - 1{{,}}5({fmt(iqr_11)}) = {fmt(lf_11)}, \qquad U = {fmt(q3_11)} + 1{{,}}5({fmt(iqr_11)}) = {fmt(uf_11)}',
            },
            {
                'section': 'Bước 2 — Kết luận ngoại lai',
                'lead': 'So sánh dữ liệu với đoạn [138,5; 398,5]',
                'text': 'Vì toàn bộ 11 giá trị (`199` đến `371`) đều nằm trong $[138{,}5;\; 398{,}5]$ nên **không có giá trị ngoại lai**.',
                'blocks': [{'type': 'plot', 'path': bp11, 'caption': 'Biểu đồ hộp dãy 11 số liệu (không có điểm ngoại lai).'}],
            },
        ],
    })

    # 2.8 (Bài 2.8 — trùng Chuẩn hóa tiếp câu 2): Z-score 13 số
    d13 = [13, 16, 19, 22, 23, 38, 47, 56, 58, 63, 65, 70, 71]
    z13 = [(x - 43.15) / 22.13 for x in d13]
    theory_calc.append({
        'key': 'ch2_zscore13',
        'chapter': 2,
        'title': 'Chuẩn hóa Z-score mẫu dữ liệu phân phối chuẩn (13 giá trị)',
        'prompt': 'Giả sử mẫu dữ liệu sau: 13, 16, 19, 22, 23, 38, 47, 56, 58, 63, 65, 70, 71 được trích ra từ biến ngẫu nhiên có phân phối chuẩn với kỳ vọng μ = 43,15 và độ lệch chuẩn σ = 22,13. Chuẩn hóa mẫu dữ liệu đã cho.',
        'keywords': ['Chuẩn hóa Z-score', 'Kỳ vọng μ', 'Độ lệch chuẩn σ'],
        'steps': [
            {
                'section': 'Áp dụng công thức chuẩn hóa Z-score',
                'lead': 'zᵢ = (xᵢ - μ) / σ với μ = 43,15 và σ = 22,13',
                'text': 'Thay lần lượt từng giá trị $x_i$ vào công thức để đưa về thang chuẩn tắc $N(0, 1)$:',
                'formula': r'z_i = \frac{x_i - 43{,}15}{22{,}13}',
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng kết quả chuẩn hóa Z-score (làm tròn 4 chữ số thập phân)',
                    'headers': ['xᵢ'] + [str(v) for v in d13[:7]],
                    'rows': [['zᵢ'] + [f'{z:.4f}' for z in z13[:7]]],
                }, {
                    'type': 'table',
                    'headers': ['xᵢ'] + [str(v) for v in d13[7:]],
                    'rows': [['zᵢ'] + [f'{z:.4f}' for z in z13[7:]]],
                }],
            },
        ],
    })

    # 2.9 (Bài 2.14): PCA 2D -> 1D cho 6 điểm
    X2d = np.array([[1,1],[2,2],[2,4],[4,4],[4,2],[5,5]], dtype=float)
    mu2d = X2d.mean(axis=0)
    Xc2d = X2d - mu2d
    cov2d = (Xc2d.T @ Xc2d) / (len(X2d) - 1)
    eigvals2d, eigvecs2d = np.linalg.eigh(cov2d)
    idx2 = np.argsort(eigvals2d)[::-1]
    eigvals2d, eigvecs2d = eigvals2d[idx2], eigvecs2d[:, idx2]
    u1_2d = eigvecs2d[:, 0]
    if u1_2d[0] < 0:
        u1_2d = -u1_2d
    proj2d = Xc2d @ u1_2d
    theory_calc.append({
        'key': 'ch2_pca_2d1d',
        'chapter': 2,
        'title': 'Áp dụng thuật toán PCA giảm chiều 2D → 1D (6 điểm)',
        'prompt': 'Áp dụng thuật toán PCA giảm chiều (2D → 1D) cho bộ dữ liệu: x₁=(1,1), x₂=(2,2), x₃=(2,4), x₄=(4,4), x₅=(4,2), x₆=(5,5).',
        'keywords': ['PCA 2D→1D', 'Ma trận hiệp phương sai', 'Trị riêng & vector riêng'],
        'steps': [
            {
                'section': 'Bước 1 — Tâm hóa dữ liệu (trừ vector trung bình)',
                'lead': 'Vector trung bình x̄ = (3, 3)',
                'text': (
                    '• $\\bar{x} = (\\frac{1+2+2+4+4+5}{6},\\; \\frac{1+2+4+4+2+5}{6}) = (3,\\; 3)$.\n'
                    '• Các điểm sau khi tâm hóa $\\hat{x}_i = x_i - (3,3)$: $(-2,-2), (-1,-1), (-1,1), (1,1), (1,-1), (2,2)$.'
                ),
            },
            {
                'section': 'Bước 2 — Tính ma trận hiệp phương sai S',
                'lead': 'S = (1/(n-1)) X̂ᵀ X̂ với n - 1 = 5',
                'text': 'Ta có $\\sum \\hat{x}_{i1}^2 = 12$, $\\sum \\hat{x}_{i2}^2 = 12$, $\\sum \\hat{x}_{i1}\\hat{x}_{i2} = 8$.',
                'formula': r'S = \frac{1}{5}\begin{bmatrix}12 & 8\\ 8 & 12\end{bmatrix} = \begin{bmatrix}2{,}4 & 1{,}6\\ 1{,}6 & 2{,}4\end{bmatrix}',
            },
            {
                'section': 'Bước 3 — Tìm trị riêng, vector riêng và chiếu về 1D',
                'lead': 'λ₁ = 4,0 (giữ 83,33% phương sai) và λ₂ = 0,8',
                'text': (
                    '• Phương trình đặc trưng: $(2{,}4 - \\lambda)^2 - 1{,}6^2 = 0 \\Rightarrow \\lambda_1 = 4{,}0,\\; \\lambda_2 = 0{,}8$.\n'
                    f'• Vector riêng đơn vị ứng với $\\lambda_1 = 4{{,}}0$: $u_1 = (\\frac{{1}}{{\\sqrt{{2}}}}, \\frac{{1}}{{\\sqrt{{2}}}}) \\approx ({u1_2d[0]:.4f},\\; {u1_2d[1]:.4f})$.\n'
                    f'• Tọa độ 1D mới $z_i = u_1^T \\hat{{x}}_i$: ' + ', '.join(f'$z_{i+1}={v:.3f}$' for i, v in enumerate(proj2d)) + '.'
                ),
                'formula': r'z_i = \frac{\hat{x}_{i1} + \hat{x}_{i2}}{\sqrt{2}} \;\Rightarrow\; Z = (-2\sqrt{2},\; -\sqrt{2},\; 0,\; \sqrt{2},\; 0,\; 2\sqrt{2})',
            },
        ],
    })

    # 2.10 (Bài 2.15): PCA 3D -> 2D bộ dữ liệu BMI
    Xbmi = np.array([[160,55,21.5],[170,65,22.5],[180,80,24.7],[175,70,22.9],[165,60,22.0]], dtype=float)
    m_bmi = Xbmi.mean(axis=0)
    Xc_bmi = Xbmi - m_bmi
    cov_bmi = (Xc_bmi.T @ Xc_bmi) / (len(Xbmi) - 1)
    ev_bmi, evec_bmi = np.linalg.eigh(cov_bmi)
    idx_b = np.argsort(ev_bmi)[::-1]
    ev_bmi, evec_bmi = ev_bmi[idx_b], evec_bmi[:, idx_b]
    U2_bmi = evec_bmi[:, :2]
    for j in range(2):
        if U2_bmi[0, j] < 0:
            U2_bmi[:, j] *= -1
    Z_bmi = Xc_bmi @ U2_bmi
    var_ratio = ev_bmi / ev_bmi.sum() * 100
    theory_calc.append({
        'key': 'ch2_pca_bmi',
        'chapter': 2,
        'title': 'Áp dụng PCA giảm chiều 3D → 2D cho bộ dữ liệu BMI',
        'prompt': 'Cho dữ liệu quan sát về chiều cao (cm), cân nặng (kg) và chỉ số BMI của 5 người A, B, C, D, E. Sử dụng PCA, giảm chiều dữ liệu gốc từ 3 chiều về 2 chiều.',
        'promptTable': {
            'headers': ['Tên', 'Chiều cao (cm)', 'Cân nặng (kg)', 'BMI'],
            'rows': [['A','160','55','21.5'], ['B','170','65','22.5'], ['C','180','80','24.7'], ['D','175','70','22.9'], ['E','165','60','22.0']],
        },
        'keywords': ['PCA 3D→2D', 'Ma trận hiệp phương sai 3×3', 'Tỷ lệ phương sai giữ lại'],
        'steps': [
            {
                'section': 'Bước 1 — Tính vector trung bình và ma trận hiệp phương sai S',
                'lead': 'x̄ = (170; 66; 22,72)',
                'text': f'Tâm hóa $\\hat{{X}} = X - \\bar{{x}}$ rồi tính $S = \\frac{{1}}{{4}}\\hat{{X}}^T\\hat{{X}}$:',
                'formula': (
                    r'S = \begin{bmatrix}'
                    + f'{cov_bmi[0,0]:.3f} & {cov_bmi[0,1]:.3f} & {cov_bmi[0,2]:.3f}\\\\ '
                    + f'{cov_bmi[1,0]:.3f} & {cov_bmi[1,1]:.3f} & {cov_bmi[1,2]:.3f}\\\\ '
                    + f'{cov_bmi[2,0]:.3f} & {cov_bmi[2,1]:.3f} & {cov_bmi[2,2]:.3f}'
                    + r'\end{bmatrix}'
                ),
            },
            {
                'section': 'Bước 2 — Trị riêng, vector riêng và tọa độ 2D sau chiếu',
                'lead': f'Giữ 2 thành phần chính (PC1 + PC2 giải thích {var_ratio[0]+var_ratio[1]:.2f}% phương sai)',
                'text': (
                    f'• Các trị riêng: $\\lambda_1 \\approx {ev_bmi[0]:.4f}$ ({var_ratio[0]:.2f}%), $\\lambda_2 \\approx {ev_bmi[1]:.4f}$ ({var_ratio[1]:.2f}%), $\\lambda_3 \\approx {ev_bmi[2]:.4f}$ ({var_ratio[2]:.2f}%).\n'
                    f'• $u_1 \\approx ({U2_bmi[0,0]:.4f},\\; {U2_bmi[1,0]:.4f},\\; {U2_bmi[2,0]:.4f})^T$; $u_2 \\approx ({U2_bmi[0,1]:.4f},\\; {U2_bmi[1,1]:.4f},\\; {U2_bmi[2,1]:.4f})^T$.'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Dữ liệu sau khi chiếu xuống không gian 2 chiều Z = X̂ · [u₁, u₂]',
                    'headers': ['Người', 'PC1 (z₁)', 'PC2 (z₂)'],
                    'rows': [[nm, f'{Z_bmi[i,0]:.4f}', f'{Z_bmi[i,1]:.4f}'] for i, nm in enumerate(['A','B','C','D','E'])],
                }],
            },
        ],
    })

    # 2.11 (Đề cương ôn tập INT14150 2025-2026): Co giãn Min-Max sau khi loại ngoại lai (12 số)
    d12_mm = [10, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 60]
    q1_mm, q2_mm, q3_mm, iqr_mm, lf_mm, uf_mm, out_mm = quartiles_tukey(d12_mm)
    clean_mm = [x for x in d12_mm if lf_mm <= x <= uf_mm]
    xmin_mm, xmax_mm = min(clean_mm), max(clean_mm)
    scaled_mm = [(x - xmin_mm) / (xmax_mm - xmin_mm) for x in clean_mm]
    theory_calc.append({
        'key': 'ch2_minmax_12',
        'chapter': 2,
        'title': 'Co giãn cực đại – cực tiểu (Min–Max) sau khi kiểm tra ngoại lai (12 số)',
        'prompt': (
            'Nêu công thức của phép co giãn cực đại–cực tiểu (Min–Max)? '
            'Áp dụng để ánh xạ dữ liệu sau vào đoạn [0, 1]. Loại bỏ giá trị ngoại lai (nếu có) trước khi thực hiện phép co giãn:\n'
            '10, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 60.'
        ),
        'keywords': ['Co giãn Min–Max', 'Tứ phân vị & IQR', 'Loại bỏ ngoại lai'],
        'steps': [
            {
                'section': 'Công thức phép co giãn Min–Max (ánh xạ về [0, 1])',
                'lead': 'Đưa mọi phần tử về đoạn [0, 1] theo giá trị nhỏ nhất và lớn nhất',
                'text': 'Với tập dữ liệu sau khi loại bỏ ngoại lai có $x_{\\min}$ và $x_{\\max}$ ($x_{\\max} > x_{\\min}$):',
                'formula': r"x_i' = \frac{x_i - x_{\min}}{x_{\max} - x_{\min}} \in [0,\; 1]",
            },
            {
                'section': 'Bước 1 — Kiểm tra và loại bỏ giá trị ngoại lai (n = 12)',
                'lead': 'Tính Q₁, Q₂, Q₃, IQR và hai ngưỡng rào',
                'text': (
                    f'Dãy 12 số đã sắp tăng dần: $Q_2 = (37+40)/2 = {fmt(q2_mm)}$; '
                    f'nửa dưới (`10, 22, 25, 33, 35, 37`) $\\Rightarrow Q_1 = (25+33)/2 = {fmt(q1_mm)}$; '
                    f'nửa trên (`40, 41, 42, 45, 50, 60`) $\\Rightarrow Q_3 = (42+45)/2 = {fmt(q3_mm)}$; '
                    f'$\\mathrm{{IQR}} = {fmt(iqr_mm)}$.\n'
                    f'• Ngưỡng dưới $L = {fmt(q1_mm)} - 1{{,}}5({fmt(iqr_mm)}) = {fmt(lf_mm)}$; ngưỡng trên $U = {fmt(q3_mm)} + 1{{,}}5({fmt(iqr_mm)}) = {fmt(uf_mm)}$.\n'
                    f'• Vì toàn bộ 12 giá trị (`10` đến `60`) đều nằm trong $[{fmt(lf_mm)};\; {fmt(uf_mm)}]$ nên **không có giá trị ngoại lai** (giữ nguyên cả 12 phần tử).'
                ),
            },
            {
                'section': 'Bước 2 — Thực hiện co giãn Min–Max vào đoạn [0, 1]',
                'lead': f'x_min = {xmin_mm}, x_max = {xmax_mm} → x\'ᵢ = (xᵢ − 10) / 50',
                'text': 'Thay lần lượt từng giá trị vào công thức $x\'_i = (x_i - 10) / 50$:',
                'blocks': [
                    {
                        'type': 'table',
                        'label': 'Bảng kết quả co giãn Min–Max vào [0, 1]',
                        'headers': ['xᵢ'] + [str(x) for x in clean_mm[:6]],
                        'rows': [['x\'ᵢ'] + [f'{v:.2f}' for v in scaled_mm[:6]]],
                    },
                    {
                        'type': 'table',
                        'headers': ['xᵢ'] + [str(x) for x in clean_mm[6:]],
                        'rows': [['x\'ᵢ'] + [f'{v:.2f}' for v in scaled_mm[6:]]],
                    },
                ],
            },
        ],
    })

    # ==================== CHƯƠNG 2 PYTHON (2 bài) ====================
    python_items.append({
        'key': 'py_ch2_arrhythmia',
        'chapter': 2,
        'title': 'Chuẩn hóa Z-score và rời rạc hóa dữ liệu Arrhythmia (UCI)',
        'prompt': 'Tải dữ liệu Arrhythmia từ UCI Machine Learning Repository. Chuẩn hóa các thuộc tính số để có trung bình bằng 0 và độ lệch chuẩn bằng 1. Rời rạc hóa mỗi thuộc tính số thành: (a) 10 đoạn độ rộng bằng nhau (equal-width) và (b) 10 đoạn độ sâu bằng nhau (equal-depth).',
        'keywords': ['StandardScaler', 'Equal-width (pd.cut)', 'Equal-depth (pd.qcut)', 'UCI Arrhythmia'],
        'steps': [
            {
                'section': 'Chương trình Python đầy đủ',
                'lead': 'Xử lý giá trị thiếu "?", chuẩn hóa Z-score và rời rạc hóa 10 bin',
                'text': 'Dùng `pandas` tải dữ liệu từ UCI, thay `?` bằng `NaN` và điền trung bình cột, chuẩn hóa bằng `StandardScaler` (Z-score), sau đó dùng `pd.cut(..., bins=10)` cho equal-width và `pd.qcut(..., q=10, duplicates="drop")` cho equal-depth.',
                'blocks': [{
                    'type': 'code',
                    'label': 'Python (pandas + scikit-learn)',
                    'content': (
                        "import pandas as pd\n"
                        "import numpy as np\n"
                        "from sklearn.preprocessing import StandardScaler\n\n"
                        "# 1. Tải dữ liệu Arrhythmia từ UCI (giá trị thiếu ký hiệu '?')\n"
                        "url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/arrhythmia/arrhythmia.data'\n"
                        "df = pd.read_csv(url, header=None, na_values='?')\n\n"
                        "# Tách các thuộc tính số (bỏ cột nhãn cuối cùng)\n"
                        "X = df.iloc[:, :-1].apply(pd.to_numeric, errors='coerce')\n"
                        "X = X.fillna(X.mean())\n\n"
                        "# 2. Chuẩn hóa Z-score (trung bình = 0, độ lệch chuẩn = 1)\n"
                        "scaler = StandardScaler()\n"
                        "X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)\n\n"
                        "# 3a. Rời rạc hóa 10 đoạn độ rộng bằng nhau (Equal-Width)\n"
                        "X_eq_width = X_scaled.apply(lambda col: pd.cut(col, bins=10, labels=False) if col.nunique() > 1 else 0)\n\n"
                        "# 3b. Rời rạc hóa 10 đoạn độ sâu/tần suất bằng nhau (Equal-Depth)\n"
                        "X_eq_depth = X_scaled.apply(lambda col: pd.qcut(col, q=10, labels=False, duplicates='drop') if col.nunique() > 1 else 0)\n\n"
                        "print('Shape:', X_scaled.shape)\n"
                        "print('Mean (first 3 cols):', X_scaled.iloc[:, :3].mean().round(4).to_dict())\n"
                        "print('Std  (first 3 cols):', X_scaled.iloc[:, :3].std(ddof=0).round(4).to_dict())\n"
                        "print(X_eq_width.iloc[:5, :5])\n"
                        "print(X_eq_depth.iloc[:5, :5])"
                    ),
                }],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch2_boxplot11',
        'chapter': 2,
        'title': 'Tính Q1, Q2, Q3, IQR và vẽ biểu đồ hộp (Boxplot) bằng Python',
        'prompt': 'Cho dãy số liệu: 199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371. Viết chương trình Python tính Q1, Q2, Q3, IQR, xác định giá trị ngoại lai và vẽ minh họa bằng biểu đồ hộp.',
        'keywords': ['matplotlib.pyplot.boxplot', 'numpy.percentile', 'IQR', 'Outlier'],
        'steps': [
            {
                'section': 'Chương trình Python và hình kết quả',
                'lead': 'Tính tứ phân vị và vẽ biểu đồ hộp ngang với matplotlib',
                'text': 'Chương trình tính $Q_1=236, Q_2=278, Q_3=301, \\mathrm{IQR}=65$, hai ngưỡng $[138{,}5;\; 398{,}5]$ và vẽ biểu đồ hộp xác nhận không có điểm ngoại lai.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (numpy + matplotlib)',
                        'content': (
                            "import numpy as np\n"
                            "import matplotlib.pyplot as plt\n\n"
                            "data = [199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371]\n"
                            "q1, q2, q3 = np.percentile(data, [25, 50, 75])\n"
                            "iqr = q3 - q1\n"
                            "lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr\n"
                            "outliers = [x for x in data if x < lower or x > upper]\n"
                            "print(f'Q1={q1}, Q2={q2}, Q3={q3}, IQR={iqr}')\n"
                            "print(f'Khoang hop le: [{lower}, {upper}], Ngoai lai: {outliers}')\n\n"
                            "plt.boxplot(data, vert=False)\n"
                            "plt.title('Bieu do hop day 11 so lieu')\n"
                            "plt.xlabel('Gia tri')\n"
                            "plt.grid(True, axis='x')\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': bp11, 'caption': 'Biểu đồ hộp sinh từ đoạn mã Python trên.'},
                ],
            },
        ],
    })

    # ==================== CHƯƠNG 3: TRỰC QUAN HÓA DỮ LIỆU (4 bài Python) ====================
    p_world, p_2010, p_hist, p_scatter = save_ch3_plots()

    python_items.append({
        'key': 'py_ch3_pop_world',
        'chapter': 3,
        'title': 'Vẽ đồ thị đường dân số thế giới 2016–2025 (HK1 2025–2026)',
        'prompt': (
            'Biết rằng dân số thế giới năm 2016 là 7,43 tỷ người; năm 2020 là 7,79 tỷ người; năm 2022 là 8,02 tỷ người; '
            'năm 2023 là 8,09 tỷ người; năm 2024 là 8,16 tỷ người và năm 2025 là 8,2 tỷ người.\n'
            'Viết chương trình bằng Python thực hiện các yêu cầu sau:\n'
            '- Vẽ đồ thị đường biểu diễn dân số theo thời gian.\n'
            '- Gắn nhãn trục X là "Năm" và trục Y là "Population (tỷ người)".\n'
            '- Thêm tiêu đề "Thay đổi dân số thế giới theo năm".\n'
            '- Đánh dấu các điểm dữ liệu bằng chấm tròn và nối bằng đường đứt.\n'
            '- Hiển thị lưới (grid) của đồ thị.'
        ),
        'keywords': ['matplotlib', 'plt.plot', 'marker="o"', 'linestyle="--"', 'plt.grid(True)'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.plot(..., marker="o", linestyle="--") và plt.grid(True)',
                'text': 'Lưu ý: Trong bản đề thi HK1 2025–2026 có thể ghi nhãn tiếng Anh (`"Years"`, `"Population (billion people)"`, `"Population Change by Year"`), chỉ cần thay đúng chuỗi trong `xlabel`, `ylabel`, `title` theo đề.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "years = [2016, 2020, 2022, 2023, 2024, 2025]\n"
                            "population = [7.43, 7.79, 8.02, 8.09, 8.16, 8.2]\n\n"
                            "plt.plot(years, population, marker='o', linestyle='--')\n"
                            "plt.xlabel('Năm')\n"
                            "plt.ylabel('Population (tỷ người)')\n"
                            "plt.title('Thay đổi dân số thế giới theo năm')\n"
                            "plt.grid(True)\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_world, 'caption': 'Đồ thị đường chấm tròn – nét đứt có lưới sinh từ đoạn mã trên.'},
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch3_pop_2010',
        'chapter': 3,
        'title': 'Vẽ đồ thị đường tăng trưởng dân số 2010–2022 (Đề thi mẫu)',
        'prompt': (
            'Cho dữ liệu về dân số và thời gian như sau:\n'
            'years = [2010, 2012, 2014, 2016, 2018, 2020, 2022]\n'
            'population = [1.2, 1.35, 1.5, 1.65, 1.8, 1.95, 2.1]\n'
            'Viết chương trình trong Python thực hiện:\n'
            '- Vẽ đồ thị đường biểu diễn dân số theo thời gian.\n'
            '- Gắn nhãn trục X là "Năm" và trục Y là "Dân số (triệu người)".\n'
            '- Thêm tiêu đề "Tăng trưởng dân số qua các năm".\n'
            '- Đánh dấu các điểm dữ liệu bằng chấm tròn và nối bằng đường liền.'
        ),
        'keywords': ['matplotlib', 'plt.plot', 'marker="o"', 'linestyle="-"'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.plot(years, population, marker="o", linestyle="-")',
                'text': 'Đặt `marker="o"` cho chấm tròn và `linestyle="-"` (hoặc định dạng rút gọn `"o-"`) cho đường liền.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "years = [2010, 2012, 2014, 2016, 2018, 2020, 2022]\n"
                            "population = [1.2, 1.35, 1.5, 1.65, 1.8, 1.95, 2.1]\n\n"
                            "plt.plot(years, population, marker='o', linestyle='-')\n"
                            "plt.xlabel('Năm')\n"
                            "plt.ylabel('Dân số (triệu người)')\n"
                            "plt.title('Tăng trưởng dân số qua các năm')\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_2010, 'caption': 'Đồ thị đường chấm tròn – nét liền sinh từ đoạn mã trên.'},
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch3_elec_hist',
        'chapter': 3,
        'title': 'Vẽ biểu đồ histogram mức tiêu thụ điện 20 hộ gia đình (Kỳ hè 2026)',
        'prompt': (
            'Mức tiêu thụ điện (kWh mỗi tháng) của 20 hộ gia đình được ghi nhận:\n'
            '120, 130, 140, 150, 160, 170, 180, 200, 210, 220, 230, 130, 140, 145, 155, 165, 175, 185, 195, 205.\n'
            'Viết chương trình Python thực hiện:\n'
            '- Vẽ biểu đồ histogram thể hiện phân phối mức tiêu thụ điện của 20 hộ.\n'
            '- Gắn nhãn trục X là "Monthly electricity consumption (kWh)" và trục Y là "Frequency".\n'
            '- Thêm tiêu đề "Distribution of Monthly Electricity Consumption".\n'
            '- Chia histogram thành 5 bins.\n'
            '- Thêm đường viền cho mỗi cột và hiển thị lưới (grid).'
        ),
        'keywords': ['plt.hist', 'bins=5', 'edgecolor="black"', 'plt.grid(True)'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.hist(consumption, bins=5, edgecolor="black")',
                'text': 'Tham số `bins=5` chia thành 5 khoảng đều nhau, `edgecolor="black"` thêm đường viền cột, và `plt.grid(True)` bật lưới.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "consumption = [\n"
                            "    120, 130, 140, 150, 160, 170, 180, 200, 210, 220,\n"
                            "    230, 130, 140, 145, 155, 165, 175, 185, 195, 205\n"
                            "]\n\n"
                            "plt.hist(consumption, bins=5, edgecolor='black')\n"
                            "plt.xlabel('Monthly electricity consumption (kWh)')\n"
                            "plt.ylabel('Frequency')\n"
                            "plt.title('Distribution of Monthly Electricity Consumption')\n"
                            "plt.grid(True)\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_hist, 'caption': 'Biểu đồ histogram 5 bins có đường viền cột và lưới.'},
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch3_scatter_hw',
        'chapter': 3,
        'title': 'Vẽ biểu đồ phân tán (Scatter plot) chiều cao và cân nặng 10 người',
        'prompt': (
            'Cho dữ liệu về chiều cao và cân nặng của 10 người như sau:\n'
            'height = [150, 155, 160, 165, 170, 172, 175, 178, 180, 185]\n'
            'weight = [45, 48, 52, 56, 60, 63, 65, 70, 72, 78]\n'
            'Viết chương trình Python thực hiện các yêu cầu:\n'
            '- Vẽ scatter plot với chiều cao trên trục X và cân nặng trên trục Y.\n'
            '- Dùng màu sắc khác nhau (ví dụ: đỏ) và kích thước điểm là 60.\n'
            '- Thêm tiêu đề "Mối quan hệ giữa chiều cao và cân nặng".\n'
            '- Hiển thị lưới (grid) của đồ thị.'
        ),
        'keywords': ['plt.scatter', 'color="red"', 's=60', 'plt.grid(True)'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.scatter(height, weight, color="red", s=60) và plt.grid(True)',
                'text': 'Tham số `color="red"` chọn màu đỏ cho các điểm phân tán, `s=60` quy định kích thước điểm bằng 60 và `plt.grid(True)` hiển thị lưới.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "height = [150, 155, 160, 165, 170, 172, 175, 178, 180, 185]\n"
                            "weight = [45, 48, 52, 56, 60, 63, 65, 70, 72, 78]\n\n"
                            "plt.scatter(height, weight, color='red', s=60)\n"
                            "plt.xlabel('Chiều cao (cm)')\n"
                            "plt.ylabel('Cân nặng (kg)')\n"
                            "plt.title('Mối quan hệ giữa chiều cao và cân nặng')\n"
                            "plt.grid(True)\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_scatter, 'caption': 'Biểu đồ scatter plot chiều cao – cân nặng (màu đỏ, s = 60, có lưới).'},
                ],
            },
        ],
    })

    # ==================== CHƯƠNG 4: HỌC MÁY (7 bài Lý thuyết & Bài tính) ====================
    # 4.1 (HK1 2025-2026 Câu 4 + Bài 4.1): Mục tiêu đánh giá + 1000 ảnh gà/vịt/ngan
    cm_an = np.array([[250, 20, 30], [10, 300, 40], [15, 30, 305]], dtype=float)
    labels_an = ['Gà', 'Vịt', 'Ngan']
    acc_an = np.trace(cm_an) / cm_an.sum()
    rows_an = []
    precs_an, recs_an, f1s_an = [], [], []
    for i, lb in enumerate(labels_an):
        tp = cm_an[i, i]
        fp = cm_an[:, i].sum() - tp
        fn = cm_an[i, :].sum() - tp
        tn = cm_an.sum() - tp - fp - fn
        p = tp / (tp + fp)
        r = tp / (tp + fn)
        f1 = 2 * p * r / (p + r)
        precs_an.append(p); recs_an.append(r); f1s_an.append(f1)
        rows_an.append([lb, f'{int(tp)}', f'{int(fp)}', f'{int(fn)}', f'{int(tn)}', f'{p:.4f}', f'{r:.4f}', f'{f1:.4f}'])
    macro_p_an, macro_r_an, macro_f1_an = np.mean(precs_an), np.mean(recs_an), np.mean(f1s_an)
    theory_calc.append({
        'key': 'ch4_animals_1000',
        'chapter': 4,
        'title': 'Đánh giá mô hình phân loại 3 lớp (1000 ảnh gà, vịt, ngan — HK1 2025–2026)',
        'prompt': (
            'a) Mục tiêu của việc đánh giá mô hình là gì? Nêu các độ đo đánh giá cho mô hình phân loại: Accuracy, Precision, Recall, F1-score?\n'
            'b) Giả sử có 1000 ảnh cần phân loại: gà (300), vịt (350), ngan (350). Kết quả dự đoán của mô hình X:\n'
            '- 300 ảnh gà: 250 đúng, 20 nhầm vịt, 30 nhầm ngan.\n'
            '- 350 ảnh vịt: 300 đúng, 10 nhầm gà, 40 nhầm ngan.\n'
            '- 350 ảnh ngan: 305 đúng, 15 nhầm gà, 30 nhầm vịt.\n'
            'Lập ma trận nhầm lẫn, tính Accuracy, Precision, Recall, F1-score và nhận xét.'
        ),
        'keywords': ['Confusion Matrix', 'Accuracy', 'Precision', 'Recall', 'F1-score'],
        'steps': [
            {
                'section': 'Câu (a) — Mục tiêu đánh giá mô hình và các độ đo phân loại (Giáo trình tr. 136–137)',
                'lead': 'Mục tiêu và 4 độ đo chuẩn',
                'text': (
                    '• **Mục tiêu đánh giá mô hình:** Đo lường mức độ chính xác và khả năng tổng quát hóa của mô hình trên dữ liệu mới, phát hiện hiện tượng quá khớp (overfitting)/chưa khớp (underfitting), và làm cơ sở so sánh, lựa chọn mô hình tối ưu.\n'
                    '• **Accuracy:** Tỷ lệ dự đoán đúng trên tổng số mẫu (phù hợp khi các lớp cân bằng).\n'
                    '• **Precision:** Trong các mẫu mô hình dự đoán là dương, bao nhiêu phần trăm thực sự dương (giảm báo động giả FP).\n'
                    '• **Recall:** Trong các mẫu thực sự dương, mô hình phát hiện đúng được bao nhiêu phần trăm (giảm bỏ sót FN).\n'
                    '• **F1-score:** Trung bình điều hòa giữa Precision và Recall, cân bằng cả hai tiêu chí.'
                ),
                'formula': r'\mathrm{Acc}=\frac{TP+TN}{N},\quad P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad F_1=\frac{2PR}{P+R}',
            },
            {
                'section': 'Câu (b) — Ma trận nhầm lẫn và các độ đo từng lớp',
                'lead': 'Hàng = Nhãn thực tế, Cột = Nhãn dự đoán',
                'text': f'Tổng số dự đoán đúng $= 250 + 300 + 305 = 855$ trên $1000$ ảnh $\\Rightarrow \\mathrm{{Accuracy}} = \\frac{{855}}{{1000}} = {acc_an:.4f}\\; (85{{,}}5\\%)$.',
                'blocks': [
                    {
                        'type': 'table',
                        'label': 'Ma trận nhầm lẫn (Confusion Matrix)',
                        'headers': ['Thực tế \\ Dự đoán', 'Gà', 'Vịt', 'Ngan', 'Tổng thực tế'],
                        'rows': [
                            ['Gà', '250', '20', '30', '300'],
                            ['Vịt', '10', '300', '40', '350'],
                            ['Ngan', '15', '30', '305', '350'],
                            ['Tổng dự đoán', '275', '350', '375', '1000'],
                        ],
                    },
                    {
                        'type': 'table',
                        'label': 'Các độ đo theo từng lớp (One-vs-Rest) và trung bình Macro',
                        'headers': ['Lớp', 'TP', 'FP', 'FN', 'TN', 'Precision', 'Recall', 'F1-score'],
                        'rows': rows_an + [['Macro-avg', '—', '—', '—', '—', f'{macro_p_an:.4f}', f'{macro_r_an:.4f}', f'{macro_f1_an:.4f}']],
                    },
                ],
            },
            {
                'section': 'Câu (b) — Nhận xét độ chính xác của mô hình',
                'lead': 'Đánh giá tổng quan',
                'text': (
                    '• Mô hình đạt độ chính xác tổng thể khá tốt ($85{,}5\\%$, Macro-F1 $\\approx 85{,}76\\%$), các lớp phân bố cân bằng và đều có $F_1 > 84\\%$.\n'
                    '• Lớp Gà có Precision cao nhất ($90{,}91\\%$) nhưng Recall thấp nhất ($83{,}33\\%$); nhầm lẫn nhiều nhất xảy ra giữa Vịt và Ngan (40 Vịt → Ngan và 30 Ngan → Vịt).'
                ),
            },
        ],
    })

    # 4.2 (Đề mẫu Câu 4 + Bài 4.3): MSE và MAE (11 SV)
    genders = [1,2,1,2,2,1,2,2,1,1,1]
    hours   = [5,10,5,3,8,5,8,5,6,11,2]
    y_true  = [70,93,69,74,88,69,79,80,78,97,70]
    y_pred  = [42.5 + 7.942*g + 3.235*h for g, h in zip(genders, hours)]
    errs    = [yt - yp for yt, yp in zip(y_true, y_pred)]
    abs_e   = [abs(e) for e in errs]
    sq_e    = [e**2 for e in errs]
    mae_v   = sum(abs_e) / len(y_true)
    mse_v   = sum(sq_e) / len(y_true)
    rmse_v  = math.sqrt(mse_v)
    theory_calc.append({
        'key': 'ch4_mse_mae_11',
        'chapter': 4,
        'title': 'Đánh giá mô hình hồi quy bằng MSE và MAE (bảng 11 sinh viên — Đề thi mẫu)',
        'prompt': (
            'a) Nêu các độ đo đánh giá mô hình hồi quy: MSE và MAE?\n'
            'b) Cho bảng dữ liệu 11 sinh viên (Giới tính: 1=nữ, 2=nam; Giờ ôn tập; Điểm thi cuối kỳ). '
            'Mô hình dự đoán: Diemthi = 42.5 + 7.942*(Giới tính) + 3.235*(Giờ ôn tập). '
            'Tính các độ đo MSE và MAE cho mô hình và nhận xét.'
        ),
        'promptTable': {
            'headers': ['STT'] + [str(i) for i in range(1, 12)],
            'rows': [
                ['Giới tính'] + [str(v) for v in genders],
                ['Giờ ôn tập'] + [str(v) for v in hours],
                ['Điểm cuối kỳ'] + [str(v) for v in y_true],
            ],
        },
        'keywords': ['Hồi quy', 'MSE', 'MAE', 'RMSE'],
        'steps': [
            {
                'section': 'Câu (a) — Định nghĩa và công thức MSE, MAE (Giáo trình tr. 138)',
                'lead': 'Mean Absolute Error (MAE) và Mean Squared Error (MSE)',
                'text': (
                    '• **MAE:** Trung bình cộng giá trị tuyệt đối sai số giữa giá trị thực $y_i$ và dự đoán $\\hat{y}_i$. Ưu điểm: cùng đơn vị gốc, ít nhạy cảm với ngoại lai.\n'
                    '• **MSE:** Trung bình cộng bình phương sai số. Ưu điểm: phạt nặng các sai số lớn, khả vi thuận tiện tối ưu hóa; nhược điểm: đơn vị là bình phương đơn vị gốc.'
                ),
                'formula': r'\mathrm{MAE} = \frac{1}{n}\sum_{i=1}^{n} |y_i - \hat{y}_i|, \qquad \mathrm{MSE} = \frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2',
            },
            {
                'section': 'Câu (b) — Bảng tính sai số từng sinh viên',
                'lead': 'Tính ŷᵢ = 42,5 + 7,942·(Giới tính) + 3,235·(Giờ ôn tập)',
                'text': f'Tổng $|y_i - \\hat{{y}}_i| = {sum(abs_e):.3f}$, tổng $(y_i - \\hat{{y}}_i)^2 = {sum(sq_e):.4f}$ với $n = 11$.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng chi tiết giá trị dự đoán và sai số',
                    'headers': ['STT', 'Giới tính', 'Giờ ôn', 'Thực tế yᵢ', 'Dự đoán ŷᵢ', '|yᵢ - ŷᵢ|', '(yᵢ - ŷᵢ)²'],
                    'rows': [[str(i+1), str(genders[i]), str(hours[i]), str(y_true[i]), f'{y_pred[i]:.3f}', f'{abs_e[i]:.3f}', f'{sq_e[i]:.4f}'] for i in range(11)],
                }],
            },
            {
                'section': 'Câu (b) — Kết quả MSE, MAE và nhận xét',
                'lead': 'Thay tổng vào công thức với n = 11',
                'text': (
                    f'• Sai số tuyệt đối trung bình $\\mathrm{{MAE}} \\approx {mae_v:.4f}$ điểm (trên thang 100 điểm, tương đương sai lệch trung bình khoảng $4{{,}}4\\%$), $\\mathrm{{RMSE}} = \\sqrt{{\\mathrm{{MSE}}}} \\approx {rmse_v:.4f}$ điểm.\n'
                    '• Nhận xét: Mô hình hồi quy dự đoán điểm thi khá sát thực tế ở đa số sinh viên, nhưng có một vài điểm lệch mạnh (STT 11 lệch $+13{,}088$ điểm, STT 7 lệch $-5{,}264$ điểm) làm cho $\\mathrm{MSE}$ lớn hơn đáng kể so với $\\mathrm{MAE}^2$.'
                ),
                'formula': rf'\mathrm{{MAE}} = \frac{{{sum(abs_e):.3f}}}{{11}} \approx {mae_v:.4f}, \qquad \mathrm{{MSE}} = \frac{{{sum(sq_e):.4f}}}{{11}} \approx {mse_v:.4f}',
            },
        ],
    })

    # 4.3 (Kỳ hè 2026 Câu 3): 200 ảnh phương tiện
    cm_v = np.array([[85, 5, 10], [5, 45, 10], [7, 3, 30]], dtype=float)
    labels_v = ['Xe máy', 'Xe đạp', 'Xe đạp điện']
    acc_v = np.trace(cm_v) / cm_v.sum()
    rows_v = []
    pv, rv, f1v = [], [], []
    for i, lb in enumerate(labels_v):
        tp = cm_v[i, i]; fp = cm_v[:, i].sum() - tp; fn = cm_v[i, :].sum() - tp; tn = cm_v.sum() - tp - fp - fn
        p = tp / (tp + fp); r = tp / (tp + fn); f1 = 2 * p * r / (p + r)
        pv.append(p); rv.append(r); f1v.append(f1)
        rows_v.append([lb, f'{int(tp)}', f'{int(tn)}', f'{int(fp)}', f'{int(fn)}', f'{p:.4f}', f'{r:.4f}', f'{f1:.4f}'])
    theory_calc.append({
        'key': 'ch4_vehicles_200',
        'chapter': 4,
        'title': 'Ma trận nhầm lẫn & các độ đo phân loại 3 lớp (200 ảnh phương tiện — Kỳ hè 2026)',
        'prompt': (
            'Hệ thống phân loại 200 ảnh thành 3 lớp: Xe máy (100), Xe đạp (60), Xe đạp điện (40):\n'
            '- 100 Xe máy: 85 đúng, 5 nhầm Xe đạp, 10 nhầm Xe đạp điện.\n'
            '- 60 Xe đạp: 45 đúng, 5 nhầm Xe máy, 10 nhầm Xe đạp điện.\n'
            '- 40 Xe đạp điện: 30 đúng, 7 nhầm Xe máy, 3 nhầm Xe đạp.\n'
            'a) Lập Ma trận nhầm lẫn và xác định TP, TN, FP, FN cho từng lớp.\n'
            'b) Tính Accuracy, Precision, Recall và F1-score.'
        ),
        'keywords': ['Confusion Matrix', 'TP, TN, FP, FN', 'Accuracy', 'Macro-average'],
        'steps': [
            {
                'section': 'Câu (a) — Ma trận nhầm lẫn và TP, TN, FP, FN',
                'lead': 'Lập bảng 3×3 (Hàng = Thực tế, Cột = Dự đoán)',
                'text': 'Với bài toán đa lớp, TP/TN/FP/FN được xác định theo từng lớp theo chiến lược One-vs-Rest:',
                'blocks': [
                    {
                        'type': 'table',
                        'label': 'Ma trận nhầm lẫn 3 lớp phương tiện',
                        'headers': ['Thực tế \\ Dự đoán', 'Xe máy', 'Xe đạp', 'Xe đạp điện', 'Tổng thực tế'],
                        'rows': [
                            ['Xe máy', '85', '5', '10', '100'],
                            ['Xe đạp', '5', '45', '10', '60'],
                            ['Xe đạp điện', '7', '3', '30', '40'],
                            ['Tổng dự đoán', '97', '53', '50', '200'],
                        ],
                    },
                ],
            },
            {
                'section': 'Câu (b) — Tính Accuracy, Precision, Recall, F1-score',
                'lead': 'Accuracy toàn cục = (85 + 45 + 30) / 200 = 0,8000 (80%)',
                'text': f'Tính từng lớp và trung bình Macro (Precision={np.mean(pv):.4f}, Recall={np.mean(rv):.4f}, F1={np.mean(f1v):.4f}):',
                'formula': rf'\mathrm{{Accuracy}} = \frac{{85 + 45 + 30}}{{200}} = \frac{{160}}{{200}} = {acc_v:.4f} \; (80\%)',
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng tổng hợp TP, TN, FP, FN và các độ đo',
                    'headers': ['Lớp', 'TP', 'TN', 'FP', 'FN', 'Precision', 'Recall', 'F1-score'],
                    'rows': rows_v + [['Macro-avg', '—', '—', '—', '—', f'{np.mean(pv):.4f}', f'{np.mean(rv):.4f}', f'{np.mean(f1v):.4f}']],
                }],
            },
        ],
    })

    # 4.4 (Kỳ hè 2026 Câu 4): Bag-of-bigrams 4 câu tiếng Anh
    sents_en = [
        "We often play football on Sunday.",
        "They often play football on Monday.",
        "We often watch football on Sunday.",
        "They often watch tennis on Monday.",
    ]
    def tokenize_en(s):
        return [w.lower() for w in re.findall(r"[A-Za-z]+", s)]
    sent_bigrams = []
    vocab_bg = set()
    for s in sents_en:
        toks = tokenize_en(s)
        bgs = [f"{toks[i]} {toks[i+1]}" for i in range(len(toks)-1)]
        sent_bigrams.append(bgs)
        vocab_bg.update(bgs)
    vocab_bg = sorted(vocab_bg)
    bg_rows = []
    for idx_s, bgs in enumerate(sent_bigrams, 1):
        vec = [bgs.count(v) for v in vocab_bg]
        bg_rows.append([f'Câu {idx_s}'] + [str(c) for c in vec])
    theory_calc.append({
        'key': 'ch4_bigrams',
        'chapter': 4,
        'title': 'Từ điển Bigrams và vector đặc trưng Bag-of-Bigrams (Kỳ hè 2026)',
        'prompt': (
            'Cho đoạn văn sau:\n'
            '"We often play football on Sunday. They often play football on Monday. We often watch football on Sunday. They often watch tennis on Monday."\n'
            'a) Hãy xác định từ điển gồm các bigrams cho đoạn văn trên và sắp xếp theo thứ tự bảng chữ cái.\n'
            'b) Xác định các vector đặc trưng cho mỗi câu trong đoạn trên bằng phương pháp "bag-of-bigrams", với từ điển ở câu a).'
        ),
        'keywords': ['N-gram', 'Bigram', 'Bag-of-bigrams', 'Trích chọn đặc trưng văn bản'],
        'steps': [
            {
                'section': 'Câu (a) — Từ điển các Bigrams sắp xếp theo thứ tự bảng chữ cái',
                'lead': f'Chuẩn hóa chữ thường, bỏ dấu câu → thu được {len(vocab_bg)} bigrams duy nhất',
                'text': 'Tách từng cặp 2 từ liên tiếp trong mỗi câu rồi loại trùng và sắp xếp A → Z:\n' + ', '.join(f'`{i+1}. {w}`' for i, w in enumerate(vocab_bg)) + '.',
            },
            {
                'section': 'Câu (b) — Vector đặc trưng Bag-of-Bigrams cho 4 câu',
                'lead': f'Mỗi câu biểu diễn thành vector {len(vocab_bg)} chiều đếm tần suất xuất hiện của từng bigram',
                'text': 'Ký hiệu các cột từ `1` đến `' + str(len(vocab_bg)) + '` tương ứng đúng thứ tự từ điển câu (a):',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận vector đặc trưng Bag-of-Bigrams (4 câu × 12 chiều)',
                    'headers': ['Câu \\ Bigram'] + [f'{i+1}. {w}' for i, w in enumerate(vocab_bg)],
                    'rows': bg_rows,
                }],
            },
        ],
    })

    # 4.5 (Bài 4.2): 2000 ảnh ung thư da (1800 bệnh, 200 không bệnh)
    tp_s, fn_s, tn_s, fp_s = 1600, 200, 170, 30
    acc_s = (tp_s + tn_s) / 2000
    prec_s = tp_s / (tp_s + fp_s)
    rec_s = tp_s / (tp_s + fn_s)
    f1_s = 2 * prec_s * rec_s / (prec_s + rec_s)
    theory_calc.append({
        'key': 'ch4_skin_2000',
        'chapter': 4,
        'title': 'Đánh giá mô hình phân loại nhị phân (2000 ảnh ung thư da)',
        'prompt': (
            'Giả sử có 2000 ảnh cần phân loại bệnh nhân có bị bệnh ung thư da hay không (1800 ảnh mắc bệnh, 200 ảnh không mắc bệnh). Mô hình X dự đoán:\n'
            '• Trong 1800 ảnh mắc bệnh: 1600 dự đoán đúng, 200 dự đoán sai.\n'
            '• Trong 200 ảnh không mắc bệnh: 170 dự đoán đúng, 30 dự đoán sai.\n'
            'Tính các độ đo Accuracy, Precision, Recall, F1-score và nhận xét về độ chính xác của mô hình.'
        ),
        'keywords': ['Phân loại nhị phân', 'Dữ liệu mất cân bằng', 'Recall trong y tế'],
        'steps': [
            {
                'section': 'Bước 1 — Xác định TP, FN, TN, FP',
                'lead': 'Chọn lớp Dương (Positive) = "Bị ung thư da"',
                'text': 'Ta có $TP = 1600$, $FN = 200$, $TN = 170$, $FP = 30$ (tổng $N = 2000$).',
                'blocks': [{
                    'type': 'table',
                    'headers': ['Thực tế \\ Dự đoán', 'Dự đoán Bệnh (+)', 'Dự đoán Không bệnh (−)'],
                    'rows': [['Thực tế Bệnh (+)', 'TP = 1600', 'FN = 200'], ['Thực tế Không bệnh (−)', 'FP = 30', 'TN = 170']],
                }],
            },
            {
                'section': 'Bước 2 — Tính Accuracy, Precision, Recall, F1-score và nhận xét',
                'lead': 'Thay số vào 4 công thức',
                'text': (
                    '• **Nhận xét:** Tập dữ liệu bị **mất cân bằng mạnh** (90% bệnh vs 10% không bệnh). '
                    'Mô hình có Precision rất cao ($98{,}16\\%$) và F1-score tốt ($93{,}29\\%$). '
                    'Tuy nhiên trong bài toán y tế chẩn đoán ung thư, việc bỏ sót $FN = 200$ bệnh nhân (Recall $= 88{,}89\\%$, tức còn $11{,}11\\%$ ca bệnh bị đoán nhầm là bình thường) là rủi ro cao — cần ưu tiên tinh chỉnh ngưỡng để tăng **Recall**.'
                ),
                'formula': (
                    rf'\mathrm{{Acc}} = \frac{{1600+170}}{{2000}} = {acc_s:.4f},\quad '
                    rf'P = \frac{{1600}}{{1630}} \approx {prec_s:.4f},\quad '
                    rf'R = \frac{{1600}}{{1800}} \approx {rec_s:.4f},\quad '
                    rf'F_1 \approx {f1_s:.4f}'
                ),
            },
        ],
    })

    # 4.6 (Bài 4.4): Bag-of-words đoạn văn tiếng Việt (5 câu)
    vi_sents = [
        "Trong một khu vườn rộng, có nhiều người thích những hoạt động khác nhau.",
        "Lan yêu thích việc vẽ tranh và đọc sách.",
        "An cũng thích vẽ tranh, nhưng bạn ấy không thích đọc sách.",
        "Hoa không thích vẽ tranh, nhưng bạn ấy rất thích đọc sách và chơi piano.",
        "Hoàng không hề thích cả hai hoạt động này, thay vào đó bạn ấy thích chơi thể thao và đi du lịch.",
    ]
    def tok_vi(s):
        return [w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]
    vi_toks = [tok_vi(s) for s in vi_sents]
    vi_vocab = sorted(set(w for ts in vi_toks for w in ts))
    # Represent compactly as sparse/full vector listing
    vi_vec_lines = []
    for i, ts in enumerate(vi_toks, 1):
        vec = [ts.count(w) for w in vi_vocab]
        nz = ', '.join(f'{w}:{ts.count(w)}' for w in vi_vocab if ts.count(w) > 0)
        vi_vec_lines.append([f'Câu {i}', '[' + ','.join(str(x) for x in vec) + ']', nz])
    theory_calc.append({
        'key': 'ch4_bow_vi',
        'chapter': 4,
        'title': 'Từ điển và vector đặc trưng Bag-of-Words (đoạn văn tiếng Việt)',
        'prompt': (
            'Xác định từ điển và các vector đặc trưng của các câu văn trong đoạn văn sau bằng phương pháp "bag-of-words":\n'
            '"Trong một khu vườn rộng, có nhiều người thích những hoạt động khác nhau. Lan yêu thích việc vẽ tranh và đọc sách. '
            'An cũng thích vẽ tranh, nhưng bạn ấy không thích đọc sách. Hoa không thích vẽ tranh, nhưng bạn ấy rất thích đọc sách và chơi piano. '
            'Hoàng không hề thích cả hai hoạt động này, thay vào đó bạn ấy thích chơi thể thao và đi du lịch."'
        ),
        'keywords': ['Bag-of-Words (BoW)', 'Từ điển (Vocabulary)', 'Vector tần suất từ'],
        'steps': [
            {
                'section': 'Bước 1 — Tiền xử lý và lập từ điển (tách theo đơn vị tiếng/từ đơn)',
                'lead': f'Chuyển chữ thường, loại dấu câu → từ điển gồm {len(vi_vocab)} từ sắp xếp A–Z',
                'text': (
                    'Từ điển $V$ (đánh số $1 \\dots ' + str(len(vi_vocab)) + '$): '
                    + ', '.join(f'`{i+1}:{w}`' for i, w in enumerate(vi_vocab)) + '.\n'
                    '*(Lưu ý: Nếu dùng bộ tách từ ghép tiếng Việt như `hoạt_động`, `vẽ_tranh`, `đọc_sách`, `bạn_ấy`, `thể_thao`, `du_lịch`... thì số chiều từ điển sẽ gọn hơn theo cùng nguyên tắc đếm tần suất.)*'
                ),
            },
            {
                'section': 'Bước 2 — Vector đặc trưng Bag-of-Words cho 5 câu',
                'lead': f'Mỗi câu là vector {len(vi_vocab)} chiều ghi số lần xuất hiện của từng từ trong V',
                'text': 'Bảng dưới liệt kê đầy đủ vector nhị phân/tần suất theo đúng thứ tự từ điển $V$ cùng các thành phần khác $0$ để dễ kiểm tra:',
                'blocks': [{
                    'type': 'table',
                    'label': 'Vector đặc trưng Bag-of-Words của 5 câu',
                    'headers': ['Câu', 'Các từ xuất hiện (từ: tần suất)'],
                    'rows': [[r[0], r[2]] for r in vi_vec_lines],
                }],
            },
        ],
    })

    # 4.7 (Đề cương ôn tập INT14150 2025-2026): TF-IDF đoạn văn 4 câu An & Hồng
    ah_sents = [
        'An và Hồng chơi thân với nhau.',
        'Nhưng họ có sở thích khác nhau.',
        'An thích đi du lịch nhưng ghét mua sắm.',
        'Hồng thích đi mua sắm nhưng ghét đi du lịch.',
    ]
    ah_toks = [tok_vi(s) for s in ah_sents]
    ah_vocab = sorted(set(w for ts in ah_toks for w in ts))
    N_ah = len(ah_toks)
    ah_df = {w: sum(1 for ts in ah_toks if w in ts) for w in ah_vocab}
    ah_idf_std = {w: math.log(N_ah / ah_df[w]) for w in ah_vocab}
    ah_rows = []
    for idx_w, w in enumerate(ah_vocab, 1):
        vals = []
        for ts in ah_toks:
            tf = ts.count(w) / len(ts)
            vals.append(f'{tf * ah_idf_std[w]:.4f}' if tf > 0 else '0')
        ah_rows.append([str(idx_w), w, str(ah_df[w]), f'{ah_idf_std[w]:.4f}'] + vals)
    theory_calc.append({
        'key': 'ch4_tfidf_anhong',
        'chapter': 4,
        'title': 'Từ điển và vector đặc trưng TF-IDF cho đoạn văn tiếng Việt (4 câu)',
        'prompt': (
            'Xác định từ điển và các vector đặc trưng của các câu văn trong đoạn văn sau bằng phương pháp TF-IDF:\n'
            '"An và Hồng chơi thân với nhau. Nhưng họ có sở thích khác nhau. An thích đi du lịch nhưng ghét mua sắm. Hồng thích đi mua sắm nhưng ghét đi du lịch."'
        ),
        'keywords': ['TF-IDF', 'Term Frequency (TF)', 'Inverse Document Frequency (IDF)', 'Từ điển'],
        'note': 'Dùng chuẩn TF = count(t,d)/|d| và IDF = ln(|D|/df(t)) (|D| = 4 câu). Nếu áp dụng bản làm mượt của slide IDF_smooth = ln(|D|/(df(t)+1)) hoặc sklearn (ln((|D|+1)/(df+1))+1) thì tính tương tự bằng cách thay giá trị cột IDF.',
        'steps': [
            {
                'section': 'Bước 1 — Tiền xử lý, lập từ điển V và công thức TF-IDF',
                'lead': f'Tách thành |D| = 4 câu (độ dài 7, 7, 9, 10 tiếng) → từ điển gồm {len(ah_vocab)} từ đơn',
                'text': (
                    'Chuẩn hóa chữ thường, bỏ dấu câu và sắp xếp từ điển $V$ theo bảng chữ cái ($1 \\dots ' + str(len(ah_vocab)) + '$): '
                    + ', '.join(f'`{w}`' for w in ah_vocab) + '.\n'
                    'Công thức áp dụng với $|D| = 4$ tài liệu (câu):'
                ),
                'formula': r'\mathrm{TF}(t, d) = \frac{f_{t,d}}{|d|}, \qquad \mathrm{IDF}(t) = \ln\!\left(\frac{|D|}{\mathrm{df}(t)}\right), \qquad \mathrm{TF\text{-}IDF}(t, d) = \mathrm{TF}(t, d)\cdot \mathrm{IDF}(t)',
            },
            {
                'section': 'Bước 2 — Bảng giá trị IDF và vector đặc trưng TF-IDF của 4 câu',
                'lead': f'Mỗi cột Câu 1..Câu 4 chính là vector TF-IDF {len(ah_vocab)} chiều tương ứng (từ xuất hiện ở 3/4 câu có IDF nhỏ hơn từ hiếm)',
                'text': 'Các giá trị $\\mathrm{IDF}$ theo tần suất tài liệu $\\mathrm{df}$: $\\mathrm{df}=1 \\Rightarrow \\ln 4 \\approx 1{,}3863$; $\\mathrm{df}=2 \\Rightarrow \\ln 2 \\approx 0{,}6931$; $\\mathrm{df}=3 \\Rightarrow \\ln(4/3) \\approx 0{,}2877$.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng IDF và tọa độ vector TF-IDF của 4 câu văn',
                    'headers': ['#', 'Từ t', 'df(t)', 'IDF(t)', 'Câu 1 (7 từ)', 'Câu 2 (7 từ)', 'Câu 3 (9 từ)', 'Câu 4 (10 từ)'],
                    'rows': ah_rows,
                }],
            },
        ],
    })

    # ==================== CHƯƠNG 6: HỆ KHUYẾN NGHỊ (7 bài Lý thuyết & Tính + 3 bài Python) ====================
    cf_theory_step = {
        'section': 'Câu (a) — Ý tưởng lọc cộng tác dựa trên người dùng (User-User CF)',
        'lead': 'Gợi ý dựa trên những người dùng có hành vi đánh giá tương tự (Giáo trình mục 6.3)',
        'text': (
            '• **Ý tưởng cốt lõi:** Hai người dùng có lịch sử đánh giá tương đồng nhau trên các sản phẩm đã cùng xem thì có xu hướng đánh giá giống nhau trên các sản phẩm mới.\n'
            '• **Quy trình theo giáo trình (tr. 186–188):**\n'
            '  1. Tính trung bình đánh giá $\\bar{r}_u$ của từng người dùng và chuẩn hóa ma trận bằng cách trừ $\\bar{r}_u$ (ô thiếu điền $0$).\n'
            '  2. Tính độ tương đồng giữa người dùng mục tiêu với các người dùng khác bằng hàm Cosine trên vector đã chuẩn hóa (tương đương Pearson).\n'
            '  3. Chọn $k$ người dùng lân cận tương đồng nhất đã đánh giá sản phẩm $i$ và dự đoán theo trung bình có trọng số (6.10): '
            '$\\hat{r}_{u,i} = \\bar{r}_u + \\frac{\\sum_{v \\in N(u,i)} \\operatorname{sim}(u,v)(r_{v,i} - \\bar{r}_v)}{\\sum_{v \\in N(u,i)} |\\operatorname{sim}(u,v)|}$.'
        ),
    }

    # 6.1 (HK1 2025-2026 Câu 5): 4 người A-D × 5 SP, dự đoán C cho SP 3
    m61 = [[2,3,4,None,5], [3,None,4,3,4], [5,4,None,3,None], [4,None,3,3,5]]
    u61 = ['A','B','C','D']
    it61 = ['SP1','SP2','SP3','SP4','SP5']
    means61, norm61, sims61, chosen61, pred61 = centered_cosine_cf(m61, u61, it61, 'C', 'SP3', k=1)
    _, _, _, chosen61_all, pred61_all = centered_cosine_cf(m61, u61, it61, 'C', 'SP3', k=None)
    theory_calc.append({
        'key': 'ch6_cf_4x5',
        'chapter': 6,
        'title': 'Lọc cộng tác User-User CF (4 người × 5 sản phẩm — HK1 2025–2026)',
        'prompt': (
            'a) Nêu ý tưởng của lọc cộng tác dựa trên người dùng (user-user collaborative filtering)?\n'
            'b) Cho Utility matrix đánh giá của 4 người dùng A, B, C, D với 5 sản phẩm. '
            'Tìm người dùng có độ tương đồng cao nhất với người dùng C và dự đoán đánh giá của người dùng C với sản phẩm 3.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'SP 1', 'SP 2', 'SP 3', 'SP 4', 'SP 5'],
            'rows': [['A','2','3','4','-','5'], ['B','3','-','4','3','4'], ['C','5','4','-','3','-'], ['D','4','-','3','3','5']],
        },
        'keywords': ['User-User CF', 'Chuẩn hóa ma trận', 'Cosine similarity', 'Dự đoán rating'],
        'steps': [
            cf_theory_step,
            {
                'section': 'Câu (b) — Bước 1: Tính trung bình và chuẩn hóa Utility Matrix',
                'lead': 'Trừ trung bình từng người dùng, điền 0 cho ô trống',
                'text': ', '.join(f'$\\bar{{r}}_{u} = {means61[u]:.2f}$' for u in u61) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Utility Matrix đã chuẩn hóa (r - r̄_u)',
                    'headers': ['Người dùng', 'r̄_u', 'SP 1', 'SP 2', 'SP 3', 'SP 4', 'SP 5'],
                    'rows': [[u, f'{means61[u]:.2f}'] + [f'{v:.2f}' for v in norm61[u]] for u in u61],
                }],
            },
            {
                'section': 'Câu (b) — Bước 2: Tính độ tương đồng Cosine với người dùng C & dự đoán SP 3',
                'lead': f'Người dùng tương đồng cao nhất với C là người dùng {chosen61[0]}',
                'text': (
                    '• Độ tương đồng với C: ' + ', '.join(f'$\\operatorname{{sim}}(C,{u}) = {sims61[u]:.4f}$' for u in ['A','B','D']) + '.\n'
                    f'• Người dùng có độ tương đồng cao nhất với C là **{chosen61[0]}** ($\\operatorname{{sim}}(C,{chosen61[0]}) = {sims61[chosen61[0]]:.4f}$).\n'
                    f'• Dự đoán cho C với SP 3 dựa trên lân cận gần nhất ({chosen61[0]}): $\\hat{{r}}_{{C,3}} = {means61["C"]:.2f} + ({norm61[chosen61[0]][2]:.2f}) = {pred61:.4f}$.\n'
                    f'• *(Ghi chú: nếu dùng trọng số cả 3 người A, B, D theo công thức (6.10) thì $\\hat{{r}}_{{C,3}} \\approx {pred61_all:.4f}$.)*'
                ),
                'formula': rf'\hat{{r}}_{{C,\text{{SP3}}}} = \bar{{r}}_C + \frac{{\operatorname{{sim}}(C,{chosen61[0]})\cdot \bar{{y}}_{{{chosen61[0]},3}}}}{{|\operatorname{{sim}}(C,{chosen61[0]})|}} = {means61["C"]:.2f} + ({norm61[chosen61[0]][2]:.2f}) = {pred61:.4f}',
            },
        ],
    })

    # 6.2 (Đề mẫu Câu 5): 5 người A-E × 5 sách, tìm 2 người tương tự A, dự đoán A cho Sách 3
    m62 = [[4,5,None,2,3], [None,5,4,3,None], [4,None,3,None,5], [3,2,5,4,None], [None,3,None,5,4]]
    u62 = ['A','B','C','D','E']
    it62 = ['Sách 1','Sách 2','Sách 3','Sách 4','Sách 5']
    means62, norm62, sims62, chosen62, pred62 = centered_cosine_cf(m62, u62, it62, 'A', 'Sách 3', k=2)
    theory_calc.append({
        'key': 'ch6_cf_books_5x5',
        'chapter': 6,
        'title': 'Lọc cộng tác User-User CF (5 người × 5 sách — Đề thi mẫu)',
        'prompt': (
            'a) Nêu ý tưởng của lọc cộng tác dựa trên người dùng (user-user collaborative filtering)?\n'
            'b) Cho Utility matrix đánh giá của 5 người dùng A–E với 5 cuốn sách. '
            'Tìm 2 người dùng có sở thích tương tự nhất với người dùng A và dự đoán đánh giá của người dùng A với Sách 3.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'Sách 1', 'Sách 2', 'Sách 3', 'Sách 4', 'Sách 5'],
            'rows': [['A','4','5','-','2','3'], ['B','-','5','4','3','-'], ['C','4','-','3','-','5'], ['D','3','2','5','4','-'], ['E','-','3','-','5','4']],
        },
        'keywords': ['User-User CF', 'Top-2 lân cận', 'Cosine trên ma trận chuẩn hóa'],
        'note': 'Trong file PDF Đề thi mẫu có lỗi đánh máy ghi "sách 2", nhưng theo bảng Người A đã đánh giá Sách 2 = 5 và chỉ khuyết Sách 3 ("-") — khớp với bản Ngân hàng hỏi dự đoán Sách 3.',
        'steps': [
            cf_theory_step,
            {
                'section': 'Câu (b) — Bước 1: Tính trung bình và chuẩn hóa Utility Matrix',
                'lead': 'Tính r̄_u cho 5 người dùng A, B, C, D, E',
                'text': ', '.join(f'$\\bar{{r}}_{u} = {means62[u]:.2f}$' for u in u62) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Utility Matrix đã chuẩn hóa',
                    'headers': ['Người dùng', 'r̄_u', 'Sách 1', 'Sách 2', 'Sách 3', 'Sách 4', 'Sách 5'],
                    'rows': [[u, f'{means62[u]:.2f}'] + [f'{v:.2f}' for v in norm62[u]] for u in u62],
                }],
            },
            {
                'section': 'Câu (b) — Bước 2: Độ tương đồng với A & dự đoán Sách 3 từ 2 người gần nhất',
                'lead': f'Hai người tương tự nhất với A đã đánh giá Sách 3: {chosen62[0]} và {chosen62[1]}',
                'text': (
                    '• Độ tương đồng với A: ' + ', '.join(f'$\\operatorname{{sim}}(A,{u}) = {sims62[u]:.4f}$' for u in ['B','C','D','E']) + '.\n'
                    f'• Xếp hạng giảm dần trong các người đã đánh giá Sách 3 (B, C, D): **{chosen62[0]}** (${sims62[chosen62[0]]:.4f}$) và **{chosen62[1]}** (${sims62[chosen62[1]]:.4f}$).\n'
                    f'• Áp dụng công thức (6.10) với $k = 2$ lân cận $\\{{{chosen62[0]}, {chosen62[1]}\\}}$:'
                ),
                'formula': (
                    rf'\hat{{r}}_{{A,\text{{Sách 3}}}} = {means62["A"]:.2f} + '
                    rf'\frac{{({sims62[chosen62[0]]:.4f})({norm62[chosen62[0]][2]:.2f}) + ({sims62[chosen62[1]]:.4f})({norm62[chosen62[1]][2]:.2f})}}'
                    rf'{{|{sims62[chosen62[0]]:.4f}| + |{sims62[chosen62[1]]:.4f}|}} \approx {pred62:.4f}'
                ),
            },
        ],
    })

    # 6.3 (Kỳ hè 2026 Câu 5): 3 người A,B,C × 4 SP X,Y,Z,W — Pearson sim & p_AZ
    m63 = [[5,3,None,None], [4,2,4,2], [2,4,2,4]]
    u63 = ['A','B','C']
    it63 = ['X','Y','Z','W']
    means63, norm63, sims63, _, pred63 = centered_cosine_cf(m63, u63, it63, 'A', 'Z', k=None)
    theory_calc.append({
        'key': 'ch6_cf_pearson_kyhe',
        'chapter': 6,
        'title': 'Lọc cộng tác User-User CF bằng tương đồng Pearson (Kỳ hè 2026)',
        'prompt': (
            'Cho Utility matrix lưu đánh giá của 3 người dùng (A, B, C) với 4 sản phẩm (X, Y, Z, W) trên thang 5:\n'
            'a) Tính đánh giá trung bình (r̄_u) của từng người dùng A, B, C.\n'
            'b) Tính độ tương đồng Pearson sim(A, B) và sim(A, C).\n'
            'c) Dự đoán điểm đánh giá của người dùng A cho sản phẩm Z (p_AZ) theo công thức User-User CF.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'Sản phẩm X', 'Sản phẩm Y', 'Sản phẩm Z', 'Sản phẩm W'],
            'rows': [['A','5','3','?','?'], ['B','4','2','4','2'], ['C','2','4','2','4']],
        },
        'keywords': ['Pearson correlation', 'Đánh giá trung bình r̄_u', 'Dự đoán p_AZ'],
        'steps': [
            {
                'section': 'Câu (a) — Đánh giá trung bình r̄_u của từng người dùng',
                'lead': 'Tính trung bình trên các sản phẩm đã đánh giá',
                'text': 'Bỏ qua các ô `?` khi tính trung bình:',
                'formula': r'\bar{r}_A = \frac{5+3}{2} = 4, \qquad \bar{r}_B = \frac{4+2+4+2}{4} = 3, \qquad \bar{r}_C = \frac{2+4+2+4}{4} = 3',
            },
            {
                'section': 'Câu (b) — Độ tương đồng Pearson sim(A, B) và sim(A, C)',
                'lead': 'Tính trên tập sản phẩm chung I_AB = I_AC = {X, Y}',
                'text': (
                    '• Vector lệch trung bình trên $\\{X, Y\\}$: '
                    '$A: (5-4,\\; 3-4) = (1, -1)$; $B: (4-3,\\; 2-3) = (1, -1)$; $C: (2-3,\\; 4-3) = (-1, 1)$.'
                ),
                'formula': (
                    r'\operatorname{sim}(A, B) = \frac{1(1) + (-1)(-1)}{\sqrt{1^2+(-1)^2}\sqrt{1^2+(-1)^2}} = \frac{2}{2} = +1, \qquad '
                    r'\operatorname{sim}(A, C) = \frac{1(-1) + (-1)(1)}{\sqrt{2}\sqrt{2}} = \frac{-2}{2} = -1'
                ),
            },
            {
                'section': 'Câu (c) — Dự đoán điểm đánh giá p_AZ',
                'lead': 'Thay vào công thức User-User CF có trị tuyệt đối ở mẫu',
                'text': 'Cả B (cùng sở thích, $\\operatorname{sim}=+1$, chấm Z cao hơn trung bình $+1$) và C (ngược sở thích, $\\operatorname{sim}=-1$, chấm Z thấp hơn trung bình $-1$) đều đồng thuận đẩy dự đoán của A cho Z lên mức tối đa **5,0**.',
                'formula': r'p_{AZ} = \bar{r}_A + \frac{\operatorname{sim}(A,B)(r_{BZ}-\bar{r}_B) + \operatorname{sim}(A,C)(r_{CZ}-\bar{r}_C)}{|\operatorname{sim}(A,B)| + |\operatorname{sim}(A,C)|} = 4 + \frac{1(4-3) + (-1)(2-3)}{|1| + |-1|} = 4 + \frac{2}{2} = 5{,}0',
            },
        ],
    })

    # 6.4 (Bài 6.1): Content-Based phim Việt Nam
    theory_calc.append({
        'key': 'ch6_cb_movies',
        'chapter': 6,
        'title': 'Hệ thống gợi ý phim Việt Nam dựa trên nội dung (Content-Based Filtering)',
        'prompt': (
            'Cho bảng thông tin 4 bộ phim Việt Nam (Em chưa 18, Cô gái đến từ hôm qua, Trạng Quỳnh, Lời nguyền huyết ngải) với các thuộc tính Thể loại, Đạo diễn, Diễn viên, Mô tả và Ma trận Rating của 6 người dùng A–F (F chưa đánh giá).\n'
            'Trình bày cách xây dựng hệ khuyến nghị dựa trên nội dung (Content-Based): biểu diễn hồ sơ phim, điền rating người dùng F, tính độ tương đồng Cosine giữa các phim và gợi ý top-K phim cho người dùng F.'
        ),
        'promptTable': {
            'headers': ['Tên phim', 'Thể loại', 'Đạo diễn', 'Diễn viên'],
            'rows': [
                ['Em chưa 18', 'Hài hước, Tình cảm', 'Lê Thanh Sơn', 'Kaity Nguyễn, Kiều Minh Tuấn'],
                ['Cô gái đến từ hôm qua', 'Tâm lý, Tình cảm', 'Phan Gia Nhật Linh', 'Hoàng Yến, Jun Phạm'],
                ['Trạng Quỳnh', 'Hài hước, Dân gian', 'Đức Thịnh', 'Trần Quốc Anh, Trấn Thành'],
                ['Lời nguyền huyết ngải', 'Kinh dị, Giật gân', 'Bùi Thạc Chuyên', 'Yu Dương, Thành Lộc'],
            ],
        },
        'keywords': ['Content-Based Filtering', 'TF-IDF / One-hot', 'Cosine Similarity', 'Cold-start user F'],
        'note': 'Mã nguồn Python chạy đầy đủ TF-IDF + Cosine + gợi ý Top-K phim nằm tại khu Bài code Python (Chương 6 — Bài 6.1).',
        'steps': [
            {
                'section': 'Bước 1 — Biểu diễn đặc trưng nội dung phim (Item Profile)',
                'lead': 'Mã hóa thể loại (One-hot) hoặc văn bản gộp (TF-IDF)',
                'text': (
                    'Xét không gian 6 thể loại `[Hài hước, Tình cảm, Tâm lý, Dân gian, Kinh dị, Giật gân]`:\n'
                    '• `Em chưa 18` ($M_1$): $(1, 1, 0, 0, 0, 0)$\n'
                    '• `Cô gái đến từ hôm qua` ($M_2$): $(0, 1, 1, 0, 0, 0)$\n'
                    '• `Trạng Quỳnh` ($M_3$): $(1, 0, 0, 1, 0, 0)$\n'
                    '• `Lời nguyền huyết ngải` ($M_4$): $(0, 0, 0, 0, 1, 1)$'
                ),
            },
            {
                'section': 'Bước 2 — Tính ma trận tương đồng Cosine giữa các phim',
                'lead': 'sim(Mᵢ, Mⱼ) = (vᵢ · vⱼ) / (‖vᵢ‖ ‖vⱼ‖)',
                'text': 'Vì mỗi vector thể loại có chuẩn $\\sqrt{2}$ nên hai phim chung 1 thể loại có $\\cos = 1/2 = 0{,}5$, không chung thể loại có $\\cos = 0$:',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận tương đồng Cosine theo thể loại phim',
                    'headers': ['Phim', 'M1 (Em chưa 18)', 'M2 (Cô gái...)', 'M3 (Trạng Quỳnh)', 'M4 (Lời nguyền...)'],
                    'rows': [
                        ['M1', '1.0', '0.5', '0.5', '0.0'],
                        ['M2', '0.5', '1.0', '0.0', '0.0'],
                        ['M3', '0.5', '0.0', '1.0', '0.0'],
                        ['M4', '0.0', '0.0', '0.0', '1.0'],
                    ],
                }],
            },
            {
                'section': 'Bước 3 — Xử lý người dùng mới F (Cold-start) và gợi ý Top-K',
                'lead': 'Điền rating ban đầu cho F và tính điểm gợi ý',
                'text': (
                    '• **Trường hợp F chưa có đánh giá (cold-start):** Khởi tạo bằng điểm trung bình từng phim từ A–E: '
                    '`Em chưa 18` $= 4{,}2$, `Cô gái đến từ hôm qua` $= 4{,}2$, `Lời nguyền huyết ngải` $= 3{,}8$, `Trạng Quỳnh` $= 3{,}0$ → Top-2 gợi ý ban đầu là **Em chưa 18** và **Cô gái đến từ hôm qua**.\n'
                    '• **Khi F đã đánh giá (ví dụ F chấm Em chưa 18 = 5, còn lại chưa xem):** Tính hồ sơ người dùng $p_F$ từ phim F thích rồi tính $\\operatorname{sim}(p_F, M_j)$ → đề xuất tiếp **Cô gái đến từ hôm qua** ($0{,}5$) và **Trạng Quỳnh** ($0{,}5$) trước **Lời nguyền huyết ngải** ($0{,}0$).'
                ),
            },
        ],
    })

    # 6.5 (Bài 6.2): User-User CF sách + thông tin cá nhân (Sở thích, Tuổi, Giới tính)
    theory_calc.append({
        'key': 'ch6_cf_books_profile',
        'chapter': 6,
        'title': 'User-User CF kết hợp thông tin cá nhân (đề xuất sách cho Người A)',
        'prompt': (
            'Cho Ma trận Rating 5 người (A–E) × 5 sách và bảng Thông tin cá nhân (Sở thích, Tuổi, Giới tính):\n'
            '1. Dự đoán xếp hạng Người A sẽ đánh giá cho Sách 3.\n'
            '2. Tính độ tương tự giữa Người A và các người dùng khác dựa trên thông tin cá nhân (Sở thích, Tuổi, Giới tính).'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'Sở thích', 'Tuổi', 'Giới tính', 'Rating (S1..S5)'],
            'rows': [
                ['A', 'Khoa học', '25', 'Nam', '4, 5, -, 2, 3'],
                ['B', 'Trinh thám', '30', 'Nữ', '-, 5, 4, 3, -'],
                ['C', 'Kinh doanh', '28', 'Nam', '4, -, 3, -, 5'],
                ['D', 'Hài hước', '22', 'Nữ', '3, 2, 5, 4, -'],
                ['E', 'Khoa học', '27', 'Nữ', '-, 3, -, 5, 4'],
            ],
        },
        'keywords': ['User-User CF', 'Thông tin nhân khẩu học', 'Cosine kết hợp'],
        'note': 'Mã nguồn Python cài đặt đầy đủ nằm tại khu Bài code Python (Chương 6 — Bài 6.2).',
        'steps': [
            {
                'section': 'Ý 1 — Dự đoán xếp hạng của Người A cho Sách 3 từ Ma trận Rating',
                'lead': 'Chuẩn hóa theo trung bình người dùng & dùng Top-2 lân cận (B và C)',
                'text': (
                    f'• Từ ma trận rating đã chuẩn hóa: $\\bar{{r}}_A = 3{{,}}5$, $\\operatorname{{sim}}(A,B) = {sims62["B"]:.4f}$, $\\operatorname{{sim}}(A,C) = {sims62["C"]:.4f}$, $\\operatorname{{sim}}(A,D) = {sims62["D"]:.4f}$, $\\operatorname{{sim}}(A,E) = {sims62["E"]:.4f}$.\n'
                    f'• Dự đoán cho Người A với Sách 3 (dùng $k=2$ lân cận gần nhất B, C): $\\hat{{r}}_{{A,\\text{{Sách 3}}}} \\approx {pred62:.4f}$.'
                ),
            },
            {
                'section': 'Ý 2 — Tính độ tương tự dựa trên thông tin cá nhân',
                'lead': 'Chuẩn hóa Min-Max cho Tuổi ∈ [22, 30] và One-hot cho Sở thích, Giới tính',
                'text': (
                    '• Vector đặc trưng gồm: `Tuổi chuẩn hóa` $t = (\\text{Tuổi} - 22)/8$, `Giới tính Nam` ($1/0$), và khớp `Sở thích` ($1$ nếu trùng Khoa học).\n'
                    '• So khớp với A (`Khoa học, 25 tuổi, Nam`):\n'
                    '  - **Người E** (`Khoa học, 27, Nữ`): cùng sở thích Khoa học và gần tuổi nhất ($|\\Delta \\text{tuổi}| = 2$) → **tương tự nhất về nhân khẩu học**.\n'
                    '  - **Người C** (`Kinh doanh, 28, Nam`): cùng giới tính Nam và chênh 3 tuổi → **tương tự thứ hai**.\n'
                    '  - **Người D** và **Người B**: khác cả sở thích lẫn giới tính → độ tương tự thấp hơn.'
                ),
            },
        ],
    })

    # 6.6 (Bài 6.3): Item-Item CF 5 sản phẩm — dự đoán D cho SP 2 & độ tương tự SP 4 với các SP khác
    m63_items = np.array([
        [5, 4, np.nan, 2, 3],
        [np.nan, 3, 5, 4, np.nan],
        [3, 2, 5, 4, np.nan],
        [4, np.nan, 3, np.nan, 5],
        [3, np.nan, 5, 4, np.nan],
    ], dtype=float)
    # Transpose: rows = items SP1..SP5, cols = users A..E
    item_mat = m63_items.T.tolist()
    item_mat_clean = [[None if math.isnan(x) else x for x in row] for row in item_mat]
    sp_names = ['SP1','SP2','SP3','SP4','SP5']
    u_names = ['A','B','C','D','E']
    # Predict User D for SP2 using Item-Item CF (SP2 as target_item in transposed view)
    imeans, inorm, isims_sp2, ichosen_sp2, ipred_d_sp2 = centered_cosine_cf(item_mat_clean, sp_names, u_names, 'SP2', 'D', k=2)
    _, _, isims_sp4, _, _ = centered_cosine_cf(item_mat_clean, sp_names, u_names, 'SP4', 'D', k=None)
    theory_calc.append({
        'key': 'ch6_item_cf_5x5',
        'chapter': 6,
        'title': 'Lọc cộng tác dựa trên sản phẩm (Item-Item CF — 5 sản phẩm)',
        'prompt': (
            'Cho Ma trận Rating 5 người dùng (A–E) × 5 sản phẩm (SP1–SP5) cùng thông tin sản phẩm:\n'
            '1. Dự đoán xếp hạng mà Người D sẽ đánh giá cho Sản phẩm 2 bằng Item-Item CF.\n'
            '2. Tính toán độ tương tự giữa Sản phẩm 4 và các sản phẩm khác.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'SP 1', 'SP 2', 'SP 3', 'SP 4', 'SP 5'],
            'rows': [['A','5','4','-','2','3'], ['B','-','3','5','4','-'], ['C','3','2','5','4','-'], ['D','4','-','3','-','5'], ['E','3','-','5','4','-']],
        },
        'keywords': ['Item-Item CF', 'Chuyển vị Utility Matrix', 'Cosine giữa sản phẩm'],
        'note': 'Mã nguồn Python cài đặt đầy đủ nằm tại khu Bài code Python (Chương 6 — Bài 6.3).',
        'steps': [
            {
                'section': 'Bước 1 — Chuẩn hóa theo trung bình từng sản phẩm (theo cột)',
                'lead': 'Tính r̄_i cho SP1..SP5 rồi trừ r̄_i (ô thiếu điền 0)',
                'text': ', '.join(f'$\\bar{{r}}_{{{sp}}} = {imeans[sp]:.2f}$' for sp in sp_names) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận sản phẩm sau chuẩn hóa (hàng = Sản phẩm, cột = Người dùng)',
                    'headers': ['Sản phẩm', 'r̄_i', 'A', 'B', 'C', 'D', 'E'],
                    'rows': [[sp, f'{imeans[sp]:.2f}'] + [f'{v:.2f}' for v in inorm[sp]] for sp in sp_names],
                }],
            },
            {
                'section': 'Ý 1 — Dự đoán Người D đánh giá Sản phẩm 2',
                'lead': f'Hai sản phẩm tương đồng nhất với SP2 mà D đã đánh giá: {ichosen_sp2[0]} và {ichosen_sp2[1]}',
                'text': (
                    '• Độ tương đồng với SP2: ' + ', '.join(f'$\\operatorname{{sim}}(\\text{{SP2}}, {sp}) = {isims_sp2[sp]:.4f}$' for sp in ['SP1','SP3','SP4','SP5']) + '.\n'
                    f'• Người D đã đánh giá SP1 (4), SP3 (3), SP5 (5). Chọn Top-2 sản phẩm tương đồng nhất với SP2 là **{ichosen_sp2[0]}** và **{ichosen_sp2[1]}**:'
                ),
                'formula': rf'\hat{{r}}_{{D,\text{{SP2}}}} = {imeans["SP2"]:.2f} + \frac{{({isims_sp2[ichosen_sp2[0]]:.4f})({inorm[ichosen_sp2[0]][3]:.2f}) + ({isims_sp2[ichosen_sp2[1]]:.4f})({inorm[ichosen_sp2[1]][3]:.2f})}}{{|{isims_sp2[ichosen_sp2[0]]:.4f}| + |{isims_sp2[ichosen_sp2[1]]:.4f}|}} \approx {ipred_d_sp2:.4f}',
            },
            {
                'section': 'Ý 2 — Độ tương tự giữa Sản phẩm 4 và các sản phẩm khác',
                'lead': 'Cosine trên vector sản phẩm đã chuẩn hóa',
                'text': (
                    '• Kết quả: ' + ', '.join(f'$\\operatorname{{sim}}(\\text{{SP4}}, {sp}) = {isims_sp4[sp]:.4f}$' for sp in ['SP1','SP2','SP3','SP5']) + '.\n'
                    '• Nhận xét: Dựa trên hành vi đánh giá, SP4 có độ tương đồng dương cao nhất với **SP3** ($+0{,}7746$), ngược chiều rõ rệt với **SP1** và **SP2** (những người thích SP1/SP2 lại chấm SP4 thấp). Nếu xét thêm thuộc tính sản phẩm, SP4 cùng nhóm `Điện tử` với SP1.'
                ),
            },
        ],
    })

    # 6.7 (Đề cương ôn tập INT14150 2025-2026): Item-Item CF 5 người × 5 sách — dự đoán Người D cho Sách 5
    books_T = np.array([[np.nan if v is None else float(v) for v in row] for row in m62]).T.tolist()
    books_T_clean = [[None if math.isnan(x) else x for x in row] for row in books_T]
    b_imeans, b_inorm, b_isims, b_ichosen, b_ipred_k2 = centered_cosine_cf(books_T_clean, it62, u62, 'Sách 5', 'D', k=2)
    _, _, _, _, b_ipred_all = centered_cosine_cf(books_T_clean, it62, u62, 'Sách 5', 'D', k=None)
    theory_calc.append({
        'key': 'ch6_item_cf_books_d5',
        'chapter': 6,
        'title': 'Lọc cộng tác Item-Item CF dự đoán xếp hạng Người D cho Sách 5 (5 người × 5 sách)',
        'prompt': (
            'a) Nêu ý tưởng của lọc cộng tác dựa trên sản phẩm (item-item collaborative filtering)?\n'
            'b) Cho dữ liệu Utility matrix đánh giá của 5 người dùng A–E với 5 cuốn sách. '
            'Hãy dự đoán xếp hạng của Người D cho Sách 5 bằng phương pháp lọc cộng tác dựa trên sản phẩm.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'Sách 1', 'Sách 2', 'Sách 3', 'Sách 4', 'Sách 5'],
            'rows': [['A','4','5','-','2','3'], ['B','-','5','4','3','-'], ['C','4','-','3','-','5'], ['D','3','2','5','4','-'], ['E','-','3','-','5','4']],
        },
        'keywords': ['Item-Item CF', 'Chuyển vị ma trận', 'Cosine trên vector sản phẩm', 'Dự đoán Người D – Sách 5'],
        'steps': [
            {
                'section': 'Câu (a) — Ý tưởng lọc cộng tác dựa trên sản phẩm (Item-Item CF)',
                'lead': 'Đo độ tương đồng giữa các sản phẩm thay vì giữa người dùng (Giáo trình mục 6.3.2)',
                'text': (
                    '• **Ý tưởng cốt lõi:** Hai sản phẩm được cùng những người dùng đánh giá theo xu hướng giống nhau thì có độ tương đồng cao. Để dự đoán điểm của người dùng $u$ cho sản phẩm $i$, ta tìm các sản phẩm tương đồng nhất với $i$ mà $u$ đã đánh giá rồi tính trung bình có trọng số.\n'
                    '• **Ưu điểm thực tế:** Khi số lượng người dùng lớn hơn nhiều so với số sản phẩm và sở thích từng sản phẩm ổn định hơn, ma trận tương đồng sản phẩm ít biến động và tính toán nhanh hơn User-User CF.'
                ),
            },
            {
                'section': 'Câu (b) — Bước 1: Chuyển vị và chuẩn hóa theo trung bình từng sách',
                'lead': 'Trừ trung bình r̄ᵢ của từng cuốn sách, điền 0 cho ô khuyết',
                'text': ', '.join(f'$\\bar{{r}}_{{\\text{{{it}}}}} = {b_imeans[it]:.2f}$' for it in it62) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận sản phẩm (Sách 1..5 × Người A..E) đã chuẩn hóa theo trung bình từng sách',
                    'headers': ['Sản phẩm', 'r̄ᵢ', 'A', 'B', 'C', 'D', 'E'],
                    'rows': [[it, f'{b_imeans[it]:.2f}'] + [f'{v:.2f}' for v in b_inorm[it]] for it in it62],
                }],
            },
            {
                'section': 'Câu (b) — Bước 2: Độ tương đồng với Sách 5 & dự đoán cho Người D',
                'lead': f'Top-2 sách tương đồng nhất với Sách 5 là {b_ichosen[0]} và {b_ichosen[1]}',
                'text': (
                    '• Độ tương đồng Cosine với **Sách 5**: '
                    + ', '.join(f'$\\operatorname{{sim}}(\\text{{Sách 5}}, \\text{{{it}}}) = {b_isims[it]:.4f}$' for it in it62[:4]) + '.\n'
                    f'• Người D đã đánh giá đủ 4 cuốn Sách 1–4. Dùng Top-2 sách tương đồng nhất (**{b_ichosen[0]}**, **{b_ichosen[1]}**) thu được $\\hat{{r}}_{{D,\\text{{Sách 5}}}} \\approx {b_ipred_k2:.4f}$ '
                    f'*(nếu dùng trọng số cả 4 sách đã chấm thì $\\hat{{r}}_{{D,\\text{{Sách 5}}}} \\approx {b_ipred_all:.4f}$)*.'
                ),
                'formula': rf'\hat{{r}}_{{D,\text{{Sách 5}}}} = {b_imeans["Sách 5"]:.2f} + \frac{{({b_isims[b_ichosen[0]]:.4f})({b_inorm[b_ichosen[0]][3]:.2f}) + ({b_isims[b_ichosen[1]]:.4f})({b_inorm[b_ichosen[1]][3]:.2f})}}{{|{b_isims[b_ichosen[0]]:.4f}| + |{b_isims[b_ichosen[1]]:.4f}|}} \approx {b_ipred_k2:.4f}',
            },
        ],
    })

    # ==================== CHƯƠNG 6 PYTHON (3 bài) ====================
    python_items.append({
        'key': 'py_ch6_cb_movies',
        'chapter': 6,
        'title': 'Code Python: Hệ khuyến nghị phim Việt Nam dựa trên nội dung (TF-IDF + Cosine)',
        'prompt': 'Viết chương trình Python xây dựng hệ thống khuyến nghị phim Việt Nam dựa trên nội dung (Content-Based Filtering) dùng TF-IDF và Cosine Similarity để tính độ tương đồng giữa 4 bộ phim và gợi ý Top-K phim cho người dùng F.',
        'keywords': ['TfidfVectorizer', 'cosine_similarity', 'Content-Based', 'Top-K'],
        'steps': [
            {
                'section': 'Chương trình Python hoàn chỉnh',
                'lead': 'Dùng pandas và scikit-learn (TfidfVectorizer + cosine_similarity)',
                'text': 'Gộp các trường nội dung (thể loại, đạo diễn, diễn viên, mô tả), vector hóa bằng TF-IDF, tính ma trận tương đồng Cosine và gợi ý Top-K cho người dùng F (có xử lý cả trường hợp F mới chưa đánh giá).',
                'blocks': [{
                    'type': 'code',
                    'label': 'Python (pandas + scikit-learn)',
                    'content': (
                        "import pandas as pd\n"
                        "from sklearn.feature_extraction.text import TfidfVectorizer\n"
                        "from sklearn.metrics.pairwise import cosine_similarity\n\n"
                        "movies = pd.DataFrame([\n"
                        "    {'ten': 'Em chưa 18', 'noi_dung': 'Hài hước Tình cảm Lê Thanh Sơn Kaity Nguyễn Kiều Minh Tuấn tuổi teen'},\n"
                        "    {'ten': 'Cô gái đến từ hôm qua', 'noi_dung': 'Tâm lý Tình cảm Phan Gia Nhật Linh Hoàng Yến Jun Phạm quá khứ'},\n"
                        "    {'ten': 'Trạng Quỳnh', 'noi_dung': 'Hài hước Dân gian Đức Thịnh Trần Quốc Anh Trấn Thành phiêu lưu'},\n"
                        "    {'ten': 'Lời nguyền huyết ngải', 'noi_dung': 'Kinh dị Giật gân Bùi Thạc Chuyên Yu Dương Thành Lộc ám ảnh'},\n"
                        "])\n\n"
                        "tfidf = TfidfVectorizer()\n"
                        "X = tfidf.fit_transform(movies['noi_dung'])\n"
                        "sim_df = pd.DataFrame(cosine_similarity(X), index=movies['ten'], columns=movies['ten'])\n"
                        "print('Ma tran tuong dong Cosine:\\n', sim_df.round(3))\n\n"
                        "# Giả sử người dùng F thích 'Em chưa 18' (5 điểm) -> gợi ý Top-K = 2 phim tương tự nhất\n"
                        "def recommend_for_F(liked_movie, k=2):\n"
                        "    scores = sim_df[liked_movie].drop(liked_movie).sort_values(ascending=False)\n"
                        "    return scores.head(k)\n\n"
                        "print('\\nTop-2 goi y cho nguoi dung F:\\n', recommend_for_F('Em chưa 18', k=2))"
                    ),
                }],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch6_user_cf_books',
        'chapter': 6,
        'title': 'Code Python: Lọc cộng tác User-User CF dự đoán xếp hạng Sách 3 cho Người A',
        'prompt': 'Viết chương trình Python cài đặt User-User Collaborative Filtering theo công thức giáo trình (chuẩn hóa ma trận rating theo trung bình người dùng, tính Cosine similarity, chọn Top-2 lân cận và dự đoán điểm Người A cho Sách 3).',
        'keywords': ['User-User CF', 'numpy', 'cosine_similarity', 'Top-k neighbors'],
        'steps': [
            {
                'section': 'Chương trình Python và kết quả chạy',
                'lead': 'Cài đặt đúng quy trình chuẩn hóa + công thức (6.10)',
                'text': f'Chương trình cho kết quả dự đoán $\\hat{{r}}_{{A,\\text{{Sách 3}}}} \\approx {pred62:.4f}$, khớp hoàn toàn với kết quả tính tay.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (numpy + pandas)',
                        'content': (
                            "import numpy as np\n"
                            "import pandas as pd\n\n"
                            "ratings = pd.DataFrame({\n"
                            "    'Sach1': [4, np.nan, 4, 3, np.nan],\n"
                            "    'Sach2': [5, 5, np.nan, 2, 3],\n"
                            "    'Sach3': [np.nan, 4, 3, 5, np.nan],\n"
                            "    'Sach4': [2, 3, np.nan, 4, 5],\n"
                            "    'Sach5': [3, np.nan, 5, np.nan, 4],\n"
                            "}, index=['A', 'B', 'C', 'D', 'E'])\n\n"
                            "means = ratings.mean(axis=1)\n"
                            "normed = ratings.sub(means, axis=0).fillna(0.0)\n\n"
                            "def cosine(u, v):\n"
                            "    return float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))\n\n"
                            "sims = {u: cosine(normed.loc['A'], normed.loc[u]) for u in ratings.index if u != 'A'}\n"
                            "# Chọn k=2 lân cận gần nhất đã đánh giá Sach3\n"
                            "cands = sorted([u for u in sims if not np.isnan(ratings.loc[u, 'Sach3'])], key=lambda u: sims[u], reverse=True)[:2]\n"
                            "pred = means['A'] + sum(sims[u] * normed.loc[u, 'Sach3'] for u in cands) / sum(abs(sims[u]) for u in cands)\n"
                            "print('Do tuong dong voi A:', {k: round(v, 4) for k, v in sims.items()})\n"
                            "print('Top-2 lan can:', cands, '-> Du doan r(A, Sach3) =', round(pred, 4))"
                        ),
                    },
                    {
                        'type': 'code',
                        'label': 'Kết quả chạy mẫu (Output)',
                        'content': (
                            f"Do tuong dong voi A: {{'B': {sims62['B']:.4f}, 'C': {sims62['C']:.4f}, 'D': {sims62['D']:.4f}, 'E': {sims62['E']:.4f}}}\n"
                            f"Top-2 lan can: {chosen62} -> Du doan r(A, Sach3) = {pred62:.4f}"
                        ),
                    },
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch6_item_cf_prod',
        'chapter': 6,
        'title': 'Code Python: Lọc cộng tác Item-Item CF dự đoán Sản phẩm 2 cho Người D',
        'prompt': 'Viết chương trình Python cài đặt Item-Item Collaborative Filtering trên ma trận 5 người dùng × 5 sản phẩm để: (1) dự đoán xếp hạng Người D cho Sản phẩm 2 và (2) tính độ tương đồng giữa Sản phẩm 4 với các sản phẩm còn lại.',
        'keywords': ['Item-Item CF', 'Chuyển vị ma trận', 'Cosine similarity'],
        'steps': [
            {
                'section': 'Chương trình Python và kết quả chạy',
                'lead': 'Chuyển vị ma trận (hàng = sản phẩm) và áp dụng chuẩn hóa + Cosine',
                'text': f'Chương trình cho $\\hat{{r}}_{{D,\\text{{SP2}}}} \\approx {ipred_d_sp2:.4f}$ và in bảng độ tương đồng của Sản phẩm 4 với các sản phẩm khác.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (numpy + pandas)',
                        'content': (
                            "import numpy as np\n"
                            "import pandas as pd\n\n"
                            "R = pd.DataFrame({\n"
                            "    'SP1': [5, np.nan, 3, 4, 3],\n"
                            "    'SP2': [4, 3, 2, np.nan, np.nan],\n"
                            "    'SP3': [np.nan, 5, 5, 3, 5],\n"
                            "    'SP4': [2, 4, 4, np.nan, 4],\n"
                            "    'SP5': [3, np.nan, np.nan, 5, np.nan],\n"
                            "}, index=['A', 'B', 'C', 'D', 'E'])\n\n"
                            "items_df = R.T\n"
                            "means = items_df.mean(axis=1)\n"
                            "normed = items_df.sub(means, axis=0).fillna(0.0)\n"
                            "cos = lambda a, b: float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))\n\n"
                            "sims_sp2 = {it: cos(normed.loc['SP2'], normed.loc[it]) for it in items_df.index if it != 'SP2'}\n"
                            "cands = sorted([it for it in sims_sp2 if not np.isnan(R.loc['D', it])], key=lambda it: sims_sp2[it], reverse=True)[:2]\n"
                            "pred_d_sp2 = means['SP2'] + sum(sims_sp2[it] * normed.loc[it, 'D'] for it in cands) / sum(abs(sims_sp2[it]) for it in cands)\n"
                            "sims_sp4 = {it: round(cos(normed.loc['SP4'], normed.loc[it]), 4) for it in items_df.index if it != 'SP4'}\n"
                            "print('Du doan r(D, SP2) =', round(pred_d_sp2, 4), 'tu', cands)\n"
                            "print('Do tuong dong cua SP4:', sims_sp4)"
                        ),
                    },
                    {
                        'type': 'code',
                        'label': 'Kết quả chạy mẫu (Output)',
                        'content': (
                            f"Du doan r(D, SP2) = {ipred_d_sp2:.4f} tu {ichosen_sp2}\n"
                            f"Do tuong dong cua SP4: {{'SP1': {isims_sp4['SP1']:.4f}, 'SP2': {isims_sp4['SP2']:.4f}, 'SP3': {isims_sp4['SP3']:.4f}, 'SP5': {isims_sp4['SP5']:.4f}}}"
                        ),
                    },
                ],
            },
        ],
    })

    return theory_calc, python_items
