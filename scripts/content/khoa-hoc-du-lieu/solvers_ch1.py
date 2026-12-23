import math
import os
import numpy as np
from scipy import stats as sp_stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

PLOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '.analysis', 'khdl', 'plots'))
os.makedirs(PLOT_DIR, exist_ok=True)


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def fmt(x: float, nd: int = 4) -> str:
    s = f"{x:.{nd}f}".rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def mat_tex(M) -> str:
    rows = []
    for r in M:
        rows.append(' & '.join(fmt(float(v), 4) if isinstance(v, float) and not v.is_integer() else str(int(round(v))) for v in r))
    return r'\begin{bmatrix}' + r' \\ '.join(rows) + r'\end{bmatrix}'


def save_normal_plot() -> str:
    out = os.path.join(PLOT_DIR, 'ch1_battery_normal.png')
    mu, sigma = 260, 50
    x = np.linspace(mu - 3.5 * sigma, mu + 3.5 * sigma, 400)
    y = (1.0 / (sigma * math.sqrt(2 * math.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    fig, ax = plt.subplots(figsize=(6.2, 3.2), dpi=160)
    ax.plot(x, y, color='#1d4ed8', lw=2, label=r'$X \sim N(260, 50^2)$')
    ax.fill_between(x, y, where=(x >= 240), color='#93c5fd', alpha=0.45, label=r'$P(X > 240) \approx 0.6554$')
    ax.axvline(mu, color='#0f172a', ls='--', lw=1.2, label=r'$\mu = 260$')
    ax.axvline(240, color='#dc2626', ls=':', lw=1.4, label=r'$x = 240$ phút (4 giờ)')
    ax.set_title('Phân phối chuẩn thời gian sử dụng pin laptop N(260, 50²)')
    ax.set_xlabel('Thời gian sử dụng pin (phút)')
    ax.set_ylabel('Mật độ xác suất f(x)')
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return out


def build_ch1_items():
    theory_calc = []
    python_items = []

    # 1.1 (HK1 2025-2026 Câu 1): Kiểm định trung bình KCN A vs B
    n_a, xbar_a, s_a, mu_b = 40, 34.0, 5.8, 35.0
    t_val = (xbar_a - mu_b) / (s_a / math.sqrt(n_a))
    theory_calc.append({
        'key': 'ch1_kcn_ab',
        'chapter': 1,
        'title': 'Kiểm định giả thuyết trung bình chi tiêu công nhân KCN A và B',
        'prompt': (
            'Điều tra chi tiêu hàng năm của 40 công nhân khu công nghiệp A thấy trung bình mẫu là 34 triệu đồng và độ lệch chuẩn mẫu là 5,8 triệu đồng.\n'
            'Điều tra công nhân tại khu công nghiệp B thì chi tiêu trung bình là 35 triệu đồng và độ lệch chuẩn là 5 triệu đồng.\n'
            'Với mức ý nghĩa 5%, có thể cho rằng chi tiêu trung bình của công nhân khu công nghiệp A và B là như nhau không?\n'
            'Cho biết: z(0.975) ≈ 1.96; z(0.95) ≈ 1.65; t(0.025; 39) ≈ 2.042; t(0.025; 40) ≈ 2.021.'
        ),
        'keywords': ['Kiểm định hai phía', 'Trung bình mẫu', 't-test / z-test', 'Mức ý nghĩa 5%'],
        'note': 'Đề chỉ cho cỡ mẫu n = 40 của KCN A và không cho cỡ mẫu của KCN B (coi μ₀ = 35 là chuẩn đối chiếu của KCN B). Vì n = 40 ≥ 30, dùng thống kê kiểm định z hoặc t (df = 39) đều cho cùng kết luận.',
        'steps': [
            {
                'section': 'Bước 1 — Đặt cặp giả thuyết',
                'lead': 'Đặt giả thuyết H₀ và đối thuyết H₁ (kiểm định hai phía)',
                'text': 'Gọi $\\mu_A$ là chi tiêu trung bình thực sự của công nhân KCN A, đối chiếu với mức trung bình $\\mu_0 = 35$ (triệu đồng) của KCN B ở mức ý nghĩa $\\alpha = 0{,}05$.',
                'formula': r'H_0: \mu_A = 35 \quad ; \quad H_1: \mu_A \ne 35',
            },
            {
                'section': 'Bước 2 — Tính giá trị thống kê kiểm định',
                'lead': 'Thay số vào công thức tiêu chuẩn kiểm định',
                'text': f'Ta có mẫu KCN A: $n = {n_a}$, $\\bar{{x}} = {xbar_a:.0f}$, $s = {s_a}$.',
                'formula': rf'T = \frac{{\bar{{x}} - \mu_0}}{{s / \sqrt{{n}}}} = \frac{{34 - 35}}{{5{{,}}8 / \sqrt{{40}}}} \approx {t_val:.4f}',
            },
            {
                'section': 'Bước 3 — So sánh miền bác bỏ và kết luận',
                'lead': 'So sánh |T| với giá trị tới hạn',
                'text': (
                    f'• Với kiểm định hai phía $\\alpha = 0{{,}}05$: giá trị tới hạn $z_{{0{{,}}975}} \\approx 1{{,}}96$ (hoặc $t_{{0{{,}}025; 39}} \\approx 2{{,}}042$ theo đề cho).\n'
                    f'• Vì $|T| = {abs(t_val):.4f} < 1{{,}}96$ (và $< 2{{,}}042$) nên $T$ không rơi vào miền bác bỏ $H_0$.\n'
                    '• Kết luận: Chưa đủ cơ sở bác bỏ $H_0$. Với mức ý nghĩa 5%, có thể cho rằng chi tiêu trung bình của công nhân KCN A và KCN B là như nhau.'
                ),
            },
        ],
    })

    # 1.2 (Đề mẫu Câu 1): Ước lượng khoảng tin cậy tỷ lệ 310 khách hàng
    n_kh, k_kh = 310, 93
    f_kh = k_kh / n_kh
    z95 = 1.96
    eps_kh = z95 * math.sqrt(f_kh * (1 - f_kh) / n_kh)
    n_req = math.ceil((z95 ** 2 * f_kh * (1 - f_kh)) / (0.03 ** 2))
    theory_calc.append({
        'key': 'ch1_proportion_310',
        'chapter': 1,
        'title': 'Ước lượng khoảng tin cậy tỷ lệ khách hàng & cỡ mẫu cần thiết',
        'prompt': (
            'Một xí nghiệp hỏi 310 khách hàng về một loại sản phẩm; kết quả có 93 người đánh giá cao sản phẩm. Với độ tin cậy 0,95 hãy:\n'
            'a) Ước lượng xác suất khách hàng ưa chuộng sản phẩm bằng khoảng tin cậy.\n'
            'b) Cần hỏi bao nhiêu khách hàng để sai số của xác suất trên không vượt quá 0,03.'
        ),
        'keywords': ['Khoảng tin cậy tỷ lệ', 'Tần suất mẫu f', 'Sai số ước lượng', 'Cỡ mẫu tối thiểu'],
        'steps': [
            {
                'section': 'Câu (a) — Khoảng tin cậy 95% cho tỷ lệ p',
                'lead': 'Tính tần suất mẫu và bán kính sai số ε',
                'text': f'Cỡ mẫu $n = {n_kh}$, số khách hàng đánh giá cao $k = {k_kh}$, độ tin cậy $1 - \\alpha = 0{{,}}95 \\Rightarrow z_{{0{{,}}975}} \\approx 1{{,}}96$.',
                'formula': rf'f = \frac{{93}}{{310}} = 0{{,}}3, \qquad \varepsilon = z_{{0{{,}}975}}\sqrt{{\frac{{f(1-f)}}{{n}}}} = 1{{,}}96\sqrt{{\frac{{0{{,}}3 \cdot 0{{,}}7}}{{310}}}} \approx {eps_kh:.4f}',
            },
            {
                'section': 'Câu (a) — Khoảng tin cậy 95% cho tỷ lệ p',
                'lead': 'Khoảng tin cậy cần tìm',
                'text': f'Khoảng tin cậy 95% cho xác suất khách hàng ưa chuộng sản phẩm là:',
                'formula': rf'p \in (f - \varepsilon;\; f + \varepsilon) = ({f_kh - eps_kh:.4f};\; {f_kh + eps_kh:.4f}) \approx (24{{,}}90\%;\; 35{{,}}10\%)',
            },
            {
                'section': 'Câu (b) — Tìm cỡ mẫu tối thiểu',
                'lead': 'Giải bất đẳng thức sai số ε ≤ 0,03',
                'text': f'Để sai số không vượt quá $\\varepsilon_0 = 0{{,}}03$, sử dụng $f = 0{{,}}3$ (hoặc trường hợp an toàn nhất $f(1-f) \\le 0{{,}}25$):',
                'formula': rf'n \ge \frac{{z_{{0{{,}}975}}^2 \cdot f(1-f)}}{{\varepsilon_0^2}} = \frac{{1{{,}}96^2 \cdot 0{{,}}3 \cdot 0{{,}}7}}{{0{{,}}03^2}} \approx {(z95**2*0.21)/(0.03**2):.2f} \Rightarrow n \ge {n_req}',
            },
            {
                'section': 'Câu (b) — Tìm cỡ mẫu tối thiểu',
                'lead': 'Kết luận',
                'text': f'Cần hỏi ít nhất **{n_req} khách hàng** (nếu tính theo cận trên an toàn $p(1-p) \\le 0{{,}}25$ thì $n \\ge 1068$ khách hàng).',
            },
        ],
    })

    # 1.3: Nhân ma trận AB, BA (docx_image1)
    A1 = np.array([[1, 1, 3], [2, -1, -2]])
    B1 = np.array([[1, -2], [-2, 1], [1, 2]])
    AB = A1 @ B1
    BA = B1 @ A1
    theory_calc.append({
        'key': 'ch1_matmul',
        'chapter': 1,
        'title': 'Nhân hai ma trận AB và BA',
        'prompt': 'Cho hai ma trận:\nA = [[1, 1, 3], [2, -1, -2]] (cỡ 2×3) và B = [[1, -2], [-2, 1], [1, 2]] (cỡ 3×2).\nTính tích ma trận AB và BA.',
        'promptLatex': r'A = \begin{bmatrix}1 & 1 & 3\\ 2 & -1 & -2\end{bmatrix}, \quad B = \begin{bmatrix}1 & -2\\ -2 & 1\\ 1 & 2\end{bmatrix}. \text{ Tính } AB, \; BA.',
        'keywords': ['Nhân ma trận', 'Kích thước tương thích', 'Không giao hoán'],
        'steps': [
            {
                'section': 'Tính tích AB (cỡ 2×2)',
                'lead': 'Nhân từng hàng của A với từng cột của B',
                'text': (
                    '• $(AB)_{11} = 1\\cdot 1 + 1\\cdot(-2) + 3\\cdot 1 = 2$; $(AB)_{12} = 1\\cdot(-2) + 1\\cdot 1 + 3\\cdot 2 = 5$.\n'
                    '• $(AB)_{21} = 2\\cdot 1 + (-1)\\cdot(-2) + (-2)\\cdot 1 = 2$; $(AB)_{22} = 2\\cdot(-2) + (-1)\\cdot 1 + (-2)\\cdot 2 = -9$.'
                ),
                'formula': rf'AB = {mat_tex(AB)}',
            },
            {
                'section': 'Tính tích BA (cỡ 3×3)',
                'lead': 'Nhân từng hàng của B với từng cột của A',
                'text': (
                    '• Hàng 1: $(1\\cdot 1 + (-2)\\cdot 2,\\; 1\\cdot 1 + (-2)(-1),\\; 1\\cdot 3 + (-2)(-2)) = (-3,\\; 3,\\; 7)$.\n'
                    '• Hàng 2: $((-2)\\cdot 1 + 1\\cdot 2,\\; (-2)\\cdot 1 + 1(-1),\\; (-2)\\cdot 3 + 1(-2)) = (0,\\; -3,\\; -8)$.\n'
                    '• Hàng 3: $(1\\cdot 1 + 2\\cdot 2,\\; 1\\cdot 1 + 2(-1),\\; 1\\cdot 3 + 2(-2)) = (5,\\; -1,\\; -1)$.'
                ),
                'formula': rf'BA = {mat_tex(BA)}',
            },
        ],
    })

    # 1.4: Tính định thức ma trận 3x3 (docx_image2)
    A2 = np.array([[1, 1, 3], [1, 0, 5], [3, 1, 2]])
    det_A2 = int(round(np.linalg.det(A2)))
    theory_calc.append({
        'key': 'ch1_det',
        'chapter': 1,
        'title': 'Tính định thức của ma trận vuông cấp 3',
        'prompt': 'Tính định thức của ma trận A = [[1, 1, 3], [1, 0, 5], [3, 1, 2]].',
        'promptLatex': r'\text{Tính định thức của ma trận } A = \begin{bmatrix}1 & 1 & 3\\ 1 & 0 & 5\\ 3 & 1 & 2\end{bmatrix}.',
        'keywords': ['Định thức ma trận', 'Quy tắc Sarrus', 'Khai triển Laplace'],
        'steps': [
            {
                'section': 'Khai triển theo hàng 2 (có phần tử 0)',
                'lead': 'Áp dụng công thức khai triển định thức cấp 3',
                'text': 'Khai triển theo hàng 2 ($a_{21}=1, a_{22}=0, a_{23}=5$):',
                'formula': r'\det(A) = -1\cdot\begin{vmatrix}1 & 3\\ 1 & 2\end{vmatrix} + 0 - 5\cdot\begin{vmatrix}1 & 1\\ 3 & 1\end{vmatrix} = -1(2 - 3) - 5(1 - 3) = 1 + 10 = 11',
            },
            {
                'section': 'Kết luận',
                'lead': 'Giá trị định thức',
                'text': f'Định thức $\\det(A) = {det_A2} \\ne 0$ nên ma trận $A$ khả nghịch.',
            },
        ],
    })

    # 1.5: Ma trận nghịch đảo (docx_image3)
    theory_calc.append({
        'key': 'ch1_inv',
        'chapter': 1,
        'title': 'Tìm ma trận nghịch đảo của ma trận cấp 3',
        'prompt': 'Tìm ma trận nghịch đảo của A = [[1, 1, 3], [1, 0, 5], [3, 1, 2]].',
        'promptLatex': r'\text{Tìm ma trận nghịch đảo của } A = \begin{bmatrix}1 & 1 & 3\\ 1 & 0 & 5\\ 3 & 1 & 2\end{bmatrix}.',
        'keywords': ['Ma trận nghịch đảo', 'Ma trận phụ hợp', 'Định thức khác 0'],
        'steps': [
            {
                'section': 'Bước 1 — Kiểm tra khả nghịch và tính các phần bù đại số',
                'lead': 'Tính det(A) = 11 và ma trận phần bù đại số C',
                'text': (
                    '• Từ bài trước: $\\det(A) = 11 \\ne 0 \\Rightarrow$ tồn tại $A^{-1} = \\frac{1}{\\det(A)} C^T$.\n'
                    '• Các phần bù đại số $C_{ij} = (-1)^{i+j} M_{ij}$:\n'
                    '  $C_{11} = -5,\\; C_{12} = 13,\\; C_{13} = 1$; '
                    '$C_{21} = 1,\\; C_{22} = -7,\\; C_{23} = 2$; '
                    '$C_{31} = 5,\\; C_{32} = -2,\\; C_{33} = -1$.'
                ),
                'formula': r'C = \begin{bmatrix}-5 & 13 & 1\\ 1 & -7 & 2\\ 5 & -2 & -1\end{bmatrix} \Rightarrow \operatorname{adj}(A) = C^T = \begin{bmatrix}-5 & 1 & 5\\ 13 & -7 & -2\\ 1 & 2 & -1\end{bmatrix}',
            },
            {
                'section': 'Bước 2 — Tính ma trận nghịch đảo A⁻¹',
                'lead': 'Chia ma trận phụ hợp cho det(A) = 11',
                'text': 'Kiểm chứng nhanh: $A \\cdot A^{-1} = I_3$.',
                'formula': r'A^{-1} = \frac{1}{11}\begin{bmatrix}-5 & 1 & 5\\ 13 & -7 & -2\\ 1 & 2 & -1\end{bmatrix}',
            },
        ],
    })

    # 1.6: Xác suất có điều kiện 1 (docx_image4)
    theory_calc.append({
        'key': 'ch1_cond1',
        'chapter': 1,
        'title': 'Xác suất có điều kiện với ngân hàng đề thi',
        'prompt': 'Một ngân hàng đề thi có cấu trúc: Lý thuyết (20 Dễ, 10 Khó); Bài tập (30 Dễ, 40 Khó). Bốc ngẫu nhiên một câu hỏi. Tính xác suất bốc trúng câu dễ. Nếu biết bốc được câu bài tập, tính xác suất bốc được câu dễ.',
        'promptTable': {
            'headers': ['Loại câu', 'Dễ', 'Khó', 'Tổng'],
            'rows': [['Lý thuyết', '20', '10', '30'], ['Bài tập', '30', '40', '70'], ['Tổng', '50', '50', '100']],
        },
        'keywords': ['Xác suất cổ điển', 'Xác suất có điều kiện', 'P(A|B)'],
        'steps': [
            {
                'section': 'Ý 1 — Xác suất bốc trúng câu dễ',
                'lead': 'Tính P(D)',
                'text': 'Tổng số câu hỏi là $20 + 10 + 30 + 40 = 100$. Số câu dễ là $20 + 30 = 50$.',
                'formula': r'P(D) = \frac{50}{100} = 0{,}5',
            },
            {
                'section': 'Ý 2 — Xác suất bốc được câu dễ khi biết là câu bài tập',
                'lead': 'Áp dụng công thức P(D | B) = P(D ∩ B) / P(B)',
                'text': 'Số câu bài tập là $30 + 40 = 70$, trong đó có $30$ câu bài tập dễ.',
                'formula': r'P(D \mid B) = \frac{30}{70} = \frac{3}{7} \approx 0{,}4286',
            },
        ],
    })

    # 1.7: Xác suất có điều kiện 2 (4 que thăm)
    theory_calc.append({
        'key': 'ch1_cond2',
        'chapter': 1,
        'title': 'Xác suất rút thăm lần lượt không hoàn lại (4 que thăm)',
        'prompt': 'Có 4 que thăm, trong đó có 3 que thăm dài bằng nhau và 1 que thăm ngắn hơn. Bốn người lần lượt lên rút ngẫu nhiên một que thăm. Tính xác suất người thứ i rút được thăm ngắn (i = 1, 2, 3, 4).',
        'keywords': ['Công thức nhân xác suất', 'Rút không hoàn lại', 'Tính công bằng'],
        'steps': [
            {
                'section': 'Tính lần lượt cho i = 1, 2, 3, 4',
                'lead': 'Áp dụng công thức nhân xác suất có điều kiện',
                'text': (
                    'Gọi $A_i$ là biến cố người thứ $i$ rút được que thăm ngắn.\n'
                    '• Người 1: $P(A_1) = \\frac{1}{4}$.\n'
                    '• Người 2: $P(A_2) = P(\\bar{A}_1) P(A_2 \\mid \\bar{A}_1) = \\frac{3}{4} \\cdot \\frac{1}{3} = \\frac{1}{4}$.\n'
                    '• Người 3: $P(A_3) = \\frac{3}{4} \\cdot \\frac{2}{3} \\cdot \\frac{1}{2} = \\frac{1}{4}$.\n'
                    '• Người 4: $P(A_4) = \\frac{3}{4} \\cdot \\frac{2}{3} \\cdot \\frac{1}{2} \\cdot 1 = \\frac{1}{4}$.'
                ),
                'formula': r'P(A_i) = \frac{1}{4} = 0{,}25 \quad \forall i \in \{1, 2, 3, 4\}',
            },
            {
                'section': 'Nhận xét',
                'lead': 'Xác suất rút trúng thăm ngắn không phụ thuộc thứ tự rút',
                'text': 'Cả 4 người đều có cơ hội như nhau bằng $1/4$ (rút thăm không hoàn lại là hoàn toàn công bằng).',
            },
        ],
    })

    # 1.8: Công thức cộng xác suất (100 SV)
    theory_calc.append({
        'key': 'ch1_add_sv',
        'chapter': 1,
        'title': 'Công thức cộng xác suất (sinh viên giỏi Anh và Xác suất)',
        'prompt': 'Một lớp có 100 sinh viên, trong đó có 30 sinh viên giỏi tiếng Anh, 40 sinh viên giỏi xác suất, 10 sinh viên giỏi cả tiếng Anh lẫn xác suất. Chọn ngẫu nhiên một sinh viên trong lớp. Tìm xác suất để sinh viên đó giỏi ít nhất 1 trong 2 môn trên.',
        'keywords': ['Công thức cộng', 'Biến cố hợp A ∪ B'],
        'steps': [
            {
                'section': 'Áp dụng công thức cộng xác suất',
                'lead': 'Tính P(A ∪ B)',
                'text': 'Gọi $A$: giỏi tiếng Anh ($P(A)=0{,}3$), $B$: giỏi xác suất ($P(B)=0{,}4$), $AB$: giỏi cả hai ($P(AB)=0{,}1$).',
                'formula': r'P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}3 + 0{,}4 - 0{,}1 = 0{,}6',
            },
        ],
    })

    # 1.9: Công thức xác suất đầy đủ (3 hộp bi)
    p_trang = (1/3)*(4/10) + (1/3)*(3/9) + (1/3)*(5/8)
    theory_calc.append({
        'key': 'ch1_total_bi',
        'chapter': 1,
        'title': 'Công thức xác suất đầy đủ (3 hộp đựng bi)',
        'prompt': 'Có 3 hộp đựng bi. Hộp I đựng 4 bi trắng và 6 bi đen, hộp II đựng 3 bi trắng và 6 bi đen, hộp III đựng 5 bi trắng và 3 bi đen. Lấy ngẫu nhiên một hộp, rồi từ hộp đó lấy ngẫu nhiên một viên bi. Tìm xác suất để được bi trắng.',
        'keywords': ['Hệ đầy đủ biến cố', 'Công thức xác suất đầy đủ'],
        'steps': [
            {
                'section': 'Lập hệ đầy đủ và thay công thức',
                'lead': 'Gọi H₁, H₂, H₃ là biến cố chọn hộp I, II, III',
                'text': (
                    '• $P(H_1) = P(H_2) = P(H_3) = \\frac{1}{3}$.\n'
                    '• Gọi $T$ là biến cố lấy được bi trắng: $P(T\\mid H_1) = \\frac{4}{10} = \\frac{2}{5}$, $P(T\\mid H_2) = \\frac{3}{9} = \\frac{1}{3}$, $P(T\\mid H_3) = \\frac{5}{8}$.'
                ),
                'formula': rf'P(T) = \sum_{{i=1}}^3 P(H_i)P(T\mid H_i) = \frac{{1}}{{3}}\left(\frac{{2}}{{5}} + \frac{{1}}{{3}} + \frac{{5}}{{8}}\right) = \frac{{1}}{{3}}\cdot\frac{{163}}{{120}} = \frac{{163}}{{360}} \approx {p_trang:.4f}',
            },
        ],
    })

    # 1.10: Công thức Bayes (2 xạ thủ)
    p1, p2 = 0.6, 0.7
    p_h0 = (1 - p1) * (1 - p2)
    p_h1 = p1 * (1 - p2) + (1 - p1) * p2
    p_h2 = p1 * p2
    p_diet = p_h1 * 0.5 + p_h2 * 0.8
    p_h1_given_d = (p_h1 * 0.5) / p_diet
    theory_calc.append({
        'key': 'ch1_bayes_xathu',
        'chapter': 1,
        'title': 'Xác suất đầy đủ và công thức Bayes (hai xạ thủ)',
        'prompt': (
            'Hai xạ thủ bắn mỗi người một phát đạn vào mục tiêu. Xác suất bắn trúng của từng người lần lượt là 0,6 và 0,7. '
            'Xác suất mục tiêu bị tiêu diệt khi trúng 1 phát đạn là 0,5 và khi trúng 2 phát là 0,8.\n'
            'a) Tính xác suất mục tiêu bị tiêu diệt.\n'
            'b) Giả sử mục tiêu bị diệt. Tính xác suất chỉ có một xạ thủ bắn trúng.'
        ),
        'keywords': ['Xác suất đầy đủ', 'Công thức Bayes', 'Biến cố độc lập'],
        'steps': [
            {
                'section': 'Câu (a) — Xác suất mục tiêu bị tiêu diệt',
                'lead': 'Tính xác suất số phát trúng H₀, H₁, H₂ và áp dụng công thức xác suất đầy đủ',
                'text': (
                    f'• $P(H_0) = 0{{,}}4 \\times 0{{,}}3 = {p_h0:.2f}$; $P(H_1) = 0{{,}}6 \\times 0{{,}}3 + 0{{,}}4 \\times 0{{,}}7 = {p_h1:.2f}$; $P(H_2) = 0{{,}}6 \\times 0{{,}}7 = {p_h2:.2f}$.\n'
                    '• Với $D$ là biến cố mục tiêu bị diệt: $P(D\\mid H_0)=0,\\; P(D\\mid H_1)=0{,}5,\\; P(D\\mid H_2)=0{,}8$.'
                ),
                'formula': rf'P(D) = 0{{,}}12(0) + 0{{,}}46(0{{,}}5) + 0{{,}}42(0{{,}}8) = 0{{,}}23 + 0{{,}}336 = {p_diet:.3f}',
            },
            {
                'section': 'Câu (b) — Xác suất chỉ có 1 xạ thủ bắn trúng biết mục tiêu bị diệt',
                'lead': 'Áp dụng công thức Bayes P(H₁ | D)',
                'text': 'Thay kết quả $P(D) = 0{,}566$ vào công thức Bayes:',
                'formula': rf'P(H_1 \mid D) = \frac{{P(H_1)P(D \mid H_1)}}{{P(D)}} = \frac{{0{{,}}46 \times 0{{,}}5}}{{0{{,}}566}} = \frac{{0{{,}}23}}{{0{{,}}566}} \approx {p_h1_given_d:.4f}',
            },
        ],
    })

    # 1.11: Bài tập xác suất theo slide (3 ý)
    N_s = 10000
    n4, n6, n9 = N_s // 4, N_s // 6, N_s // 9
    n12, n18, n36 = N_s // 12, N_s // 18, N_s // 36
    div_any = n4 + n6 + n9 - n12 - n18 - n36 + n36
    p_not_div = (N_s - div_any) / N_s
    p_phepham = 0.2 * 0.001 + 0.3 * 0.005 + 0.5 * 0.006
    p_pass = 0.9 * 0.9 + 0.1 * 0.05
    p_bad_given_pass = (0.1 * 0.05) / p_pass
    theory_calc.append({
        'key': 'ch1_slide_3parts',
        'chapter': 1,
        'title': 'Tổng hợp 3 bài xác suất theo slide (Bao hàm–Loại trừ, Đầy đủ, Bayes)',
        'prompt': (
            '1. Tính xác suất để chọn được 1 số trong đoạn từ 1 đến 10000 thỏa mãn điều kiện không chia hết cho bất kỳ số nào trong ba số 4, 6 và 9?\n'
            '2. Xét lô sản phẩm rất lớn: phân xưởng I chiếm 20% (phế phẩm 0,001), phân xưởng II chiếm 30% (phế phẩm 0,005), phân xưởng III chiếm 50% (phế phẩm 0,006). Tìm xác suất lấy ngẫu nhiên 1 sản phẩm là phế phẩm và nêu ý nghĩa.\n'
            '3. Nhà máy bóng đèn có tỉ lệ tốt 90%. Bóng tốt có xác suất 0,9 được công nhận tốt; bóng hỏng có xác suất 0,95 bị loại bỏ. Tính tỉ lệ bóng qua được kiểm tra chất lượng mà lại là bóng hỏng.'
        ),
        'keywords': ['Nguyên lý bao hàm–loại trừ', 'Xác suất đầy đủ', 'Công thức Bayes'],
        'steps': [
            {
                'section': 'Ý 1 — Số từ 1 đến 10000 không chia hết cho 4, 6, 9',
                'lead': 'Áp dụng công thức cộng mở rộng (bao hàm – loại trừ)',
                'text': (
                    f'• $|A_4| = {n4}$, $|A_6| = {n6}$, $|A_9| = {n9}$.\n'
                    f'• $\\operatorname{{BCNN}}(4,6)=12 \\Rightarrow |A_4\\cap A_6|={n12}$; $\\operatorname{{BCNN}}(6,9)=18 \\Rightarrow |A_6\\cap A_9|={n18}$; $\\operatorname{{BCNN}}(4,9)=\\operatorname{{BCNN}}(4,6,9)=36 \\Rightarrow |A_4\\cap A_9|=|A_4\\cap A_6\\cap A_9|={n36}$.\n'
                    f'• Số lượng chia hết ít nhất 1 trong 3 số: ${n4}+{n6}+{n9}-{n12}-{n18}-{n36}+{n36} = {div_any}$.'
                ),
                'formula': rf'P = 1 - \frac{{{div_any}}}{{10000}} = \frac{{{N_s - div_any}}}{{10000}} = {p_not_div:.4f}',
            },
            {
                'section': 'Ý 2 — Tỷ lệ phế phẩm toàn lô hàng',
                'lead': 'Áp dụng công thức xác suất đầy đủ',
                'text': 'Ý nghĩa: Trung bình cứ 1000 sản phẩm của lô hàng thì có khoảng 4,7 sản phẩm là phế phẩm (tỷ lệ phế phẩm chung là 0,47%).',
                'formula': rf'P(E) = 0{{,}}2(0{{,}}001) + 0{{,}}3(0{{,}}005) + 0{{,}}5(0{{,}}006) = {p_phepham:.4f}',
            },
            {
                'section': 'Ý 3 — Tỷ lệ bóng qua kiểm tra nhưng thực chất là bóng hỏng',
                'lead': 'Áp dụng công thức Bayes',
                'text': (
                    'Gọi $T$: bóng tốt ($0{,}9$), $H$: bóng hỏng ($0{,}1$), $Q$: qua được kiểm tra.\n'
                    'Ta có $P(Q\\mid T) = 0{,}9$, $P(Q\\mid H) = 1 - 0{,}95 = 0{,}05$.'
                ),
                'formula': rf'P(Q) = 0{{,}}9(0{{,}}9) + 0{{,}}1(0{{,}}05) = {p_pass:.3f} \;\Rightarrow\; P(H \mid Q) = \frac{{0{{,}}1 \times 0{{,}}05}}{{{p_pass:.3f}}} \approx {p_bad_given_pass:.4f} \;(\approx 0{{,}}61\%)',
            },
        ],
    })

    # 1.12: Chuẩn hóa dữ liệu 25/8 (chi tiết máy N(20, 0.5^2))
    p_lt_195 = norm_cdf((19.5 - 20) / 0.5)
    p_19_21 = norm_cdf(2.0) - norm_cdf(-2.0)
    theory_calc.append({
        'key': 'ch1_norm_2508',
        'chapter': 1,
        'title': 'Tính xác suất phân phối chuẩn độ dài chi tiết máy N(20; 0,5²)',
        'prompt': (
            'Giả sử độ dài một chi tiết máy tuân theo phân bố chuẩn với giá trị trung bình là 20cm và độ lệch chuẩn là 0,5cm. Tính xác suất khi chọn ngẫu nhiên ra một chi tiết thì độ dài của nó:\n'
            '1. Lớn hơn 20cm\n2. Bé hơn 19,5cm\n3. Nằm trong khoảng 19cm đến 21cm.'
        ),
        'keywords': ['Phân phối chuẩn', 'Chuẩn hóa Z', 'Hàm phân phối chuẩn tắc Φ(z)'],
        'steps': [
            {
                'section': 'Ý 1 — P(X > 20)',
                'lead': 'Do phân phối chuẩn đối xứng quanh μ = 20',
                'text': 'Chuẩn hóa $Z = (X - 20)/0{,}5 \\sim N(0, 1)$.',
                'formula': r'P(X > 20) = P(Z > 0) = 1 - \Phi(0) = 0{,}5',
            },
            {
                'section': 'Ý 2 — P(X < 19,5)',
                'lead': 'Đổi về z = (19,5 - 20)/0,5 = -1',
                'text': 'Tra bảng chuẩn tắc với $\\Phi(-1) = 1 - \\Phi(1) \\approx 1 - 0{,}8413$.',
                'formula': rf'P(X < 19{{,}}5) = \Phi(-1) \approx {p_lt_195:.4f}',
            },
            {
                'section': 'Ý 3 — P(19 ≤ X ≤ 21)',
                'lead': 'Khoảng ±2σ quanh trung bình',
                'text': 'Ta có $z_1 = (19-20)/0{,}5 = -2$, $z_2 = (21-20)/0{,}5 = 2$.',
                'formula': rf'P(19 \le X \le 21) = \Phi(2) - \Phi(-2) = 2\Phi(2) - 1 \approx {p_19_21:.4f}',
            },
        ],
    })

    # 1.13: Pin laptop N(260, 50^2) (Trùng Bài tập 1.14 GT — bản tính toán a, b)
    p_gt_240 = 1.0 - norm_cdf((240 - 260) / 50)
    z_95_exact = float(sp_stats.norm.ppf(0.95))
    t_min_95 = 260 - z_95_exact * 50
    theory_calc.append({
        'key': 'ch1_battery_pin',
        'chapter': 1,
        'title': 'Phân phối chuẩn thời gian sử dụng pin laptop N(260; 50²)',
        'prompt': (
            'Thời gian sử dụng pin cho máy tính xách tay có phân phối chuẩn với giá trị trung bình là 260 phút và độ lệch chuẩn là 50 phút.\n'
            'a) Tính xác suất để thời gian sử dụng pin là hơn bốn giờ?\n'
            'b) Thời gian sử dụng pin tối thiểu bằng bao nhiêu để có xác suất là 95%?'
        ),
        'keywords': ['Phân phối chuẩn', 'Phân vị chuẩn tắc', 'Z-score'],
        'note': 'Ý (c) vẽ đồ thị phân phối chuẩn bằng Python được trình bày riêng đầy đủ mã nguồn và hình minh họa tại khu Bài code Python (Chương 1 — Bài 1.1).',
        'steps': [
            {
                'section': 'Câu (a) — Xác suất pin dùng hơn 4 giờ (240 phút)',
                'lead': 'Chuẩn hóa x = 240 phút',
                'text': 'Đổi $4\\text{ giờ} = 240\\text{ phút}$. Giá trị chuẩn hóa $z = (240 - 260)/50 = -0{,}4$.',
                'formula': rf'P(X > 240) = P(Z > -0{{,}}4) = \Phi(0{{,}}4) \approx {p_gt_240:.4f} \;(\approx 65{{,}}54\%)',
            },
            {
                'section': 'Câu (b) — Thời gian tối thiểu để xác suất đạt 95%',
                'lead': 'Tìm t₀ sao cho P(X ≥ t₀) = 0,95',
                'text': 'Ta cần $P(X < t_0) = 0{,}05 \\Rightarrow z_0 = -z_{0{,}95} \\approx -1{,}6449$ (nếu làm tròn $z_0 = -1{,}645$ thì $t_0 = 177{,}75$ phút).',
                'formula': rf'\frac{{t_0 - 260}}{{50}} = -1{{,}}6449 \;\Rightarrow\; t_0 = 260 - 1{{,}}6449 \times 50 \approx {t_min_95:.2f}\text{{ phút}}',
            },
        ],
    })

    # 1.14: Ước lượng KTC 1 (22 cây)
    trees22 = np.array([11,12,12.5,13,13,15.5,16,17,22,23,25,26,27,28,28,29,30,32,33,33,34,34], dtype=float)
    m22, s22 = float(trees22.mean()), float(trees22.std(ddof=1))
    t21 = float(sp_stats.t.ppf(0.975, len(trees22) - 1))
    e22 = t21 * s22 / math.sqrt(len(trees22))
    theory_calc.append({
        'key': 'ch1_ci_22trees',
        'chapter': 1,
        'title': 'Ước lượng khoảng tin cậy 95% chiều cao trung bình (22 cây)',
        'prompt': 'Ước lượng bằng khoảng tin cậy 95% chiều cao trung bình của một tổng thể cây dựa vào mẫu quan sát gồm độ cao của 22 cây sau:\n11, 12, 12.5, 13, 13, 15.5, 16, 17, 22, 23, 25, 26, 27, 28, 28, 29, 30, 32, 33, 33, 34, 34.',
        'keywords': ['Khoảng tin cậy trung bình', 'Phân phối Student t', 'Mẫu nhỏ n < 30'],
        'steps': [
            {
                'section': 'Bước 1 — Tính trung bình mẫu và độ lệch chuẩn mẫu',
                'lead': 'Tính x̄ và s (với n - 1 = 21)',
                'text': f'Tổng $\\sum x_i = {trees22.sum():.1f}$, cỡ mẫu $n = 22$.',
                'formula': rf'\bar{{x}} = \frac{{{trees22.sum():.1f}}}{{22}} \approx {m22:.4f}, \qquad s = \sqrt{{\frac{{1}}{{21}}\sum (x_i - \bar{{x}})^2}} \approx {s22:.4f}',
            },
            {
                'section': 'Bước 2 — Tính khoảng tin cậy 95% theo phân phối Student',
                'lead': f'Vì chưa biết σ và n = 22 < 30, dùng t(0,025; 21) ≈ {t21:.4f}'.replace('.', ','),
                'text': f'Bán kính khoảng tin cậy $\\varepsilon = t_{{0{{,}}025; 21}} \\cdot \\frac{{s}}{{\\sqrt{{22}}}} = {t21:.4f} \\cdot \\frac{{{s22:.4f}}}{{\\sqrt{{22}}}} \\approx {e22:.4f}$.',
                'formula': rf'\mu \in ({m22:.4f} - {e22:.4f};\; {m22:.4f} + {e22:.4f}) = ({m22 - e22:.4f};\; {m22 + e22:.4f})',
            },
        ],
    })

    # 1.15: Ước lượng KTC 2 (33 cây)
    trees33 = np.array([11,11,11.5,11.5,11.5,12,12,12,12.5,13,13,15.5,16,17,22,23,25,26,27,28,28,29,30,32,33,33,34,34,35,35,35.5,35.5,36], dtype=float)
    m33, s33 = float(trees33.mean()), float(trees33.std(ddof=1))
    e33_z = 1.96 * s33 / math.sqrt(len(trees33))
    e33_t = 2.0369 * s33 / math.sqrt(len(trees33))
    theory_calc.append({
        'key': 'ch1_ci_33trees',
        'chapter': 1,
        'title': 'Ước lượng khoảng tin cậy 95% chiều cao trung bình (33 cây)',
        'prompt': 'Ước lượng bằng khoảng tin cậy 95% chiều cao trung bình của một tổng thể cây dựa vào mẫu quan sát gồm độ cao của 33 cây sau:\n11, 11, 11.5, 11.5, 11.5, 12, 12, 12, 12.5, 13, 13, 15.5, 16, 17, 22, 23, 25, 26, 27, 28, 28, 29, 30, 32, 33, 33, 34, 34, 35, 35, 35.5, 35.5, 36.',
        'keywords': ['Khoảng tin cậy trung bình', 'Mẫu lớn n ≥ 30', 'z = 1,96'],
        'steps': [
            {
                'section': 'Bước 1 — Tính trung bình mẫu và độ lệch chuẩn mẫu',
                'lead': 'Tính x̄ và s (với n = 33)',
                'text': f'Tổng $\\sum x_i = {trees33.sum():.1f}$, cỡ mẫu $n = 33 \\ge 30$.',
                'formula': rf'\bar{{x}} = \frac{{{trees33.sum():.1f}}}{{33}} \approx {m33:.4f}, \qquad s \approx {s33:.4f}',
            },
            {
                'section': 'Bước 2 — Tính khoảng tin cậy 95%',
                'lead': 'Dùng xấp xỉ chuẩn z(0,975) = 1,96 (vì n ≥ 30)',
                'text': (
                    f'• Theo xấp xỉ chuẩn: $\\varepsilon = 1{{,}}96 \\cdot \\frac{{{s33:.4f}}}{{\\sqrt{{33}}}} \\approx {e33_z:.4f}$.\n'
                    f'• (Nếu dùng phân phối Student $t_{{0{{,}}025; 32}} \\approx 2{{,}}037$ thì $\\varepsilon \\approx {e33_t:.4f}$, khoảng $({m33 - e33_t:.4f};\\; {m33 + e33_t:.4f})$.)'
                ),
                'formula': rf'\mu \in ({m33 - e33_z:.4f};\; {m33 + e33_z:.4f})',
            },
        ],
    })

    # 1.16: Kiểm định 1 (bảo hiểm 8500 USD)
    z_bh = (8900 - 8500) / (2600 / math.sqrt(25))
    theory_calc.append({
        'key': 'ch1_ht_baohiem',
        'chapter': 1,
        'title': 'Kiểm định giả thuyết trung bình (hãng bảo hiểm ô tô)',
        'prompt': 'Một hãng bảo hiểm thông báo rằng số tiền trung bình hãng chi trả cho khách hàng bị tai nạn ô tô là 8500 USD. Kiểm tra ngẫu nhiên 25 khách hàng thấy trung bình là 8900 USD. Giả sử số tiền chi trả tuân theo phân phối chuẩn với độ lệch chuẩn σ = 2600 USD. Kiểm định thông báo của hãng với mức ý nghĩa 5%.',
        'keywords': ['Kiểm định hai phía', 'Đã biết σ', 'Thống kê Z'],
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết và chọn tiêu chuẩn kiểm định',
                'lead': 'Kiểm định hai phía với σ đã biết',
                'text': 'Đặt $H_0: \\mu = 8500$ (thông báo đúng) và $H_1: \\mu \\ne 8500$. Vì $X \\sim N(\\mu, \\sigma^2)$ và đã biết $\\sigma = 2600$, dùng tiêu chuẩn $Z$.',
                'formula': rf'Z = \frac{{\bar{{x}} - \mu_0}}{{\sigma / \sqrt{{n}}}} = \frac{{8900 - 8500}}{{2600 / \sqrt{{25}}}} = \frac{{400}}{{520}} \approx {z_bh:.4f}',
            },
            {
                'section': 'Bước 2 — Kết luận ở mức ý nghĩa α = 5%',
                'lead': 'So sánh |Z| với z(0,975) = 1,96',
                'text': f'Vì $|Z| = {abs(z_bh):.4f} < 1{{,}}96$ nên chưa bác bỏ $H_0$. Ở mức ý nghĩa 5%, thông báo của hãng bảo hiểm là chấp nhận được.',
            },
        ],
    })

    # 1.17: Kiểm định 2 (trọng lượng SP 100g, nghi tăng)
    z_tl = (100.4 - 100) / (2 / math.sqrt(100))
    theory_calc.append({
        'key': 'ch1_ht_100g',
        'chapter': 1,
        'title': 'Kiểm định một phía (trọng lượng sản phẩm nghi tăng lên)',
        'prompt': 'Nếu máy móc hoạt động bình thường thì trọng lượng sản phẩm có phân phối chuẩn N(μ, σ²) với μ₀ = 100 gam, σ = 2 gam. Nghi ngờ trọng lượng có xu hướng tăng lên, cân thử 100 sản phẩm thấy trung bình là 100,4 gam. Với mức ý nghĩa α = 5% hãy kết luận về điều nghi ngờ trên.',
        'keywords': ['Kiểm định phía phải', 'Đã biết σ', 'z(0,95) = 1,645'],
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết phía phải và tính Z',
                'lead': 'H₀: μ = 100; H₁: μ > 100',
                'text': 'Đã biết $\\sigma = 2$, $n = 100$, $\\bar{x} = 100{,}4$, $\\alpha = 0{,}05$.',
                'formula': rf'Z = \frac{{100{{,}}4 - 100}}{{2 / \sqrt{{100}}}} = \frac{{0{{,}}4}}{{0{{,}}2}} = {z_tl:.1f}',
            },
            {
                'section': 'Bước 2 — Kết luận',
                'lead': 'Miền bác bỏ phía phải: Z > z(0,95) = 1,645',
                'text': 'Vì $Z = 2{,}0 > 1{,}645$ nên **bác bỏ $H_0$, chấp nhận $H_1$**. Với mức ý nghĩa 5%, điều nghi ngờ trọng lượng sản phẩm tăng lên là có cơ sở.',
            },
        ],
    })

    # 1.18: Kiểm định 3 (hệ thống xử lý hóa đơn 1200)
    z_hd = (1260 - 1200) / (215 / math.sqrt(40))
    theory_calc.append({
        'key': 'ch1_ht_hoadon',
        'chapter': 1,
        'title': 'Kiểm định phía phải (hệ thống máy tính xử lý hóa đơn)',
        'prompt': 'Một công ty có hệ thống máy tính xử lý 1200 hóa đơn/giờ. Hệ thống mới chạy kiểm tra trong 40 giờ xử lý trung bình 1260 hóa đơn/giờ với độ lệch chuẩn hiệu chỉnh 215. Với mức ý nghĩa 5%, hệ thống mới có tốt hơn hệ thống cũ không?',
        'keywords': ['Kiểm định phía phải', 'Mẫu lớn n = 40', 'Độ lệch chuẩn hiệu chỉnh s'],
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết và tính giá trị kiểm định',
                'lead': 'H₀: μ = 1200; H₁: μ > 1200 (hệ thống mới tốt hơn)',
                'text': 'Ta có $n = 40 \\ge 30$, $\\bar{x} = 1260$, $s = 215$, $\\alpha = 0{,}05$.',
                'formula': rf'T = \frac{{1260 - 1200}}{{215 / \sqrt{{40}}}} = \frac{{60}}{{33{{,}}9945}} \approx {z_hd:.4f}',
            },
            {
                'section': 'Bước 2 — Kết luận',
                'lead': 'So sánh với z(0,95) = 1,645 (và t(0,05; 39) = 1,685)',
                'text': f'Vì $T = {z_hd:.4f} > 1{{,}}645$ (và $> 1{{,}}685$) nên **bác bỏ $H_0$, chấp nhận $H_1$**. Ở mức ý nghĩa 5%, hệ thống mới thực sự tốt hơn hệ thống cũ.',
            },
        ],
    })

    # 1.19: Kiểm định 4 (10 quả táo)
    apples = np.array([98,102,95,105,99,101,97,103,100,98], dtype=float)
    ma, sa = float(apples.mean()), float(apples.std(ddof=1))
    ta = (ma - 100.0) / (sa / math.sqrt(len(apples)))
    theory_calc.append({
        'key': 'ch1_ht_apples',
        'chapter': 1,
        'title': 'Kiểm định t mẫu nhỏ (khối lượng 10 quả táo)',
        'prompt': 'Giả sử có một mẫu dữ liệu gồm khối lượng (gam) của 10 quả táo: 98, 102, 95, 105, 99, 101, 97, 103, 100, 98. Hãy kiểm tra xem khối lượng trung bình của những quả táo có sai khác 100 gam hay không (mức ý nghĩa 5%)?',
        'keywords': ['Kiểm định t một mẫu', 'Mẫu nhỏ n = 10', 'Kiểm định hai phía'],
        'steps': [
            {
                'section': 'Bước 1 — Tính trung bình mẫu và độ lệch chuẩn mẫu',
                'lead': 'Tính x̄ và s với n = 10',
                'text': f'Tổng $\\sum x_i = {apples.sum():.0f}$, $n = 10$.',
                'formula': rf'\bar{{x}} = {ma:.2f}, \qquad s = \sqrt{{\frac{{1}}{{9}}\sum (x_i - {ma:.1f})^2}} \approx {sa:.4f}',
            },
            {
                'section': 'Bước 2 — Tính thống kê t và kết luận',
                'lead': 'Đặt H₀: μ = 100; H₁: μ ≠ 100 với t(0,025; 9) ≈ 2,262',
                'text': f'Vì $|t| = {abs(ta):.4f} < 2{{,}}262$ nên chưa bác bỏ $H_0$. Chưa có cơ sở cho rằng khối lượng trung bình khác 100 gam.',
                'formula': rf't = \frac{{{ma:.2f} - 100}}{{{sa:.4f} / \sqrt{{10}}}} \approx {ta:.4f}',
            },
        ],
    })

    # 1.20 -> 1.34: Giáo trình Chương 1 (1.5 -> 1.21, bỏ 1.14 đã có ở 1.13 và 1.22 trùng 1.21)
    # 1.20 (BT 1.5 GT): Hệ thống bơm
    theory_calc.append({
        'key': 'ch1_gt_1_5',
        'chapter': 1,
        'title': 'Xác suất hệ thống bơm ngừng hoạt động (công thức cộng)',
        'prompt': 'Một hệ thống bơm trong sản xuất nông nghiệp sẽ ngừng hoạt động khi máy bơm bị hỏng hoặc các chỗ nối bị rò rỉ. Xác suất hỏng bơm là 0,07, xác suất rò rỉ là 0,1, xác suất hỏng bơm và rò rỉ là 0,03. Tính xác suất hệ thống bơm ngừng hoạt động.',
        'keywords': ['Công thức cộng xác suất', 'P(A ∪ B)'],
        'steps': [
            {
                'section': 'Tính P(A ∪ B)',
                'lead': 'Gọi A: hỏng bơm (0,07), B: rò rỉ (0,1), AB: cả hai (0,03)',
                'text': 'Hệ thống ngừng hoạt động khi xảy ra biến cố $A \\cup B$.',
                'formula': r'P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}07 + 0{,}1 - 0{,}03 = 0{,}14',
            },
        ],
    })

    # 1.21 (BT 1.6 GT): Đúng 2 trong 3 biến cố A, B, C
    theory_calc.append({
        'key': 'ch1_gt_1_6',
        'chapter': 1,
        'title': 'Xác suất xảy ra đúng 2 trong 3 biến cố A, B, C',
        'prompt': 'Cho ba biến cố A, B và C trong cùng một không gian xác suất có P(A) = 0,7; P(B) = 0,6; P(C) = 0,5; P(AB) = 0,4; P(BC) = 0,2; P(AC) = 0,3 và P(ABC) = 0,1. Tính xác suất để có đúng 2 trong 3 biến cố A, B và C xảy ra.',
        'keywords': ['Biến cố giao', 'Biểu đồ Venn', 'Đúng 2 biến cố'],
        'steps': [
            {
                'section': 'Phân tách thành 3 biến cố xung khắc đôi một',
                'lead': 'Biến cố D = (AB C̄) ∪ (A B̄ C) ∪ (Ā BC)',
                'text': (
                    '• $P(AB\\bar{C}) = P(AB) - P(ABC) = 0{,}4 - 0{,}1 = 0{,}3$.\n'
                    '• $P(A\\bar{B}C) = P(AC) - P(ABC) = 0{,}3 - 0{,}1 = 0{,}2$.\n'
                    '• $P(\\bar{A}BC) = P(BC) - P(ABC) = 0{,}2 - 0{,}1 = 0{,}1$.'
                ),
                'formula': r'P(D) = P(AB) + P(BC) + P(AC) - 3P(ABC) = 0{,}4 + 0{,}2 + 0{,}3 - 3(0{,}1) = 0{,}6',
            },
        ],
    })

    # 1.22 (BT 1.7 GT): Dùng cả X và Y
    theory_calc.append({
        'key': 'ch1_gt_1_7',
        'chapter': 1,
        'title': 'Công thức nhân xác suất (sản phẩm X và Y)',
        'prompt': 'Ở một thành phố, có 20,7% dân số dùng sản phẩm X, 50% dùng sản phẩm Y và trong số những người dùng Y có 36,5% dùng X. Phỏng vấn ngẫu nhiên một người dân, tính xác suất để người ấy dùng cả X và Y.',
        'keywords': ['Công thức nhân xác suất', 'Xác suất có điều kiện'],
        'steps': [
            {
                'section': 'Tính P(XY)',
                'lead': 'Áp dụng P(XY) = P(Y) · P(X | Y)',
                'text': 'Ta có $P(Y) = 0{,}5$ và $P(X \\mid Y) = 0{,}365$.',
                'formula': r'P(XY) = P(Y)\cdot P(X \mid Y) = 0{,}5 \times 0{,}365 = 0{,}1825 \; (18{,}25\%)',
            },
        ],
    })

    # 1.23 (BT 1.8 GT): Xét nghiệm HIV dương tính P(+)
    p_hiv_pos = 0.01 * 0.95 + 0.99 * 0.01
    theory_calc.append({
        'key': 'ch1_gt_1_8',
        'chapter': 1,
        'title': 'Xác suất xét nghiệm HIV cho kết quả dương tính',
        'prompt': 'Khi làm xét nghiệm X, người bị HIV có kết quả dương tính với xác suất 95%, người không bị HIV có kết quả dương tính với xác suất 1%. Làm xét nghiệm X cho một người đến từ địa phương có tỉ lệ nhiễm HIV là 1%. Tính xác suất kết quả là dương tính.',
        'keywords': ['Xác suất đầy đủ', 'Độ nhạy', 'Dương tính giả'],
        'steps': [
            {
                'section': 'Áp dụng công thức xác suất đầy đủ',
                'lead': 'Gọi B: bị HIV (0,01), B̄: không bị HIV (0,99), D: dương tính',
                'text': 'Ta có $P(D \\mid B) = 0{,}95$ và $P(D \\mid \\bar{B}) = 0{,}01$.',
                'formula': rf'P(D) = P(B)P(D\mid B) + P(\bar{{B}})P(D\mid \bar{{B}}) = 0{{,}}01(0{{,}}95) + 0{{,}}99(0{{,}}01) = {p_hiv_pos:.4f} \; (1{{,}}94\%)',
            },
        ],
    })

    # 1.24 (BT 1.9 GT): 3 lô thuốc A, B, C lấy 3 chai -> 2 tốt 1 hỏng
    p_thuoc = (1/3) * (3*0.9**2*0.1 + 3*0.92**2*0.08 + 3*0.95**2*0.05)
    theory_calc.append({
        'key': 'ch1_gt_1_9',
        'chapter': 1,
        'title': 'Xác suất đầy đủ kết hợp phân phối nhị thức (3 lô thuốc)',
        'prompt': 'Ba lô thuốc A, B và C chứa rất nhiều chai thuốc. Tỉ lệ chai thuốc hỏng ở mỗi lô lần lượt là 0,1; 0,08 và 0,05. Chọn ngẫu nhiên một trong 3 lô rồi từ đó lấy ra 3 chai. Tính xác suất để được 2 chai tốt và 1 chai hỏng.',
        'keywords': ['Xác suất đầy đủ', 'Công thức Bernoulli', 'Lấy mẫu lô lớn'],
        'steps': [
            {
                'section': 'Tính xác suất có điều kiện tại mỗi lô theo Bernoulli',
                'lead': 'Xác suất được 1 hỏng, 2 tốt trong 3 chai: C(3,1) · p · (1 - p)²',
                'text': (
                    f'• Lô A ($p=0{{,}}1$): $P(E\\mid A) = 3(0{{,}}1)(0{{,}}9)^2 = {3*0.1*0.81:.6f}$.\n'
                    f'• Lô B ($p=0{{,}}08$): $P(E\\mid B) = 3(0{{,}}08)(0{{,}}92)^2 = {3*0.08*0.92**2:.6f}$.\n'
                    f'• Lô C ($p=0{{,}}05$): $P(E\\mid C) = 3(0{{,}}05)(0{{,}}95)^2 = {3*0.05*0.95**2:.6f}$.'
                ),
                'formula': rf'P(E) = \frac{{1}}{{3}}\bigl(0{{,}}243 + 0{{,}}203136 + 0{{,}}135375\bigr) \approx {p_thuoc:.4f}',
            },
        ],
    })

    # 1.25 (BT 1.10 GT): 2 lô sản phẩm (Bayes)
    theory_calc.append({
        'key': 'ch1_gt_1_10',
        'chapter': 1,
        'title': 'Công thức Bayes cho 2 lô sản phẩm loại 1',
        'prompt': 'Có hai lô sản phẩm. Lô thứ nhất có tỉ lệ sản phẩm loại 1 là 90%, lô thứ hai có tỉ lệ sản phẩm loại 1 là 70%. Chọn ngẫu nhiên một lô rồi từ lô đó lấy ngẫu nhiên ra 1 sản phẩm thì được sản phẩm loại 1. Tính xác suất để sản phẩm đó thuộc lô thứ nhất.',
        'keywords': ['Công thức Bayes', 'Xác suất hậu nghiệm'],
        'steps': [
            {
                'section': 'Tính P(A) và P(H₁ | A)',
                'lead': 'Gọi H₁, H₂ là biến cố chọn lô 1, lô 2 (xác suất 0,5 mỗi lô)',
                'text': 'Xác suất lấy được sản phẩm loại 1: $P(A) = 0{,}5(0{,}9) + 0{,}5(0{,}7) = 0{,}8$.',
                'formula': r'P(H_1 \mid A) = \frac{0{,}5 \times 0{,}9}{0{,}8} = \frac{0{,}45}{0{,}8} = 0{,}5625 \; (56{,}25\%)',
            },
        ],
    })

    # 1.26 (BT 1.11 GT): Xét nghiệm HIV Bayes P(B|+)
    p_hiv_bayes = (0.01 * 0.95) / p_hiv_pos
    theory_calc.append({
        'key': 'ch1_gt_1_11',
        'chapter': 1,
        'title': 'Công thức Bayes cho xét nghiệm HIV dương tính',
        'prompt': 'Khi làm xét nghiệm X, người bị HIV có kết quả dương tính với xác suất 95%, người không bị HIV có kết quả dương tính với xác suất 1%. Làm xét nghiệm X cho một người đến từ địa phương có tỉ lệ nhiễm HIV là 1% thì được kết quả dương tính. Tính xác suất để người này thực sự nhiễm HIV.',
        'keywords': ['Công thức Bayes', 'Tỷ lệ hiện mắc', 'Nghịch lý dương tính giả'],
        'steps': [
            {
                'section': 'Áp dụng công thức Bayes P(B | D)',
                'lead': 'Sử dụng P(D) = 0,0194',
                'text': 'Do tỷ lệ nhiễm nền rất nhỏ (1%), gần một nửa số ca dương tính là dương tính giả.',
                'formula': rf'P(B \mid D) = \frac{{P(B)P(D\mid B)}}{{P(D)}} = \frac{{0{{,}}01 \times 0{{,}}95}}{{0{{,}}0194}} = \frac{{0{{,}}0095}}{{0{{,}}0194}} \approx {p_hiv_bayes:.4f} \; (\approx 48{{,}}97\%)',
            },
        ],
    })

    # 1.27 (BT 1.12 GT): Tuổi thọ N(1000, 100) — lưu ý σ²=100 => σ=10
    p_bh_var = norm_cdf((980 - 1000) / 10.0)
    theory_calc.append({
        'key': 'ch1_gt_1_12',
        'chapter': 1,
        'title': 'Tỷ lệ sản phẩm phải bảo hành theo phân phối chuẩn N(1000, 100)',
        'prompt': 'Tuổi thọ của một loại sản phẩm là biến ngẫu nhiên X (giờ) với X ~ N(1000, 100). Nếu thời gian bảo hành là 980 giờ thì tỷ lệ sản phẩm phải bảo hành là bao nhiêu?',
        'keywords': ['Phân phối chuẩn N(μ, σ²)', 'Tỷ lệ bảo hành'],
        'note': 'Theo ký hiệu chuẩn của giáo trình X ~ N(μ, σ²), ta có μ = 1000 và σ² = 100 ⇒ σ = 10 giờ.',
        'steps': [
            {
                'section': 'Tính P(X < 980)',
                'lead': 'Chuẩn hóa với μ = 1000, σ = 10',
                'text': 'Sản phẩm phải bảo hành khi $X < 980$. Ta có $z = (980 - 1000)/10 = -2$.',
                'formula': rf'P(X < 980) = \Phi(-2) = 1 - \Phi(2) \approx {p_bh_var:.4f} \; (\approx 2{{,}}28\%)',
            },
        ],
    })

    # 1.28 (BT 1.13 GT): Chi tiết không đạt chuẩn |X-μ| > 0.02 với σ=0.01
    p_fail_ct = 1.0 - (norm_cdf(2.0) - norm_cdf(-2.0))
    theory_calc.append({
        'key': 'ch1_gt_1_13',
        'chapter': 1,
        'title': 'Tỷ lệ chi tiết không đạt chuẩn theo quy tắc 2σ',
        'prompt': 'Chiều dài của chi tiết gia công trên máy tự động tuân theo phân phối chuẩn với độ lệch chuẩn σ = 0,01 mm. Chi tiết đạt tiêu chuẩn nếu kích thước thực tế sai lệch so với trung bình không vượt quá 0,02 mm. Tính tỷ lệ chi tiết không đạt tiêu chuẩn.',
        'keywords': ['Phân phối chuẩn', 'Khoảng ±2σ', 'Tỷ lệ phế phẩm'],
        'steps': [
            {
                'section': 'Tính P(|X - μ| > 0,02)',
                'lead': 'Đưa về biến chuẩn tắc Z = (X - μ)/σ',
                'text': 'Tỷ lệ đạt chuẩn là $P(|X - \\mu| \\le 0{,}02) = P(|Z| \\le 2) = 2\\Phi(2) - 1 \\approx 0{,}9545$.',
                'formula': rf'P(|X - \mu| > 0{{,}}02) = 1 - P(|Z| \le 2) = 2(1 - \Phi(2)) \approx {p_fail_ct:.4f} \; (\approx 4{{,}}55\%)',
            },
        ],
    })

    # 1.29 (BT 1.15 GT): SX SP A ~ N(10, 1^2), P(9 <= X <= 12)
    p_9_12 = norm_cdf(2.0) - norm_cdf(-1.0)
    theory_calc.append({
        'key': 'ch1_gt_1_15',
        'chapter': 1,
        'title': 'Xác suất thời gian sản xuất nằm trong [9, 12] phút',
        'prompt': 'Thời gian sản xuất một sản phẩm loại A tuân theo phân phối chuẩn với μ = 10 và σ = 1 (phút). Tính xác suất để một sản phẩm loại A được sản xuất trong khoảng từ 9 phút đến 12 phút.',
        'keywords': ['Phân phối chuẩn', 'Φ(2) - Φ(-1)'],
        'steps': [
            {
                'section': 'Chuẩn hóa hai cận 9 và 12',
                'lead': 'z₁ = -1 và z₂ = 2',
                'text': 'Ta có $\\Phi(2) \\approx 0{,}9772$ và $\\Phi(-1) = 1 - \\Phi(1) \\approx 0{,}1587$.',
                'formula': rf'P(9 \le X \le 12) = \Phi(2) - \Phi(-1) \approx {p_9_12:.4f} \; (\approx 81{{,}}86\%)',
            },
        ],
    })

    # 1.30 (BT 1.16 GT): Bóng đèn TV σ=500, n=15, x̄=8900, KTC 95%
    e116 = 1.96 * 500 / math.sqrt(15)
    theory_calc.append({
        'key': 'ch1_gt_1_16',
        'chapter': 1,
        'title': 'Khoảng tin cậy 95% tuổi thọ bóng đèn TV (đã biết σ, n = 15)',
        'prompt': 'Tuổi thọ một loại bóng đèn hình TV tuân theo phân phối chuẩn với σ = 500 giờ (chưa biết μ). Khảo sát mẫu ngẫu nhiên n = 15 bóng được trung bình x̄ = 8900 giờ. Tìm khoảng tin cậy 95% cho tuổi thọ trung bình.',
        'keywords': ['Khoảng tin cậy trung bình', 'Đã biết σ', 'z = 1,96'],
        'note': 'Phần viết chương trình Python kiểm nghiệm được tách riêng tại khu Bài code Python (Chương 1 — Bài 1.2).',
        'steps': [
            {
                'section': 'Áp dụng công thức khoảng tin cậy khi đã biết σ',
                'lead': 'Tính sai số ε và khoảng tin cậy',
                'text': 'Vì tổng thể chuẩn và **đã biết $\\sigma = 500$**, dùng $z_{0{,}975} = 1{,}96$ dù $n = 15$.',
                'formula': rf'\varepsilon = 1{{,}}96 \cdot \frac{{500}}{{\sqrt{{15}}}} \approx {e116:.2f} \;\Rightarrow\; \mu \in ({8900 - e116:.2f};\; {8900 + e116:.2f})\text{{ giờ}}',
            },
        ],
    })

    # 1.31 (BT 1.17 GT): n=25, x̄=15, s=3, KTC 95%
    t24 = float(sp_stats.t.ppf(0.975, 24))
    e117 = t24 * 3 / math.sqrt(25)
    theory_calc.append({
        'key': 'ch1_gt_1_17',
        'chapter': 1,
        'title': 'Khoảng tin cậy 95% cho kỳ vọng (chưa biết σ, n = 25)',
        'prompt': 'Một tổng thể X có phân phối chuẩn. Quan sát mẫu ngẫu nhiên kích thước n = 25 tính được trung bình x̄ = 15 và độ lệch chuẩn mẫu s = 3. Ước lượng kỳ vọng của X bằng khoảng tin cậy 95%.',
        'keywords': ['Khoảng tin cậy Student', 'Chưa biết σ', 'df = 24'],
        'note': 'Phần viết chương trình Python kiểm nghiệm được tách riêng tại khu Bài code Python (Chương 1 — Bài 1.3).',
        'steps': [
            {
                'section': 'Áp dụng phân phối Student với df = n - 1 = 24',
                'lead': 'Tra bảng t(0,025; 24) ≈ 2,0639',
                'text': f'Vì chưa biết $\\sigma$ và $n = 25 < 30$, dùng $t_{{0{{,}}025; 24}} \\approx {t24:.4f}$ (nếu làm tròn $2{{,}}064$ thì $\\varepsilon = 1{{,}}2384$).',
                'formula': rf'\varepsilon = {t24:.4f} \cdot \frac{{3}}{{\sqrt{{25}}}} \approx {e117:.4f} \;\Rightarrow\; \mu \in ({15 - e117:.4f};\; {15 + e117:.4f})',
            },
        ],
    })

    # 1.32 (BT 1.18 GT): n=100, x̄=8900, s=500, KTC 95%
    e118 = 1.96 * 500 / math.sqrt(100)
    theory_calc.append({
        'key': 'ch1_gt_1_18',
        'chapter': 1,
        'title': 'Khoảng tin cậy 95% tuổi thọ bóng đèn TV (mẫu lớn n = 100)',
        'prompt': 'Kiểm tra tuổi thọ một loại bóng đèn hình TV trên mẫu ngẫu nhiên n = 100 bóng đèn tính được trung bình mẫu x̄ = 8900 giờ và độ lệch chuẩn mẫu s = 500 giờ. Tìm khoảng tin cậy 95% cho trung bình tổng thể.',
        'keywords': ['Khoảng tin cậy mẫu lớn', 'n = 100', 'z = 1,96'],
        'note': 'Phần viết chương trình Python kiểm nghiệm được tách riêng tại khu Bài code Python (Chương 1 — Bài 1.4).',
        'steps': [
            {
                'section': 'Áp dụng công thức mẫu lớn n ≥ 30',
                'lead': 'Thay z(0,975) = 1,96, s = 500, n = 100',
                'text': 'Vì $n = 100 \\ge 30$, dùng xấp xỉ chuẩn $z_{0{,}975} = 1{,}96$ (hoặc $t_{0{,}025; 99} \\approx 1{,}984$ cho $\\varepsilon \\approx 99{,}21$).',
                'formula': rf'\varepsilon = 1{{,}}96 \cdot \frac{{500}}{{\sqrt{{100}}}} = {e118:.1f} \;\Rightarrow\; \mu \in ({8900 - e118:.1f};\; {8900 + e118:.1f})\text{{ giờ}}',
            },
        ],
    })

    # 1.33 (BT 1.19 GT): Trọng lượng SP 6kg, n=121, x̄=5.975, s²=5.7596, nghi giảm
    s119 = math.sqrt(5.7596)
    z119 = (5.975 - 6.0) / (s119 / math.sqrt(121))
    theory_calc.append({
        'key': 'ch1_gt_1_19',
        'chapter': 1,
        'title': 'Kiểm định phía trái (trọng lượng sản phẩm nghi giảm đi)',
        'prompt': 'Trọng lượng sản phẩm theo quy định là 6 kg. Nghi ngờ trọng lượng giảm đi, kiểm tra 121 sản phẩm thấy trung bình mẫu 5,975 kg và phương sai mẫu hiệu chỉnh s² = 5,7596 kg². Với mức ý nghĩa 5%, hãy kết luận về nghi ngờ nói trên.',
        'keywords': ['Kiểm định phía trái', 'Mẫu lớn n = 121', 'Phương sai hiệu chỉnh'],
        'note': 'Phần viết chương trình Python kiểm nghiệm được tách riêng tại khu Bài code Python (Chương 1 — Bài 1.5).',
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết và tính giá trị kiểm định',
                'lead': 'H₀: μ = 6; H₁: μ < 6 (kiểm định phía trái)',
                'text': f'Độ lệch chuẩn mẫu $s = \\sqrt{{5{{,}}7596}} \\approx {s119:.4f}$, $n = 121 \\ge 30$.',
                'formula': rf'Z = \frac{{5{{,}}975 - 6}}{{{s119:.4f} / \sqrt{{121}}}} = \frac{{-0{{,}}025}}{{{s119/11:.4f}}} \approx {z119:.4f}',
            },
            {
                'section': 'Bước 2 — Kết luận ở α = 5%',
                'lead': 'Miền bác bỏ phía trái: Z < -z(0,95) = -1,645',
                'text': f'Vì $Z = {z119:.4f} > -1{{,}}645$ nên **chưa bác bỏ $H_0$**. Chưa đủ cơ sở kết luận trọng lượng sản phẩm bị giảm đi.',
            },
        ],
    })

    # 1.34 (BT 1.20 GT): Hạt giống 21.5 tạ/ha, 16 vườn
    seeds = np.array([19.2,18.7,22.4,20.3,16.8,25.1,17.0,15.8,21.0,18.6,23.7,24.1,23.4,19.8,21.7,18.9], dtype=float)
    m_s, s_s = float(seeds.mean()), float(seeds.std(ddof=1))
    t_s, p_s = sp_stats.ttest_1samp(seeds, popmean=21.5)
    t_s, p_s = float(t_s), float(p_s)
    theory_calc.append({
        'key': 'ch1_gt_1_20',
        'chapter': 1,
        'title': 'Kiểm định t hai phía (năng suất giống cây trồng — 16 vườn)',
        'prompt': 'Một công ty hạt giống tuyên bố giống mới có năng suất trung bình 21,5 tạ/ha. Gieo thử tại 16 vườn thí nghiệm thu được: 19.2, 18.7, 22.4, 20.3, 16.8, 25.1, 17.0, 15.8, 21.0, 18.6, 23.7, 24.1, 23.4, 19.8, 21.7, 18.9. Với mức ý nghĩa α = 5%, xác nhận quảng cáo có đúng không (biết năng suất có phân phối chuẩn)?',
        'keywords': ['Kiểm định t hai phía', 'df = 15', 't(0,025; 15) = 2,131'],
        'note': 'Phần viết chương trình Python kiểm nghiệm được tách riêng tại khu Bài code Python (Chương 1 — Bài 1.6).',
        'steps': [
            {
                'section': 'Bước 1 — Tính trung bình và độ lệch chuẩn mẫu',
                'lead': 'Với n = 16 vườn thí nghiệm',
                'text': f'Tổng $\\sum x_i = {seeds.sum():.1f}$.',
                'formula': rf'\bar{{x}} = \frac{{{seeds.sum():.1f}}}{{16}} = {m_s:.5f}, \qquad s = \sqrt{{\frac{{1}}{{15}}\sum (x_i - \bar{{x}})^2}} \approx {s_s:.4f}',
            },
            {
                'section': 'Bước 2 — Tính thống kê t và kết luận',
                'lead': 'H₀: μ = 21,5; H₁: μ ≠ 21,5 với t(0,025; 15) ≈ 2,131',
                'text': f'Vì $|t| = {abs(t_s):.4f} < 2{{,}}131$ nên **chưa bác bỏ $H_0$**. Với mức ý nghĩa 5%, tuyên bố của công ty hạt giống là chấp nhận được.',
                'formula': rf't = \frac{{{m_s:.5f} - 21{{,}}5}}{{{s_s:.4f} / \sqrt{{16}}}} \approx {t_s:.4f}',
            },
        ],
    })

    # 1.35 (BT 1.21 & 1.22 GT trùng nhau): Gà công nghiệp
    t_ga = (3.2 - 2.8) / (math.sqrt(0.25) / math.sqrt(25))
    theory_calc.append({
        'key': 'ch1_gt_1_21',
        'chapter': 1,
        'title': 'Kiểm định t phía phải (trọng lượng gà công nghiệp với thức ăn mới)',
        'prompt': 'Trọng lượng một loại gà công nghiệp có phân phối chuẩn, trung bình năm trước là 2,8 kg/con. Năm nay dùng thức ăn mới, cân thử 25 con thấy trung bình mẫu 3,2 kg và phương sai mẫu hiệu chỉnh 0,25 kg². Với mức ý nghĩa 5%, loại thức ăn mới có thực sự làm tăng trọng lượng trung bình không?',
        'keywords': ['Kiểm định t phía phải', 'df = 24', 't(0,05; 24) = 1,711'],
        'note': 'Trong file ngân hàng, Bài tập 1.22 trùng nguyên văn với Bài tập 1.21 nên được gộp chung vào 1 bài. Phần code Python kiểm nghiệm nằm tại khu Bài code Python (Chương 1 — Bài 1.7).',
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết và tính thống kê t',
                'lead': 'H₀: μ = 2,8; H₁: μ > 2,8 (tăng trọng lượng)',
                'text': 'Ta có $n = 25$, $\\bar{x} = 3{,}2$, $s = \\sqrt{0{,}25} = 0{,}5$.',
                'formula': rf't = \frac{{3{{,}}2 - 2{{,}}8}}{{0{{,}}5 / \sqrt{{25}}}} = \frac{{0{{,}}4}}{{0{{,}}1}} = {t_ga:.1f}',
            },
            {
                'section': 'Bước 2 — Kết luận ở α = 5%',
                'lead': 'So sánh với t(0,05; 24) ≈ 1,711',
                'text': 'Vì $t = 4{,}0 > 1{,}711$ nên **bác bỏ $H_0$, chấp nhận $H_1$**. Loại thức ăn mới thực sự làm tăng trọng lượng trung bình của đàn gà.',
            },
        ],
    })

    # 1.36 (Đề cương ôn tập INT14150 2025-2026): Bayes kiểm tra chi tiết điện thoại
    p_a_ph = 0.87
    p_na_ph = 1.0 - p_a_ph
    p_k_a = 0.92
    p_nk_na = 0.96
    p_k_na = 1.0 - p_nk_na
    p_k_ph = p_a_ph * p_k_a + p_na_ph * p_k_na
    p_na_given_k = (p_na_ph * p_k_na) / p_k_ph
    p_exact_ph = p_a_ph * p_k_a + p_na_ph * p_nk_na
    theory_calc.append({
        'key': 'ch1_bayes_phone_87',
        'chapter': 1,
        'title': 'Xác suất đầy đủ & Bayes cho thiết bị kiểm tra chi tiết điện thoại',
        'prompt': (
            'Một nhà máy sản xuất một chi tiết của điện thoại di động có tỷ lệ sản phẩm đạt tiêu chuẩn chất lượng là 87%. '
            'Trước khi xuất xưởng người ta dùng một thiết bị kiểm tra để kết luận sản phẩm có đạt yêu cầu chất lượng hay không. '
            'Thiết bị có khả năng phát hiện đúng sản phẩm đạt tiêu chuẩn với xác suất là 0,92 và phát hiện đúng sản phẩm không đạt tiêu chuẩn với xác suất là 0,96. '
            'Tìm xác suất để 1 sản phẩm được chọn ngẫu nhiên sau khi kiểm tra:\n'
            'a) Được kết luận là đạt tiêu chuẩn.\n'
            'b) Được kết luận là đạt tiêu chuẩn thì lại không đạt tiêu chuẩn.\n'
            'c) Được kết luận đúng với thực chất của nó.'
        ),
        'keywords': ['Xác suất đầy đủ', 'Công thức Bayes', 'Kiểm định chất lượng'],
        'steps': [
            {
                'section': 'Đặt biến cố và xác định các xác suất thành phần',
                'lead': 'Gọi A: sản phẩm đạt tiêu chuẩn; K: thiết bị kết luận đạt tiêu chuẩn',
                'text': (
                    '• Hệ đầy đủ: $P(A) = 0{,}87$, $P(\\bar{A}) = 1 - 0{,}87 = 0{,}13$.\n'
                    '• Xác suất có điều kiện: $P(K\\mid A) = 0{,}92$; $P(\\bar{K}\\mid \\bar{A}) = 0{,}96 \\Rightarrow P(K\\mid \\bar{A}) = 1 - 0{,}96 = 0{,}04$.'
                ),
            },
            {
                'section': 'Câu (a) — Xác suất được kết luận đạt tiêu chuẩn P(K)',
                'lead': 'Áp dụng công thức xác suất đầy đủ',
                'text': f'Xác suất để sản phẩm được kết luận đạt tiêu chuẩn là **{p_k_ph:.4f}** ($80{{,}}56\\%$).',
                'formula': rf'P(K) = P(A)P(K\mid A) + P(\bar{{A}})P(K\mid \bar{{A}}) = 0{{,}}87 \cdot 0{{,}}92 + 0{{,}}13 \cdot 0{{,}}04 = 0{{,}}8004 + 0{{,}}0052 = {p_k_ph:.4f}',
            },
            {
                'section': 'Câu (b) — Xác suất không đạt chuẩn khi đã bị kết luận đạt chuẩn P(Ā|K)',
                'lead': 'Áp dụng công thức Bayes',
                'text': f'Xác suất sản phẩm thực tế không đạt chuẩn dù bị kết luận đạt chuẩn là **{p_na_given_k:.4f}** ($\\approx 0{{,}}65\\%$).',
                'formula': rf'P(\bar{{A}}\mid K) = \frac{{P(\bar{{A}})P(K\mid \bar{{A}})}}{{P(K)}} = \frac{{0{{,}}13 \cdot 0{{,}}04}}{{{p_k_ph:.4f}}} = \frac{{0{{,}}0052}}{{{p_k_ph:.4f}}} \approx {p_na_given_k:.4f}',
            },
            {
                'section': 'Câu (c) — Xác suất được kết luận đúng với thực chất',
                'lead': 'Tổng xác suất hai biến cố xung khắc (A∩K) và (Ā∩K̄)',
                'text': f'Xác suất sản phẩm được kết luận đúng với thực chất là **{p_exact_ph:.4f}** ($92{{,}}52\\%$).',
                'formula': rf'P(\text{{đúng}}) = P(A)P(K\mid A) + P(\bar{{A}})P(\bar{{K}}\mid \bar{{A}}) = 0{{,}}87 \cdot 0{{,}}92 + 0{{,}}13 \cdot 0{{,}}96 = 0{{,}}8004 + 0{{,}}1248 = {p_exact_ph:.4f}',
            },
        ],
    })

    # 1.37 (Đề số 1 năm học 2026–2027 · Câu 1): Khoảng tin cậy 95% tỷ lệ (n = 360, k = 128) & cỡ mẫu sai số <= 0.035
    n360, k128 = 360, 128
    p360 = k128 / n360
    se360 = math.sqrt(p360 * (1.0 - p360) / n360)
    eps360 = 1.96 * se360
    ci360_lo, ci360_hi = p360 - eps360, p360 + eps360
    nmin_360_raw = (1.96 / 0.035) ** 2 * p360 * (1.0 - p360)
    nmin_360 = math.ceil(nmin_360_raw)
    theory_calc.append({
        'key': 'ch1_prop_360_2627',
        'chapter': 1,
        'title': 'Ước lượng khoảng tin cậy 95% tỷ lệ & cỡ mẫu tối thiểu (Đề 1 năm 2026–2027)',
        'prompt': (
            'Khảo sát ngẫu nhiên 360 khách hàng cho thấy có 128 người ưa chuộng một sản phẩm mới. Với mức tin cậy 95%, hãy:\n'
            'a) Xây dựng khoảng tin cậy cho tỷ lệ khách hàng ưa chuộng sản phẩm.\n'
            'b) Xác định cỡ mẫu tối thiểu (tổng số khách cần khảo sát) để sai số không vượt quá 0,035, sử dụng tỷ lệ mẫu đã có làm ước lượng ban đầu.\n'
            'Cho biết: $z_{0{,}025} = 1{,}96$. (Giữ ít nhất 4 chữ số thập phân ở bước trung gian; làm tròn kết quả không nguyên đến 3 chữ số thập phân.)'
        ),
        'keywords': ['Khoảng tin cậy tỷ lệ', 'z₀.₀₂₅ = 1,96', 'Cỡ mẫu tối thiểu'],
        'steps': [
            {
                'section': 'Câu (a) — Xây dựng khoảng tin cậy 95% cho tỷ lệ p',
                'lead': 'Tỷ lệ mẫu f = 128/360 ≈ 0,35556; mẫu lớn (nf = 128 ≥ 10, n(1−f) = 232 ≥ 10)',
                'text': (
                    f'• Tỷ lệ mẫu: $f = \\hat{{p}} = \\frac{{128}}{{360}} = \\frac{{16}}{{45}} \\approx {p360:.5f}$.\n'
                    f'• Độ tin cậy $1 - \\alpha = 0{{,}}95 \\Rightarrow \\alpha = 0{{,}}05 \\Rightarrow z_{{0{{,}}025}} = 1{{,}}96$.\n'
                    f'• Sai số chuẩn: $\\mathrm{{SE}} = \\sqrt{{\\frac{{f(1-f)}}{{n}}}} = \\sqrt{{\\frac{{(16/45)(29/45)}}{{360}}}} \\approx {se360:.6f}$.\n'
                    f'• Độ chính xác (biên sai số): $\\varepsilon = z_{{0{{,}}025}}\\cdot\\mathrm{{SE}} = 1{{,}}96 \\cdot {se360:.6f} \\approx {eps360:.5f}$.\n'
                    f'• Khoảng tin cậy 95%: $({ci360_lo:.4f};\\; {ci360_hi:.4f}) \\approx$ **({ci360_lo:.3f}; {ci360_hi:.3f})** (từ $30{{,}}6\\%$ đến $40{{,}}5\\%$).'
                ),
                'formula': rf'\left(f - \varepsilon;\; f + \varepsilon\right) = \left({p360:.5f} - {eps360:.5f};\; {p360:.5f} + {eps360:.5f}\right) = ({ci360_lo:.4f};\; {ci360_hi:.4f}) \approx ({ci360_lo:.3f};\; {ci360_hi:.3f})',
            },
            {
                'section': 'Câu (b) — Cỡ mẫu tối thiểu để sai số không vượt quá 0,035',
                'lead': 'Giải bất phương trình $z_{0{,}025}\\cdot\\sqrt{f(1-f)/n} \\le 0{,}035$',
                'text': f'Vì cỡ mẫu là số nguyên nên làm tròn lên: cần khảo sát tối thiểu **{nmin_360} khách hàng**.',
                'formula': rf'n \ge \left(\frac{{z_{{0{{,}}025}}}}{{\varepsilon_0}}\right)^2 f(1-f) = \left(\frac{{1{{,}}96}}{{0{{,}}035}}\right)^2 \cdot \frac{{16}}{{45}} \cdot \frac{{29}}{{45}} = 3136 \cdot 0{{,}}229136 \approx {nmin_360_raw:.4f} \;\Rightarrow\; n_{{\min}} = {nmin_360}',
            },
        ],
    })

    # 1.38 (Đề số 2 năm học 2026–2027 · Câu 1): Kiểm định 2 mẫu độc lập cơ sở A và B (biết σA=5, σB=6)
    se_ab2 = math.sqrt(5.0 ** 2 / 50.0 + 6.0 ** 2 / 50.0)
    z_ab2 = (34.2 - 36.8) / se_ab2
    theory_calc.append({
        'key': 'ch1_two_sample_ab_2627',
        'chapter': 1,
        'title': 'Kiểm định hai mẫu độc lập so sánh trung bình cơ sở A và B (Đề 2 năm 2026–2027)',
        'prompt': (
            'Hai mẫu ngẫu nhiên độc lập của hai cơ sở A và B cho kết quả: A có n = 50, trung bình mẫu = 34,2; B có n = 50, trung bình mẫu = 36,8. '
            'Biết độ lệch chuẩn tổng thể tương ứng $\\sigma_A = 5$ và $\\sigma_B = 6$.\n'
            'Ở mức ý nghĩa $\\alpha = 0{,}05$, hãy kiểm định xem trung bình tổng thể của hai cơ sở có khác nhau hay không. '
            'Nêu giả thuyết, tính thống kê kiểm định, miền bác bỏ và kết luận. Giả sử hai mẫu độc lập và phép xấp xỉ chuẩn là phù hợp.\n'
            'Cho biết: $z_{0{,}025} = 1{,}96$. (Giữ ít nhất 4 chữ số thập phân ở bước trung gian; làm tròn kết quả không nguyên đến 3 chữ số thập phân.)'
        ),
        'keywords': ['Kiểm định 2 mẫu độc lập', 'Biết σ₁, σ₂', 'Kiểm định Z hai phía', 'Miền bác bỏ'],
        'steps': [
            {
                'section': 'Bước 1 — Thiết lập cặp giả thuyết thống kê',
                'lead': 'Kiểm định hai phía so sánh hai kỳ vọng $\\mu_A$ và $\\mu_B$',
                'text': (
                    'Gọi $\\mu_A, \\mu_B$ lần lượt là giá trị trung bình tổng thể của hai cơ sở A và B.\n'
                    '• Giả thuyết không: $H_0: \\mu_A = \\mu_B$ (hay $\\mu_A - \\mu_B = 0$).\n'
                    '• Đối thuyết: $H_1: \\mu_A \\ne \\mu_B$ (kiểm định hai phía).'
                ),
            },
            {
                'section': 'Bước 2 — Tính thống kê kiểm định Z và miền bác bỏ',
                'lead': 'Hai mẫu độc lập đã biết $\\sigma_A = 5, \\sigma_B = 6$ ($n_A = n_B = 50$) → dùng tiêu chuẩn Z',
                'text': (
                    f'• Sai số chuẩn hiệu hai trung bình: $\\mathrm{{SE}} = \\sqrt{{\\frac{{5^2}}{{50}} + \\frac{{6^2}}{{50}}}} = \\sqrt{{0{{,}}5 + 0{{,}}72}} = \\sqrt{{1{{,}}22}} \\approx {se_ab2:.4f}$.\n'
                    f'• Với $\\alpha = 0{{,}}05$, kiểm định hai phía có giá trị tới hạn $z_{{\\alpha/2}} = z_{{0{{,}}025}} = 1{{,}}96$, miền bác bỏ:\n'
                    '  $W_\\alpha = (-\\infty;\\; -1{,}96) \\cup (1{,}96;\\; +\\infty)$ (bác bỏ $H_0$ nếu $|z_{\\text{qs}}| > 1{,}96$).'
                ),
                'formula': rf'z_{{\text{{qs}}}} = \frac{{\bar{{x}}_A - \bar{{x}}_B}}{{\sqrt{{\dfrac{{\sigma_A^2}}{{n_A}} + \dfrac{{\sigma_B^2}}{{n_B}}}}}} = \frac{{34{{,}}2 - 36{{,}}8}}{{\sqrt{{1{{,}}22}}}} = \frac{{-2{{,}}6}}{{{se_ab2:.4f}}} \approx {z_ab2:.4f} \approx {z_ab2:.3f}',
            },
            {
                'section': 'Bước 3 — Kết luận',
                'lead': f'So sánh $|z_{{\\text{{qs}}}}| = {abs(z_ab2):.3f}$ với $1{{,}}96$',
                'text': f'Vì $z_{{\\text{{qs}}}} \\approx {z_ab2:.3f} \\in W_\\alpha$ ($|{z_ab2:.3f}| > 1{{,}}96$), ta **bác bỏ $H_0$ và chấp nhận $H_1$**. Ở mức ý nghĩa $\\alpha = 0{{,}}05$, có đủ cơ sở thống kê để kết luận trung bình tổng thể của hai cơ sở A và B là **khác nhau**.',
            },
        ],
    })

    # 1.39 (Bài tập theo chương Ch1 BT1): Kiểm định phía phải 1600 hóa đơn/giờ (40h, 1708, s=215, α=2,5%)
    z_hd1600 = (1708.0 - 1600.0) / (215.0 / math.sqrt(40.0))
    theory_calc.append({
        'key': 'ch1_bt_hoadon_1600',
        'chapter': 1,
        'title': 'Kiểm định phía phải hệ thống xử lý 1600 hóa đơn/giờ (α = 2,5%)',
        'prompt': (
            'Một công ty có một hệ thống máy tính có thể xử lý 1600 hóa đơn trong 1 giờ. '
            'Công ty mới nhập một hệ thống máy tính mới, hệ thống này chạy kiểm tra trong 40 giờ cho thấy số hóa đơn xử lý trung bình trong 1 giờ là 1708 với độ lệch tiêu chuẩn 215. '
            'Với mức ý nghĩa 2,5%, hãy nhận định xem hệ thống mới có tốt hơn hệ thống cũ hay không?'
        ),
        'keywords': ['Kiểm định phía phải', 'Mẫu lớn n = 40', 'α = 2,5%', 'z₀.₀₂₅ = 1,96'],
        'steps': [
            {
                'section': 'Bước 1 — Đặt giả thuyết và xác định miền bác bỏ',
                'lead': 'H₀: μ = 1600; H₁: μ > 1600 (kiểm định phía phải)',
                'text': (
                    'Gọi $X$ là số hóa đơn hệ thống mới xử lý trong 1 giờ ($\\mu = E(X)$). Do chưa biết phương sai tổng thể nhưng cỡ mẫu lớn $n = 40 > 30$, dùng tiêu chuẩn $Z$.\n'
                    '• Với mức ý nghĩa $\\alpha = 0{,}025$ (một phía phải): $z_\\alpha = z_{0{,}025} = 1{,}96 \\Rightarrow W_\\alpha = (1{,}96;\\; +\\infty)$.'
                ),
            },
            {
                'section': 'Bước 2 — Tính giá trị quan sát và kết luận',
                'lead': 'Thay n = 40, x̄ = 1708, s = 215, μ₀ = 1600',
                'text': f'Vì $z_{{\\text{{qs}}}} \\approx {z_hd1600:.3f} > 1{{,}}96$ (thuộc miền bác bỏ $W_\\alpha$) nên **bác bỏ $H_0$, chấp nhận $H_1$**. Với mức ý nghĩa $2{{,}}5\\%$, có thể kết luận **hệ thống mới tốt hơn hệ thống cũ**.',
                'formula': rf'z_{{\text{{qs}}}} = \frac{{\bar{{x}} - \mu_0}}{{s / \sqrt{{n}}}} = \frac{{1708 - 1600}}{{215 / \sqrt{{40}}}} = \frac{{108}}{{33{{,}}9945}} \approx {z_hd1600:.4f}',
            },
        ],
    })

    # 1.40 (Bài tập theo chương Ch1 BT3): 28 gói mỳ chính quy định 450g (bảng tần số, kiểm định t phía trái α = 5%)
    mc_x = np.array([430, 436, 448, 452, 454, 460], dtype=float)
    mc_n = np.array([3, 8, 10, 4, 2, 1], dtype=int)
    mc_all = np.repeat(mc_x, mc_n)
    mc_mean = float(mc_all.mean())
    mc_s = float(mc_all.std(ddof=1))
    mc_t = (mc_mean - 450.0) / (mc_s / math.sqrt(len(mc_all)))
    theory_calc.append({
        'key': 'ch1_bt_mychinh_28',
        'chapter': 1,
        'title': 'Kiểm định t phía trái từ bảng tần số (28 gói mỳ chính quy định 450g)',
        'prompt': (
            'Trọng lượng X (gram) của mỳ chính được đóng trên máy tự động là biến ngẫu nhiên phân phối chuẩn với trọng lượng quy định 450 gram/gói. '
            'Có dư luận cho rằng các gói mỳ chính của hãng không đủ trọng lượng quy định. Lấy ngẫu nhiên 28 gói thu được bảng số liệu sau.\n'
            'Với mức ý nghĩa 5%, hãy cho biết ý kiến của người tiêu dùng là đúng hay sai?'
        ),
        'promptTable': {
            'headers': ['Trọng lượng (gram)', '430', '436', '448', '452', '454', '460'],
            'rows': [['Số gói tương ứng', '3', '8', '10', '4', '2', '1']],
        },
        'keywords': ['Bảng tần số', 'Kiểm định t phía trái', 'df = 27', 't(0,05; 27) = 1,703'],
        'steps': [
            {
                'section': 'Bước 1 — Tính các tham số mẫu từ bảng tần số (n = 28)',
                'lead': 'Tổng cỡ mẫu n = 3 + 8 + 10 + 4 + 2 + 1 = 28',
                'text': (
                    f'• Tổng trọng lượng: $\\sum n_i x_i = 3(430) + 8(436) + 10(448) + 4(452) + 2(454) + 1(460) = 12434$.\n'
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{12434}}{{28}} \\approx {mc_mean:.4f}$ (gram).\n'
                    f'• Độ lệch chuẩn mẫu hiệu chỉnh: $s = \\sqrt{{\\frac{{1}}{{27}}\\sum n_i (x_i - \\bar{{x}})^2}} \\approx {mc_s:.4f}$ (gram).'
                ),
            },
            {
                'section': 'Bước 2 — Kiểm định t phía trái với α = 5%, df = 27',
                'lead': 'H₀: μ = 450; H₁: μ < 450 (không đủ trọng lượng quy định)',
                'text': (
                    'Do chưa biết $\\sigma$ và cỡ mẫu nhỏ $n = 28 < 30$, dùng tiêu chuẩn Student $t$ với bậc tự do $df = n - 1 = 27$.\n'
                    '• Tra bảng Student một phía ở $\\alpha = 0{,}05$: $t_{0{,}05}(27) \\approx 1{,}703 \\Rightarrow$ miền bác bỏ $W_\\alpha = (-\\infty;\\; -1{,}703)$.\n'
                    f'• Vì $t_{{\\text{{qs}}}} \\approx {mc_t:.3f} < -1{{,}}703$ (thuộc $W_\\alpha$), ta **bác bỏ $H_0$, chấp nhận $H_1$**. Với mức ý nghĩa $5\\%$, **ý kiến của người tiêu dùng là ĐÚNG** (trọng lượng trung bình nhỏ hơn 450g).'
                ),
                'formula': rf't_{{\text{{qs}}}} = \frac{{\bar{{x}} - \mu_0}}{{s / \sqrt{{n}}}} = \frac{{{mc_mean:.4f} - 450}}{{{mc_s:.4f} / \sqrt{{28}}}} \approx {mc_t:.4f}',
            },
        ],
    })

    # 1.41 (Bài tập theo chương Ch1 BT4): 62 công nhân định mức 34 phút (bảng phân lớp, kiểm định Z phía trái α = 2,5%)
    cn_mids = np.array([32.25, 32.75, 33.25, 33.75, 34.25, 34.75], dtype=float)
    cn_n = np.array([2, 7, 15, 25, 9, 4], dtype=int)
    cn_all = np.repeat(cn_mids, cn_n)
    cn_mean = float(cn_all.mean())
    cn_s = float(cn_all.std(ddof=1))
    cn_z = (cn_mean - 34.0) / (cn_s / math.sqrt(len(cn_all)))
    theory_calc.append({
        'key': 'ch1_bt_dinhmuc_62',
        'chapter': 1,
        'title': 'Kiểm định Z phía trái từ bảng phân khoảng lớp (62 công nhân, định mức 34 phút)',
        'prompt': (
            'Định mức thời gian hoàn thành sản phẩm là 34 phút. Có ý kiến cho rằng cần giảm định mức. '
            'Theo dõi thời gian hoàn thành sản phẩm ở 62 công nhân thu được bảng phân lớp sau.\n'
            'Với mức ý nghĩa 2,5%, hãy kết luận về ý kiến trên.'
        ),
        'promptTable': {
            'headers': ['Thời gian (phút)', '32–32,5', '32,5–33', '33–33,5', '33,5–34', '34–34,5', '34,5–35'],
            'rows': [['Số công nhân', '2', '7', '15', '25', '9', '4']],
        },
        'keywords': ['Bảng phân khoảng lớp', 'Giá trị đại diện xᵢ', 'Kiểm định Z phía trái', 'α = 2,5%'],
        'steps': [
            {
                'section': 'Bước 1 — Lấy giá trị đại diện từng khoảng lớp và tính x̄, s',
                'lead': 'Cỡ mẫu n = 2 + 7 + 15 + 25 + 9 + 4 = 62',
                'text': (
                    'Chọn trung điểm mỗi khoảng làm giá trị đại diện $x_i$: `32,25; 32,75; 33,25; 33,75; 34,25; 34,75`.\n'
                    f'• Tổng $\\sum n_i x_i = 2(32{{,}}25) + 7(32{{,}}75) + 15(33{{,}}25) + 25(33{{,}}75) + 9(34{{,}}25) + 4(34{{,}}75) = 2083{{,}}5$.\n'
                    f'• Trung bình mẫu: $\\bar{{x}} = \\frac{{2083{{,}}5}}{{62}} \\approx {cn_mean:.4f}$ (phút).\n'
                    f'• Độ lệch chuẩn mẫu hiệu chỉnh: $s = \\sqrt{{\\frac{{1}}{{61}}\\sum n_i(x_i - \\bar{{x}})^2}} \\approx {cn_s:.4f}$ (phút).'
                ),
                'blocks': [{
                    'type': 'table',
                    'label': 'Bảng chuyển đổi khoảng lớp sang giá trị đại diện',
                    'headers': ['Khoảng thời gian', '32–32,5', '32,5–33', '33–33,5', '33,5–34', '34–34,5', '34,5–35'],
                    'rows': [
                        ['Đại diện xᵢ', '32,25', '32,75', '33,25', '33,75', '34,25', '34,75'],
                        ['Tần số nᵢ', '2', '7', '15', '25', '9', '4'],
                        ['Tích nᵢ·xᵢ', '64,50', '229,25', '498,75', '843,75', '308,25', '139,00'],
                    ],
                }],
            },
            {
                'section': 'Bước 2 — Kiểm định Z phía trái ở mức ý nghĩa α = 2,5%',
                'lead': 'H₀: μ = 34; H₁: μ < 34 (cần giảm định mức)',
                'text': (
                    'Cỡ mẫu lớn $n = 62 > 30$ nên dùng chuẩn $Z$. Với $\\alpha = 0{,}025$ (phía trái): $z_{0{,}025} = 1{,}96 \\Rightarrow W_\\alpha = (-\\infty;\\; -1{,}96)$.\n'
                    f'• Vì $z_{{\\text{{qs}}}} \\approx {cn_z:.3f} < -1{{,}}96$ (thuộc $W_\\alpha$), ta **bác bỏ $H_0$, chấp nhận $H_1$**. Ở mức ý nghĩa $2{{,}}5\\%$, **ý kiến cho rằng cần giảm định mức thời gian là ĐÚNG**.'
                ),
                'formula': rf'z_{{\text{{qs}}}} = \frac{{\bar{{x}} - \mu_0}}{{s / \sqrt{{n}}}} = \frac{{{cn_mean:.4f} - 34}}{{{cn_s:.4f} / \sqrt{{62}}}} \approx {cn_z:.4f}',
            },
        ],
    })

    # ================= KHU 2: PYTHON CHƯƠNG 1 (7 bài) =================
    plot_norm = save_normal_plot()
    python_items.append({
        'key': 'py_ch1_normal_plot',
        'chapter': 1,
        'title': 'Vẽ đồ thị phân phối chuẩn thời gian sử dụng pin laptop N(260; 50²)',
        'prompt': 'Thời gian sử dụng pin cho máy tính xách tay có phân phối chuẩn N(μ = 260, σ = 50) (phút). Viết chương trình Python tính P(X > 240), phân vị 5% (P ≥ 95%) và vẽ đồ thị mật độ của phân phối chuẩn trên.',
        'keywords': ['scipy.stats.norm', 'matplotlib', 'Phân phối chuẩn', 'pdf / sf / ppf'],
        'steps': [
            {
                'section': 'Chương trình Python đầy đủ',
                'lead': 'Dùng numpy, scipy.stats.norm và matplotlib.pyplot',
                'text': 'Hàm `norm.pdf` tính mật độ xác suất, `norm.sf(240, mu, sigma)` tính $P(X > 240)$ và `norm.ppf(0.05, mu, sigma)` tìm ngưỡng tối thiểu ứng với xác suất đạt 95%.',
                'blocks': [
                    {
                        'type': 'code',
                        'label': 'Python (numpy + scipy + matplotlib)',
                        'content': (
                            "import numpy as np\n"
                            "import matplotlib.pyplot as plt\n"
                            "from scipy.stats import norm\n\n"
                            "mu, sigma = 260, 50\n"
                            "p_gt_4h = norm.sf(240, loc=mu, scale=sigma)      # P(X > 240)\n"
                            "t_min_95 = norm.ppf(0.05, loc=mu, scale=sigma)   # P(X >= t) = 0.95\n"
                            "print(f'P(X > 240) = {p_gt_4h:.4f}')\n"
                            "print(f'Thoi gian toi thieu (95%) = {t_min_95:.2f} phut')\n\n"
                            "x = np.linspace(mu - 3.5*sigma, mu + 3.5*sigma, 400)\n"
                            "y = norm.pdf(x, loc=mu, scale=sigma)\n"
                            "plt.plot(x, y, label='N(260, 50^2)')\n"
                            "plt.fill_between(x, y, where=(x >= 240), alpha=0.4, label='P(X > 240)')\n"
                            "plt.axvline(mu, linestyle='--', color='black', label='mu = 260')\n"
                            "plt.title('Phan phoi chuan thoi gian su dung pin N(260, 50^2)')\n"
                            "plt.xlabel('Thoi gian (phut)')\n"
                            "plt.ylabel('Mat do xac suat f(x)')\n"
                            "plt.grid(True)\n"
                            "plt.legend()\n"
                            "plt.show()"
                        ),
                    },
                    {
                        'type': 'plot',
                        'path': plot_norm,
                        'caption': 'Hình kết quả chạy thực tế: Đường cong mật độ N(260, 50²) và miền P(X > 240) ≈ 0.6554.',
                    },
                ],
            },
        ],
    })

    # 6 bài Python kiểm nghiệm KTC & Kiểm định (BT 1.16 -> 1.21 GT)
    ci116_lo, ci116_hi = sp_stats.norm.interval(0.95, loc=8900, scale=500 / math.sqrt(15))
    ci117_lo, ci117_hi = sp_stats.t.interval(0.95, df=24, loc=15, scale=3 / math.sqrt(25))
    ci118z_lo, ci118z_hi = sp_stats.norm.interval(0.95, loc=8900, scale=500 / math.sqrt(100))
    ci118t_lo, ci118t_hi = sp_stats.t.interval(0.95, df=99, loc=8900, scale=500 / math.sqrt(100))
    py_stats_specs = [
        (
            'py_ch1_ci_116',
            'Kiểm nghiệm Python: Khoảng tin cậy 95% bóng đèn TV (đã biết σ, n = 15)',
            'Viết chương trình Python kiểm nghiệm khoảng tin cậy 95% cho tuổi thọ trung bình bóng đèn TV với σ = 500, n = 15, x̄ = 8900 giờ.',
            ['scipy.stats.norm.interval', 'Khoảng tin cậy đã biết σ'],
            (
                "import math\n"
                "from scipy.stats import norm\n\n"
                "x_bar, sigma, n = 8900, 500, 15\n"
                "se = sigma / math.sqrt(n)\n"
                "low, high = norm.interval(0.95, loc=x_bar, scale=se)\n"
                "print(f'KTC 95% (z): ({low:.2f}, {high:.2f}) gio')"
            ),
            f'KTC 95% (z): ({ci116_lo:.2f}, {ci116_hi:.2f}) gio',
        ),
        (
            'py_ch1_ci_117',
            'Kiểm nghiệm Python: Khoảng tin cậy 95% phân phối Student (n = 25)',
            'Viết chương trình Python kiểm nghiệm khoảng tin cậy 95% cho kỳ vọng tổng thể chuẩn với mẫu n = 25, x̄ = 15, s = 3.',
            ['scipy.stats.t.interval', 'Phân phối Student'],
            (
                "import math\n"
                "from scipy.stats import t\n\n"
                "x_bar, s, n = 15, 3, 25\n"
                "se = s / math.sqrt(n)\n"
                "low, high = t.interval(0.95, df=n-1, loc=x_bar, scale=se)\n"
                "print(f'KTC 95% (t, df={n-1}): ({low:.4f}, {high:.4f})')"
            ),
            f'KTC 95% (t, df=24): ({ci117_lo:.4f}, {ci117_hi:.4f})',
        ),
        (
            'py_ch1_ci_118',
            'Kiểm nghiệm Python: Khoảng tin cậy 95% mẫu lớn bóng đèn TV (n = 100)',
            'Viết chương trình Python kiểm nghiệm khoảng tin cậy 95% cho tuổi thọ trung bình bóng đèn TV với n = 100, x̄ = 8900, s = 500.',
            ['scipy.stats.norm.interval', 'scipy.stats.t.interval', 'Mẫu lớn'],
            (
                "import math\n"
                "from scipy.stats import norm, t\n\n"
                "x_bar, s, n = 8900, 500, 100\n"
                "se = s / math.sqrt(n)\n"
                "lo_z, hi_z = norm.interval(0.95, loc=x_bar, scale=se)\n"
                "lo_t, hi_t = t.interval(0.95, df=n-1, loc=x_bar, scale=se)\n"
                "print(f'KTC 95% (z): ({lo_z:.2f}, {hi_z:.2f})')\n"
                "print(f'KTC 95% (t): ({lo_t:.2f}, {hi_t:.2f})')"
            ),
            f'KTC 95% (z): ({ci118z_lo:.2f}, {ci118z_hi:.2f})\nKTC 95% (t): ({ci118t_lo:.2f}, {ci118t_hi:.2f})',
        ),
        (
            'py_ch1_ht_119',
            'Kiểm nghiệm Python: Kiểm định phía trái trọng lượng sản phẩm (n = 121)',
            'Viết chương trình Python kiểm định giả thuyết H₀: μ = 6, H₁: μ < 6 với n = 121, x̄ = 5,975, s² = 5,7596 ở mức ý nghĩa α = 5%.',
            ['Kiểm định Z phía trái', 'p-value', 'scipy.stats.norm'],
            (
                "import math\n"
                "from scipy.stats import norm\n\n"
                "mu0, x_bar, s2, n, alpha = 6.0, 5.975, 5.7596, 121, 0.05\n"
                "s = math.sqrt(s2)\n"
                "z_stat = (x_bar - mu0) / (s / math.sqrt(n))\n"
                "p_val = norm.cdf(z_stat)  # kiểm định phía trái\n"
                "print(f'z = {z_stat:.4f}, p-value = {p_val:.4f}')\n"
                "print('Bac bo H0' if p_val < alpha else 'Chua du co so bac bo H0')"
            ),
            f'z = {z119:.4f}, p-value = {norm_cdf(z119):.4f}\nChua du co so bac bo H0',
        ),
        (
            'py_ch1_ht_120',
            'Kiểm nghiệm Python: Kiểm định t một mẫu cho 16 vườn hạt giống',
            'Viết chương trình Python dùng `scipy.stats.ttest_1samp` kiểm định năng suất trung bình 16 vườn thí nghiệm so với μ₀ = 21,5 tạ/ha (α = 5%).',
            ['scipy.stats.ttest_1samp', 'Kiểm định hai phía'],
            (
                "from scipy.stats import ttest_1samp\n\n"
                "data = [19.2, 18.7, 22.4, 20.3, 16.8, 25.1, 17.0, 15.8,\n"
                "        21.0, 18.6, 23.7, 24.1, 23.4, 19.8, 21.7, 18.9]\n"
                "t_stat, p_val = ttest_1samp(data, popmean=21.5)\n"
                "print(f't = {t_stat:.4f}, p-value = {p_val:.4f}')\n"
                "print('Bac bo H0' if p_val < 0.05 else 'Chua du co so bac bo H0')"
            ),
            f't = {t_s:.4f}, p-value = {p_s:.4f}\nChua du co so bac bo H0',
        ),
        (
            'py_ch1_ht_121',
            'Kiểm nghiệm Python: Kiểm định t phía phải trọng lượng gà công nghiệp',
            'Viết chương trình Python kiểm định giả thuyết H₀: μ = 2,8; H₁: μ > 2,8 với n = 25, x̄ = 3,2, s² = 0,25 ở mức ý nghĩa 5%.',
            ['scipy.stats.t', 'Kiểm định phía phải', 'p-value'],
            (
                "import math\n"
                "from scipy.stats import t\n\n"
                "mu0, x_bar, s2, n, alpha = 2.8, 3.2, 0.25, 25, 0.05\n"
                "t_stat = (x_bar - mu0) / (math.sqrt(s2) / math.sqrt(n))\n"
                "t_crit = t.ppf(1 - alpha, df=n-1)\n"
                "p_val = t.sf(t_stat, df=n-1)\n"
                "print(f't = {t_stat:.4f}, t_crit = {t_crit:.4f}, p-value = {p_val:.6f}')\n"
                "print('Bac bo H0 -> Thuc an moi lam tang trong luong' if p_val < alpha else 'Chua bac bo H0')"
            ),
            't = 4.0000, t_crit = 1.7109, p-value = 0.000263\nBac bo H0 -> Thuc an moi lam tang trong luong',
        ),
    ]
    for key, title, prompt, kws, code, out_txt in py_stats_specs:
        python_items.append({
            'key': key,
            'chapter': 1,
            'title': title,
            'prompt': prompt,
            'keywords': kws,
            'steps': [
                {
                    'section': 'Mã nguồn Python và kết quả chạy kiểm nghiệm',
                    'lead': 'Cài đặt bằng thư viện scipy.stats',
                    'text': 'Chạy chương trình thu được kết quả khớp hoàn toàn với tính tay ở khu Lý thuyết & Bài tính.',
                    'blocks': [
                        {'type': 'code', 'label': 'Python', 'content': code},
                        {'type': 'code', 'label': 'Kết quả chạy mẫu (Output)', 'content': out_txt},
                    ],
                },
            ],
        })

    return theory_calc, python_items
