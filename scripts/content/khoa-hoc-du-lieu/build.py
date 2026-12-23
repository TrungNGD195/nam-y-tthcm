import json
import os
from datetime import date
from solvers_ch1 import build_ch1_items
from solvers_ch2346 import build_ch2346_items

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT_JSON = os.path.join(ROOT, 'src', 'subjects', 'khoa-hoc-du-lieu', 'solutions.json')

CHAPTERS = [
    {'number': 1, 'title': 'Kiến thức cơ sở (Đại số tuyến tính, Xác suất & Thống kê)'},
    {'number': 2, 'title': 'Chuẩn bị dữ liệu (Ngoại lai, Chuẩn hóa & PCA)'},
    {'number': 3, 'title': 'Trực quan hóa dữ liệu (Python Matplotlib)'},
    {'number': 4, 'title': 'Học máy (Đánh giá mô hình & Đặc trưng văn bản)'},
    {'number': 6, 'title': 'Hệ khuyến nghị (Content-Based & Collaborative Filtering)'},
]

# Phân chia dạng bài cho toàn bộ 94 bài theo từng khu & chương (bám sát đề cương + cấu trúc đề thi PTIT)
TOPICS = [
    # Khu Lý thuyết & Bài tính — Chương 1
    {
        'id': 'c1-matrix', 'area': 'theory-calc', 'chapter': 1, 'order': 1,
        'title': 'Ma trận, định thức & ma trận nghịch đảo',
        'priority': 'low',
        'summary': 'Nhân ma trận AB/BA, tính định thức cấp 3 và tìm ma trận nghịch đảo.',
    },
    {
        'id': 'c1-prob-bayes', 'area': 'theory-calc', 'chapter': 1, 'order': 2,
        'title': 'Xác suất cổ điển, xác suất đầy đủ & công thức Bayes',
        'priority': 'medium',
        'summary': 'Công thức cộng/nhân, xác suất có điều kiện, xác suất đầy đủ và hậu nghiệm Bayes.',
    },
    {
        'id': 'c1-normal', 'area': 'theory-calc', 'chapter': 1, 'order': 3,
        'title': 'Phân phối chuẩn N(μ, σ²) & tra bảng Z',
        'priority': 'medium',
        'summary': 'Chuẩn hóa biến ngẫu nhiên về N(0, 1), tính xác suất và phân vị chuẩn.',
    },
    {
        'id': 'c1-ci', 'area': 'theory-calc', 'chapter': 1, 'order': 4,
        'title': 'Ước lượng khoảng tin cậy (trung bình μ, tỷ lệ p) & cỡ mẫu',
        'priority': 'high',
        'summary': 'Khoảng tin cậy 95% cho kỳ vọng (Z/t) hoặc tỷ lệ p và tìm cỡ mẫu tối thiểu theo sai số.',
    },
    {
        'id': 'c1-test', 'area': 'theory-calc', 'chapter': 1, 'order': 5,
        'title': 'Kiểm định giả thuyết thống kê (1 mẫu Z/t, bảng tần số & 2 mẫu)',
        'priority': 'high',
        'summary': 'Đặt giả thuyết H₀/H₁, tính thống kê Z/t, miền bác bỏ (1 phía/2 phía, mẫu bảng tần số & so sánh 2 mẫu).',
    },
    # Khu Lý thuyết & Bài tính — Chương 2
    {
        'id': 'c2-boxplot', 'area': 'theory-calc', 'chapter': 2, 'order': 1,
        'title': 'Phát hiện ngoại lai bằng tứ phân vị (1,5×IQR) & biểu đồ hộp',
        'priority': 'high',
        'summary': 'Sắp xếp dãy, tính Q1, Q2, Q3, IQR, hai ngưỡng 1,5×IQR, chỉ ra ngoại lai và phác họa Boxplot.',
    },
    {
        'id': 'c2-sigma', 'area': 'theory-calc', 'chapter': 2, 'order': 2,
        'title': 'Phát hiện ngoại lai bằng trung bình & độ lệch chuẩn (2s / 3s / 4s)',
        'priority': 'high',
        'summary': 'Tính x̄, phương sai mẫu s², dựng khoảng (x̄ ± 2s) hoặc (x̄ ± 3s) để xác định giá trị bất thường.',
    },
    {
        'id': 'c2-scaling', 'area': 'theory-calc', 'chapter': 2, 'order': 3,
        'title': 'Chuẩn hóa Z-score & co giãn cực đại – cực tiểu (Min–Max)',
        'priority': 'medium',
        'summary': 'Chuẩn hóa phân phối chuẩn tắc (x − x̄)/s và ánh xạ Min–Max vào [0, 1] sau khi kiểm tra ngoại lai.',
    },
    {
        'id': 'c2-pca', 'area': 'theory-calc', 'chapter': 2, 'order': 4,
        'title': 'Giảm chiều dữ liệu bằng PCA (tính toán ma trận hiệp phương sai)',
        'priority': 'medium',
        'summary': 'Tâm hóa dữ liệu, lập ma trận hiệp phương sai, tìm trị riêng/vector riêng và chiếu sang không gian mới.',
    },
    {
        'id': 'c2-clean-ner', 'area': 'theory-calc', 'chapter': 2, 'order': 5,
        'title': 'Xử lý dữ liệu thiếu (nội suy tuyến tính) & trích xuất văn bản (NER)',
        'priority': 'low',
        'summary': 'Ước lượng phần tử khuyết trong chuỗi thời gian và nhận diện thực thể tên riêng trong văn bản.',
    },
    # Khu Lý thuyết & Bài tính — Chương 4
    {
        'id': 'c4-cls-metrics', 'area': 'theory-calc', 'chapter': 4, 'order': 1,
        'title': 'Ma trận nhầm lẫn (Confusion Matrix) & độ đo phân loại',
        'priority': 'high',
        'summary': 'Lập Confusion Matrix 2×2 / 3×3 và tính Accuracy, Precision, Recall, F1-score theo từng lớp.',
    },
    {
        'id': 'c4-reg-metrics', 'area': 'theory-calc', 'chapter': 4, 'order': 2,
        'title': 'Đánh giá mô hình hồi quy bằng MSE và MAE',
        'priority': 'medium',
        'summary': 'Tính giá trị dự đoán từ phương trình hồi quy, sai số tuyệt đối/bình phương và rút ra MSE, MAE.',
    },
    {
        'id': 'c4-text-vec', 'area': 'theory-calc', 'chapter': 4, 'order': 3,
        'title': 'Vector hóa văn bản (Bag-of-Words, Bag-of-Bigrams & TF-IDF)',
        'priority': 'high',
        'summary': 'Tiền xử lý câu, lập từ điển từ đơn/bigrams và xây dựng vector tần suất BoW hoặc trọng số TF-IDF.',
    },
    # Khu Lý thuyết & Bài tính — Chương 6
    {
        'id': 'c6-user-cf', 'area': 'theory-calc', 'chapter': 6, 'order': 1,
        'title': 'Lọc cộng tác dựa trên người dùng (User-User CF)',
        'priority': 'high',
        'summary': 'Tính r̄_u, độ tương đồng Cosine/Pearson (cả chuẩn điền 0 giáo trình & chuẩn I_uv đề 2026–2027) và dự đoán rating.',
    },
    {
        'id': 'c6-item-cf', 'area': 'theory-calc', 'chapter': 6, 'order': 2,
        'title': 'Lọc cộng tác dựa trên sản phẩm (Item-Item CF)',
        'priority': 'medium',
        'summary': 'Chuyển vị Utility Matrix, chuẩn hóa theo trung bình sản phẩm, tính Cosine giữa sản phẩm và dự đoán.',
    },
    {
        'id': 'c6-content', 'area': 'theory-calc', 'chapter': 6, 'order': 3,
        'title': 'Hệ khuyến nghị dựa trên nội dung (Content-Based Filtering)',
        'priority': 'low',
        'summary': 'Biểu diễn hồ sơ sản phẩm (One-hot/TF-IDF), đo tương đồng Cosine và xử lý người dùng mới (cold-start).',
    },
    # Khu Bài code Python — Chương 1
    {
        'id': 'py-c1-dist', 'area': 'python', 'chapter': 1, 'order': 1,
        'title': 'Vẽ đồ thị & tính xác suất phân phối chuẩn (scipy.stats.norm)',
        'priority': 'low',
        'summary': 'Dùng norm.pdf, norm.sf, norm.ppf và plt.fill_between vẽ đường cong mật độ chuẩn.',
    },
    {
        'id': 'py-c1-ci', 'area': 'python', 'chapter': 1, 'order': 2,
        'title': 'Code kiểm nghiệm khoảng tin cậy (norm.interval & t.interval)',
        'priority': 'medium',
        'summary': 'Tính khoảng tin cậy 95% cho kỳ vọng bằng scipy.stats với mẫu nhỏ/mẫu lớn.',
    },
    {
        'id': 'py-c1-ht', 'area': 'python', 'chapter': 1, 'order': 3,
        'title': 'Code kiểm định giả thuyết thống kê (ttest_1samp & Z/t)',
        'priority': 'medium',
        'summary': 'Tính thống kê kiểm định, p-value và kết luận bác bỏ H₀ bằng scipy.stats.',
    },
    # Khu Bài code Python — Chương 2
    {
        'id': 'py-c2-prep', 'area': 'python', 'chapter': 2, 'order': 1,
        'title': 'Chuẩn hóa Z-score & rời rạc hóa dữ liệu UCI (pandas + sklearn)',
        'priority': 'low',
        'summary': 'Xử lý giá trị thiếu, StandardScaler và rời rạc hóa equal-width (pd.cut) / equal-depth (pd.qcut).',
    },
    {
        'id': 'py-c2-box', 'area': 'python', 'chapter': 2, 'order': 2,
        'title': 'Tính tứ phân vị Q1–Q3, IQR & vẽ Boxplot (numpy + matplotlib)',
        'priority': 'medium',
        'summary': 'Dùng np.percentile, lọc ngoại lai 1,5×IQR và vẽ biểu đồ hộp plt.boxplot.',
    },
    # Khu Bài code Python — Chương 3
    {
        'id': 'py-c3-line', 'area': 'python', 'chapter': 3, 'order': 1,
        'title': 'Vẽ biểu đồ đường (plt.plot — marker, đường liền/đứt, lưới)',
        'priority': 'high',
        'summary': 'Dạng hay ra Câu 3: plt.plot với marker="o", linestyle="-"/"--", xlabel, ylabel, title, grid.',
    },
    {
        'id': 'py-c3-hist', 'area': 'python', 'chapter': 3, 'order': 2,
        'title': 'Vẽ biểu đồ tần suất Histogram (plt.hist — bins, viền cột, random)',
        'priority': 'high',
        'summary': 'Dạng hay ra Câu 3: plt.hist chia đúng số bins, edgecolor="black", color, grid và sinh dữ liệu random.',
    },
    {
        'id': 'py-c3-scatter', 'area': 'python', 'chapter': 3, 'order': 3,
        'title': 'Vẽ biểu đồ phân tán Scatter plot (plt.scatter — màu & kích thước)',
        'priority': 'medium',
        'summary': 'Dùng plt.scatter với color, kích thước điểm s, nhãn trục, tiêu đề và lưới.',
    },
    # Khu Bài code Python — Chương 6
    {
        'id': 'py-c6-cb', 'area': 'python', 'chapter': 6, 'order': 1,
        'title': 'Cài đặt Content-Based Filtering (TfidfVectorizer + cosine_similarity)',
        'priority': 'low',
        'summary': 'Vector hóa nội dung phim bằng TF-IDF, tính ma trận Cosine và gợi ý Top-K.',
    },
    {
        'id': 'py-c6-cf', 'area': 'python', 'chapter': 6, 'order': 2,
        'title': 'Cài đặt Collaborative Filtering (User-User CF & Item-Item CF)',
        'priority': 'medium',
        'summary': 'Chuẩn hóa Utility Matrix bằng pandas/numpy, tính Cosine và dự đoán điểm thiếu.',
    },
]

KEY_TO_TOPIC = {
    # Ch1 theory-calc (41 bài)
    'ch1_matmul': 'c1-matrix', 'ch1_det': 'c1-matrix', 'ch1_inv': 'c1-matrix',
    'ch1_cond1': 'c1-prob-bayes', 'ch1_cond2': 'c1-prob-bayes', 'ch1_add_sv': 'c1-prob-bayes',
    'ch1_total_bi': 'c1-prob-bayes', 'ch1_bayes_xathu': 'c1-prob-bayes', 'ch1_slide_3parts': 'c1-prob-bayes',
    'ch1_gt_1_5': 'c1-prob-bayes', 'ch1_gt_1_6': 'c1-prob-bayes', 'ch1_gt_1_7': 'c1-prob-bayes',
    'ch1_gt_1_8': 'c1-prob-bayes', 'ch1_gt_1_9': 'c1-prob-bayes', 'ch1_gt_1_10': 'c1-prob-bayes',
    'ch1_gt_1_11': 'c1-prob-bayes', 'ch1_bayes_phone_87': 'c1-prob-bayes',
    'ch1_norm_2508': 'c1-normal', 'ch1_battery_pin': 'c1-normal',
    'ch1_gt_1_12': 'c1-normal', 'ch1_gt_1_13': 'c1-normal', 'ch1_gt_1_15': 'c1-normal',
    'ch1_proportion_310': 'c1-ci', 'ch1_ci_22trees': 'c1-ci', 'ch1_ci_33trees': 'c1-ci',
    'ch1_gt_1_16': 'c1-ci', 'ch1_gt_1_17': 'c1-ci', 'ch1_gt_1_18': 'c1-ci', 'ch1_prop_360_2627': 'c1-ci',
    'ch1_kcn_ab': 'c1-test', 'ch1_ht_baohiem': 'c1-test', 'ch1_ht_100g': 'c1-test',
    'ch1_ht_hoadon': 'c1-test', 'ch1_ht_apples': 'c1-test', 'ch1_gt_1_19': 'c1-test',
    'ch1_gt_1_20': 'c1-test', 'ch1_gt_1_21': 'c1-test', 'ch1_two_sample_ab_2627': 'c1-test',
    'ch1_bt_hoadon_1600': 'c1-test', 'ch1_bt_mychinh_28': 'c1-test', 'ch1_bt_dinhmuc_62': 'c1-test',
    # Ch2 theory-calc (15 bài)
    'ch2_box16': 'c2-boxplot', 'ch2_box12': 'c2-boxplot', 'ch2_box11': 'c2-boxplot',
    'ch2_box12_2627_d1': 'c2-boxplot', 'ch2_box12_2627_d2': 'c2-boxplot',
    'ch2_pca_3s_kyhe': 'c2-sigma', 'ch2_2s3s_11': 'c2-sigma', 'ch2_bt_4s_12': 'c2-sigma',
    'ch2_zscore13': 'c2-scaling', 'ch2_minmax_12': 'c2-scaling', 'ch2_bt_zscore_13': 'c2-scaling',
    'ch2_pca_2d1d': 'c2-pca', 'ch2_pca_bmi': 'c2-pca',
    'ch2_interp': 'c2-clean-ner', 'ch2_ner': 'c2-clean-ner',
    # Ch4 theory-calc (10 bài)
    'ch4_animals_1000': 'c4-cls-metrics', 'ch4_vehicles_200': 'c4-cls-metrics', 'ch4_skin_2000': 'c4-cls-metrics',
    'ch4_cats_dogs_rabbits_2627': 'c4-cls-metrics', 'ch4_vehicles_225_2627': 'c4-cls-metrics',
    'ch4_mse_mae_11': 'c4-reg-metrics',
    'ch4_bigrams': 'c4-text-vec', 'ch4_bow_vi': 'c4-text-vec', 'ch4_tfidf_anhong': 'c4-text-vec', 'ch4_bow_anhong': 'c4-text-vec',
    # Ch6 theory-calc (9 bài)
    'ch6_cf_4x5': 'c6-user-cf', 'ch6_cf_books_5x5': 'c6-user-cf', 'ch6_cf_pearson_kyhe': 'c6-user-cf',
    'ch6_cf_books_profile': 'c6-user-cf', 'ch6_cf_b_w_2627': 'c6-user-cf', 'ch6_cf_c_x_2627': 'c6-user-cf',
    'ch6_item_cf_5x5': 'c6-item-cf', 'ch6_item_cf_books_d5': 'c6-item-cf',
    'ch6_cb_movies': 'c6-content',
    # Python items (19 bài)
    'py_ch1_normal_plot': 'py-c1-dist',
    'py_ch1_ci_116': 'py-c1-ci', 'py_ch1_ci_117': 'py-c1-ci', 'py_ch1_ci_118': 'py-c1-ci',
    'py_ch1_ht_119': 'py-c1-ht', 'py_ch1_ht_120': 'py-c1-ht', 'py_ch1_ht_121': 'py-c1-ht',
    'py_ch2_arrhythmia': 'py-c2-prep',
    'py_ch2_boxplot11': 'py-c2-box',
    'py_ch3_pop_world': 'py-c3-line', 'py_ch3_pop_2010': 'py-c3-line', 'py_ch3_users_2627': 'py-c3-line',
    'py_ch3_elec_hist': 'py-c3-hist', 'py_ch3_elec_hist_2627': 'py-c3-hist', 'py_ch3_random_hist_50': 'py-c3-hist',
    'py_ch3_scatter_hw': 'py-c3-scatter',
    'py_ch6_cb_movies': 'py-c6-cb',
    'py_ch6_user_cf_books': 'py-c6-cf', 'py_ch6_item_cf_prod': 'py-c6-cf',
}


def assign_sequential(raw_items, area: str):
    prefix = 'tc' if area == 'theory-calc' else 'py'
    counters = {}
    out = []
    key_to_id = {}
    valid_topics = {t['id']: t for t in TOPICS}
    for raw in raw_items:
        ch = raw['chapter']
        counters[ch] = counters.get(ch, 0) + 1
        seq = counters[ch]
        item_id = f'{prefix}-c{ch}-{seq:02d}'
        code = f'{ch}.{seq}'
        key_to_id[raw['key']] = item_id
        topic_id = KEY_TO_TOPIC[raw['key']]
        tinfo = valid_topics[topic_id]
        assert tinfo['area'] == area and tinfo['chapter'] == ch, f"Topic mismatch for {raw['key']}: {topic_id}"
        out.append({
            'id': item_id,
            'revision': 1,
            'code': code,
            'area': area,
            'chapter': ch,
            'topicId': topic_id,
            'title': raw['title'],
            'prompt': raw['prompt'],
            **({'promptLatex': raw['promptLatex']} if 'promptLatex' in raw else {}),
            **({'promptTable': raw['promptTable']} if 'promptTable' in raw else {}),
            'keywords': raw['keywords'],
            'note': raw.get('note', ''),
            'steps': raw['steps'],
        })
    return out, key_to_id


def main():
    tc1, py1 = build_ch1_items()
    tc246, py236 = build_ch2346_items()

    tc_items, tc_map = assign_sequential(tc1 + tc246, 'theory-calc')
    py_items, py_map = assign_sequential(py1 + py236, 'python')
    all_items = tc_items + py_items
    id_map = {**tc_map, **py_map}

    exams = [
        {
            'id': 'de-01',
            'number': 1,
            'title': 'Đề 01 — Đề thi mẫu (INT14150)',
            'subtitle': 'Đề thi mẫu chính thức của bộ môn — làm chuẩn cấu trúc 5 câu × 2 điểm (90 phút)',
            'isSample': True,
            'durationMinutes': 90,
            'source': 'Đề thi mẫu - INT14150 - Nhập môn khoa học dữ liệu.pdf',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_proportion_310'], 'label': 'Câu 1 · Ước lượng khoảng tin cậy tỷ lệ & cỡ mẫu'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_box12'], 'label': 'Câu 2 · Giá trị ngoại lai & biểu đồ hộp (12 số)'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_pop_2010'], 'label': 'Câu 3 · Code Python vẽ đồ thị đường dân số 2010–2022'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_mse_mae_11'], 'label': 'Câu 4 · Đánh giá mô hình hồi quy MSE & MAE'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_books_5x5'], 'label': 'Câu 5 · Lọc cộng tác User-User CF (5 người × 5 sách)'},
            ],
        },
        {
            'id': 'de-02',
            'number': 2,
            'title': 'Đề 02 — Đề thi HK1 năm học 2025–2026',
            'subtitle': 'Đề thi kết thúc học phần HK1 2025–2026 (5 câu × 2 điểm, 90 phút)',
            'isSample': False,
            'durationMinutes': 90,
            'source': '2025-2026.pdf',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_kcn_ab'], 'label': 'Câu 1 · Kiểm định trung bình chi tiêu công nhân KCN A–B'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_box16'], 'label': 'Câu 2 · Giá trị ngoại lai & biểu đồ hộp (16 số)'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_pop_world'], 'label': 'Câu 3 · Code Python vẽ đồ thị đường dân số thế giới 2016–2025'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_animals_1000'], 'label': 'Câu 4 · Confusion Matrix & đánh giá 1000 ảnh gà/vịt/ngan'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_4x5'], 'label': 'Câu 5 · Lọc cộng tác User-User CF (4 người × 5 sản phẩm)'},
            ],
        },
        {
            'id': 'de-03',
            'number': 3,
            'title': 'Đề 03 — Đề thi Kỳ hè năm học 2025–2026',
            'subtitle': 'Đề thi kết thúc học phần Kỳ hè 2025–2026 (5 câu × 2 điểm, 90 phút)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'De_KyHe2026.pdf',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_pca_3s_kyhe'], 'label': 'Câu 1 · Lý thuyết PCA & ngoại lai bằng khoảng 3s (22 số)'},
                {'order': 2, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_elec_hist'], 'label': 'Câu 2 · Code Python vẽ histogram tiêu thụ điện 20 hộ (5 bins)'},
                {'order': 3, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_vehicles_200'], 'label': 'Câu 3 · Confusion Matrix & độ đo 200 ảnh phương tiện'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_bigrams'], 'label': 'Câu 4 · Từ điển Bigrams & vector Bag-of-Bigrams'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_pearson_kyhe'], 'label': 'Câu 5 · Lọc cộng tác User-User CF Pearson (3 người × 4 SP)'},
            ],
        },
        {
            'id': 'de-04',
            'number': 4,
            'title': 'Đề 04 — Đề luyện tổng hợp chuẩn cấu trúc #1',
            'subtitle': 'Lắp ghép theo đúng khung Đề thi mẫu (Ch1 · Ch2 · Ch3 Python · Ch4 · Ch6)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'Tổng hợp từ Ngân hàng & Giáo trình',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_ht_hoadon'], 'label': 'Câu 1 · Kiểm định phía phải hệ thống xử lý hóa đơn'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_2s3s_11'], 'label': 'Câu 2 · Phát hiện bất thường bằng khoảng 2s và 3s (11 số)'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_pop_world'], 'label': 'Câu 3 · Code Python vẽ đồ thị đường dân số thế giới'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_skin_2000'], 'label': 'Câu 4 · Đánh giá mô hình phân loại nhị phân (2000 ảnh ung thư da)'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_books_profile'], 'label': 'Câu 5 · User-User CF kết hợp thông tin cá nhân'},
            ],
        },
        {
            'id': 'de-05',
            'number': 5,
            'title': 'Đề 05 — Đề luyện tổng hợp chuẩn cấu trúc #2',
            'subtitle': 'Lắp ghép theo đúng khung Đề thi mẫu (Ch1 · Ch2 PCA · Ch3 Python · Ch4 BoW · Ch6 Item-CF)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'Tổng hợp từ Ngân hàng & Giáo trình',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_gt_1_17'], 'label': 'Câu 1 · Ước lượng khoảng tin cậy 95% mẫu nhỏ (n = 25)'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_pca_2d1d'], 'label': 'Câu 2 · Giảm chiều dữ liệu PCA 2D → 1D'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_elec_hist'], 'label': 'Câu 3 · Code Python vẽ biểu đồ histogram 5 bins'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_bow_vi'], 'label': 'Câu 4 · Từ điển & vector đặc trưng Bag-of-Words tiếng Việt'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_item_cf_5x5'], 'label': 'Câu 5 · Lọc cộng tác Item-Item CF (5 sản phẩm)'},
            ],
        },
        {
            'id': 'de-06',
            'number': 6,
            'title': 'Đề 06 — Đề ôn tập bổ sung INT14150 (2025–2026)',
            'subtitle': 'Tuyển chọn 5 dạng mới từ bộ Nội dung ôn tập KHDL PTIT (Bayes · Min–Max · Scatter · TF-IDF · Item-CF)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'Nội dung ôn tập KHDL (INT14150 · 2025–2026)',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_bayes_phone_87'], 'label': 'Câu 1 · Xác suất đầy đủ & Bayes kiểm tra chi tiết điện thoại'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_minmax_12'], 'label': 'Câu 2 · Co giãn Min–Max [0, 1] sau khi loại ngoại lai (12 số)'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_scatter_hw'], 'label': 'Câu 3 · Code Python vẽ Scatter plot chiều cao – cân nặng'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_tfidf_anhong'], 'label': 'Câu 4 · Từ điển & vector đặc trưng TF-IDF (4 câu tiếng Việt)'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_item_cf_books_d5'], 'label': 'Câu 5 · Item-Item CF dự đoán Người D cho Sách 5'},
            ],
        },
        {
            'id': 'de-07',
            'number': 7,
            'title': 'Đề 07 — Đề thi năm học 2026–2027 (Đề số 1 · Đại trà)',
            'subtitle': 'Đề thi kết thúc học phần INT14150 năm học 2026–2027 — Đề số 1 (5 câu × 2 điểm, 90 phút)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'Đề số 1 — INT14150 Năm học 2026–2027 (GV Nguyễn Tất Thắng · TBM Đặng Hoàng Long)',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_prop_360_2627'], 'label': 'Câu 1 · Khoảng tin cậy 95% tỷ lệ (n = 360) & cỡ mẫu tối thiểu'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_box12_2627_d1'], 'label': 'Câu 2 · Ngoại lai 1,5×IQR, PCA & biểu đồ hộp 12 số'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_users_2627'], 'label': 'Câu 3 · Code Python vẽ biểu đồ đường tăng trưởng người dùng 2016–2026'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_cats_dogs_rabbits_2627'], 'label': 'Câu 4 · Confusion Matrix 3×3 (Mèo/Chó/Thỏ) & độ đo lớp Mèo'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_b_w_2627'], 'label': 'Câu 5 · User-User CF (công thức I_uv) dự đoán B cho sản phẩm W'},
            ],
        },
        {
            'id': 'de-08',
            'number': 8,
            'title': 'Đề 08 — Đề thi năm học 2026–2027 (Đề số 2 · Đại trà)',
            'subtitle': 'Đề thi kết thúc học phần INT14150 năm học 2026–2027 — Đề số 2 (5 câu × 2 điểm, 90 phút)',
            'isSample': False,
            'durationMinutes': 90,
            'source': 'Đề số 2 — INT14150 Năm học 2026–2027 (GV Nguyễn Tất Thắng · TBM Đặng Hoàng Long)',
            'questions': [
                {'order': 1, 'points': 2, 'chapter': 1, 'itemId': id_map['ch1_two_sample_ab_2627'], 'label': 'Câu 1 · Kiểm định 2 mẫu độc lập so sánh trung bình cơ sở A và B'},
                {'order': 2, 'points': 2, 'chapter': 2, 'itemId': id_map['ch2_box12_2627_d2'], 'label': 'Câu 2 · Ngoại lai 1,5×IQR, PCA & biểu đồ hộp 12 số'},
                {'order': 3, 'points': 2, 'chapter': 3, 'itemId': id_map['py_ch3_elec_hist_2627'], 'label': 'Câu 3 · Code Python vẽ histogram điện năng 20 hộ (5 bins)'},
                {'order': 4, 'points': 2, 'chapter': 4, 'itemId': id_map['ch4_vehicles_225_2627'], 'label': 'Câu 4 · Confusion Matrix 3×3 (Ô tô/Xe máy/Xe đạp) & độ đo lớp Xe máy'},
                {'order': 5, 'points': 2, 'chapter': 6, 'itemId': id_map['ch6_cf_c_x_2627'], 'label': 'Câu 5 · User-User CF (công thức I_uv) dự đoán C cho sản phẩm X'},
            ],
        },
    ]

    payload = {
        'subjectId': 'khoa-hoc-du-lieu',
        'version': '2026.12.23-khdl-topics',
        'updatedAt': str(date.today()),
        'chapters': CHAPTERS,
        'topics': TOPICS,
        'items': all_items,
        'exams': exams,
        'sources': [
            {'id': 'nganhang', 'title': 'Ngân hàng bài tập Nhập môn Khoa học dữ liệu', 'path': 'content/khoa-hoc-du-lieu/Nganhang.docx'},
            {'id': 'textbook', 'title': 'Bài giảng Nhập môn Khoa học dữ liệu (PTIT)', 'path': 'BaiGiang_NhapMonKHDL.pdf (197 trang)'},
            {'id': 'slides', 'title': 'Bộ 6 slide bài giảng Chương 1–6 (EN)', 'path': '1_1_Introduction_EN.pdf .. 6_RecommendationSystems_EN.pdf'},
            {'id': 'sample-exam', 'title': 'Đề thi mẫu INT14150, Đề HK1/Kỳ hè 2025–2026 & Đề 1–2 năm 2026–2027', 'path': 'Đề thi mẫu, 2025-2026.pdf, De_KyHe2026.pdf, Đề 1 & Đề 2 2026-2027'},
            {'id': 'review-sheet', 'title': 'Nội dung & Bài tập ôn tập theo chương (INT14150)', 'path': 'Bài tập theo chương.pdf & Lý thuyết theo chương.pdf'},
        ],
        'coverage': {
            'total': len(all_items),
            'theoryCalc': len(tc_items),
            'python': len(py_items),
            'exams': len(exams),
        },
        'examStructure': {
            'durationMinutes': 90,
            'totalQuestions': 5,
            'pointsPerQuestion': 2,
            'note': 'Cấu trúc theo Đề thi mẫu INT14150 (90 phút, thi viết, 5 câu × 2 điểm = 10 điểm): Câu 1 Chương 1 (Xác suất/Thống kê), Câu 2 Chương 2 (Ngoại lai Boxplot/3s/PCA), Câu 3 Chương 3 (Code Python Matplotlib), Câu 4 Chương 4 (Đánh giá mô hình/Bag-of-words), Câu 5 Chương 6 (Hệ khuyến nghị User-User CF).',
        },
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(json.dumps({
        'status': 'ok',
        'output': OUT_JSON,
        'total': len(all_items),
        'theoryCalc': len(tc_items),
        'python': len(py_items),
        'exams': len(exams),
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
