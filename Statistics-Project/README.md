# Kiểm Định Thống Kê Phi Tham Số Cho Dữ Liệu Ghép Cặp: Wilcoxon Signed-Rank Test & McNemar's Test

Đồ án môn học **Thống kê Ứng dụng (Applied Statistics)** cài đặt hoàn toàn từ đầu (from scratch) bằng Python hai kiểm định phi tham số kinh điển cho dữ liệu ghép cặp, kèm theo 6 bộ dữ liệu ví dụ thực tế, bộ kiểm thử tự động (`pytest`), slide thuyết trình 22 trang và kịch bản thuyết trình chi tiết.

---

## 1. Tổng Quan & Quy Định Cài Đặt

Dự án trình bày đầy đủ cơ sở lý thuyết, công thức toán học và cài đặt thuật toán cho hai kiểm định dùng trên **dữ liệu ghép cặp (paired/dependent data)**:

1. **Phần A — Kiểm định Wilcoxon Signed-Rank (`Wilcoxon Signed-Rank Test`):** Dùng cho dữ liệu ghép cặp liên tục hoặc thứ bậc khi hiệu số không giả định tuân theo phân phối chuẩn.
2. **Phần B — Kiểm định McNemar (`McNemar's Test`):** Dùng cho dữ liệu ghép cặp nhị phân/định danh được tóm tắt trong bảng chéo $2 \times 2$.

### Quy Định Bắt Buộc (Cài Đặt Từ Đầu)
Theo yêu cầu của bài tập, mã nguồn **không sử dụng bất kỳ hàm kiểm định giả thuyết có sẵn nào** (`scipy.stats.wilcoxon`, `statsmodels.stats.contingency_tables.mcnemar`, `scipy.stats.binomtest`, v.v.). Toàn bộ các hàm tính xác suất phân phối chuẩn (`erf`/`erfc`), phân phối $\chi^2$ bậc tự do $1$ (thông qua $Z^2$), xác suất nhị thức chính xác, xếp hạng xử lý giá trị trùng (`average ties`), quy hoạch động tính $p$-value chính xác cho hoán vị dấu và các thống kê kiểm định đều được tự cài đặt từ thư viện chuẩn `math` của Python.

---

## 2. Cấu Trúc Thư Mục Dự Án

```text
Statistics-Project/
├── slides/
│   ├── charts/                  # Biểu đồ matplotlib cho cả 6 ví dụ
│   ├── build_presentation.py    # Script tạo biểu đồ & file presentation.pptx
│   └── presentation.pptx        # Slide thuyết trình PowerPoint (22 slides)
├── src/
│   ├── __init__.py
│   ├── statistical_utils.py     # Hàm xác suất (Normal, Chi2 df=1, Binomial) & xếp hạng ties
│   ├── wilcoxon.py              # Cài đặt Wilcoxon Signed-Rank Test từ đầu
│   ├── mcnemar.py               # Cài đặt McNemar's Test từ đầu
│   └── main.py                  # Chương trình chạy minh họa toàn bộ 6 ví dụ
├── examples/
│   ├── __init__.py
│   ├── wilcoxon_examples.py     # 3 bài toán thực tế cho Wilcoxon Signed-Rank Test
│   └── mcnemar_examples.py      # 3 bài toán thực tế cho McNemar's Test
├── tests/
│   ├── __init__.py
│   ├── test_wilcoxon.py         # Unit test tự động cho Wilcoxon
│   └── test_mcnemar.py          # Unit test tự động cho McNemar
├── presentation_script.md       # Kịch bản thuyết trình chi tiết (Anh - Việt) & Q&A
├── requirements.txt
└── README.md
```

---

## 3. Các Phương Pháp Thống Kê Đã Cài Đặt

### Phần A: Wilcoxon Signed-Rank Test (`src/wilcoxon.py`)
- **Tính hiệu số ghép cặp:** $d_i = \text{After}_i - \text{Before}_i$.
- **Loại bỏ hiệu số bằng 0:** Các cặp có $|d_i| \le 10^{-12}$ được loại bỏ theo quy ước chuẩn của Wilcoxon, còn lại $n_r$ cặp khác 0.
- **Xếp hạng và xử lý trùng lặp (Ties):** Xếp hạng $|d_i|$ từ $1 \dots n_r$; các giá trị bằng nhau nhận hạng trung bình (`average rank`).
- **Thống kê kiểm định:** $W^+ = \sum_{d_i > 0} R_i$, $W^- = \sum_{d_i < 0} R_i$, và $W = \min(W^+, W^-)$.
- **Tính $p$-value chính xác ($n_r \le 25$):** Sử dụng quy hoạch động trên toàn bộ $2^{n_r}$ cấu hình dấu (chính xác ngay cả khi có ties).
- **Xấp xỉ chuẩn cho mẫu lớn:** Dùng kỳ vọng $\mu_W = \frac{n_r(n_r+1)}{4}$ và phương sai có hiệu chỉnh ties:
  $$\sigma_W^2 = \frac{n_r(n_r+1)(2n_r+1)}{24} - \frac{\sum (t_j^3 - t_j)}{48}$$

### Phần B: McNemar's Test (`src/mcnemar.py`)
- **Bảng chéo $2 \times 2$:** Các ô đồng thuận (concordant) $a\ (1 \to 1), d\ (0 \to 0)$ và các ô bất đồng (discordant) $b\ (1 \to 0), c\ (0 \to 1)$.
- **Kiểm định nhị thức chính xác ($b + c < 25$):** Dưới $H_0$, $b \sim \text{Binomial}(b + c, 0.5)$.
- **Kiểm định $\chi^2$ tiệm cận (không hiệu chỉnh):** $\chi^2 = \frac{(b - c)^2}{b + c}$ với $df = 1$.
- **Kiểm định $\chi^2$ tiệm cận (hiệu chỉnh liên tục Edwards):** $\chi^2_{\text{cc}} = \frac{\max(0, |b - c| - 1)^2}{b + c}$ với $df = 1$.
- **Xử lý trường hợp biên:** Khi $b + c = 0$, hàm trả về $\chi^2 = 0$, $p = 1.0$ và không bác bỏ $H_0$ (tránh lỗi chia cho 0).

---

## 4. Hướng Dẫn Cài Đặt & Chạy Chương Trình

### Yêu cầu môi trường
- Python 3.11 trở lên.
- Các thư viện trong `requirements.txt`: `numpy`, `pandas`, `matplotlib`, `python-pptx`, `pytest`.

### Bước 1: Cài đặt thư viện
```bash
cd Statistics-Project
pip install -r requirements.txt
```

### Bước 2: Chạy minh họa 6 ví dụ thực tế
```bash
python -m src.main
```

### Bước 3: Chạy bộ kiểm thử tự động (Unit Tests)
```bash
python -m pytest -v
```

### Bước 4: Tạo lại biểu đồ và file PowerPoint (nếu cần)
```bash
python slides/build_presentation.py
```

---

## 5. Kết Quả Chạy Thực Tế (Đã Kiểm Chứng)

### Tóm tắt kết quả 6 ví dụ ($\alpha = 0.05$)

| Bài toán minh họa | Phương pháp áp dụng | Thống kê kiểm định | $p$-value | Kết luận |
| :--- | :--- | :--- | :--- | :--- |
| **Wilcoxon 1:** Điểm thi trước/sau khóa học ($n=12, n_r=11$) | Hoán vị chính xác (Exact DP) | $W = 1.00$ ($W^+=65, W^-=1$) | `0.001953` | **Bác bỏ $H_0$** |
| **Wilcoxon 2:** Huyết áp tâm thu trước/sau điều trị ($n=15, n_r=14$) | Hoán vị chính xác (Exact DP) | $W = 1.00$ ($W^+=1, W^-=104$) | `0.000244` | **Bác bỏ $H_0$** |
| **Wilcoxon 3:** Thời gian hoàn thành tác vụ ($n=14, n_r=14$) | Hoán vị chính xác (Exact DP) | $W = 45.00$ ($W^+=45, W^-=60$) | `0.672729` | **Không bác bỏ $H_0$** |
| **McNemar 1:** Tình trạng bệnh nhân ($n=40, b+c=14$) | Nhị thức chính xác | $b = 12, c = 2$ | `0.012939` | **Bác bỏ $H_0$** |
| **McNemar 2:** Sinh viên Đạt/Trượt ($n=80, b+c=32$) | $\chi^2$ hiệu chỉnh Edwards | $\chi^2_{\text{cc}} = 11.2812$ | `0.000783` | **Bác bỏ $H_0$** |
| **McNemar 3:** Khách hàng mua hàng ($n=120, b+c=40$) | $\chi^2$ hiệu chỉnh Edwards | $\chi^2_{\text{cc}} = 0.6250$ | `0.429195` | **Không bác bỏ $H_0$** |

### Kết quả chạy `python -m pytest -v`
```text
============================= test session starts =============================
collected 14 items

tests/test_mcnemar.py::TestMcNemar::test_asymptotic_and_continuity_correction PASSED [  7%]
tests/test_mcnemar.py::TestMcNemar::test_build_contingency_table PASSED  [ 14%]
tests/test_mcnemar.py::TestMcNemar::test_equal_discordant_pairs_edge_case PASSED [ 21%]
tests/test_mcnemar.py::TestMcNemar::test_exact_binomial_manual_verification PASSED [ 28%]
tests/test_mcnemar.py::TestMcNemar::test_invalid_inputs_raise PASSED     [ 35%]
tests/test_mcnemar.py::TestMcNemar::test_three_examples_decisions PASSED [ 42%]
tests/test_mcnemar.py::TestMcNemar::test_zero_discordant_pairs_edge_case PASSED [ 50%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_all_zero_differences_edge_case PASSED [ 57%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_exact_no_ties_manual_verification PASSED [ 64%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_invalid_inputs_raise PASSED [ 71%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_ranking_with_ties PASSED [ 78%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_three_examples_decisions PASSED [ 85%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_tie_corrected_variance_and_large_sample_approx PASSED [ 92%]
tests/test_wilcoxon.py::TestWilcoxonSignedRank::test_zero_differences_excluded PASSED [100%]

============================= 14 passed in 0.08s ==============================
```

---

## 6. Tài Liệu Tham Khảo Học Thuật

1. Wilcoxon, F. (1945). Individual comparisons by ranking methods. *Biometrics Bulletin*, 1(6), 80–83.
2. McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages. *Psychometrika*, 12(2), 153–157.
3. Edwards, A. L. (1948). Note on the "correction for continuity" in testing the significance of the difference between correlated proportions. *Psychometrika*, 13(3), 185–187.
4. Hollander, M., Wolfe, D. A., & Chicken, E. (2014). *Nonparametric Statistical Methods* (3rd ed.). Wiley.
5. Agresti, A. (2013). *Categorical Data Analysis* (3rd ed.). Wiley.
6. Conover, W. J. (1999). *Practical Nonparametric Statistics* (3rd ed.). Wiley.
