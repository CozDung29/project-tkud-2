# Presentation Script & Speaker Notes

**Course:** Applied Statistics  
**Topic:** Nonparametric Statistical Tests for Paired Data: Wilcoxon Signed-Rank Test and McNemar's Test  
**Total Slides:** 22  
**Target Duration:** ~18 minutes (within the 15–20 minute target)

---

## Slide 1: Title Slide
- **Estimated Duration:** 0:30
- **What the slide contains:** Course title, project topic, subtitle covering Wilcoxon Signed-Rank Test & McNemar's Test, and scope (theory, math, from-scratch Python, 6 case studies).
- **Giải thích tiếng Việt:** Slide mở đầu giới thiệu chủ đề bài thuyết trình: các kiểm định phi tham số cho dữ liệu ghép cặp (Paired Data), tập trung vào hai kiểm định kinh điển là Wilcoxon Signed-Rank Test và McNemar's Test, kèm theo cài đặt Python từ đầu và 6 ví dụ thực tế.
- **Key English Terminology:** *Nonparametric statistical tests*, *Paired data*, *Wilcoxon Signed-Rank Test*, *McNemar's Test*.
- **Suggested Speaking Script:**
  > "Good morning, Professor and everyone. Today I am presenting on Nonparametric Statistical Tests for Paired Data, focusing on two foundational methods: the Wilcoxon Signed-Rank Test for continuous or ordinal differences, and McNemar's Test for paired binary data. Alongside the mathematical foundations, I will demonstrate a complete from-scratch Python implementation and six real-world case studies."
- **Potential Lecturer Q&A:**
  - *Q:* Why focus on paired data specifically?
  - *A:* Because ignoring within-pair correlation leads to incorrect standard errors and loss of statistical power.

---

## Slide 2: Introduction & Motivation
- **Estimated Duration:** 0:45
- **What the slide contains:** Why paired data arises (Before/After, matched pairs), limitations of parametric tests, why nonparametric methods are needed, and project scope.
- **Giải thích tiếng Việt:** Trong thực tế (y học, giáo dục, kinh doanh), ta thường đo cùng một đối tượng ở hai thời điểm Trước–Sau. Do các quan sát phụ thuộc nhau và thường không tuân theo phân phối chuẩn (hoặc cỡ mẫu nhỏ, dữ liệu thứ bậc/nhị phân), ta cần kiểm định phi tham số.
- **Key English Terminology:** *Within-pair correlation*, *Distribution-free*, *Normality assumption*, *Outliers*.
- **Suggested Speaking Script:**
  > "In many applied studies—such as evaluating a medical treatment or a training course—we measure the exact same subjects before and after an intervention. Because each pair shares the same subject baseline, the observations are correlated. When differences are skewed, sample sizes are small, or outcomes are binary, parametric tests like the paired t-test are inappropriate, and nonparametric tests become essential."
- **Potential Lecturer Q&A:**
  - *Q:* Does "nonparametric" mean there are no assumptions at all?
  - *A:* No. It means we do not assume a specific parametric family like the normal distribution, though we still have structural assumptions such as independence between pairs and symmetry of differences for Wilcoxon.

---

## Slide 3: Paired vs. Independent Observations
- **Estimated Duration:** 0:45
- **What the slide contains:** Comparison table of Paired vs. Independent samples across sampling structure, covariance, tests for continuous/binary data, and risks of misuse.
- **Giải thích tiếng Việt:** So sánh trực diện giữa mẫu ghép cặp và mẫu độc lập. Sai lầm phổ biến là dùng kiểm định độc lập (như Mann-Whitney U hay Chi-square độc lập) cho dữ liệu ghép cặp, làm mất thông tin ghép cặp và sai lệch kết quả.
- **Key English Terminology:** *Dependent samples*, *Independent samples*, *Matched pairs*, *Within-pair covariance*.
- **Suggested Speaking Script:**
  > "This table highlights the critical distinction between paired and independent designs. In paired data, observations within each pair have non-zero covariance. Treating paired data as independent wastes the variance reduction from pairing, while treating independent data as paired is mathematically undefined."
- **Potential Lecturer Q&A:**
  - *Q:* Can we use the paired t-test on binary 0/1 data?
  - *A:* Not ideally for small samples; McNemar's test is the exact, standard method for paired binary outcomes.

---

## Slide 4: Landscape of Nonparametric Tests
- **Estimated Duration:** 0:40
- **What the slide contains:** Taxonomy matrix mapping measurement scale (Binary vs. Ordinal/Continuous) and design (2 paired, k>=3 paired, 2 independent, k>=3 independent).
- **Giải thích tiếng Việt:** Bức tranh tổng quan giúp sinh viên chọn đúng kiểm định dựa trên hai câu hỏi: (1) Thang đo dữ liệu là gì? (2) Dữ liệu ghép cặp hay độc lập, mấy nhóm?
- **Key English Terminology:** *Measurement scale*, *Binary/Nominal*, *Ordinal/Continuous*, *Marginal homogeneity*.
- **Suggested Speaking Script:**
  > "To place our two tests in context, this taxonomy maps nonparametric methods by data scale and study design. For two paired conditions, continuous or ordinal data lead to the Wilcoxon Signed-Rank Test, whereas binary data lead to McNemar's Test."
- **Potential Lecturer Q&A:**
  - *Q:* What if we have 3 or more paired binary measurements?
  - *A:* Then we generalize McNemar's test to Cochran's Q test.

---

## Slide 5: Part A — Wilcoxon Signed-Rank Test: Definition & Purpose
- **Estimated Duration:** 0:45
- **What the slide contains:** Definition (Wilcoxon, 1945), why it is nonparametric (rank-based, outlier-resistant), and when to use it.
- **Giải thích tiếng Việt:** Wilcoxon Signed-Rank (1945) kiểm tra xem phân phối của hiệu số ghép cặp có đối xứng quanh 0 hay không. Nó dùng cả dấu (+/−) và độ lớn (thứ hạng của |d_i|), nên mạnh hơn Sign Test.
- **Key English Terminology:** *Signed-rank*, *Rank transformation*, *Statistical power*, *Location shift*.
- **Suggested Speaking Script:**
  > "Moving to Part A: the Wilcoxon Signed-Rank Test, introduced by Frank Wilcoxon in 1945. It tests whether the distribution of paired differences is symmetric around zero. Unlike a simple sign test, it incorporates both the direction and the relative magnitude of each difference via ranks, making it robust to outliers while retaining high statistical power."
- **Potential Lecturer Q&A:**
  - *Q:* Why is it more resistant to outliers than the paired t-test?
  - *A:* An extreme outlier only receives the maximum rank n_r rather than inflating the sample mean and variance quadratically.

---

## Slide 6: Wilcoxon Assumptions & Hypotheses
- **Estimated Duration:** 0:50
- **What the slide contains:** Assumptions (paired independence, ordinal differences, symmetry around median under H0), limitations, two-sided/one-sided hypotheses, and zero/tie conventions.
- **Giải thích tiếng Việt:** Nhấn mạnh giả định quan trọng thường bị bỏ qua: hiệu số d_i phải đối xứng quanh trung vị. Nếu hiệu số lệch quá mạnh, Wilcoxon kiểm định tính đối xứng chứ không thuần túy là trung vị. Quy ước trong bài: d_i = After - Before, loại bỏ d_i = 0, và chia trung bình hạng cho các giá trị trùng nhau (ties).
- **Key English Terminology:** *Symmetry assumption*, *Zero differences*, *Tied ranks*, *Average rank*.
- **Suggested Speaking Script:**
  > "A crucial theoretical point is the symmetry assumption: under the null hypothesis, the differences D_i are assumed to be symmetric about zero. If differences are heavily skewed, Wilcoxon actually tests symmetry rather than purely the median. In our implementation, we define d_i = After - Before, exclude zero differences per standard Wilcoxon convention, and assign average ranks to ties."
- **Potential Lecturer Q&A:**
  - *Q:* Is there another way to handle zero differences?
  - *A:* Yes, Pratt's method (1959) includes zeros in the ranking before dropping them, whereas Wilcoxon's original method excludes zeros upfront. Both are valid if documented; we use the standard zero-exclusion convention.

---

## Slide 7: Wilcoxon Mathematical Foundation
- **Estimated Duration:** 1:00
- **What the slide contains:** Formulas for W+, W-, W = min(W+, W-), exact permutation distribution (2^n_r), and normal approximation with tie-corrected variance.
- **Giải thích tiếng Việt:** Trình bày công thức W+, W-, thống kê kiểm định W = min(W+, W-). Với mẫu nhỏ (n_r <= 25), tính p-value chính xác bằng quy hoạch động trên 2^n_r tổ hợp dấu. Với mẫu lớn, dùng xấp xỉ chuẩn Z với phương sai đã hiệu chỉnh cho ties: trừ đi sum(t_j^3 - t_j) / 48.
- **Key English Terminology:** *Positive rank sum (W+)*, *Negative rank sum (W-)*, *Exact permutation p-value*, *Tie-corrected variance*.
- **Suggested Speaking Script:**
  > "Mathematically, we sum the ranks of positive differences to get W+ and negative differences to get W-. Their sum always equals n_r(n_r + 1)/2, and our two-sided statistic is W = min(W+, W-). For n_r up to 25, we compute the exact two-sided p-value using dynamic programming over all 2^n_r equally likely sign assignments. For larger samples, we use the normal approximation with the exact tie-correction term sum(t_j^3 - t_j)/48 subtracted from the variance."
- **Potential Lecturer Q&A:**
  - *Q:* Why does tie correction reduce the variance?
  - *A:* Averaging tied ranks compresses the spread of possible rank sums, reducing variance under H0.

---

## Slide 8: Wilcoxon Step-by-Step Algorithm
- **Estimated Duration:** 0:40
- **What the slide contains:** 6-step visual workflow from computing d_i to making the reject/fail-to-reject decision.
- **Giải thích tiếng Việt:** Tóm tắt thuật toán 6 bước rõ ràng giúp người nghe dễ hình dung quy trình tính tay lẫn lập trình.
- **Key English Terminology:** *Absolute difference*, *Dynamic programming*, *Normal approximation*, *Significance level (alpha)*.
- **Suggested Speaking Script:**
  > "Here is the six-step algorithm we implemented from scratch: compute paired differences, drop zeros, rank absolute differences with average tie-breaking, accumulate W+ and W-, compute exact or normal p-values, and compare against alpha = 0.05."
- **Potential Lecturer Q&A:**
  - *Q:* What happens if all paired differences are zero?
  - *A:* n_r = 0, so our code safely returns W = 0, p = 1.0, and fails to reject H0 without division by zero.

---

## Slide 9: Wilcoxon vs. Other Statistical Tests
- **Estimated Duration:** 0:50
- **What the slide contains:** Comparison table against Paired t-test, Sign Test, Mann-Whitney U, Kruskal-Wallis, and Friedman Test.
- **Giải thích tiếng Việt:** Giải thích tại sao Wilcoxon vượt trội hơn Sign Test (tận dụng độ lớn), không bị thay thế bởi Mann-Whitney U (vì Mann-Whitney cho mẫu độc lập), và khác Kruskal-Wallis/Friedman (cho >= 3 nhóm).
- **Key English Terminology:** *Sign Test*, *Mann-Whitney U Test*, *Kruskal-Wallis Test*, *Friedman Test*.
- **Suggested Speaking Script:**
  > "Comparing Wilcoxon with related tests: the paired t-test requires normality; the Sign Test ignores magnitude and loses power; Mann-Whitney U and Kruskal-Wallis are for independent groups; and Friedman is for three or more paired conditions. Wilcoxon Signed-Rank is the exact right tool for two paired non-normal samples."
- **Potential Lecturer Q&A:**
  - *Q:* When would you still prefer the Sign Test over Wilcoxon?
  - *A:* When the distribution of differences is severely asymmetric, or when data are purely dichotomous/directional without meaningful difference magnitudes.

---

## Slide 10: Wilcoxon Example 1 — Student Exam Scores
- **Estimated Duration:** 0:50
- **What the slide contains:** Problem, H0/H1, n=12 (1 zero, tie groups [3,2,4]), W+=65, W-=1, W=1, exact p=0.001953, Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 1: Điểm thi của 12 sinh viên trước và sau khóa học. Có 1 cặp bằng nhau (loại bỏ, còn n_r = 11) và nhiều cặp trùng độ lớn. W = 1.0, p = 0.001953 < 0.05 -> Bác bỏ H0: khóa học cải thiện điểm rõ rệt.
- **Key English Terminology:** *Zero exclusion*, *Tied absolute differences*, *Statistically significant*.
- **Suggested Speaking Script:**
  > "In Example 1, 12 students took an exam before and after a 4-week workshop. One student had zero change and is excluded, leaving n_r = 11 with three tie groups. Only one student scored lower after the course, giving W- = 1 and W+ = 65. The exact p-value is 0.001953, well below 0.05, so we reject H0 and conclude the training significantly improved scores."
- **Potential Lecturer Q&A:**
  - *Q:* Notice normal p = 0.004151 vs exact p = 0.001953. Why the difference?
  - *A:* With n_r = 11, the discrete exact distribution is slightly different from the continuous normal curve; exact inference is preferred here.

---

## Slide 11: Wilcoxon Example 2 — Patients' Systolic Blood Pressure
- **Estimated Duration:** 0:45
- **What the slide contains:** Clinical study n=15, 1 zero, n_r=14, W+=1, W-=104, W=1, exact p=0.000244, Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 2: Huyết áp tâm thu của 15 bệnh nhân trước và sau điều trị. Hầu hết đều giảm mạnh, chỉ 1 bệnh nhân tăng nhẹ (+2) và 1 giữ nguyên (0). W = 1, p = 0.000244 -> Bác bỏ H0.
- **Key English Terminology:** *Systolic blood pressure*, *Clinical pilot study*, *Paired reduction*.
- **Suggested Speaking Script:**
  > "Example 2 examines systolic blood pressure in 15 hypertensive patients after 8 weeks of treatment. One patient had zero change, leaving n_r = 14. Almost every patient experienced a drop in blood pressure, yielding W = 1.0 and an exact p-value of 0.000244. We reject H0: the medication significantly reduced systolic blood pressure."
- **Potential Lecturer Q&A:**
  - *Q:* Why not use a one-sided test here?
  - *A:* A two-sided test is more conservative because it also guards against unexpected increases in blood pressure.

---

## Slide 12: Wilcoxon Example 3 — Employee Task Completion Times
- **Estimated Duration:** 0:45
- **What the slide contains:** IT workflow n=14, n_r=14, W+=45, W-=60, W=45, exact p=0.672729, Fail to Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 3 (kết quả KHÔNG có ý nghĩa thống kê): Thời gian hoàn thành tác vụ của 14 nhân viên sau tối ưu phần mềm. Người nhanh hơn, người chậm hơn khá cân bằng (W+ = 45, W- = 60), p = 0.6727 -> Không bác bỏ H0.
- **Key English Terminology:** *Insignificant result*, *Fail to reject H0*, *Balanced rank sums*.
- **Suggested Speaking Script:**
  > "Example 3 demonstrates a non-significant outcome. Fourteen employees completed a workflow before and after a minor UI tweak. Some improved while others slowed down, resulting in balanced rank sums W+ = 45 and W- = 60. The exact p-value is 0.6727, far above 0.05, so we fail to reject H0."
- **Potential Lecturer Q&A:**
  - *Q:* Does failing to reject H0 prove the UI tweak had zero effect?
  - *A:* No, it means we lack sufficient statistical evidence at alpha = 0.05 to conclude there is a systematic effect.

---

## Slide 13: Part B — McNemar's Test: Definition & Purpose
- **Estimated Duration:** 0:45
- **What the slide contains:** Definition (McNemar, 1947), why it is nonparametric (categorical counts, binomial exactness), and when to use it.
- **Giải thích tiếng Việt:** Chuyển sang Phần B: McNemar's Test (1947) dùng cho dữ liệu nhị phân ghép cặp (Có/Không, Đạt/Trượt, Bệnh/Không bệnh) trên cùng đối tượng. Kiểm tra tính đồng nhất biên (marginal homogeneity).
- **Key English Terminology:** *Dichotomous/Binary data*, *2x2 contingency table*, *Marginal homogeneity*.
- **Suggested Speaking Script:**
  > "Now let's turn to Part B: McNemar's Test, introduced by Quinn McNemar in 1947. It is designed for paired binary outcomes—such as Pass/Fail or Positive/Negative—measured on the same subjects. It is nonparametric because it operates purely on cell counts and uses an exact binomial distribution rather than continuous parameters."
- **Potential Lecturer Q&A:**
  - *Q:* Where is McNemar's test used in machine learning?
  - *A:* Comparing the error rates of two classifiers evaluated on the exact same test dataset.

---

## Slide 14: McNemar Assumptions & Hypotheses
- **Estimated Duration:** 0:50
- **What the slide contains:** Assumptions, limitations, H0 (p_b = p_c), and algebraic proof of why only discordant pairs (b, c) matter.
- **Giải thích tiếng Việt:** Giải thích ngắn gọn nhưng rất thuyết phục vì sao chỉ cặp bất đồng (discordant pairs b và c) mới đóng góp vào kiểm định: hiệu hai xác suất biên là (p_a + p_b) - (p_a + p_c) = p_b - p_c, nên p_a và p_d tự triệt tiêu!
- **Key English Terminology:** *Concordant pairs (a, d)*, *Discordant pairs (b, c)*, *Marginal probability*.
- **Suggested Speaking Script:**
  > "Why does McNemar's test only use the off-diagonal cells b and c? Notice the algebra: the marginal probability before is p_a + p_b, and after is p_a + p_c. Their difference simplifies to p_b - p_c; the concordant cell p_a cancels out completely. Thus, only discordant pairs carry information about marginal change."
- **Potential Lecturer Q&A:**
  - *Q:* What if concordant cells a and d are very large?
  - *A:* They tell us many subjects did not change, which is useful for descriptive context, but they do not affect the test of marginal difference.

---

## Slide 15: McNemar Mathematical Foundation
- **Estimated Duration:** 1:00
- **What the slide contains:** 2x2 table layout, exact binomial formula b ~ Binomial(b+c, 0.5), uncorrected chi2, and Edwards' continuity-corrected chi2.
- **Giải thích tiếng Việt:** Trình bày 3 công thức cốt lõi: (1) Exact Binomial khi b+c < 25; (2) Chi-square không hiệu chỉnh (b-c)^2 / (b+c); (3) Chi-square hiệu chỉnh liên tục Edwards (|b-c|-1)^2 / (b+c) để xấp xỉ tốt hơn phân phối nhị thức rời rạc.
- **Key English Terminology:** *Exact binomial test*, *Edwards' continuity correction*, *Chi-square distribution (df=1)*.
- **Suggested Speaking Script:**
  > "Here are the mathematical formulas. When the total discordant count b + c is small—below 25—we use the exact binomial test where b follows Binomial(b + c, 0.5) under H0. For larger discordant counts, we use the chi-square approximation with 1 degree of freedom, either uncorrected or with Edwards' continuity correction, which subtracts 1 from |b - c| to align the discrete binomial with the continuous chi-square curve."
- **Potential Lecturer Q&A:**
  - *Q:* Is Edwards' continuity correction always better?
  - *A:* It closely approximates the exact binomial p-value and avoids anti-conservative Type I error, though some authors prefer the uncorrected statistic or simply using the exact binomial test directly since computers make it fast.

---

## Slide 16: McNemar Algorithm & Edge Cases
- **Estimated Duration:** 0:35
- **What the slide contains:** 4-step workflow and explicit guard for b + c = 0 (division by zero prevention).
- **Giải thích tiếng Việt:** Quy trình 4 bước và xử lý trường hợp biên b + c = 0 (không có cặp bất đồng nào) để tránh lỗi chia cho 0, trả về p = 1.0.
- **Key English Terminology:** *Edge case*, *Division-by-zero guard*, *Asymptotic inference*.
- **Suggested Speaking Script:**
  > "Our implementation follows four clean steps: construct the 2x2 table, count discordant pairs, guard against the edge case b + c = 0 by returning p = 1.0, and select exact binomial when b + c < 25 or continuity-corrected chi-square otherwise."
- **Potential Lecturer Q&A:**
  - *Q:* Why compute both exact and asymptotic p-values in the output?
  - *A:* Reporting both allows full transparency and lets researchers compare the exact and approximate inference side by side.

---

## Slide 17: McNemar vs. Other Categorical Tests
- **Estimated Duration:** 0:50
- **What the slide contains:** Comparison with Pearson Chi-Square of Independence, Fisher's Exact Test, Cochran's Q, and Cohen's Kappa.
- **Giải thích tiếng Việt:** Nhấn mạnh sự khác biệt kinh điển: Chi-square độc lập kiểm tra xem Before có liên hệ với After không (thường luôn có!), chứ KHÔNG kiểm tra xem tỷ lệ có thay đổi sau can thiệp hay không.
- **Key English Terminology:** *Chi-square Test of Independence*, *Fisher's Exact Test*, *Cochran's Q*, *Cohen's Kappa*.
- **Suggested Speaking Script:**
  > "A common mistake is applying Pearson's Chi-Square Test of Independence to a paired 2x2 table. That tests whether Before and After are independent—which is almost always false because it's the same person! McNemar's Test specifically tests whether the marginal proportions changed."
- **Potential Lecturer Q&A:**
  - *Q:* How does Cohen's Kappa differ from McNemar's test?
  - *A:* Kappa measures overall agreement (concordant cells), whereas McNemar measures systematic bias or shift (discordant cells).

---

## Slide 18: McNemar Example 1 — Patients' Disease Status
- **Estimated Duration:** 0:45
- **What the slide contains:** Clinical study n=40 (a=12, b=12, c=2, d=14), b+c=14 < 25 -> Exact Binomial p=0.012939, Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 1: Tình trạng bệnh của 40 bệnh nhân trước và sau điều trị. b + c = 14 < 25 nên dùng Exact Binomial: 12 người khỏi (Pos->Neg) so với chỉ 2 người nặng thêm (Neg->Pos). p = 0.012939 < 0.05 -> Bác bỏ H0.
- **Key English Terminology:** *Exact binomial p-value*, *Prevalence reduction*, *Small discordant count*.
- **Suggested Speaking Script:**
  > "In McNemar Example 1, 40 patients were assessed before and after therapy. Twelve patients cleared the disease while only 2 worsened, giving b + c = 14 discordant pairs. Because 14 is under 25, we use the exact binomial test, obtaining p = 0.012939. We reject H0: the treatment significantly reduced disease prevalence."
- **Potential Lecturer Q&A:**
  - *Q:* What would the uncorrected chi-square p-value have been?
  - *A:* 0.0075, which is slightly anti-conservative compared to the exact 0.0129; Edwards' corrected chi-square gives 0.0162, much closer to exact.

---

## Slide 19: McNemar Example 2 — Students Passing/Failing Exam
- **Estimated Duration:** 0:45
- **What the slide contains:** Academic prep n=80 (a=30, b=6, c=26, d=18), b+c=32 >= 25 -> chi2_cc=11.2812, p=0.000783, Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 2: Kết quả Đạt/Trượt của 80 sinh viên trước và sau khóa ôn tập. b + c = 32 >= 25 nên dùng Chi-square hiệu chỉnh liên tục: 26 bạn từ Trượt lên Đạt, chỉ 6 bạn từ Đạt xuống Trượt. p = 0.000783 < 0.05 -> Bác bỏ H0.
- **Key English Terminology:** *Pass rate*, *Continuity-corrected chi-square*, *Large-sample approximation*.
- **Suggested Speaking Script:**
  > "Example 2 evaluates 80 students before and after a prep course. Twenty-six students moved from Fail to Pass while 6 moved from Pass to Fail, giving 32 discordant pairs. Using Edwards' continuity-corrected chi-square, we get chi2_cc = 11.28 and p = 0.000783, strongly rejecting H0."
- **Potential Lecturer Q&A:**
  - *Q:* Does the exact binomial p-value agree here?
  - *A:* Yes, exact binomial gives p = 0.000537, leading to the exact same conclusion.

---

## Slide 20: McNemar Example 3 — Customers Purchasing Before/After Campaign
- **Estimated Duration:** 0:45
- **What the slide contains:** Marketing campaign n=120 (a=25, b=17, c=23, d=55), b+c=40, chi2_cc=0.6250, p=0.429195, Fail to Reject H0, plus chart.
- **Giải thích tiếng Việt:** Ví dụ 3 (KHÔNG có ý nghĩa thống kê): Hành vi mua hàng của 120 khách hàng trước và sau chiến dịch email. Có 23 người mới mua nhưng cũng có 17 người ngừng mua, chênh lệch ròng không đủ lớn (p = 0.4292 >= 0.05) -> Không bác bỏ H0.
- **Key English Terminology:** *Marketing campaign*, *Net shift*, *Fail to reject H0*.
- **Suggested Speaking Script:**
  > "Example 3 shows a non-significant result in a marketing campaign with 120 customers. Although 23 non-buyers started purchasing, 17 prior buyers stopped. With 40 discordant pairs, chi2_cc is only 0.625 and p = 0.4292. We fail to reject H0: the campaign did not significantly alter the overall purchase rate."
- **Potential Lecturer Q&A:**
  - *Q:* What is the business takeaway from this result?
  - *A:* The campaign may have churned or failed to retain existing buyers while attracting new ones, resulting in no net lift.

---

## Slide 21: Python Implementation & Validation
- **Estimated Duration:** 0:55
- **What the slide contains:** Modular project structure, adherence to from-scratch restriction (no scipy.stats.wilcoxon / statsmodels.mcnemar / binomtest), summary table of all 6 runs, and 14/14 passing pytest tests.
- **Giải thích tiếng Việt:** Giới thiệu cấu trúc code Python sạch sẽ, viết từ đầu 100% không dùng hàm kiểm định có sẵn, và kết quả chạy thực tế cả 6 ví dụ cùng 14 unit test đều PASSED.
- **Key English Terminology:** *From-scratch implementation*, *Unit testing (pytest)*, *Reproducibility*.
- **Suggested Speaking Script:**
  > "All calculations were implemented from scratch in modular Python—using only standard math functions like erf, erfc, and combinatorics, without calling any built-in hypothesis test functions. The summary table shows all six live demonstrations, and our 14 automated pytest unit tests verify ranking, ties, zeros, exact p-values, and edge cases."
- **Potential Lecturer Q&A:**
  - *Q:* How did you compute the chi-square p-value without SciPy?
  - *A:* Since a chi-square random variable with 1 degree of freedom equals Z^2 for a standard normal Z, P(chi2_1 >= x) equals erfc(sqrt(x / 2)), which is exact in Python's math module.

---

## Slide 22: Conclusion & Academic References
- **Estimated Duration:** 0:40
- **What the slide contains:** Summary of key takeaways and 6 peer-reviewed/textbook references (Wilcoxon 1945, McNemar 1947, Edwards 1948, Hollander et al., Agresti, Conover).
- **Giải thích tiếng Việt:** Tổng kết lại vai trò của hai kiểm định, tầm quan trọng của suy diễn chính xác với mẫu nhỏ, và danh mục tài liệu tham khảo chuẩn học thuật.
- **Key English Terminology:** *Exact vs. asymptotic inference*, *Academic integrity*, *Peer-reviewed literature*.
- **Suggested Speaking Script:**
  > "In conclusion, matching the statistical test to both the pairing structure and the measurement scale is fundamental in applied statistics. Wilcoxon Signed-Rank and McNemar's Test provide rigorous, distribution-free inference for paired continuous/ordinal and paired binary data respectively. Thank you for listening—I welcome your questions."
- **Potential Lecturer Q&A:**
  - *Q:* If you had to summarize the decision rule between these two tests in one sentence?
  - *A:* For paired data, use Wilcoxon Signed-Rank when differences have meaningful order or magnitude, and use McNemar's Test when outcomes are binary categories.
