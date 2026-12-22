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


def assign_sequential(raw_items, area: str):
    prefix = 'tc' if area == 'theory-calc' else 'py'
    counters = {}
    out = []
    key_to_id = {}
    for raw in raw_items:
        ch = raw['chapter']
        counters[ch] = counters.get(ch, 0) + 1
        seq = counters[ch]
        item_id = f'{prefix}-c{ch}-{seq:02d}'
        code = f'{ch}.{seq}'
        key_to_id[raw['key']] = item_id
        out.append({
            'id': item_id,
            'revision': 1,
            'code': code,
            'area': area,
            'chapter': ch,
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
        'version': '2026.12.22-khdl-3',
        'updatedAt': str(date.today()),
        'chapters': CHAPTERS,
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
