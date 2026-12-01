# Tóm Tắt Lý Thuyết Trọng Tâm: Kiểm Định Phi Tham Số Cho Dữ Liệu Ghép Cặp

Tài liệu này tổng hợp toàn bộ **lý thuyết thống kê cốt lõi**, **công thức toán học**, **giả định**, **quy trình thực hiện** và **so sánh các kiểm định** cho đồ án môn **Thống Kê Ứng Dụng**: **Wilcoxon Signed-Rank Test** và **McNemar's Test**.

> Để xem hướng dẫn cài đặt, cấu trúc mã nguồn và cách chạy demo/test, xem [Statistics-Project/README.md](file:///d:/project-tkud-2/Statistics-Project/README.md).

---

## 1. Dữ Liệu Ghép Cặp (Paired Data) vs. Dữ Liệu Độc Lập (Independent Data)

| Tiêu chí | Dữ liệu ghép cặp (Paired / Dependent) | Dữ liệu độc lập (Independent) |
| :--- | :--- | :--- |
| **Cấu trúc mẫu** | Cùng một đối tượng được đo 2 lần (Trước – Sau) hoặc các cặp được ghép tương đồng (1:1 matched pairs). | Hai nhóm đối tượng hoàn toàn tách biệt, không liên quan nhau. |
| **Tương quan** | Các quan sát trong cùng một cặp có tương quan: $\text{Cov}(X_i, Y_i) \neq 0$. | Các quan sát giữa hai nhóm độc lập: $\text{Cov}(X_i, Y_j) = 0$. |
| **Kiểm định liên tục / thứ bậc** | Paired $t$-test (tham số) / **Wilcoxon Signed-Rank Test** (phi tham số). | Independent $t$-test (tham số) / Mann–Whitney $U$ Test (phi tham số). |
| **Kiểm định nhị phân** | **McNemar's Test**. | Chi-Square Test of Independence / Fisher's Exact Test. |
| **Hậu quả dùng sai** | Dùng kiểm định độc lập cho dữ liệu ghép cặp làm mất lợi thế giảm phương sai theo cặp và sai lệch sai số chuẩn. | Dùng kiểm định ghép cặp cho hai nhóm độc lập là sai về mặt toán học vì không có cặp tương ứng. |

---

## 2. Phần A: Kiểm Định Wilcoxon Signed-Rank (Wilcoxon, 1945)

### 2.1. Định nghĩa & Lý do là kiểm định phi tham số
- **Mục đích:** Kiểm tra xem phân phối hiệu số ghép cặp $D_i = Y_i - X_i$ (Sau $-$ Trước) có đối xứng quanh $0$ (hay trung vị hiệu số $M_d = 0$) hay không.
- **Tại sao là phi tham số?** Thuật toán thay thế giá trị hiệu số thô bằng **thứ hạng (ranks)** của trị tuyệt đối $|D_i|$. Do đó:
  - Không yêu cầu hiệu số tuân theo phân phối chuẩn (Normal distribution).
  - Ít bị ảnh hưởng bởi giá trị ngoại lai (outliers), vì ngoại lai lớn nhất cũng chỉ nhận hạng tối đa là $n_r$.
  - Sử dụng được cho cả **dấu ($+ / -$)** lẫn **độ lớn tương đối** (mạnh hơn Sign Test).

### 2.2. Giả định & Giới hạn
1. **Các cặp độc lập nhau:** Các cặp $(X_i, Y_i)$ được lấy mẫu ngẫu nhiên và độc lập với nhau.
2. **Thang đo ít nhất là thứ bậc (Ordinal+):** Hiệu số $D_i$ có thể sắp xếp thứ tự lớn nhỏ một cách có ý nghĩa.
3. **Giả định đối xứng (Symmetry Assumption):** Dưới $H_0$, phân phối của $D_i$ phải **đối xứng quanh trung vị $M_d$**.
   - *Lưu ý học thuật quan trọng:* Nếu phân phối của $D_i$ bị lệch mạnh (skewed), Wilcoxon thực chất đang kiểm định tính đối xứng chứ không thuần túy là trung vị.
4. **Giới hạn:** Nếu có quá nhiều hiệu số bằng $0$ hoặc nhiều giá trị trùng hạng (ties), cỡ mẫu hiệu dụng $n_r$ giảm và lực kiểm định (power) giảm.

### 2.3. Giả thuyết thống kê (Kiểm định hai phía)
- $H_0: M_d = 0$ (phân phối hiệu số đối xứng quanh $0$, không có sự thay đổi có hệ thống).
- $H_1: M_d \neq 0$ (trung vị hiệu số khác $0$).

### 2.4. Công thức toán học & Quy trình xếp hạng
1. Tính hiệu số ghép cặp: $d_i = \text{After}_i - \text{Before}_i$ với $i = 1, \dots, n$.
2. **Xử lý hiệu số bằng $0$:** Theo quy ước chuẩn của Wilcoxon, loại bỏ tất cả $d_i = 0$, còn lại $n_r \le n$ hiệu số khác $0$.
3. **Xếp hạng & Xử lý trùng nhau (Ties):** Sắp xếp $|d_i|$ tăng dần và gán hạng $1, 2, \dots, n_r$. Nếu có các giá trị $|d_i|$ bằng nhau, gán **hạng trung bình (average rank)** cho cả nhóm trùng.
4. Tính tổng hạng dương và tổng hạng âm:
   $$W^+ = \sum_{d_i > 0} R_i, \qquad W^- = \sum_{d_i < 0} R_i$$
   Luôn có đồng nhất thức: $W^+ + W^- = \frac{n_r(n_r + 1)}{2}$.
5. **Thống kê kiểm định (hai phía):**
   $$W = \min(W^+, W^-)$$
6. **Tính $p$-value:**
   - **Mẫu nhỏ ($n_r \le 25$ — Chính xác / Exact):** Dưới $H_0$, mỗi hạng $R_i$ có xác suất nhận dấu $+$ hoặc $-$ bằng $1/2$, tạo ra $2^{n_r}$ cấu hình dấu đồng khả năng. Ta tính $p$-value chính xác bằng quy hoạch động (chính xác ngay cả khi có ties).
   - **Mẫu lớn ($n_r > 25$ — Xấp xỉ chuẩn / Normal Approximation):**
     $$\mu_W = \frac{n_r(n_r + 1)}{4}$$
     $$\sigma_W^2 = \frac{n_r(n_r + 1)(2n_r + 1)}{24} - \frac{\sum_j (t_j^3 - t_j)}{48}$$
     trong đó $t_j$ là số lượng phần tử trong nhóm trùng hạng thứ $j$. Thống kê chuẩn hóa:
     $$Z = \frac{W - \mu_W}{\sigma_W} \sim \mathcal{N}(0, 1), \qquad p = 2\bigl(1 - \Phi(|Z|)\bigr) = \operatorname{erfc}\!\left(\frac{|Z|}{\sqrt{2}}\right)$$

### 2.5. So sánh Wilcoxon Signed-Rank với các kiểm định khác

| Kiểm định | Thiết kế | Thang đo | Dùng độ lớn? | Tại sao không thay thế được Wilcoxon Signed-Rank? |
| :--- | :--- | :--- | :--- | :--- |
| **Paired $t$-test** | 2 mẫu ghép cặp | Khoảng / Tỷ lệ | Có (giá trị thô) | Yêu cầu hiệu số phân phối chuẩn; rất nhạy với ngoại lai. |
| **Sign Test** | 2 mẫu ghép cặp | Thứ bậc+ | Không (chỉ dấu) | Bỏ qua độ lớn hiệu số nên lực kiểm định thấp hơn. |
| **Mann–Whitney $U$** | 2 mẫu độc lập | Thứ bậc+ | Có (hạng) | Dành cho **2 nhóm độc lập**, bỏ qua thông tin ghép cặp. |
| **Kruskal–Wallis** | $k \ge 3$ độc lập | Thứ bậc+ | Có (hạng) | Dành cho $\ge 3$ nhóm độc lập, không phải 2 mẫu ghép cặp. |
| **Friedman Test** | $k \ge 3$ ghép cặp | Thứ bậc+ | Có (theo block) | Tổng quát cho $\ge 3$ điều kiện lặp; khi $k=2$ quy về Sign Test. |

---

## 3. Phần B: Kiểm Định McNemar (McNemar, 1947)

### 3.1. Định nghĩa & Lý do là kiểm định phi tham số
- **Mục đích:** Kiểm tra **tính đồng nhất biên (marginal homogeneity)** cho dữ liệu nhị phân (0/1, Có/Không, Đạt/Trượt) đo trên **cùng một đối tượng** ở hai thời điểm hoặc hai điều kiện.
- **Tại sao là phi tham số?** Làm việc trực tiếp trên tần số đếm (bảng $2 \times 2$), không giả định phân phối chuẩn hay tham số liên tục; suy diễn chính xác dựa hoàn toàn trên phân phối Nhị thức $\text{Binomial}(b+c, 0.5)$.

### 3.2. Bảng chéo $2 \times 2$, Cặp đồng thuận & Cặp bất đồng

| Trước \ Sau | Sau = 1 (Dương tính) | Sau = 0 (Âm tính) |
| :--- | :---: | :---: |
| **Trước = 1 (Dương tính)** | $a$ *(Đồng thuận)* | $b$ *(Bất đồng: $1 \to 0$)* |
| **Trước = 0 (Âm tính)** | $c$ *(Bất đồng: $0 \to 1$)* | $d$ *(Đồng thuận)* |

- **Tại sao chỉ các cặp bất đồng ($b$ và $c$) đóng góp vào kiểm định?**
  Xác suất biên trước can thiệp là $p_a + p_b$, sau can thiệp là $p_a + p_c$. Hiệu số hai tỷ lệ biên là:
  $$(p_a + p_b) - (p_a + p_c) = p_b - p_c$$
  Ô đồng thuận $a$ (và $d$) tự triệt tiêu! Do đó, chỉ $b$ và $c$ phản ánh sự dịch chuyển ròng của tỷ lệ biên.

### 3.3. Giả định & Giả thuyết
- **Giả định:** (1) Kết quả nhị phân ghép cặp; (2) Mỗi cặp rơi vào đúng 1 ô của bảng $2 \times 2$; (3) Các cặp (đối tượng) độc lập với nhau; (4) Để dùng xấp xỉ $\chi^2$, tổng số cặp bất đồng cần đủ lớn (thường $b + c \ge 25$).
- **Giả thuyết:**
  - $H_0: p_b = p_c$ (tỷ lệ dương tính trước và sau như nhau).
  - $H_1: p_b \neq p_c$ (tỷ lệ dương tính trước và sau khác nhau).

### 3.4. Công thức toán học
1. **Phiên bản Nhị thức chính xác (Exact Binomial — dùng khi $b + c < 25$):**
   Dưới $H_0$, cố định $n_{\text{disc}} = b + c$, ta có $b \sim \text{Binomial}(b + c, 0.5)$:
   $$p_{\text{exact}} = \min\!\left(1,\; 2 \sum_{i=0}^{\min(b, c)} \binom{b+c}{i} (0.5)^{b+c}\right)$$
2. **Thống kê $\chi^2$ tiệm cận (không hiệu chỉnh liên tục):**
   $$\chi^2 = \frac{(b - c)^2}{b + c} \sim \chi^2(df = 1)$$
3. **Thống kê $\chi^2$ với hiệu chỉnh liên tục Edwards (1948):**
   $$\chi^2_{\text{cc}} = \frac{\max(0,\; |b - c| - 1)^2}{b + c} \sim \chi^2(df = 1)$$
   *Ý nghĩa hiệu chỉnh liên tục:* Trừ $1$ ở tử số giúp đường cong liên tục $\chi^2_1$ xấp xỉ sát hơn với phân phối nhị thức rời rạc, tránh bác bỏ $H_0$ quá dễ (anti-conservative).
4. **Trường hợp biên $b + c = 0$:** Không có cặp bất đồng nào $\implies \chi^2 = 0$, $p = 1.0$, không bác bỏ $H_0$.

### 3.5. So sánh McNemar với các kiểm định dữ liệu phân loại khác

| Kiểm định | Thiết kế | Giả thuyết kiểm định | Điểm khác biệt cốt lõi so với McNemar |
| :--- | :--- | :--- | :--- |
| **Chi-square Test of Independence** | 2 biến ở mẫu **độc lập** | Hai biến độc lập nhau | Nếu áp dụng nhầm lên bảng Trước–Sau, nó chỉ kiểm tra xem *Trước có liên hệ với Sau không* (gần như luôn có vì cùng 1 người!), **không** kiểm tra tỷ lệ có thay đổi sau can thiệp hay không. |
| **Fisher's Exact Test** | Bảng $2 \times 2$ **độc lập** cỡ nhỏ | Tỷ lệ hai nhóm độc lập bằng nhau | Giả định hai nhóm độc lập nhau. |
| **Cochran's $Q$ Test** | $k \ge 3$ mẫu nhị phân **ghép cặp** | Tỷ lệ bằng nhau qua $k$ lần đo | Là mở rộng của McNemar cho từ 3 thời điểm/điều kiện trở lên. |
| **Cohen's Kappa ($\kappa$)** | 2 người đánh giá ghép cặp | Đo mức độ **đồng thuận** | Tập trung vào các ô đồng thuận ($a, d$) để đo độ nhất quán, không đo độ lệch hệ thống ($b$ vs $c$). |

---

## 4. Quy Tắc Ra Quyết Định Với $p$-value ($\alpha = 0.05$)

- Nếu $p\text{-value} < \alpha = 0.05$: **Bác bỏ $H_0$** — có bằng chứng thống kê cho thấy sự khác biệt/thay đổi giữa hai điều kiện ghép cặp là có ý nghĩa thống kê.
- Nếu $p\text{-value} \ge \alpha = 0.05$: **Không bác bỏ $H_0$** — chưa đủ bằng chứng thống kê để kết luận có sự thay đổi có hệ thống (lưu ý: *không* đồng nghĩa với chứng minh hiệu ứng bằng 0).
