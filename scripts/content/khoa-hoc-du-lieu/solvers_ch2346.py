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
    s = f"{x:.{nd}f}"
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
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


def fmt_vn(x: float, nd: int = 2) -> str:
    return fmt(x, nd).replace('.', ',')


def save_boxplot(vals, title, filename):
    """Draw horizontal boxplot strictly matching Tukey median-of-halves quartiles (Q1, Q2, Q3, IQR)
    used in PTIT exams, with explicit labels on whiskers, box quartiles, and outliers."""
    out = os.path.join(PLOT_DIR, filename)
    q1, q2, q3, iqr, lf, uf, outliers = quartiles_tukey(vals)
    non_out = [v for v in sorted(vals) if lf <= v <= uf]
    whislo, whishi = float(non_out[0]), float(non_out[-1])

    fig, ax = plt.subplots(figsize=(6.2, 2.35), dpi=160)
    bxp_stats = [{
        'med': q2,
        'q1': q1,
        'q3': q3,
        'whislo': whislo,
        'whishi': whishi,
        'fliers': outliers,
    }]
    ax.bxp(
        bxp_stats,
        vert=False,
        widths=0.42,
        patch_artist=True,
        showfliers=True,
        boxprops=dict(facecolor='#dbeafe', edgecolor='#1d4ed8', lw=1.4),
        medianprops=dict(color='#dc2626', lw=2.0),
        whiskerprops=dict(color='#334155', lw=1.3),
        capprops=dict(color='#334155', lw=1.3),
        flierprops=dict(marker='o', markerfacecolor='#ef4444', markeredgecolor='#991b1b', markersize=6),
    )

    # Add crisp non-overlapping labels above/below key boxplot points
    ax.annotate(f'Min={fmt_vn(whislo)}', xy=(whislo, 1.0), xytext=(whislo, 0.67),
                ha='center', va='top', fontsize=7.8, color='#334155')
    ax.annotate(f'Q1={fmt_vn(q1)}', xy=(q1, 1.21), xytext=(q1, 1.33),
                ha='center', va='bottom', fontsize=7.8, color='#1d4ed8', fontweight='bold')
    ax.annotate(f'Q2={fmt_vn(q2)}', xy=(q2, 0.79), xytext=(q2, 0.67),
                ha='center', va='top', fontsize=7.8, color='#dc2626', fontweight='bold')
    ax.annotate(f'Q3={fmt_vn(q3)}', xy=(q3, 1.21), xytext=(q3, 1.33),
                ha='center', va='bottom', fontsize=7.8, color='#1d4ed8', fontweight='bold')
    ax.annotate(f'Max={fmt_vn(whishi)}', xy=(whishi, 1.0), xytext=(whishi, 0.67),
                ha='center', va='top', fontsize=7.8, color='#334155')
    for fl in outliers:
        ax.annotate(f'{fmt_vn(fl)}', xy=(fl, 1.0), xytext=(fl, 1.22),
                    ha='center', va='bottom', fontsize=7.8, color='#b91c1c', fontweight='bold')

    all_x = sorted(vals)
    span = max(all_x[-1] - all_x[0], 1)
    ax.set_xlim(all_x[0] - 0.08 * span, all_x[-1] + 0.08 * span)
    ax.set_ylim(0.50, 1.54)
    ax.set_title(
        f"{title}  (Q1={fmt_vn(q1)}, Q2={fmt_vn(q2)}, Q3={fmt_vn(q3)}, IQR={fmt_vn(iqr)})",
        fontsize=9.2,
    )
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

    # Plot 5: Users 2016-2026 (solid + circle + grid, Đề 1 2026-2027)
    p5 = os.path.join(PLOT_DIR, 'ch3_users_2627.png')
    years5 = [2016, 2018, 2020, 2022, 2024, 2026]
    users5 = [2.4, 2.65, 2.92, 3.1, 3.45, 3.7]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.plot(years5, users5, marker='o', linestyle='-', color='#1d4ed8', lw=1.8)
    ax.set_xlabel('Năm')
    ax.set_ylabel('Số người dùng (triệu)')
    ax.set_title('Tăng trưởng người dùng qua các năm')
    ax.grid(True, alpha=0.4)
    fig.tight_layout()
    fig.savefig(p5, dpi=160)
    plt.close(fig)

    # Plot 6: Electricity consumption histogram 2026-2027 (5 bins, edgecolor, grid, Đề 2 2026-2027)
    p6 = os.path.join(PLOT_DIR, 'ch3_elec_hist_2627.png')
    elec6 = [140, 145, 149, 153, 157, 159, 162, 165, 169, 173, 177, 179, 182, 189, 193, 207, 215, 223, 232, 240]
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.hist(elec6, bins=5, edgecolor='black', color='#60a5fa', alpha=0.85)
    ax.set_xlabel('Điện năng (kWh)')
    ax.set_ylabel('Tần suất')
    ax.set_title('Phân bố điện năng tiêu thụ')
    ax.grid(True, alpha=0.35)
    fig.tight_layout()
    fig.savefig(p6, dpi=160)
    plt.close(fig)

    # Plot 7: Random 50 exam scores histogram (6 bins, colored + black edge, Bài tập ôn tập Ch3 BT3)
    import random as _rnd
    _rng = _rnd.Random(42)
    scores7 = [_rng.randint(40, 100) for _ in range(50)]
    p7 = os.path.join(PLOT_DIR, 'ch3_random_hist_50.png')
    fig, ax = plt.subplots(figsize=(5.8, 3.0), dpi=160)
    ax.hist(scores7, bins=6, color='skyblue', edgecolor='black', alpha=0.9)
    ax.set_xlabel('Điểm số')
    ax.set_ylabel('Số lượng sinh viên')
    ax.set_title('Phân bố điểm thi cuối kỳ')
    ax.grid(True, axis='y', alpha=0.35)
    fig.tight_layout()
    fig.savefig(p7, dpi=160)
    plt.close(fig)

    return p1, p2, p3, p4, p5, p6, p7


def common_items_cf(matrix, users, items, target_user, target_item, max_pos_k=2):
    """Exam 2026-2027 convention: centered cosine over co-rated items I_uv ONLY (no zero-fill),
    using each user's mean over all existing ratings; N = top up to max_pos_k positive-similarity neighbors who rated target_item."""
    means = {}
    for u, row in zip(users, matrix):
        rated = [v for v in row if v is not None]
        means[u] = sum(rated) / len(rated)

    u_idx = users.index(target_user)
    t_idx = items.index(target_item)
    sims = {}
    common_map = {}
    for v_idx, v in enumerate(users):
        if v == target_user:
            continue
        common = [j for j in range(len(items)) if matrix[u_idx][j] is not None and matrix[v_idx][j] is not None]
        common_map[v] = [items[j] for j in common]
        du = [matrix[u_idx][j] - means[target_user] for j in common]
        dv = [matrix[v_idx][j] - means[v] for j in common]
        num = sum(a * b for a, b in zip(du, dv))
        den = math.sqrt(sum(a * a for a in du)) * math.sqrt(sum(b * b for b in dv))
        sims[v] = num / den if den > 0 else 0.0

    pos_cands = [v for v in users if v != target_user and sims[v] > 0 and matrix[users.index(v)][t_idx] is not None]
    pos_cands.sort(key=lambda v: sims[v], reverse=True)
    chosen = pos_cands[:max_pos_k]
    num_p = sum(sims[v] * (matrix[users.index(v)][t_idx] - means[v]) for v in chosen)
    den_p = sum(sims[v] for v in chosen)
    pred = means[target_user] + (num_p / den_p if den_p > 0 else 0.0)
    return means, sims, common_map, chosen, pred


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
    sum22 = int(round(float(d22.sum())))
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
                'lead': f'Với n = 22 quan sát, tổng ∑xᵢ = {sum22}',
                'text': (
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{{sum22}}}{{22}} \\approx {m22:.4f}$.\n'
                    f'• Phương sai mẫu hiệu chỉnh: $s^2 = \\frac{{1}}{{21}}\\sum (x_i - \\bar{{x}})^2 \\approx {var22:.4f} \\Rightarrow s \\approx {s22:.4f}$.'
                ),
                'formula': rf'(\bar{{x}} - 3s;\; \bar{{x}} + 3s) = ({m22:.4f} - 3\cdot {s22:.4f};\; {m22:.4f} + 3\cdot {s22:.4f}) = ({lo3:.4f};\; {hi3:.4f})',
            },
            {
                'section': 'Câu (b) — Kết luận ngoại lai',
                'lead': f'So sánh min = 1 và max = 163 với khoảng ({lo3:.2f}; {hi3:.2f})'.replace('.', ','),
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
                'text': 'Vì toàn bộ 11 giá trị (`199` đến `371`) đều nằm trong $[138{,}5;\\; 398{,}5]$ nên **không có giá trị ngoại lai**.',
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
    bmi_names = ['A', 'B', 'C', 'D', 'E']
    m_bmi = Xbmi.mean(axis=0)
    Xc_bmi = Xbmi - m_bmi
    cov_bmi = (Xc_bmi.T @ Xc_bmi) / (len(Xbmi) - 1)
    ev_bmi, evec_bmi = np.linalg.eigh(cov_bmi)
    idx_b = np.argsort(ev_bmi)[::-1]
    ev_bmi, evec_bmi = ev_bmi[idx_b], evec_bmi[:, idx_b]
    U2_bmi = evec_bmi[:, :2].copy()
    for j in range(2):
        if U2_bmi[0, j] < 0:
            U2_bmi[:, j] *= -1
    Z_bmi = Xc_bmi @ U2_bmi
    var_ratio = ev_bmi / ev_bmi.sum() * 100
    v1_raw = U2_bmi[:, 0] / U2_bmi[0, 0]
    v2_raw = U2_bmi[:, 1] / U2_bmi[0, 1]
    n1_raw = float(np.linalg.norm(v1_raw))
    n2_raw = float(np.linalg.norm(v2_raw))

    def fmt_signed_int(val: float) -> str:
        iv = int(round(val))
        return '0' if iv == 0 else f'{iv:+d}'

    u1_str = f'({U2_bmi[0,0]:.4f};\\; {U2_bmi[1,0]:.4f};\\; {U2_bmi[2,0]:.4f})^T'
    u2_str = f'({U2_bmi[0,1]:.4f};\\; {U2_bmi[1,1]:.4f};\\; {U2_bmi[2,1]:.4f})^T'

    proj_lines = []
    for i, nm in enumerate(bmi_names):
        x1, x2, x3 = Xc_bmi[i]
        sx1 = fmt(x1, 2)
        sx2 = fmt(x2, 2)
        sx3 = f'{x3:.2f}'
        p1 = f'({sx1})' if x1 < 0 else sx1
        p2 = f'({sx2})' if x2 < 0 else sx2
        p3 = f'({sx3})' if x3 < 0 else sx3
        z1_s = f'+{Z_bmi[i,0]:.2f}' if Z_bmi[i,0] > 0 else f'{Z_bmi[i,0]:.2f}'
        z2_s = f'+{Z_bmi[i,1]:.2f}' if Z_bmi[i,1] > 0 else f'{Z_bmi[i,1]:.2f}'
        proj_lines.append(
            f'• **Người {nm}** $\\hat{{x}}_{nm} = ({sx1};\\; {sx2};\\; {sx3})$: '
            f'$z_{{{nm}1}} = {p1}({U2_bmi[0,0]:.4f}) + {p2}({U2_bmi[1,0]:.4f}) + {p3}({U2_bmi[2,0]:.4f}) \\approx {z1_s}$; '
            f'$z_{{{nm}2}} = {p1}({U2_bmi[0,1]:.4f}) + {p2}({U2_bmi[1,1]:.4f}) + {p3}({U2_bmi[2,1]:.4f}) \\approx {z2_s}$.'
        )

    theory_calc.append({
        'key': 'ch2_pca_bmi',
        'chapter': 2,
        'title': 'Áp dụng PCA giảm chiều 3D → 2D cho bộ dữ liệu BMI',
        'prompt': 'Cho dữ liệu quan sát về chiều cao (cm), cân nặng (kg) và chỉ số BMI của 5 người A, B, C, D, E. Sử dụng PCA, giảm chiều dữ liệu gốc từ 3 chiều về 2 chiều.',
        'promptTable': {
            'headers': ['Tên', 'Chiều cao (cm)', 'Cân nặng (kg)', 'BMI'],
            'rows': [['A','160','55','21.5'], ['B','170','65','22.5'], ['C','180','80','24.7'], ['D','175','70','22.9'], ['E','165','60','22.0']],
        },
        'keywords': ['PCA 3D→2D', 'Ma trận hiệp phương sai 3×3', 'Trị riêng & vector riêng', 'Tỷ lệ phương sai giữ lại'],
        'steps': [
            {
                'section': 'Bước 1 — Tính vector trung bình và tâm hóa dữ liệu',
                'lead': 'Bước 1 — Tính vector trung bình $\\bar{x}$ và ma trận tâm hóa $\\hat{X} = X - \\bar{x}$',
                'text': (
                    'Ký hiệu 3 thuộc tính là $x_1$ (Chiều cao, cm), $x_2$ (Cân nặng, kg), $x_3$ (BMI) với $n = 5$ quan sát. '
                    'Tính trung bình mẫu của từng thuộc tính:\n'
                    '• $\\bar{x}_1 = \\frac{160 + 170 + 180 + 175 + 165}{5} = \\frac{850}{5} = 170$.\n'
                    '• $\\bar{x}_2 = \\frac{55 + 65 + 80 + 70 + 60}{5} = \\frac{330}{5} = 66$.\n'
                    '• $\\bar{x}_3 = \\frac{21{,}5 + 22{,}5 + 24{,}7 + 22{,}9 + 22{,}0}{5} = \\frac{113{,}6}{5} = 22{,}72$.\n'
                    'Suy ra vector trung bình $\\bar{x} = (170;\\; 66;\\; 22{,}72)$. Lấy từng hàng của $X$ trừ $\\bar{x}$ ta thu được ma trận tâm hóa $\\hat{X}$ cỡ $5 \\times 3$:'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng dữ liệu sau khi tâm hóa $\\hat{X} = X - \\bar{x}$ (kiểm chứng: tổng mỗi cột đều bằng 0)',
                    'headers': ['Người', '$\\hat{x}_1 = x_1 - 170$', '$\\hat{x}_2 = x_2 - 66$', '$\\hat{x}_3 = x_3 - 22{,}72$'],
                    'rows': [
                        [nm, fmt_signed_int(Xc_bmi[i,0]), fmt_signed_int(Xc_bmi[i,1]), f'{Xc_bmi[i,2]:+.2f}'.replace('.', ',')]
                        for i, nm in enumerate(bmi_names)
                    ],
                }],
            },
            {
                'section': 'Bước 2 — Tính ma trận hiệp phương sai mẫu S',
                'lead': 'Bước 2 — Tính ma trận hiệp phương sai mẫu $S = \\frac{1}{n-1}\\hat{X}^T\\hat{X}$',
                'text': (
                    'Với $n - 1 = 4$, ma trận hiệp phương sai $S$ đối xứng cấp $3 \\times 3$ có các phần tử $s_{jk} = s_{kj} = \\frac{1}{4}\\sum_{i=1}^{5}\\hat{x}_{ij}\\hat{x}_{ik}$:\n'
                    '• $s_{11} = \\frac{(-10)^2 + 0^2 + 10^2 + 5^2 + (-5)^2}{4} = \\frac{100 + 0 + 100 + 25 + 25}{4} = \\frac{250}{4} = 62{,}500$.\n'
                    '• $s_{22} = \\frac{(-11)^2 + (-1)^2 + 14^2 + 4^2 + (-6)^2}{4} = \\frac{121 + 1 + 196 + 16 + 36}{4} = \\frac{370}{4} = 92{,}500$.\n'
                    '• $s_{33} = \\frac{(-1{,}22)^2 + (-0{,}22)^2 + 1{,}98^2 + 0{,}18^2 + (-0{,}72)^2}{4} = \\frac{1{,}4884 + 0{,}0484 + 3{,}9204 + 0{,}0324 + 0{,}5184}{4} = \\frac{6{,}008}{4} = 1{,}502$.\n'
                    '• $s_{12} = s_{21} = \\frac{(-10)(-11) + 0(-1) + 10(14) + 5(4) + (-5)(-6)}{4} = \\frac{110 + 0 + 140 + 20 + 30}{4} = \\frac{300}{4} = 75{,}000$.\n'
                    '• $s_{13} = s_{31} = \\frac{(-10)(-1{,}22) + 0(-0{,}22) + 10(1{,}98) + 5(0{,}18) + (-5)(-0{,}72)}{4} = \\frac{12{,}2 + 0 + 19{,}8 + 0{,}9 + 3{,}6}{4} = \\frac{36{,}5}{4} = 9{,}125$.\n'
                    '• $s_{23} = s_{32} = \\frac{(-11)(-1{,}22) + (-1)(-0{,}22) + 14(1{,}98) + 4(0{,}18) + (-6)(-0{,}72)}{4} = \\frac{13{,}42 + 0{,}22 + 27{,}72 + 0{,}72 + 4{,}32}{4} = \\frac{46{,}4}{4} = 11{,}600$.'
                ),
                'formula': (
                    r'S = \begin{bmatrix}'
                    + f'{cov_bmi[0,0]:.3f} & {cov_bmi[0,1]:.3f} & {cov_bmi[0,2]:.3f}\\\\ '
                    + f'{cov_bmi[1,0]:.3f} & {cov_bmi[1,1]:.3f} & {cov_bmi[1,2]:.3f}\\\\ '
                    + f'{cov_bmi[2,0]:.3f} & {cov_bmi[2,1]:.3f} & {cov_bmi[2,2]:.3f}'
                    + r'\end{bmatrix}'
                ),
            },
            {
                'section': 'Bước 3 — Lập phương trình đặc trưng và tìm các trị riêng',
                'lead': 'Bước 3 — Lập phương trình đặc trưng $\\det(S - \\lambda I) = 0$ và tìm trị riêng',
                'text': (
                    'Phương trình đặc trưng của ma trận $3 \\times 3$ có dạng $\\lambda^3 - c_1\\lambda^2 + c_2\\lambda - c_3 = 0$, với:\n'
                    '• $c_1 = \\operatorname{tr}(S) = 62{,}500 + 92{,}500 + 1{,}502 = 156{,}502$.\n'
                    '• $c_2 = (s_{11}s_{22} - s_{12}^2) + (s_{11}s_{33} - s_{13}^2) + (s_{22}s_{33} - s_{23}^2) = (62{,}5 \\cdot 92{,}5 - 75^2) + (62{,}5 \\cdot 1{,}502 - 9{,}125^2) + (92{,}5 \\cdot 1{,}502 - 11{,}6^2) = 156{,}25 + 10{,}609375 + 4{,}375 = 171{,}234375$.\n'
                    '• $c_3 = \\det(S) = 62{,}5(92{,}5 \\cdot 1{,}502 - 11{,}6^2) - 75(75 \\cdot 1{,}502 - 11{,}6 \\cdot 9{,}125) + 9{,}125(75 \\cdot 11{,}6 - 92{,}5 \\cdot 9{,}125) = 62{,}5(4{,}375) - 75(6{,}8) + 9{,}125(25{,}9375) = 0{,}1171875$.'
                ),
                'formula': r'\lambda^3 - 156{,}502\,\lambda^2 + 171{,}234375\,\lambda - 0{,}1171875 = 0',
            },
            {
                'section': 'Bước 3b — Nghiệm trị riêng và tỷ lệ phương sai',
                'lead': 'Nghiệm phương trình đặc trưng (sắp xếp theo thứ tự giảm dần):',
                'text': (
                    f'• $\\lambda_1 \\approx {ev_bmi[0]:.4f}$ (chiếm $\\frac{{{ev_bmi[0]:.4f}}}{{156{{,}}502}} \\approx {var_ratio[0]:.2f}\\%$ phương sai).\n'
                    f'• $\\lambda_2 \\approx {ev_bmi[1]:.4f}$ (chiếm $\\frac{{{ev_bmi[1]:.4f}}}{{156{{,}}502}} \\approx {var_ratio[1]:.2f}\\%$ phương sai).\n'
                    f'• $\\lambda_3 \\approx {ev_bmi[2]:.4f}$ (chiếm $\\frac{{{ev_bmi[2]:.4f}}}{{156{{,}}502}} \\approx {var_ratio[2]:.4f}\\% \\approx 0\\%$ phương sai).\n'
                    f'Để giảm từ 3 chiều về 2 chiều, ta chọn $K = 2$ trị riêng lớn nhất $\\lambda_1, \\lambda_2$, bảo toàn **{(var_ratio[0]+var_ratio[1]):.4f}% ≈ 100%** tổng phương sai *(kiểm chứng: $\\lambda_1 + \\lambda_2 + \\lambda_3 = 156{{,}}502 = \\operatorname{{tr}}(S)$)*.'
                    .replace('99.9996', '99,9996')
                ),
            },
            {
                'section': 'Bước 4a — Tìm vector riêng đơn vị u1',
                'lead': 'Bước 4 — Tìm và chuẩn hóa hai vector riêng đơn vị $u_1, u_2$',
                'text': (
                    f'Giải hệ thuần nhất $(S - \\lambda_j I)v^{{(j)}} = 0$ (chọn $v_1 = 1$, giải hệ 2 phương trình đầu tìm $v_2, v_3$, rồi chuẩn hóa $u_j = v^{{(j)}}/\\|v^{{(j)}}\\|$).\n'
                    f'• **Ứng với $\\lambda_1 \\approx {ev_bmi[0]:.4f}$:** hệ $(S - {ev_bmi[0]:.4f}I)v = 0$ (2 phương trình đầu):'
                ),
                'formula': (
                    r'\begin{cases}'
                    r'-92{,}9001\,v_1 + 75\,v_2 + 9{,}125\,v_3 = 0 \\'
                    r'75\,v_1 - 62{,}9001\,v_2 + 11{,}6\,v_3 = 0'
                    r'\end{cases}'
                    r'\;\xrightarrow{v_1 = 1}\;'
                    r'\begin{cases}'
                    r'75\,v_2 + 9{,}125\,v_3 = 92{,}9001 \\'
                    r'-62{,}9001\,v_2 + 11{,}6\,v_3 = -75'
                    r'\end{cases}'
                ),
            },
            {
                'section': 'Bước 4b — Kết quả u1 và tìm vector riêng đơn vị u2',
                'lead': '',
                'text': (
                    'Giải hệ 2 ẩn theo quy tắc Cramer: $D = 75(11{,}6) - 9{,}125(-62{,}9001) \\approx 1443{,}9634$, '
                    '$D_{v_2} = 92{,}9001(11{,}6) - 9{,}125(-75) \\approx 1762{,}0162$, '
                    '$D_{v_3} = 75(-75) - 92{,}9001(-62{,}9001) \\approx 218{,}4256$. '
                    f'Suy ra $v_2 = \\frac{{1762{{,}}0162}}{{1443{{,}}9634}} \\approx {v1_raw[1]:.4f}$, $v_3 = \\frac{{218{{,}}4256}}{{1443{{,}}9634}} \\approx {v1_raw[2]:.4f} \\Rightarrow v^{{(1)}} = (1;\\; {v1_raw[1]:.4f};\\; {v1_raw[2]:.4f})^T$. '
                    f'Độ dài $\\|v^{{(1)}}\\| = \\sqrt{{1^2 + {v1_raw[1]:.4f}^2 + {v1_raw[2]:.4f}^2}} \\approx {n1_raw:.4f}$, chuẩn hóa thu được $u_1 = \\frac{{v^{{(1)}}}}{{\\|v^{{(1)}}\\|}} \\approx {u1_str}$.\n'
                    f'• **Ứng với $\\lambda_2 \\approx {ev_bmi[1]:.4f}$:** hệ $(S - {ev_bmi[1]:.4f}I)v = 0$ (2 phương trình đầu):'
                ),
                'formula': (
                    r'\begin{cases}'
                    r'61{,}3988\,v_1 + 75\,v_2 + 9{,}125\,v_3 = 0 \\'
                    r'75\,v_1 + 91{,}3988\,v_2 + 11{,}6\,v_3 = 0'
                    r'\end{cases}'
                    r'\;\xrightarrow{v_1 = 1}\;'
                    r'\begin{cases}'
                    r'75\,v_2 + 9{,}125\,v_3 = -61{,}3988 \\'
                    r'91{,}3988\,v_2 + 11{,}6\,v_3 = -75'
                    r'\end{cases}'
                ),
            },
            {
                'section': 'Bước 4c — Kết quả u2 và kiểm chứng trực giao',
                'lead': '',
                'text': (
                    'Giải hệ 2 ẩn theo quy tắc Cramer: $D = 75(11{,}6) - 9{,}125(91{,}3988) \\approx 35{,}9860$, '
                    '$D_{v_2} = (-61{,}3988)(11{,}6) - 9{,}125(-75) \\approx -27{,}8511$, '
                    '$D_{v_3} = 75(-75) - (-61{,}3988)(91{,}3988) \\approx -13{,}2234$. '
                    f'Suy ra $v_2 = \\frac{{-27{{,}}8511}}{{35{{,}}9860}} \\approx {v2_raw[1]:.4f}$, $v_3 = \\frac{{-13{{,}}2234}}{{35{{,}}9860}} \\approx {v2_raw[2]:.4f} \\Rightarrow v^{{(2)}} = (1;\\; {v2_raw[1]:.4f};\\; {v2_raw[2]:.4f})^T$. '
                    f'Độ dài $\\|v^{{(2)}}\\| = \\sqrt{{1^2 + ({v2_raw[1]:.4f})^2 + ({v2_raw[2]:.4f})^2}} \\approx {n2_raw:.4f}$, chuẩn hóa thu được $u_2 = \\frac{{v^{{(2)}}}}{{\\|v^{{(2)}}\\|}} \\approx {u2_str}$.\n'
                    f'*(Kiểm chứng trực giao: $u_1^T u_2 \\approx ({U2_bmi[0,0]:.4f})({U2_bmi[0,1]:.4f}) + ({U2_bmi[1,0]:.4f})({U2_bmi[1,1]:.4f}) + ({U2_bmi[2,0]:.4f})({U2_bmi[2,1]:.4f}) \\approx 0$.)*'
                ),
            },
            {
                'section': 'Bước 5 — Chiếu dữ liệu từ 3D xuống 2D',
                'lead': 'Bước 5 — Chiếu dữ liệu xuống không gian 2 chiều $Z = \\hat{X}\\cdot U_2$ với $U_2 = [u_1,\\; u_2]$',
                'text': 'Lập ma trận chiếu $U_2 = [u_1,\\; u_2]$ (cỡ $3 \\times 2$) và công thức tọa độ 2 chiều mới cho từng người $i \\in \\{A, B, C, D, E\\}$:',
                'formula': (
                    r'U_2 \approx \begin{bmatrix}'
                    + f'{U2_bmi[0,0]:.4f} & {U2_bmi[0,1]:.4f}\\\\ '
                    + f'{U2_bmi[1,0]:.4f} & {U2_bmi[1,1]:.4f}\\\\ '
                    + f'{U2_bmi[2,0]:.4f} & {U2_bmi[2,1]:.4f}'
                    + r'\end{bmatrix}, \quad '
                    + r'\begin{cases}'
                    + f'z_{{i1}} = {U2_bmi[0,0]:.4f}\\,\\hat{{x}}_{{i1}} + {U2_bmi[1,0]:.4f}\\,\\hat{{x}}_{{i2}} + {U2_bmi[2,0]:.4f}\\,\\hat{{x}}_{{i3}} \\\\'
                    + f'z_{{i2}} = {U2_bmi[0,1]:.4f}\\,\\hat{{x}}_{{i1}} - {abs(U2_bmi[1,1]):.4f}\\,\\hat{{x}}_{{i2}} - {abs(U2_bmi[2,1]):.4f}\\,\\hat{{x}}_{{i3}}'
                    + r'\end{cases}'
                ),
            },
            {
                'section': 'Bước 5b — Thay số chi tiết và bảng kết quả 2D',
                'lead': '',
                'text': '\n'.join(proj_lines),
                'blocks': [{
                    'type': 'table',
                    'label': 'Kết quả bộ dữ liệu sau khi giảm chiều từ 3D xuống 2D ($Z = \\hat{X} \\cdot [u_1,\\; u_2]$)',
                    'headers': ['Người', 'PC1 ($z_1$)', 'PC2 ($z_2$)'],
                    'rows': [
                        [nm, f'{Z_bmi[i,0]:+.2f}'.replace('.', ','), f'{Z_bmi[i,1]:+.2f}'.replace('.', ',')]
                        for i, nm in enumerate(bmi_names)
                    ],
                }],
            },
            {
                'section': 'Nhận xét kết quả PCA',
                'lead': '',
                'text': (
                    '• **Nhận xét:** Hai thành phần chính đầu bảo toàn **99,9996%** phương sai (thành phần thứ 3 có $\\lambda_3 \\approx 0{,}0007 \\approx 0$ vì $\\mathrm{BMI} = \\text{Cân nặng}/(\\text{Chiều cao})^2$ gần như phụ thuộc tuyến tính vào chiều cao và cân nặng trong khoảng đo hẹp). '
                    'Phương sai mẫu hai cột mới khớp đúng trị riêng: $s^2(\\mathrm{PC1}) = \\lambda_1 \\approx 155{,}40$, $s^2(\\mathrm{PC2}) = \\lambda_2 \\approx 1{,}10$ '
                    '*(lưu ý: nếu đổi dấu vector riêng thành $-u_1$ hoặc $-u_2$ thì cột tọa độ tương ứng đổi dấu nhưng vẫn biểu diễn cùng không gian chiếu PCA)*.'
                ),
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
                    f'• Vì toàn bộ 12 giá trị (`10` đến `60`) đều nằm trong $[{fmt(lf_mm)};\\; {fmt(uf_mm)}]$ nên **không có giá trị ngoại lai** (giữ nguyên cả 12 phần tử).'
                ),
            },
            {
                'section': 'Bước 2 — Thực hiện co giãn Min–Max vào đoạn [0, 1]',
                'lead': f'$x_{{\\min}} = {xmin_mm}$, $x_{{\\max}} = {xmax_mm}$ → $x\'_i = (x_i - 10) / 50$',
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

    outlier_pca_theory_step = {
        'section': 'Câu (a) — Định nghĩa ngoại lai, quy tắc 1,5×IQR và mục đích của PCA',
        'lead': 'Ngoại lai, quy tắc biểu đồ hộp và giảm chiều PCA (Giáo trình Chương 2)',
        'text': (
            '• **Giá trị ngoại lai (Outlier):** là quan sát có giá trị khác biệt quá lớn (bất thường) so với phần lớn các điểm còn lại trong tập dữ liệu.\n'
            '• **Quy tắc $1{,}5\\times\\mathrm{IQR}$:** tính $Q_1, Q_2, Q_3$ và $\\mathrm{IQR} = Q_3 - Q_1$; hai ngưỡng là cận dưới $L = Q_1 - 1{,}5\\,\\mathrm{IQR}$ và cận trên $U = Q_3 + 1{,}5\\,\\mathrm{IQR}$. Mọi điểm thỏa $x < L$ hoặc $x > U$ là ngoại lai; hai đầu râu hộp dừng tại giá trị cực tiểu và cực đại không phải ngoại lai.\n'
            '• **Mục đích của PCA (Principal Component Analysis):** giảm số chiều dữ liệu từ $D$ xuống $K < D$ thông qua phép chiếu trực giao lên các thành phần chính không tương quan, nhằm giữ lại tối đa phương sai (thông tin quan trọng), loại bỏ nhiễu/dư thừa, tăng tốc tính toán và hỗ trợ trực quan hóa dữ liệu.'
        ),
    }

    # 2.12 (Đề số 1 năm học 2026–2027 · Câu 2): Dãy 12 số 25, 75, 15, ...
    d12_26a = [25, 75, 15, 29, 21, 33, 36, 18, 39, 5, 44, 11]
    s12_26a = sorted(d12_26a)
    q1, q2, q3, iqr, lf, uf, out_26a = quartiles_tukey(d12_26a)
    non_out_26a = [v for v in s12_26a if lf <= v <= uf]
    bp_26a = save_boxplot(d12_26a, 'Biểu đồ hộp (Đề 1 năm 2026–2027)', 'ch2_bp_2627_d1.png')
    theory_calc.append({
        'key': 'ch2_box12_2627_d1',
        'chapter': 2,
        'title': 'Ngoại lai 1,5×IQR, mục đích PCA & biểu đồ hộp 12 số (Đề 1 năm 2026–2027)',
        'prompt': (
            'a) Nêu định nghĩa ngoại lai, quy tắc 1,5×IQR và mục đích của PCA.\n'
            'b) Cho dữ liệu: 25, 75, 15, 29, 21, 33, 36, 18, 39, 5, 44, 11. Sắp xếp nếu cần. '
            'Tính Q1, Q2, Q3, IQR, hai ngưỡng, xác định ngoại lai và phác họa biểu đồ hộp có nhãn. '
            'Dùng trung vị của hai nửa dãy số để tính Q1 và Q3; râu hộp dừng tại các cực trị không phải ngoại lai.'
        ),
        'keywords': ['Ngoại lai', 'Quy tắc 1,5×IQR', 'Mục đích PCA', 'Biểu đồ hộp'],
        'steps': [
            outlier_pca_theory_step,
            {
                'section': 'Câu (b) — Sắp xếp, tính Q1, Q2, Q3, IQR và hai ngưỡng',
                'lead': 'Dãy tăng dần (n = 12): ' + ', '.join(str(v) for v in s12_26a),
                'text': (
                    f'• Nửa dưới (6 số): `5, 11, 15, 18, 21, 25` $\\Rightarrow Q_1 = \\frac{{15 + 18}}{{2}} = {fmt(q1)}$.\n'
                    f'• Trung vị toàn dãy: $Q_2 = \\frac{{25 + 29}}{{2}} = {fmt(q2)}$.\n'
                    f'• Nửa trên (6 số): `29, 33, 36, 39, 44, 75` $\\Rightarrow Q_3 = \\frac{{36 + 39}}{{2}} = {fmt(q3)}$.\n'
                    f'• Khoảng tứ phân vị: $\\mathrm{{IQR}} = Q_3 - Q_1 = {fmt(q3)} - {fmt(q1)} = {fmt(iqr)}$.'
                ),
                'formula': rf'L = Q_1 - 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(q1)} - 31{{,}}5 = {fmt(lf)}, \qquad U = Q_3 + 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(q3)} + 31{{,}}5 = {fmt(uf)}',
            },
            {
                'section': 'Câu (b) — Xác định ngoại lai và biểu đồ hộp có nhãn',
                'lead': f'So sánh với đoạn [{fmt_vn(lf)}; {fmt_vn(uf)}]',
                'text': (
                    f'• Vì `75 > 69` nên dãy dữ liệu **có 1 giá trị ngoại lai là {out_26a[0]}**.\n'
                    f'• Hai đầu râu hộp (cực trị không phải ngoại lai): râu dưới dừng tại **{non_out_26a[0]}**, râu trên dừng tại **{non_out_26a[-1]}**; hộp trải từ $Q_1 = {fmt(q1)}$ đến $Q_3 = {fmt(q3)}$ với vạch trung vị $Q_2 = {fmt(q2)}$.'
                ),
                'blocks': [{'type': 'plot', 'path': bp_26a, 'caption': 'Biểu đồ hộp dãy 12 số (râu 5–44, hộp 16,5–27–37,5, ngoại lai đỏ 75).'}],
            },
        ],
    })

    # 2.13 (Đề số 2 năm học 2026–2027 · Câu 2): Dãy 12 số 40, 7, 35, ...
    d12_26b = [40, 7, 35, 24, 38, 17, 45, 12, 28, 55, 31, 20]
    s12_26b = sorted(d12_26b)
    q1, q2, q3, iqr, lf, uf, out_26b = quartiles_tukey(d12_26b)
    non_out_26b = [v for v in s12_26b if lf <= v <= uf]
    bp_26b = save_boxplot(d12_26b, 'Biểu đồ hộp (Đề 2 năm 2026–2027)', 'ch2_bp_2627_d2.png')
    theory_calc.append({
        'key': 'ch2_box12_2627_d2',
        'chapter': 2,
        'title': 'Ngoại lai 1,5×IQR, mục đích PCA & biểu đồ hộp 12 số (Đề 2 năm 2026–2027)',
        'prompt': (
            'a) Nêu định nghĩa ngoại lai, quy tắc 1,5×IQR và mục đích của PCA.\n'
            'b) Cho dữ liệu: 40, 7, 35, 24, 38, 17, 45, 12, 28, 55, 31, 20. Sắp xếp nếu cần. '
            'Tính Q1, Q2, Q3, IQR, hai ngưỡng, xác định ngoại lai và phác họa biểu đồ hộp có nhãn. '
            'Dùng trung vị của hai nửa dãy số để tính Q1 và Q3; râu hộp dừng tại các cực trị không phải ngoại lai.'
        ),
        'keywords': ['Ngoại lai', 'Quy tắc 1,5×IQR', 'Mục đích PCA', 'Biểu đồ hộp'],
        'steps': [
            outlier_pca_theory_step,
            {
                'section': 'Câu (b) — Sắp xếp, tính Q1, Q2, Q3, IQR và hai ngưỡng',
                'lead': 'Dãy tăng dần (n = 12): ' + ', '.join(str(v) for v in s12_26b),
                'text': (
                    f'• Nửa dưới (6 số): `7, 12, 17, 20, 24, 28` $\\Rightarrow Q_1 = \\frac{{17 + 20}}{{2}} = {fmt(q1)}$.\n'
                    f'• Trung vị toàn dãy: $Q_2 = \\frac{{28 + 31}}{{2}} = {fmt(q2)}$.\n'
                    f'• Nửa trên (6 số): `31, 35, 38, 40, 45, 55` $\\Rightarrow Q_3 = \\frac{{38 + 40}}{{2}} = {fmt(q3)}$.\n'
                    f'• Khoảng tứ phân vị: $\\mathrm{{IQR}} = Q_3 - Q_1 = {fmt(q3)} - {fmt(q1)} = {fmt(iqr)}$.'
                ),
                'formula': rf'L = Q_1 - 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(q1)} - 30{{,}}75 = {fmt(lf)}, \qquad U = Q_3 + 1{{,}}5\cdot\mathrm{{IQR}} = {fmt(q3)} + 30{{,}}75 = {fmt(uf)}',
            },
            {
                'section': 'Câu (b) — Xác định ngoại lai và biểu đồ hộp có nhãn',
                'lead': f'So sánh min = 7 và max = 55 với đoạn [{fmt_vn(lf)}; {fmt_vn(uf)}]',
                'text': (
                    f'• Toàn bộ 12 giá trị từ `7` đến `55` đều nằm gọn trong $[{fmt(lf)};\\; {fmt(uf)}]$ nên **dãy dữ liệu không có giá trị ngoại lai**.\n'
                    f'• Hai đầu râu hộp dừng tại cực trị không ngoại lai: **{non_out_26b[0]}** và **{non_out_26b[-1]}**; hộp trải từ $Q_1 = {fmt(q1)}$ đến $Q_3 = {fmt(q3)}$ với vạch trung vị $Q_2 = {fmt(q2)}$.'
                ),
                'blocks': [{'type': 'plot', 'path': bp_26b, 'caption': 'Biểu đồ hộp dãy 12 số (râu 7–55, hộp 18,5–29,5–39, không có ngoại lai).'}],
            },
        ],
    })

    # 2.14 (Bài tập theo chương Ch2 BT2): Phát hiện ngoại lai bằng khoảng 4s (tức x̄ ± 2s) cho dãy 12 số 10..60
    d12_4s = np.array([10, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 60], dtype=float)
    m_4s = float(d12_4s.mean())
    var_4s = float(d12_4s.var(ddof=1))
    s_4s = math.sqrt(var_4s)
    lo_4s, hi_4s = m_4s - 2.0 * s_4s, m_4s + 2.0 * s_4s
    out_4s = [int(v) for v in d12_4s if v < lo_4s or v > hi_4s]
    theory_calc.append({
        'key': 'ch2_bt_4s_12',
        'chapter': 2,
        'title': 'Phát hiện giá trị ngoại lai bằng khoảng 4s = (x̄ − 2s, x̄ + 2s) (dãy 12 số)',
        'prompt': (
            'a) Thế nào là giá trị ngoại lai? Nêu cách sử dụng giá trị trung bình và phương sai để phát hiện giá trị ngoại lai?\n'
            'b) Cho dãy dữ liệu: 10, 22, 25, 33, 35, 37, 40, 41, 42, 45, 50, 60. '
            'Tính giá trị trung bình và phương sai của mẫu dữ liệu, sử dụng khoảng 4s xác định xem dữ liệu trên có giá trị ngoại lai hay không?'
        ),
        'keywords': ['Khoảng 4s = (x̄ − 2s, x̄ + 2s)', 'Phương sai mẫu', 'Giá trị ngoại lai'],
        'note': 'Theo Giáo trình PTIT (tr. 62), "khoảng 4s" là khoảng có ĐỘ RỘNG bằng 4s, tức (x̄ − 2s, x̄ + 2s) (tương tự "khoảng 6s" là (x̄ − 3s, x̄ + 3s)).',
        'steps': [
            {
                'section': 'Câu (a) — Giá trị ngoại lai & phương pháp trung bình – phương sai',
                'lead': 'Dựa trên quy tắc thực nghiệm của phân phối chuẩn (Giáo trình tr. 62)',
                'text': (
                    '• **Giá trị ngoại lai:** điểm quan sát lệch quá xa khỏi phân bố chung của đa số dữ liệu.\n'
                    '• **Cách phát hiện bằng trung bình và phương sai:**\n'
                    '  1. Tính trung bình mẫu $\\bar{x}$ và phương sai mẫu hiệu chỉnh $s^2 = \\frac{1}{n-1}\\sum (x_i - \\bar{x})^2 \\Rightarrow s = \\sqrt{s^2}$.\n'
                    '  2. Dựng khoảng tin cậy thực nghiệm có độ rộng $4s$: $(\\bar{x} - 2s;\\; \\bar{x} + 2s)$ (chứa khoảng $95\\%$ quan sát chuẩn) hoặc độ rộng $6s$: $(\\bar{x} - 3s;\\; \\bar{x} + 3s)$ (chứa $99{,}74\\%$ quan sát).\n'
                    '  3. Mọi quan sát nằm ngoài khoảng vừa dựng được xác định là giá trị ngoại lai.'
                ),
            },
            {
                'section': 'Câu (b) — Tính trung bình, phương sai mẫu và khoảng 4s',
                'lead': 'Với n = 12, ∑xᵢ = 440, ∑xᵢ² = 18062',
                'text': (
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{440}}{{12}} \\approx {m_4s:.4f}$.\n'
                    f'• Phương sai mẫu hiệu chỉnh: $s^2 = \\frac{{18062 - 440^2/12}}{{11}} = \\frac{{1928{{,}}6667}}{{11}} \\approx {var_4s:.4f} \\Rightarrow s \\approx {s_4s:.4f}$.\n'
                    f'• Khoảng có độ rộng $4s$ là $(\\bar{{x}} - 2s;\\; \\bar{{x}} + 2s) = ({lo_4s:.4f};\\; {hi_4s:.4f})$.\n'
                    f'• Đối chiếu dãy số: `10 < {lo_4s:.2f}` (còn `60 < {hi_4s:.2f}`) $\\Rightarrow$ dãy dữ liệu **có 1 giá trị ngoại lai là {out_4s[0]}** theo khoảng $4s$.'
                ),
                'formula': rf'(\bar{{x}} - 2s;\; \bar{{x}} + 2s) = ({m_4s:.4f} - 2\cdot {s_4s:.4f};\; {m_4s:.4f} + 2\cdot {s_4s:.4f}) \approx ({lo_4s:.4f};\; {hi_4s:.4f})',
            },
        ],
    })

    # 2.15 (Bài tập theo chương Ch2 BT3): Phân phối chuẩn, chuẩn tắc & chuẩn hóa Z-score dãy 13 số
    d13_z = np.array([11, 12, 13, 15, 20, 21, 22, 24, 25, 35, 32, 37, 39], dtype=float)
    m13_z = float(d13_z.mean())
    var13_z = float(d13_z.var(ddof=1))
    s13_z = math.sqrt(var13_z)
    z13_vals = [(x - m13_z) / s13_z for x in d13_z]
    theory_calc.append({
        'key': 'ch2_bt_zscore_13',
        'chapter': 2,
        'title': 'Phân phối chuẩn, chuẩn tắc & tính x̄, s chuẩn hóa Z-score (13 số)',
        'prompt': (
            'a) Nêu phân phối chuẩn và phân phối chuẩn tắc? Công thức chuẩn hóa dữ liệu?\n'
            'b) Giả sử dữ liệu sau được trích ra từ một biến ngẫu nhiên có phân phối chuẩn: '
            '11, 12, 13, 15, 20, 21, 22, 24, 25, 35, 32, 37, 39. '
            'Hãy xác định giá trị trung bình, độ lệch tiêu chuẩn của dãy dữ liệu và chuẩn hóa dữ liệu đó.'
        ),
        'keywords': ['Phân phối chuẩn N(μ, σ²)', 'Phân phối chuẩn tắc N(0, 1)', 'Chuẩn hóa Z-score'],
        'steps': [
            {
                'section': 'Câu (a) — Phân phối chuẩn, phân phối chuẩn tắc & công thức chuẩn hóa',
                'lead': 'Định nghĩa và biến đổi Z-score (Giáo trình tr. 63)',
                'text': (
                    '• **Phân phối chuẩn $N(\\mu, \\sigma^2)$:** biến ngẫu nhiên liên tục $X$ có hàm mật độ hình chuông đối xứng quanh kỳ vọng $\\mu$ với phương sai $\\sigma^2$: $f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}}e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}$.\n'
                    '• **Phân phối chuẩn tắc $N(0, 1)$:** trường hợp đặc biệt của phân phối chuẩn khi $\\mu = 0$ và $\\sigma = 1$.\n'
                    '• **Công thức chuẩn hóa dữ liệu (Z-score):** đưa dữ liệu về kỳ vọng $0$, độ lệch chuẩn $1$:'
                ),
                'formula': r'z_i = \frac{x_i - \mu}{\sigma} \quad \text{(trên mẫu: } z_i = \frac{x_i - \bar{x}}{s}\text{)}',
            },
            {
                'section': 'Câu (b) — Tính trung bình mẫu, độ lệch chuẩn mẫu và bảng chuẩn hóa',
                'lead': 'Với n = 13, ∑xᵢ = 306, ∑xᵢ² = 8324',
                'text': (
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{306}}{{13}} \\approx {m13_z:.4f}$.\n'
                    f'• Phương sai mẫu hiệu chỉnh: $s^2 = \\frac{{8324 - 306^2/13}}{{12}} \\approx {var13_z:.4f} \\Rightarrow s \\approx {s13_z:.4f}$.'
                ),
                'blocks': [
                    {
                        'type': 'table',
                        'label': 'Bảng dữ liệu sau chuẩn hóa Z-score (7 giá trị đầu)',
                        'headers': ['xᵢ'] + [str(int(x)) for x in d13_z[:7]],
                        'rows': [['zᵢ'] + [f'{v:.2f}' for v in z13_vals[:7]]],
                    },
                    {
                        'type': 'table',
                        'label': 'Bảng dữ liệu sau chuẩn hóa Z-score (6 giá trị cuối)',
                        'headers': ['xᵢ'] + [str(int(x)) for x in d13_z[7:]],
                        'rows': [['zᵢ'] + [f'{v:.2f}' for v in z13_vals[7:]]],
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
        'keywords': ['matplotlib.pyplot.bxp', 'Tứ phân vị Tukey', 'IQR', 'Outlier'],
        'steps': [
            {
                'section': 'Chương trình Python và hình kết quả',
                'lead': 'Tính tứ phân vị theo trung vị hai nửa (Tukey) và vẽ biểu đồ hộp ngang',
                'text': (
                    'Chương trình tính theo đúng quy ước trung vị hai nửa dãy số (Tukey): $Q_1=236, Q_2=278, Q_3=301, \\mathrm{IQR}=65$, hai ngưỡng $[138{,}5;\\; 398{,}5]$ và vẽ biểu đồ hộp bằng `ax.bxp` xác nhận không có điểm ngoại lai. '
                    '*(Lưu ý: Nếu dùng `np.percentile` mặc định nội suy tuyến tính trên mẫu lẻ $n=11$ thì $Q_1=252{,}5, Q_3=296{,}0$ và sẽ coi `371` là ngoại lai.)*'
                ),
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (numpy + matplotlib)',
                        'content': (
                            "import numpy as np\n"
                            "import matplotlib.pyplot as plt\n\n"
                            "data = sorted([199, 201, 236, 269, 271, 278, 283, 291, 301, 303, 371])\n"
                            "n = len(data)\n"
                            "q2 = float(np.median(data))\n"
                            "q1 = float(np.median(data[:n // 2]))\n"
                            "q3 = float(np.median(data[(n + 1) // 2:]))\n"
                            "iqr = q3 - q1\n"
                            "lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr\n"
                            "outliers = [x for x in data if x < lower or x > upper]\n"
                            "non_out = [x for x in data if lower <= x <= upper]\n"
                            "print(f'Q1={q1:g}, Q2={q2:g}, Q3={q3:g}, IQR={iqr:g}')\n"
                            "print(f'Khoang hop le: [{lower:g}, {upper:g}], Ngoai lai: {outliers}')\n\n"
                            "fig, ax = plt.subplots()\n"
                            "ax.bxp([{'med': q2, 'q1': q1, 'q3': q3,\n"
                            "         'whislo': non_out[0], 'whishi': non_out[-1],\n"
                            "         'fliers': outliers}], vert=False)\n"
                            "ax.set_title('Bieu do hop day 11 so lieu')\n"
                            "ax.set_xlabel('Gia tri')\n"
                            "ax.grid(True, axis='x')\n"
                            "plt.show()"
                        ),
                    },
                    {
                        'type': 'code',
                        'label': 'Kết quả chạy mẫu (Output)',
                        'content': (
                            "Q1=236, Q2=278, Q3=301, IQR=65\n"
                            "Khoang hop le: [138.5, 398.5], Ngoai lai: []"
                        ),
                    },
                    {'type': 'plot', 'path': bp11, 'caption': 'Biểu đồ hộp vẽ theo đúng tứ phân vị Tukey sinh từ đoạn mã Python trên.'},
                ],
            },
        ],
    })

    # ==================== CHƯƠNG 3: TRỰC QUAN HÓA DỮ LIỆU (7 bài Python) ====================
    p_world, p_2010, p_hist, p_scatter, p_users26, p_hist26, p_rand50 = save_ch3_plots()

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

    python_items.append({
        'key': 'py_ch3_users_2627',
        'chapter': 3,
        'title': 'Vẽ biểu đồ đường tăng trưởng người dùng 2016–2026 (Đề 1 năm 2026–2027)',
        'prompt': (
            'Dữ liệu số người sử dụng một dịch vụ (đơn vị: triệu người):\n'
            'years = [2016, 2018, 2020, 2022, 2024, 2026]\n'
            'users = [2.4, 2.65, 2.92, 3.1, 3.45, 3.7]\n'
            'Viết chương trình Python sử dụng matplotlib vẽ biểu đồ đường theo thời gian. '
            'Dùng dấu tròn tại mỗi điểm, đường liền; đặt nhãn trục X "Năm", nhãn trục Y "Số người dùng (triệu)", tiêu đề "Tăng trưởng người dùng qua các năm" và hiển thị lưới.'
        ),
        'keywords': ['matplotlib', 'plt.plot', 'marker="o"', 'linestyle="-"', 'plt.grid(True)'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.plot(years, users, marker="o", linestyle="-") và plt.grid(True)',
                'text': 'Kiểm tra đủ 5 yêu cầu chấm điểm: dấu tròn (`marker="o"`), đường liền (`linestyle="-"`), đúng nguyên văn nhãn trục X/Y, tiêu đề và bật lưới (`plt.grid(True)`).',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "years = [2016, 2018, 2020, 2022, 2024, 2026]\n"
                            "users = [2.4, 2.65, 2.92, 3.1, 3.45, 3.7]\n\n"
                            "plt.plot(years, users, marker='o', linestyle='-')\n"
                            "plt.xlabel('Năm')\n"
                            "plt.ylabel('Số người dùng (triệu)')\n"
                            "plt.title('Tăng trưởng người dùng qua các năm')\n"
                            "plt.grid(True)\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_users26, 'caption': 'Biểu đồ đường chấm tròn – nét liền có lưới (Đề 1 năm 2026–2027).'},
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch3_elec_hist_2627',
        'chapter': 3,
        'title': 'Vẽ histogram điện năng tiêu thụ 20 hộ gia đình — 5 bins (Đề 2 năm 2026–2027)',
        'prompt': (
            'Cho mức điện năng tiêu thụ hằng tháng (kWh) của 20 hộ gia đình:\n'
            'consumption = [140, 145, 149, 153, 157, 159, 162, 165, 169, 173, 177, 179, 182, 189, 193, 207, 215, 223, 232, 240]\n'
            'Viết chương trình Python sử dụng matplotlib vẽ histogram có đúng 5 khoảng (bins) có độ rộng bằng nhau. '
            'Đặt nhãn X "Điện năng (kWh)", nhãn Y "Tần suất", tiêu đề "Phân bố điện năng tiêu thụ"; thể hiện viền các cột và hiển thị lưới.'
        ),
        'keywords': ['plt.hist', 'bins=5', 'edgecolor="black"', 'plt.grid(True)'],
        'steps': [
            {
                'section': 'Mã nguồn Python (Matplotlib)',
                'lead': 'Dùng plt.hist(consumption, bins=5, edgecolor="black") và plt.grid(True)',
                'text': 'Khi truyền số nguyên `bins=5`, matplotlib tự động chia đoạn `[140, 240]` thành đúng 5 khoảng có độ rộng bằng nhau (mỗi khoảng rộng 20 kWh).',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (matplotlib)',
                        'content': (
                            "import matplotlib.pyplot as plt\n\n"
                            "consumption = [\n"
                            "    140, 145, 149, 153, 157, 159, 162, 165, 169, 173,\n"
                            "    177, 179, 182, 189, 193, 207, 215, 223, 232, 240\n"
                            "]\n\n"
                            "plt.hist(consumption, bins=5, edgecolor='black')\n"
                            "plt.xlabel('Điện năng (kWh)')\n"
                            "plt.ylabel('Tần suất')\n"
                            "plt.title('Phân bố điện năng tiêu thụ')\n"
                            "plt.grid(True)\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_hist26, 'caption': 'Biểu đồ histogram 5 bins đều nhau có viền cột và lưới (Đề 2 năm 2026–2027).'},
                ],
            },
        ],
    })

    python_items.append({
        'key': 'py_ch3_random_hist_50',
        'chapter': 3,
        'title': 'Sinh ngẫu nhiên điểm thi 50 sinh viên [40, 100] & vẽ histogram 6 bins',
        'prompt': (
            'Tạo dữ liệu điểm thi ngẫu nhiên của 50 sinh viên với giá trị điểm thi từ 40 đến 100 (sử dụng thư viện random).\n'
            'Yêu cầu:\n'
            '- Vẽ biểu đồ histogram của điểm thi với số bin = 6.\n'
            '- Gắn nhãn trục X là "Điểm số" và trục Y là "Số lượng sinh viên".\n'
            '- Thêm tiêu đề "Phân bố điểm thi cuối kỳ".\n'
            '- Tô màu cột histogram và thêm đường viền đen cho cột.'
        ),
        'keywords': ['random.randint', 'plt.hist', 'bins=6', 'color', 'edgecolor="black"'],
        'steps': [
            {
                'section': 'Mã nguồn Python (random + Matplotlib)',
                'lead': 'Dùng random.randint(40, 100) sinh 50 điểm và plt.hist(..., bins=6, color="skyblue", edgecolor="black")',
                'text': 'Có thể viết vòng lặp `for` hoặc list comprehension `[random.randint(40, 100) for _ in range(50)]` để tạo danh sách điểm.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (random + matplotlib)',
                        'content': (
                            "import random\n"
                            "import matplotlib.pyplot as plt\n\n"
                            "scores = [random.randint(40, 100) for _ in range(50)]\n\n"
                            "plt.hist(scores, bins=6, color='skyblue', edgecolor='black')\n"
                            "plt.xlabel('Điểm số')\n"
                            "plt.ylabel('Số lượng sinh viên')\n"
                            "plt.title('Phân bố điểm thi cuối kỳ')\n"
                            "plt.show()"
                        ),
                    },
                    {'type': 'plot', 'path': p_rand50, 'caption': 'Biểu đồ histogram minh họa cho một lượt sinh ngẫu nhiên 50 điểm thi (6 bins).'},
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
                    f'• Mô hình đạt độ chính xác tổng thể khá tốt ($85{{,}}5\\%$, Macro-F1 $\\approx {macro_f1_an*100:.2f}\\%$), các lớp phân bố cân bằng và đều có $F_1 > 84\\%$.\n'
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
                    f'• Sai số tuyệt đối trung bình $\\mathrm{{MAE}} \\approx {mae_v:.4f}$ điểm (trên thang 100 điểm, tương đương sai lệch trung bình khoảng ${mae_v:.2f}\\%$), $\\mathrm{{RMSE}} = \\sqrt{{\\mathrm{{MSE}}}} \\approx {rmse_v:.4f}$ điểm.\n'
                    '• Nhận xét: Mô hình hồi quy dự đoán sát thực tế ở nhóm sinh viên giữa, nhưng có một số điểm lệch lớn (STT 11 lệch $+13{,}088$, STT 10 lệch $+10{,}973$, STT 9 lệch $+8{,}148$, STT 7 lệch $-5{,}264$ điểm) làm cho $\\mathrm{MSE}$ lớn hơn đáng kể so với $\\mathrm{MAE}^2$.'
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
                    'label': f'Ma trận vector đặc trưng Bag-of-Bigrams (4 câu × {len(vocab_bg)} chiều)',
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
        'note': 'Dùng chuẩn TF = count(t,d)/|d| và IDF = ln(|D|/df(t)) (|D| = 4 câu). Nếu dùng bản log cơ số 10 kèm TF đếm nguyên (TF = count(t,d), IDF = log₁₀(4/df) → 0,602; 0,301; 0,125 như trong bản tóm tắt ôn tập) thì giá trị từng ô chỉ tỉ lệ theo hằng số tương ứng.',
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

    multiclass_prf_theory = {
        'section': 'Câu (a) — Định nghĩa Precision, Recall và F1-score cho một lớp trong phân loại đa lớp',
        'lead': 'Xét bài toán One-vs-Rest với lớp mục tiêu c (Positive = lớp c, Negative = các lớp còn lại)',
        'text': (
            'Với một lớp cụ thể $c$, ký hiệu $TP_c$ là số mẫu thực tế thuộc lớp $c$ được dự đoán đúng là $c$; '
            '$FP_c$ là số mẫu thuộc các lớp khác nhưng bị dự đoán nhầm thành $c$ (tổng cột $c$ trừ $TP_c$); '
            '$FN_c$ là số mẫu thực tế thuộc lớp $c$ nhưng bị dự đoán nhầm sang lớp khác (tổng hàng $c$ trừ $TP_c$):\n'
            '• **Precision (Độ chuẩn xác của lớp $c$):** tỷ lệ mẫu thực sự thuộc lớp $c$ trong tất cả các mẫu được mô hình dự đoán là lớp $c$.\n'
            '• **Recall (Độ bao phủ / độ nhạy của lớp $c$):** tỷ lệ mẫu thuộc lớp $c$ được mô hình nhận diện đúng trên tổng số mẫu thực tế thuộc lớp $c$.\n'
            '• **F1-score của lớp $c$:** trung bình điều hòa giữa $\\mathrm{Precision}_c$ và $\\mathrm{Recall}_c$, đánh giá cân bằng cả hai tiêu chí.'
        ),
        'formula': r'\mathrm{Precision}_c = \frac{TP_c}{TP_c + FP_c}, \qquad \mathrm{Recall}_c = \frac{TP_c}{TP_c + FN_c}, \qquad F_{1,c} = \frac{2\cdot \mathrm{Precision}_c \cdot \mathrm{Recall}_c}{\mathrm{Precision}_c + \mathrm{Recall}_c}',
    }

    # 4.8 (Đề số 1 năm học 2026–2027 · Câu 4): 230 ảnh Mèo/Chó/Thỏ — Accuracy toàn mô hình & P/R/F1 riêng lớp Mèo
    acc_cdr = (66 + 56 + 62) / 230.0
    p_cat = 66 / (66 + 7 + 9)
    r_cat = 66 / 80.0
    f1_cat = 2 * p_cat * r_cat / (p_cat + r_cat)
    theory_calc.append({
        'key': 'ch4_cats_dogs_rabbits_2627',
        'chapter': 4,
        'title': 'Ma trận nhầm lẫn 3×3 & độ đo lớp Mèo (230 ảnh Mèo/Chó/Thỏ — Đề 1 năm 2026–2027)',
        'prompt': (
            'a) Nêu định nghĩa Precision, Recall và F1-score đối với một lớp trong bài toán phân loại đa lớp.\n'
            'b) Một hệ thống phân loại ảnh có các kết quả phân loại theo từng lớp thực tế như sau:\n'
            '- Ảnh thực tế là Mèo (80 ảnh): 66 ảnh dự đoán Mèo, 8 ảnh dự đoán Chó, 6 ảnh dự đoán Thỏ.\n'
            '- Ảnh thực tế là Chó (70 ảnh): 7 ảnh dự đoán Mèo, 56 ảnh dự đoán Chó, 7 ảnh dự đoán Thỏ.\n'
            '- Ảnh thực tế là Thỏ (80 ảnh): 9 ảnh dự đoán Mèo, 9 ảnh dự đoán Chó, 62 ảnh dự đoán Thỏ.\n'
            'Hãy biểu diễn ma trận nhầm lẫn 3×3 (hàng là thực tế, cột là dự đoán), tính Accuracy toàn mô hình và Precision, Recall, F1-score cho riêng lớp "Mèo".'
        ),
        'keywords': ['Confusion Matrix 3×3', 'Phân loại đa lớp', 'Accuracy', 'Precision / Recall / F1 lớp Mèo'],
        'steps': [
            multiclass_prf_theory,
            {
                'section': 'Câu (b) — Ma trận nhầm lẫn 3×3 và Accuracy toàn mô hình',
                'lead': 'Tổng số ảnh N = 80 + 70 + 80 = 230; số dự đoán đúng trên đường chéo chính = 66 + 56 + 62 = 184',
                'text': f'Độ chính xác toàn mô hình: $\\mathrm{{Accuracy}} = \\frac{{184}}{{230}} = {acc_cdr:.4f}$ (**{acc_cdr:.3f}**, tức $80\\%$).',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận nhầm lẫn 3×3 (hàng = Thực tế, cột = Dự đoán)',
                    'headers': ['Thực tế \\ Dự đoán', 'Mèo', 'Chó', 'Thỏ', 'Tổng hàng'],
                    'rows': [
                        ['Mèo', '66', '8', '6', '80'],
                        ['Chó', '7', '56', '7', '70'],
                        ['Thỏ', '9', '9', '62', '80'],
                        ['Tổng cột', '82', '73', '75', '230'],
                    ],
                }],
            },
            {
                'section': 'Câu (b) — Precision, Recall và F1-score cho riêng lớp "Mèo"',
                'lead': 'Từ hàng và cột "Mèo": TP = 66, FP = 7 + 9 = 16, FN = 8 + 6 = 14',
                'text': (
                    f'• $\\mathrm{{Precision}}_{{\\text{{Mèo}}}} = \\frac{{66}}{{66 + 16}} = \\frac{{66}}{{82}} \\approx {p_cat:.4f} \\approx$ **{p_cat:.3f}**.\n'
                    f'• $\\mathrm{{Recall}}_{{\\text{{Mèo}}}} = \\frac{{66}}{{66 + 14}} = \\frac{{66}}{{80}} = {r_cat:.4f} =$ **{r_cat:.3f}**.\n'
                    f'• $F_{{1,\\text{{Mèo}}}} = \\frac{{2 \\cdot {p_cat:.4f} \\cdot {r_cat:.4f}}}{{{p_cat:.4f} + {r_cat:.4f}}} = \\frac{{132}}{{162}} \\approx {f1_cat:.4f} \\approx$ **{f1_cat:.3f}**.'
                ),
                'formula': rf'\mathrm{{Acc}} = 0{{,}}800, \quad P_{{\text{{Mèo}}}} \approx {p_cat:.3f}, \quad R_{{\text{{Mèo}}}} = {r_cat:.3f}, \quad F_{{1,\text{{Mèo}}}} \approx {f1_cat:.3f}',
            },
        ],
    })

    # 4.9 (Đề số 2 năm học 2026–2027 · Câu 4): 225 ảnh Ô tô/Xe máy/Xe đạp — Accuracy & P/R/F1 riêng lớp Xe máy
    acc_v225 = (68 + 61 + 46) / 225.0
    p_xm = 61 / (12 + 61 + 9)
    r_xm = 61 / 75.0
    f1_xm = 2 * p_xm * r_xm / (p_xm + r_xm)
    theory_calc.append({
        'key': 'ch4_vehicles_225_2627',
        'chapter': 4,
        'title': 'Ma trận nhầm lẫn 3×3 & độ đo lớp Xe máy (225 ảnh — Đề 2 năm 2026–2027)',
        'prompt': (
            'a) Nêu định nghĩa Precision, Recall và F1-score đối với một lớp trong bài toán phân loại đa lớp.\n'
            'b) Một hệ thống phân loại ảnh có các kết quả phân loại theo từng lớp thực tế như sau:\n'
            '- Ảnh thực tế là Ô tô (90 ảnh): 68 ảnh dự đoán Ô tô, 12 ảnh dự đoán Xe máy, 10 ảnh dự đoán Xe đạp.\n'
            '- Ảnh thực tế là Xe máy (75 ảnh): 7 ảnh dự đoán Ô tô, 61 ảnh dự đoán Xe máy, 7 ảnh dự đoán Xe đạp.\n'
            '- Ảnh thực tế là Xe đạp (60 ảnh): 5 ảnh dự đoán Ô tô, 9 ảnh dự đoán Xe máy, 46 ảnh dự đoán Xe đạp.\n'
            'Hãy biểu diễn ma trận nhầm lẫn 3×3 (hàng là thực tế, cột là dự đoán), tính Accuracy toàn mô hình và Precision, Recall, F1-score cho riêng lớp "Xe máy".'
        ),
        'keywords': ['Confusion Matrix 3×3', 'Phân loại đa lớp', 'Accuracy', 'Precision / Recall / F1 lớp Xe máy'],
        'steps': [
            multiclass_prf_theory,
            {
                'section': 'Câu (b) — Ma trận nhầm lẫn 3×3 và Accuracy toàn mô hình',
                'lead': 'Tổng số ảnh N = 90 + 75 + 60 = 225; số dự đoán đúng = 68 + 61 + 46 = 175',
                'text': f'Độ chính xác toàn mô hình: $\\mathrm{{Accuracy}} = \\frac{{175}}{{225}} = \\frac{{7}}{{9}} \\approx {acc_v225:.4f} \\approx$ **{acc_v225:.3f}** ($77{{,}}8\\%$).',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận nhầm lẫn 3×3 (hàng = Thực tế, cột = Dự đoán)',
                    'headers': ['Thực tế \\ Dự đoán', 'Ô tô', 'Xe máy', 'Xe đạp', 'Tổng hàng'],
                    'rows': [
                        ['Ô tô', '68', '12', '10', '90'],
                        ['Xe máy', '7', '61', '7', '75'],
                        ['Xe đạp', '5', '9', '46', '60'],
                        ['Tổng cột', '80', '82', '63', '225'],
                    ],
                }],
            },
            {
                'section': 'Câu (b) — Precision, Recall và F1-score cho riêng lớp "Xe máy"',
                'lead': 'Từ hàng và cột "Xe máy": TP = 61, FP = 12 + 9 = 21, FN = 7 + 7 = 14',
                'text': (
                    f'• $\\mathrm{{Precision}}_{{\\text{{Xe máy}}}} = \\frac{{61}}{{61 + 21}} = \\frac{{61}}{{82}} \\approx {p_xm:.4f} \\approx$ **{p_xm:.3f}**.\n'
                    f'• $\\mathrm{{Recall}}_{{\\text{{Xe máy}}}} = \\frac{{61}}{{61 + 14}} = \\frac{{61}}{{75}} \\approx {r_xm:.4f} \\approx$ **{r_xm:.3f}**.\n'
                    f'• $F_{{1,\\text{{Xe máy}}}} = \\frac{{2 \\cdot {p_xm:.4f} \\cdot {r_xm:.4f}}}{{{p_xm:.4f} + {r_xm:.4f}}} = \\frac{{122}}{{157}} \\approx {f1_xm:.4f} \\approx$ **{f1_xm:.3f}**.'
                ),
                'formula': rf'\mathrm{{Acc}} \approx {acc_v225:.3f}, \quad P_{{\text{{Xe máy}}}} \approx {p_xm:.3f}, \quad R_{{\text{{Xe máy}}}} \approx {r_xm:.3f}, \quad F_{{1,\text{{Xe máy}}}} \approx {f1_xm:.3f}',
            },
        ],
    })

    # 4.10 (Bài tập theo chương Ch4 BT3): Bag-of-Words đoạn văn 4 câu An & Hồng
    ah_bow_rows = [[str(i + 1), w] + [str(ts.count(w)) for ts in ah_toks] for i, w in enumerate(ah_vocab)]
    theory_calc.append({
        'key': 'ch4_bow_anhong',
        'chapter': 4,
        'title': 'Từ điển và vector đặc trưng Bag-of-Words cho đoạn văn 4 câu (An & Hồng)',
        'prompt': (
            'Xác định từ điển và các vector đặc trưng của các câu văn trong đoạn văn sau bằng phương pháp "bag-of-words":\n'
            '"An và Hồng chơi thân với nhau. Nhưng họ có sở thích khác nhau. An thích đi du lịch nhưng ghét mua sắm. Hồng thích đi mua sắm nhưng ghét đi du lịch."'
        ),
        'keywords': ['Bag-of-Words (BoW)', 'Từ điển 19 từ', 'Vector tần suất từ'],
        'steps': [
            {
                'section': 'Bước 1 — Tiền xử lý và lập từ điển V',
                'lead': f'Chuyển chữ thường, loại dấu câu, tách tiếng → từ điển gồm {len(ah_vocab)} từ sắp xếp A–Z',
                'text': (
                    '• **4 câu sau tiền xử lý:**\n'
                    '  - Câu 1: `an và hồng chơi thân với nhau`\n'
                    '  - Câu 2: `nhưng họ có sở thích khác nhau`\n'
                    '  - Câu 3: `an thích đi du lịch nhưng ghét mua sắm`\n'
                    '  - Câu 4: `hồng thích đi mua sắm nhưng ghét đi du lịch`\n'
                    '• **Từ điển $V$ (' + str(len(ah_vocab)) + ' từ):** ' + ', '.join(f'`{w}`' for w in ah_vocab) + '.'
                ),
            },
            {
                'section': 'Bước 2 — Vector đặc trưng Bag-of-Words cho 4 câu',
                'lead': f'Mỗi cột Câu 1..Câu 4 là vector {len(ah_vocab)} chiều ghi số lần xuất hiện của từng từ (lưu ý từ "đi" xuất hiện 2 lần ở Câu 4)',
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng từ điển và 4 vector đặc trưng Bag-of-Words',
                    'headers': ['#', 'Từ trong từ điển', 'Câu 1', 'Câu 2', 'Câu 3', 'Câu 4'],
                    'rows': ah_bow_rows,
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
                    'label': 'Utility Matrix đã chuẩn hóa ($r_{ui} - \\bar{r}_u$)',
                    'headers': ['Người dùng', '$\\bar{r}_u$', 'SP 1', 'SP 2', 'SP 3', 'SP 4', 'SP 5'],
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
                'lead': 'Tính $\\bar{r}_u$ cho 5 người dùng A, B, C, D, E',
                'text': ', '.join(f'$\\bar{{r}}_{u} = {means62[u]:.2f}$' for u in u62) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Utility Matrix đã chuẩn hóa',
                    'headers': ['Người dùng', '$\\bar{r}_u$', 'Sách 1', 'Sách 2', 'Sách 3', 'Sách 4', 'Sách 5'],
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
            'a) Tính đánh giá trung bình ($\\bar{r}_u$) của từng người dùng A, B, C.\n'
            'b) Tính độ tương đồng Pearson $\\operatorname{sim}(A, B)$ và $\\operatorname{sim}(A, C)$.\n'
            'c) Dự đoán điểm đánh giá của người dùng A cho sản phẩm Z ($p_{AZ}$) theo công thức User-User CF.'
        ),
        'promptTable': {
            'headers': ['Người dùng', 'Sản phẩm X', 'Sản phẩm Y', 'Sản phẩm Z', 'Sản phẩm W'],
            'rows': [['A','5','3','?','?'], ['B','4','2','4','2'], ['C','2','4','2','4']],
        },
        'keywords': ['Pearson correlation', 'Đánh giá trung bình r̄_u', 'Dự đoán p_AZ'],
        'steps': [
            {
                'section': 'Câu (a) — Đánh giá trung bình $\\bar{r}_u$ của từng người dùng',
                'lead': 'Tính trung bình trên các sản phẩm đã đánh giá',
                'text': 'Bỏ qua các ô `?` khi tính trung bình:',
                'formula': r'\bar{r}_A = \frac{5+3}{2} = 4, \qquad \bar{r}_B = \frac{4+2+4+2}{4} = 3, \qquad \bar{r}_C = \frac{2+4+2+4}{4} = 3',
            },
            {
                'section': 'Câu (b) — Độ tương đồng Pearson sim(A, B) và sim(A, C)',
                'lead': 'Tính trên tập sản phẩm chung $I_{AB} = I_{AC} = \\{X, Y\\}$',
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
                'section': 'Câu (c) — Dự đoán điểm đánh giá $p_{AZ}$',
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
                'lead': 'Chuẩn hóa Min–Max cho Tuổi ∈ [22, 30] và mã hóa nhị phân cho Sở thích, Giới tính',
                'text': (
                    '• Biểu diễn vector 3 chiều `(Khớp sở thích KH, Giới tính Nam, Tuổi chuẩn hóa)` với $t = (\\text{Tuổi} - 22)/8$ và tính khoảng cách Euclid $d(A, u)$ cùng độ tương tự $s = \\frac{1}{1 + d}$:\n'
                    '• Thứ tự tương tự với A (`Khoa học, 25, Nam`) giảm dần: **Người E** ($s = 0{,}4924$) > **Người C** ($s = 0{,}4836$) > **Người D** ($s = 0{,}4060$) > **Người B** ($s = 0{,}3927$).'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Vector đặc trưng nhân khẩu học và độ tương tự với Người A',
                    'headers': ['Người dùng', 'Vector (KH, Nam, t)', 'Khoảng cách Euclid d(A, u)', 'Độ tương tự 1/(1+d)'],
                    'rows': [
                        ['A (mục tiêu)', '(1; 1; 0,375)', '0,0000', '1,0000'],
                        ['E (Khoa học, 27, Nữ)', '(1; 0; 0,625)', '1,0308', '0,4924'],
                        ['C (Kinh doanh, 28, Nam)', '(0; 1; 0,750)', '1,0680', '0,4836'],
                        ['D (Hài hước, 22, Nữ)', '(0; 0; 0,000)', '1,4631', '0,4060'],
                        ['B (Trinh thám, 30, Nữ)', '(0; 0; 1,000)', '1,5462', '0,3927'],
                    ],
                }],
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
                'lead': 'Tính $\\bar{r}_i$ cho SP1..SP5 rồi trừ $\\bar{r}_i$ (ô thiếu điền 0)',
                'text': ', '.join(f'$\\bar{{r}}_{{{sp}}} = {imeans[sp]:.2f}$' for sp in sp_names) + '.',
                'blocks': [{
                    'type': 'table',
                    'label': 'Ma trận sản phẩm sau chuẩn hóa (hàng = Sản phẩm, cột = Người dùng)',
                    'headers': ['Sản phẩm', '$\\bar{r}_i$', 'A', 'B', 'C', 'D', 'E'],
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
                    f'• Nhận xét: Dựa trên hành vi đánh giá, SP4 có độ tương đồng dương cao nhất với **SP5** ($+{isims_sp4["SP5"]:.4f}$), tiếp đến là **SP3** ($+{isims_sp4["SP3"]:.4f}$), và ngược chiều rõ rệt với **SP1** (${isims_sp4["SP1"]:.4f}$) và **SP2** (${isims_sp4["SP2"]:.4f}$). Nếu xét riêng thuộc tính nội dung, SP4 cùng nhóm `Điện tử` với SP1.'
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

    cf_exam_theory_step = {
        'section': 'Câu (a) — Ý tưởng lọc cộng tác dựa trên người dùng (User-User CF)',
        'lead': 'Gợi ý dựa trên những người dùng có hành vi đánh giá tương tự (Giáo trình mục 6.3)',
        'text': (
            '• **Ý tưởng cốt lõi:** Hai người dùng có lịch sử đánh giá tương đồng nhau trên các sản phẩm đã cùng xem/mua thì có xu hướng đánh giá tương tự nhau trên các sản phẩm mới.\n'
            '• **Quy trình thực hiện:**\n'
            '  1. Tính mức đánh giá trung bình $\\bar{r}_u$ trên các mục đã chấm của mỗi người dùng để loại bỏ thiên lệch thang chấm (người dễ tính / khó tính).\n'
            '  2. Đo độ tương đồng $s(u, v)$ giữa người dùng mục tiêu $u$ và từng người dùng khác $v$ bằng cosine trên tập mục cùng đánh giá $I_{uv}$ sau khi trừ trung bình $\\bar{r}_u, \\bar{r}_v$.\n'
            '  3. Chọn tập láng giềng $N$ gồm các người dùng tương đồng dương cao nhất đã đánh giá sản phẩm đích $t$, rồi dự đoán bằng trung bình có trọng số độ lệch cộng lại $\\bar{r}_u$.'
        ),
    }

    # 6.8 (Đề số 1 năm học 2026–2027 · Câu 5): User-User CF dự đoán B cho W (công thức I_uv không gán 0)
    m_26a = [[1, 3, 2, 4], [4, 3, 4, None], [4, 4, 5, 4], [1, 2, 4, 5]]
    u_26 = ['A', 'B', 'C', 'D']
    it_26 = ['X', 'Y', 'Z', 'W']
    m26a_means, m26a_sims, m26a_common, m26a_pos, m26a_pred = common_items_cf(m_26a, u_26, it_26, 'B', 'W', max_pos_k=2)
    m26a_num = m26a_sims['C'] * (4 - m26a_means['C']) + m26a_sims['D'] * (5 - m26a_means['D'])
    m26a_den = m26a_sims['C'] + m26a_sims['D']
    theory_calc.append({
        'key': 'ch6_cf_b_w_2627',
        'chapter': 6,
        'title': 'Lọc cộng tác User-User CF dự đoán B cho sản phẩm W (Đề 1 năm 2026–2027)',
        'prompt': (
            'a) Nêu ý tưởng lọc cộng tác dựa trên người dùng.\n'
            'b) Cho ma trận Utility Matrix (rating từ 1 đến 5; "–" là chưa đánh giá). Tính trung bình của tất cả người dùng và độ tương đồng của B với ba người còn lại. Dự đoán rating của B cho sản phẩm W.\n'
            'Quy ước trên đề: Dùng độ tương đồng cosine trên các mục cùng được đánh giá $I_{uv}$ sau khi trừ trung bình người dùng $\\bar{r}_u$ (trung bình mọi rating hiện có của $u$; không gán rating thiếu bằng 0). '
            'Với sản phẩm đích $t$, tập láng giềng $N$ gồm tối đa 2 người đã đánh giá $t$ có độ tương đồng dương lớn nhất.'
        ),
        'promptLatex': r's(u,v) = \frac{\sum_{i \in I_{uv}}(r_{ui}-\bar{r}_u)(r_{vi}-\bar{r}_v)}{\sqrt{\sum_{i \in I_{uv}}(r_{ui}-\bar{r}_u)^2}\sqrt{\sum_{i \in I_{uv}}(r_{vi}-\bar{r}_v)^2}}, \qquad \hat{r}_{ut} = \bar{r}_u + \frac{\sum_{v \in N} s(u,v)(r_{vt}-\bar{r}_v)}{\sum_{v \in N} s(u,v)}',
        'promptTable': {
            'headers': ['Người dùng', 'X', 'Y', 'Z', 'W'],
            'rows': [['A', '1', '3', '2', '4'], ['B', '4', '3', '4', '–'], ['C', '4', '4', '5', '4'], ['D', '1', '2', '4', '5']],
        },
        'keywords': ['User-User CF', 'Tập mục chung I_uv', 'Không gán 0', 'Láng giềng dương'],
        'steps': [
            cf_exam_theory_step,
            {
                'section': 'Câu (b) — Bước 1: Tính trung bình $\\bar{r}_u$ và độ lệch trên các mục đã đánh giá',
                'lead': '$\\bar{r}_A = 2{,}5$; $\\bar{r}_B = 11/3 \\approx 3{,}6667$; $\\bar{r}_C = 4{,}25$; $\\bar{r}_D = 3{,}0$',
                'text': (
                    '• $\\bar{r}_A = \\frac{1+3+2+4}{4} = 2{,}5$; $\\bar{r}_B = \\frac{4+3+4}{3} = \\frac{11}{3} \\approx 3{,}6667$; '
                    '$\\bar{r}_C = \\frac{4+4+5+4}{4} = 4{,}25$; $\\bar{r}_D = \\frac{1+2+4+5}{4} = 3{,}0$.\n'
                    '• Tập mục cùng đánh giá giữa B với A, C, D đều là $I_{BA} = I_{BC} = I_{BD} = \\{X, Y, Z\\}$ (giữ nguyên ô khuyết, không điền 0).'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng độ lệch ($r_{ui} - \\bar{r}_u$) trên từng mục hiện có',
                    'headers': ['Người dùng', '$\\bar{r}_u$', 'X', 'Y', 'Z', 'W'],
                    'rows': [
                        ['A', '2,5000', '-1,5000', '+0,5000', '-0,5000', '+1,5000'],
                        ['B', '3,6667', '+0,3333', '-0,6667', '+0,3333', '—'],
                        ['C', '4,2500', '-0,2500', '-0,2500', '+0,7500', '-0,2500'],
                        ['D', '3,0000', '-2,0000', '-1,0000', '+1,0000', '+2,0000'],
                    ],
                }],
            },
            {
                'section': 'Câu (b) — Bước 2: Độ tương đồng của B với A, C, D & dự đoán rating B cho W',
                'lead': 'Chuẩn vector độ lệch của B trên {X, Y, Z}: √((1/3)² + (−2/3)² + (1/3)²) = √(6)/3 ≈ 0,8165',
                'text': (
                    f'• Với **A** trên $\\{{X,Y,Z\\}}$: $s(B, A) = \\frac{{(1/3)(-1{{,}}5) + (-2/3)(0{{,}}5) + (1/3)(-0{{,}}5)}}{{\\sqrt{{6/9}}\\cdot\\sqrt{{2{{,}}75}}}} = \\frac{{-1}}{{1{{,}}3540}} \\approx$ **{m26a_sims["A"]:.4f}**.\n'
                    f'• Với **C** trên $\\{{X,Y,Z\\}}$: $s(B, C) = \\frac{{(1/3)(-0{{,}}25) + (-2/3)(-0{{,}}25) + (1/3)(0{{,}}75)}}{{\\sqrt{{6/9}}\\cdot\\sqrt{{0{{,}}6875}}}} = \\frac{{1/3}}{{0{{,}}6770}} \\approx$ **{m26a_sims["C"]:.4f}** (chính xác ${m26a_sims["C"]:.5f}$).\n'
                    f'• Với **D** trên $\\{{X,Y,Z\\}}$: $s(B, D) = \\frac{{(1/3)(-2) + (-2/3)(-1) + (1/3)(1)}}{{\\sqrt{{6/9}}\\cdot\\sqrt{{6}}}} = \\frac{{1/3}}{{2}} = \\frac{{1}}{{6}} \\approx$ **{m26a_sims["D"]:.4f}**.\n'
                    f'• Chọn tối đa 2 láng giềng có độ tương đồng dương lớn nhất đã đánh giá W: $N = \\{{{m26a_pos[0]},\\; {m26a_pos[1]}\\}}$ (loại A vì $s(B,A) < 0$).'
                ),
                'formula': (
                    rf'\hat{{r}}_{{B,W}} = \frac{{11}}{{3}} + \frac{{{m26a_sims["C"]:.5f}\cdot(-0{{,}}25) + {m26a_sims["D"]:.5f}\cdot(2{{,}}0)}}{{{m26a_sims["C"]:.5f} + {m26a_sims["D"]:.5f}}} '
                    rf'= 3{{,}}66667 + \frac{{{m26a_num:.5f}}}{{{m26a_den:.5f}}} \approx {m26a_pred:.4f} \approx {m26a_pred:.3f}'
                ),
            },
        ],
    })

    # 6.9 (Đề số 2 năm học 2026–2027 · Câu 5): User-User CF dự đoán C cho X (công thức I_uv không gán 0)
    m_26b = [[2, 2, 5, 4], [2, 1, 3, 5], [None, 1, 5, 4], [2, None, 3, 4]]
    m26b_means, m26b_sims, m26b_common, m26b_pos, m26b_pred = common_items_cf(m_26b, u_26, it_26, 'C', 'X', max_pos_k=2)
    m26b_num = m26b_sims['A'] * (2 - m26b_means['A']) + m26b_sims['B'] * (2 - m26b_means['B'])
    m26b_den = m26b_sims['A'] + m26b_sims['B']
    theory_calc.append({
        'key': 'ch6_cf_c_x_2627',
        'chapter': 6,
        'title': 'Lọc cộng tác User-User CF dự đoán C cho sản phẩm X (Đề 2 năm 2026–2027)',
        'prompt': (
            'a) Nêu ý tưởng lọc cộng tác dựa trên người dùng.\n'
            'b) Cho ma trận Utility Matrix (rating từ 1 đến 5; "–" là chưa đánh giá). Tính trung bình của tất cả người dùng và độ tương đồng của C với ba người còn lại. Dự đoán rating của C cho sản phẩm X.\n'
            'Quy ước trên đề: Dùng độ tương đồng cosine trên các mục cùng được đánh giá $I_{uv}$ sau khi trừ trung bình người dùng $\\bar{r}_u$ (trung bình mọi rating hiện có của $u$; không gán rating thiếu bằng 0). '
            'Với sản phẩm đích $t$, tập láng giềng $N$ gồm tối đa 2 người đã đánh giá $t$ có độ tương đồng dương lớn nhất.'
        ),
        'promptLatex': r's(u,v) = \frac{\sum_{i \in I_{uv}}(r_{ui}-\bar{r}_u)(r_{vi}-\bar{r}_v)}{\sqrt{\sum_{i \in I_{uv}}(r_{ui}-\bar{r}_u)^2}\sqrt{\sum_{i \in I_{uv}}(r_{vi}-\bar{r}_v)^2}}, \qquad \hat{r}_{ut} = \bar{r}_u + \frac{\sum_{v \in N} s(u,v)(r_{vt}-\bar{r}_v)}{\sum_{v \in N} s(u,v)}',
        'promptTable': {
            'headers': ['Người dùng', 'X', 'Y', 'Z', 'W'],
            'rows': [['A', '2', '2', '5', '4'], ['B', '2', '1', '3', '5'], ['C', '–', '1', '5', '4'], ['D', '2', '–', '3', '4']],
        },
        'keywords': ['User-User CF', 'Tập mục chung I_uv', 'Không gán 0', 'Láng giềng dương'],
        'steps': [
            cf_exam_theory_step,
            {
                'section': 'Câu (b) — Bước 1: Tính trung bình $\\bar{r}_u$ và độ lệch trên các mục hiện có',
                'lead': '$\\bar{r}_A = 3{,}25$; $\\bar{r}_B = 2{,}75$; $\\bar{r}_C = 10/3 \\approx 3{,}3333$; $\\bar{r}_D = 3{,}0$',
                'text': (
                    '• $\\bar{r}_A = \\frac{2+2+5+4}{4} = 3{,}25$; $\\bar{r}_B = \\frac{2+1+3+5}{4} = 2{,}75$; '
                    '$\\bar{r}_C = \\frac{1+5+4}{3} = \\frac{10}{3} \\approx 3{,}3333$; $\\bar{r}_D = \\frac{2+3+4}{3} = 3{,}0$.\n'
                    '• Chú ý tập mục chung khác nhau giữa các cặp: $I_{CA} = I_{CB} = \\{Y, Z, W\\}$, riêng với D chỉ có $I_{CD} = \\{Z, W\\}$ (không điền 0 cho ô khuyết Y của D).'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng độ lệch ($r_{ui} - \\bar{r}_u$) trên từng mục hiện có',
                    'headers': ['Người dùng', '$\\bar{r}_u$', 'X', 'Y', 'Z', 'W'],
                    'rows': [
                        ['A', '3,2500', '-1,2500', '-1,2500', '+1,7500', '+0,7500'],
                        ['B', '2,7500', '-0,7500', '-1,7500', '+0,2500', '+2,2500'],
                        ['C', '3,3333', '—', '-2,3333', '+1,6667', '+0,6667'],
                        ['D', '3,0000', '-1,0000', '—', '0,0000', '+1,0000'],
                    ],
                }],
            },
            {
                'section': 'Câu (b) — Bước 2: Độ tương đồng của C với A, B, D & dự đoán rating C cho X',
                'lead': 'Cả 3 người A, B, D đều có độ tương đồng dương; chọn 2 người lớn nhất là A và B',
                'text': (
                    f'• Với **A** trên $I_{{CA}} = \\{{Y,Z,W\\}}$: $s(C, A) = \\frac{{(-7/3)(-1{{,}}25) + (5/3)(1{{,}}75) + (2/3)(0{{,}}75)}}{{\\sqrt{{78/9}}\\cdot\\sqrt{{5{{,}}1875}}}} = \\frac{{6{{,}}3333}}{{6{{,}}7051}} \\approx$ **{m26b_sims["A"]:.4f}** (chính xác ${m26b_sims["A"]:.5f}$).\n'
                    f'• Với **B** trên $I_{{CB}} = \\{{Y,Z,W\\}}$: $s(C, B) = \\frac{{(-7/3)(-1{{,}}75) + (5/3)(0{{,}}25) + (2/3)(2{{,}}25)}}{{\\sqrt{{78/9}}\\cdot\\sqrt{{8{{,}}1875}}}} = \\frac{{6}}{{8{{,}}4237}} \\approx$ **{m26b_sims["B"]:.4f}** (chính xác ${m26b_sims["B"]:.5f}$).\n'
                    f'• Với **D** trên $I_{{CD}} = \\{{Z,W\\}}$: $s(C, D) = \\frac{{(5/3)(0) + (2/3)(1)}}{{\\sqrt{{29/9}}\\cdot\\sqrt{{1}}}} = \\frac{{2}}{{\\sqrt{{29}}}} \\approx$ **{m26b_sims["D"]:.4f}**.\n'
                    f'• Tập láng giềng $N$ gồm 2 người tương đồng dương lớn nhất đã đánh giá X là $N = \\{{{m26b_pos[0]},\\; {m26b_pos[1]}\\}}$:'
                ),
                'formula': (
                    rf'\hat{{r}}_{{C,X}} = \frac{{10}}{{3}} + \frac{{{m26b_sims["A"]:.5f}\cdot(-1{{,}}25) + {m26b_sims["B"]:.5f}\cdot(-0{{,}}75)}}{{{m26b_sims["A"]:.5f} + {m26b_sims["B"]:.5f}}} '
                    rf'= 3{{,}}33333 + \frac{{{m26b_num:.5f}}}{{{m26b_den:.5f}}} \approx {m26b_pred:.4f} \approx {m26b_pred:.3f}'
                ),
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
                'lead': 'Dùng `pandas` và `scikit-learn` (`TfidfVectorizer` + `cosine_similarity`)',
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
                            f"Do tuong dong voi A: {{{', '.join(f'{k!r}: {round(sims62[k], 4)}' for k in ['B', 'C', 'D', 'E'])}}}\n"
                            f"Top-2 lan can: {chosen62} -> Du doan r(A, Sach3) = {round(pred62, 4)}"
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
                            f"Du doan r(D, SP2) = {round(ipred_d_sp2, 4)} tu {ichosen_sp2}\n"
                            f"Do tuong dong cua SP4: {{{', '.join(f'{k!r}: {round(isims_sp4[k], 4)}' for k in ['SP1', 'SP2', 'SP3', 'SP5'])}}}"
                        ),
                    },
                ],
            },
        ],
    })

    return theory_calc, python_items
