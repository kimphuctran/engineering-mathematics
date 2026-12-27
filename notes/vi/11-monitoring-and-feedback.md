# Khi biểu đồ kiểm soát phát tín hiệu, điều gì đã thay đổi?

Một nhà máy dệt đo độ nhỏ của sợi theo khối lượng trên một đơn vị chiều dài. Đơn vị tex là số gam trên một kilômét sợi. Sau khi thay cảm biến, số đo dao động mạnh hơn. Kỹ sư đo lường muốn biết cảm biến có thay đổi hay không. Kỹ sư chất lượng muốn biết khi sản xuất vẫn ổn định thì trung bình phải đợi bao lâu mới gặp một tín hiệu. Trưởng ca cần quyết định nên kiểm tra thiết bị đo, điều chỉnh quy trình hay tiếp tục sản xuất. Cùng một đường biểu diễn, nhưng mỗi câu hỏi đòi hỏi một mô hình và một căn cứ khác nhau.

Trong công trình về biểu đồ tổng tích lũy (CUSUM) cho hệ số biến thiên, Kim Phuc Tran và các đồng tác giả nghiên cứu ảnh hưởng của sai số đo đến hiệu năng giám sát. Trong công trình năm 2026 về Human-Centered Learning Mechanics (HCLM), tác giả xét những thay đổi nào của biểu diễn học được có thể quan sát, kết quả nào phải được bảo vệ khi cập nhật, và một mẫu hữu hạn cho phép quyết định đến đâu. Giữa hai bài toán có một câu hỏi toán học chung. **Những thay đổi nào bên trong hệ có thể cho cùng một quan sát, và phép đo hoặc can thiệp bổ sung nào giúp phân biệt chúng?** Ví dụ sợi, quy tắc phát tín hiệu và chi phí kiểm tra trong chương này được xây dựng cho ấn bản 2026. [Bài báo về giám sát, 2019](https://doi.org/10.1007/s00170-019-03987-6) · [Bản thảo HCLM, phiên bản 4](https://arxiv.org/abs/2605.22940v4)

## Một hệ số biến thiên quan sát được, hai nguyên nhân khả dĩ

Gọi $X_i$ là độ nhỏ thực của mẫu sợi thứ $i$, có kỳ vọng $\mu>0$ và phương sai $\sigma^2$. Thiết bị cho số đo $Y_i=X_i+b+\varepsilon_i$, với độ lệch cố định $b$. Sai số ngẫu nhiên có kỳ vọng bằng 0, phương sai $\tau^2$ và độc lập với $X_i$. Giả sử $\mu+b>0$. Hệ số biến thiên (CV) bằng độ lệch chuẩn chia cho kỳ vọng, nên

$$
\mathrm{CV}(Y)=\frac{\sqrt{\sigma^2+\tau^2}}{\mu+b}.
$$

Cho $\mu=20$, $b=0$, $\sigma=1$ và $\tau=1$ với đơn vị tex. Hệ số biến thiên thực bằng 5%, còn hệ số tính trên phân phối của số đo xấp xỉ 7,07%. Một thiết bị đo hoàn toàn lặp lại được, đặt trên quy trình có cùng trung bình nhưng $\sigma=\sqrt{2}$, cũng cho hệ số biến thiên quan sát ấy. Nếu các thành phần ngẫu nhiên có phân phối chuẩn thì toàn bộ phân phối của một số đo cũng trùng nhau. Dù đo bao nhiêu mẫu riêng biệt, mỗi mẫu đúng một lần, ta vẫn chỉ xác định được tổng hai phương sai.

Thay đổi *thiết kế phép đo* sẽ tách được hai thành phần. Trên cùng mẫu sợi, lấy hai số đo $Y_{i1}$ và $Y_{i2}$. Giả sử đại lượng thực của mẫu không đổi giữa hai lần đo, sai số của hai lần độc lập với nhau và với mẫu. Khi đó

$$
\operatorname{Cov}(Y_{i1},Y_{i2})=\sigma^2,\qquad
\tfrac12\operatorname{Var}(Y_{i1}-Y_{i2})=\tau^2.
$$

Lấy hiệu làm triệt tiêu đặc tính chung của mẫu. Trái lại, chính đặc tính chung ấy còn lại trong hiệp phương sai. Lập luận này phải sửa nếu hai mẫu khác nhau hoặc hai phép đo cùng chịu một độ lệch ngẫu nhiên do nhiệt độ. Muốn nhận biết độ lệch cố định $b$, vẫn cần một mẫu chuẩn đã biết độ nhỏ. Vì thế, khi viết bài toán ước lượng, trước hết hãy viết rõ phép ánh xạ từ trạng thái thực sang số đo.

## Từ chỉ báo đến thời điểm dừng

Xét một biểu đồ có bộ nhớ đơn giản. Tại lần lấy mẫu $t$, một giới hạn tham chiếu đã ấn định cho chỉ báo $B_t$ bằng 0 hoặc 1. Biểu đồ phát tín hiệu khi có **hai lần liên tiếp** nhận giá trị 1. Gọi $T$ là số thứ tự của lần lấy mẫu phát tín hiệu đầu tiên. Trong một chế độ vận hành cố định, giả sử các chỉ báo độc lập và có cùng xác suất $p$ nhận giá trị 1, với $0<p<1$. Trước khi phát tín hiệu, trạng thái 0 chỉ lúc mới khởi động hoặc lần trước chỉ báo bằng 0. Trạng thái 1 cho biết lần ngay trước có chỉ báo bằng 1.

Xếp trạng thái hiện tại theo hàng và trạng thái kế tiếp theo cột. Ma trận chuyển giữa hai trạng thái chưa phát tín hiệu là

$$
Q=\begin{pmatrix}1-p&p\\1-p&0\end{pmatrix}.
$$

Tổng hàng thứ hai thiếu $p$ vì đó là xác suất chuyển sang trạng thái hấp thụ, tức phát tín hiệu. Khởi đầu ở trạng thái 0, xác suất chưa có tín hiệu sau $n$ lần lấy mẫu bằng $(1,0)Q^n(1,1)^\top$. Gọi $m_0,m_1$ là số lần lấy mẫu **còn lại** trung bình trước khi phát tín hiệu. Đếm lần lấy mẫu kế tiếp rồi lấy kỳ vọng theo kết quả của lần đó, ta được

$$
m_0=1+(1-p)m_0+pm_1,\qquad m_1=1+(1-p)m_0.
$$

Khử $m_1$ cho độ dài loạt trung bình (average run length, ARL) từ trạng thái khởi động bằng $(1+p)/p^2$. Khi quá trình trong kiểm soát với $p_0=0{,}1$, ta có $\mathrm{ARL}_0=110$ lần lấy mẫu. Xác suất phát tín hiệu trong mười lần đầu chỉ bằng 0,080253. Nếu quá trình dịch chuyển ngay lúc khởi động sang $p_1=0{,}3$, hai kết quả tương ứng là 14,444 lần lấy mẫu và 0,503588. Nếu dịch chuyển xảy ra ngay sau một chỉ báo bằng 1 thì phải đổi trạng thái ban đầu. Với chu kỳ lấy mẫu một phút, 110 là số phút chờ trung bình từ lúc khởi động. Muốn biết xác suất báo ở lần kế tiếp phải xét trạng thái hiện tại.

![Xác suất đã có tín hiệu theo số lần lấy mẫu với quy tắc hai lần liên tiếp. Khi quá trình dịch chuyển, xác suất tăng nhanh hơn.](figures/run-length-vi.png)

Hai đường cong được tính trực tiếp bằng phép nhân ma trận trên. Hai cặp quan sát liên tiếp nhau dùng chung một chỉ báo, vì vậy không thể coi các cặp là các phép thử độc lập. Biểu đồ CUSUM cũng có bộ nhớ, nhưng đại lượng trạng thái của nó tích lũy các độ lệch có dấu so với mức tham chiếu. Cần xác định trạng thái và luật chuyển riêng cho biểu đồ đang dùng. Phép tính thời điểm phát tín hiệu thuộc giám sát quá trình bằng thống kê (statistical process monitoring, SPM). Trong kiểm soát quá trình bằng thống kê (statistical process control, SPC), kỹ sư còn phải điều tra nguyên nhân và chọn tác động phù hợp.

## Phản hồi, động lực học ngẫu nhiên và ảnh hưởng của bước tính

Giả sử một phép đo tham chiếu độc lập cho phép quan sát sai lệch hiệu chuẩn vô hướng $x$. Phản hồi tỉ lệ lý tưởng dẫn đến mô hình $\dot x=-ax$ với hệ số khuếch đại $a>0$. Chọn hàm Lyapunov $V(x)=x^2/2$. Quy tắc dây chuyền cho $\dot V=-ax^2$, và nghiệm là $x(t)=x(0)e^{-at}$. Kết quả chỉ rõ trạng thái nào co về 0 và hằng số thời gian bằng $1/a$. Một độ lệch mà thiết bị tham chiếu không quan sát được vẫn cần mô hình nhận dạng riêng.

Khi bổ sung nhiễu, ta gặp một cách phân tích dòng gradient ngẫu nhiên được sử dụng trong HCLM. Gọi $W_t$ là chuyển động Brown chuẩn, $s$ là cường độ nhiễu cố định và $x_0$ là giá trị đầu tất định. Xét $dx=-ax\,dt+s\,dW_t$. Khác với quy tắc dây chuyền thông thường, công thức Itô có thêm một số hạng phụ thuộc độ cong. Với $v(t)=\mathbb E[x(t)^2]$, ta thu được

$$
v'(t)=-2av(t)+s^2,\qquad
v(t)=e^{-2at}x_0^2+\frac{s^2}{2a}(1-e^{-2at}).
$$

Kỳ vọng của sai lệch tiến về 0, còn trung bình bình phương tiến về $s^2/(2a)$. Với $a=0{,}5$ và $s=0{,}2$, giới hạn này bằng 0,04. Một cơ chế phản hồi có thể làm tắt thành phần tất định mà vẫn duy trì phương sai dư. Ví dụ vô hướng minh họa phép cân bằng ngẫu nhiên ở chương 2 của chuyên khảo HCLM công nghiệp. Với mạng nơ-ron, muốn rút ra một kết luận tương tự phải xác định hàm thế, sự tồn tại của quá trình và các điều kiện về nhiễu, độ cong.

Một bộ điều khiển số còn có bước thời gian $h>0$. Với các nhiễu $\xi_k$ độc lập, có kỳ vọng bằng 0, phương sai bằng 1 và độc lập với quá khứ, phép Euler cho $x_{k+1}=(1-ah)x_k+s\sqrt h\,\xi_k$. Bình phương rồi lấy kỳ vọng làm mất tích chéo. Phương trình truy hồi ổn định theo trung bình bình phương khi $0<ah<2$. Phương sai giới hạn là $s^2/(2a-a^2h)$. Với $h=0{,}5$, giới hạn rời rạc bằng 0,045714, lớn hơn khoảng 14,3% so với mô hình liên tục. Khi chuyển một chứng minh từ dòng lý tưởng sang thuật toán chạy trên máy, cần kiểm tra chính bước rời rạc hóa này.

## Nên trả bao nhiêu cho một phép kiểm tra?

Sau một cảnh báo, trưởng ca đánh giá xác suất quy trình có lỗi là $q=0{,}30$. Mọi chi phí dùng cùng một đơn vị. Can thiệp tốn 2 đơn vị và ngăn được toàn bộ tổn thất trong mô hình này. Tiếp tục sản xuất gây tổn thất 7 nếu có lỗi, bằng 0 nếu không. Rủi ro Bayes khi biết $q$ là $r(q)=\min(2,7q)$. Nên can thiệp khi $q>2/7$. Với xác suất đã cho, can thiệp ngay có chi phí kỳ vọng bằng 2.

Một phép chẩn đoán có thể trả kết quả trước hạn quyết định. Trong chính nhóm ca đã phát cảnh báo, độ nhạy là 0,8 và độ đặc hiệu là 0,9. Nhánh dương tính có xác suất $0{,}30(0{,}8)+0{,}70(0{,}1)=0{,}31$ và xác suất hậu nghiệm có lỗi bằng $24/31$. Nhánh âm tính có xác suất 0,69, với hậu nghiệm $2/23$. Nên can thiệp ở nhánh dương và tiếp tục ở nhánh âm. Tổn thất quyết định kỳ vọng còn $0{,}31(2)+7(0{,}30)(0{,}2)=1{,}04$. Như vậy, giá trị gộp của phép chẩn đoán là $2-1{,}04=0{,}96$ đơn vị trên một cảnh báo. Nếu phép đo có giá 0,50, tổng chi phí còn 1,54, tiết kiệm 0,46 đơn vị cho mỗi cảnh báo theo các giả thiết đã nêu.

Phép tính sử dụng đặc tính chẩn đoán **trong nhóm ca được gửi kiểm tra**. Nếu nhà máy chỉ kiểm tra những ca mà trạm ban đầu đã báo động, các nhãn thu được chịu tác động của quy tắc chọn mẫu. Muốn áp dụng kết quả cho toàn bộ sản xuất phải lập luận về cách lấy mẫu. Nếu phép chẩn đoán trả kết quả sau hạn quyết định thì giá trị tác nghiệp tức thời của nó bằng 0 trong mô hình hành động này, dù độ chính xác của phép chẩn đoán vẫn giữ nguyên. Hạn trả lời, người có quyền can thiệp và cách xử lý kết quả muộn đều là thành phần của bài toán quyết định.

## Bài tập có lời giải

1. **Sai số chung giữa hai lần đo.** Giả sử hai sai số đều có phương sai 1, hệ số tương quan bằng 0,4. Lấy một nửa phương sai của hiệu hai số đo thì ước lượng được bao nhiêu? **Lời giải.** Phương sai của hiệu bằng $1+1-2(0{,}4)=1{,}2$. Chia đôi được 0,6. Thành phần môi trường chung bị triệt tiêu khi lấy hiệu. Có thể đo lặp trong các điều kiện được ngẫu nhiên hóa độc lập hoặc dùng chuẩn ngoài để đo thành phần chung.
2. **Đã có một chỉ báo.** Quá trình chuyển sang $p=0{,}3$ ngay sau khi chỉ báo bằng 1. Trung bình phải lấy thêm bao nhiêu mẫu mới có tín hiệu? **Lời giải.** $m_1=1+0{,}7(1{,}3/0{,}09)=11{,}111\ldots$. Độ trễ sau dịch chuyển phải tính từ trạng thái thực tại thời điểm dịch chuyển. Nếu chưa biết trạng thái thì cần phân phối của nó mới lấy trung bình được.
3. **Giá của thông tin hoàn hảo.** Với xác suất ban đầu và tổn thất như trên, một phép đo xác định đúng tuyệt đối trạng thái lỗi đáng giá nhiều nhất bao nhiêu? **Lời giải.** Có thông tin hoàn hảo, ta chỉ can thiệp ở những ca thực sự có lỗi. Chi phí kỳ vọng bằng $0{,}3(2)=0{,}6$, do đó giá trị gộp là $2-0{,}6=1{,}4$. Đây là cận trên cho giá trị gộp của mọi chẩn đoán trong bài toán có đúng các lựa chọn và chi phí này.

## Nguồn nghiên cứu và tài liệu đọc tiếp

- K. P. Tran, H. D. Nguyen, P. H. Tran và C. Heuchenne (2019). *On the performance of CUSUM control charts for monitoring the coefficient of variation with measurement errors*. International Journal of Advanced Manufacturing Technology 104, 1903–1917. [Bài báo](https://doi.org/10.1007/s00170-019-03987-6)
- K. P. Tran, P. Castagliola, G. Celano và M. B. C. Khoo (2018). *Monitoring compositional data using multivariate exponentially weighted moving average scheme*. Quality and Reliability Engineering International 34, 391–402. Công trình kết hợp biểu diễn dữ liệu thành phần, bộ nhớ có trọng số và hiệu chuẩn độ dài loạt. [Bài báo](https://doi.org/10.1002/qre.2260)
- K. P. Tran. *Human-Centered Learning Mechanics: Control, Calibration and Governed Action for Industrial AI Decision Systems*. Springer Nature, đang in. Các chương 2–4 phát triển động lực học ngẫu nhiên, hiệu chuẩn bằng chứng và tổn thất khi ra quyết định.
- K. P. Tran (2026). Bản thảo HCLM, phiên bản 4, mục 3–4. [Chương tiếp theo](12-hclm-mathematical-foundations.md) xây dựng các phép tính về thay đổi quan sát được và cập nhật có ràng buộc. [Bản thảo](https://arxiv.org/abs/2605.22940v4)
