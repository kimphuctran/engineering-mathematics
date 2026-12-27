# Phần I. Xác suất và thống kê kỹ thuật

Một trạm kiểm tra ghi một cảnh báo cho mỗi chi tiết. Xác suất cho phép đi từ mô hình của quá trình đến số cảnh báo có thể quan sát. Thống kê đi theo chiều ngược lại, dùng một mẫu hữu hạn để ước lượng đặc tính của quá trình hoặc kiểm tra một giả thuyết. Năm bài dưới đây sử dụng số liệu minh họa được thiết kế để người học có thể tính lại bằng tay rồi đối chiếu với [mã thực hành Python](../labs/01_xac_suat_thong_ke.py).

## Bài 1. Xác suất có điều kiện và chẩn đoán bằng công thức Bayes

### Đọc đúng một tỷ lệ

Một cảm biến phát hiện được 95% số chi tiết lỗi. Người vận hành muốn biết trong khay các chi tiết vừa bị cảm biến loại, bao nhiêu phần trăm thật sự có lỗi. Hai câu hỏi dùng hai mẫu số khác nhau. Gọi $D$ là biến cố chi tiết lỗi, $A$ là biến cố có báo động. Trên không gian các chi tiết đi qua trạm trong một chế độ vận hành xác định, xác suất có điều kiện được định nghĩa bởi

$$
P(D\mid A)=\frac{P(D\cap A)}{P(A)},\qquad P(A)>0.
$$

Nếu $P(D)>0$, cùng một giao điểm có thể viết $P(D\cap A)=P(A\mid D)P(D)$. Chia quần thể thành hai nhóm $D$ và $D^c$, ta suy ra $P(A)=P(A\mid D)P(D)+P(A\mid D^c)P(D^c)$. Kết hợp hai đẳng thức cho công thức Bayes. Với $\pi=P(D)$, độ nhạy $s=P(A\mid D)$ và tỷ lệ báo nhầm $f=P(A\mid D^c)$, công thức có dạng

$$
P(D\mid A)=\frac{s\pi}{s\pi+f(1-\pi)}.
$$

### Ví dụ tính tay tại trạm kiểm tra

Giả sử tỷ lệ lỗi đầu vào là 1%, độ nhạy là 95% và tỷ lệ báo nhầm là 3%. Với 10 000 chi tiết, số lượng kỳ vọng gồm 100 chi tiết lỗi và 9 900 chi tiết đạt. Cảm biến báo động cho khoảng 95 chi tiết thuộc nhóm lỗi và 297 chi tiết thuộc nhóm đạt. Xác suất cần tìm bằng $95/(95+297)=0{,}24235$. Vậy trong khay loại có khoảng 24 chi tiết lỗi trên mỗi 100 chi tiết. Tỷ lệ này phụ thuộc vào dòng sản phẩm đi vào, ngay cả khi cảm biến giữ nguyên hai thông số $s$ và $f$.

Có thể kiểm tra kết quả bằng tỷ số chênh. Khi $0<\pi<1$ và $f>0$, tỷ số chênh sau báo động bằng tỷ số chênh trước báo động nhân với $s/f$. Trong ví dụ, một lần báo động nhân tỷ số chênh với $0{,}95/0{,}03$. Một phép đo thứ hai chỉ cho phép nhân tiếp với cùng hệ số nếu hai kết quả độc lập **có điều kiện theo từng trạng thái thật** và có cùng độ nhạy, tỷ lệ báo nhầm. Hai thuật toán cùng dựa trên một vết xước trong một ảnh có thể cùng báo nhầm, nên phải kiểm tra giả thiết này trước khi kết hợp kết quả.

### Bài tập và lời giải

1. Dây chuyền đổi nhà cung cấp. Tỷ lệ lỗi đầu vào tăng lên 4%, các đặc tính cảm biến giữ nguyên. Hãy dự đoán tỷ lệ lỗi trong khay loại mới.
2. Trở lại tỷ lệ đầu vào 1%. Một chi tiết làm hai phép đo đều có báo động. Tính xác suất lỗi dưới giả thiết độc lập có điều kiện, rồi xét trường hợp phần mềm chỉ sao chép kết quả lần đo thứ nhất.

**Lời giải.** (1) Trong 10 000 chi tiết, số báo động thật kỳ vọng là $400(0{,}95)=380$, số báo động nhầm là $9600(0{,}03)=288$. Tỷ lệ cần tìm là $380/668=56{,}89\%$. (2) Với hai phép đo độc lập có điều kiện, thay $s,f$ bằng $s^2,f^2$, được $91{,}01\%$. Với bản sao, biến cố hai báo động trùng với chính biến cố $A$, nên kết quả vẫn là $24{,}23\%$. Trong [chương trình thực hành](../labs/01_xac_suat_thong_ke.py), thay đổi đối số đầu tiên của hàm `posterior_alarm` để khảo sát ảnh hưởng của tỷ lệ lỗi đầu vào.

## Bài 2. Biến ngẫu nhiên và lựa chọn phân phối

### Từ đại lượng đo đến mô hình

Gọi $X$ là số chi tiết lỗi trong một mẫu, còn $T$ là thời gian từ lúc máy khởi động đến sự kiện dừng đầu tiên. Với $X$ rời rạc, ta cộng các xác suất $P(X=k)$ ứng với giá trị quan tâm. Với $T$ liên tục có mật độ $f_T$, ta tính $P(a<T\le b)=\int_a^b f_T(t)\,dt$. Mật độ có đơn vị nghịch đảo của thời gian. Nếu thời gian tính theo giờ thì tích phân mật độ theo giờ mới cho một xác suất.

Nếu $n$ phép kiểm tra độc lập có cùng xác suất lỗi $p$, mẫu có đúng $k$ lỗi khi một trong $\binom nk$ cách đặt $k$ lỗi xuất hiện. Xác suất mỗi cách là $p^k(1-p)^{n-k}$, do đó

$$
P(X=k)=\binom nk p^k(1-p)^{n-k},\qquad k=0,\ldots,n.
$$

Viết $X$ thành tổng $n$ chỉ báo lỗi cho thấy $E(X)=np$. Nhờ độc lập, các phương sai cộng lại, cho $\operatorname{Var}(X)=np(1-p)$. Nếu lấy mẫu không hoàn lại từ một lô hữu hạn chứa chính xác $K$ chi tiết lỗi trên $N$, các chỉ báo phụ thuộc. Khi đó xác suất đúng $k$ lỗi là $\binom Kk\binom{N-K}{n-k}/\binom Nn$ trên những giá trị $k$ khả thi.

### Ví dụ về quy tắc nhận lô

Thiết lập quy tắc nhận khi thấy nhiều nhất một chi tiết lỗi trong mười phép kiểm tra độc lập. Nếu $p=0{,}02$, xác suất nhận bằng

$$
P(X\le 1)=0{,}98^{10}+10(0{,}02)0{,}98^9=0{,}983822.
$$

Quy tắc này sẽ nhận khoảng 98,38% số lần lấy mẫu trong chế độ đang xét. Để đánh giá cùng quy tắc trong chế độ xấu hơn, phải tính lại xác suất với giá trị $p$ tương ứng. Chẳng hạn ở $p=0{,}20$, xác suất nhận vẫn là $0{,}8^{10}+2(0{,}8)^9=0{,}37581$. Một xác suất nhận cao vì thế có ý nghĩa khi đi kèm tỷ lệ lỗi của quá trình.

Khi $n$ lớn và $p$ nhỏ với $np$ gần một hằng số, phân phối Poisson có trung bình $\lambda=np$ cho một xấp xỉ. Ở ví dụ trên, xấp xỉ cho $P(X\le1)=e^{-0{,}2}(1+0{,}2)=0{,}982477$. Sai khác tuyệt đối khoảng $0{,}00135$ có thể so trực tiếp vì phép tính nhị thức chính xác vẫn thực hiện được.

### Bài tập và lời giải

1. Một lô gồm 12 chi tiết, đúng 3 chi tiết lỗi. Lấy ngẫu nhiên hai chi tiết không hoàn lại. Tính xác suất cả hai đều đạt và so với mô hình rút có hoàn lại.
2. Giả sử các lần dừng tạo thành quá trình Poisson thuần nhất với tốc độ $0{,}2$ lần/giờ. Tính xác suất máy chạy thêm 3 giờ không dừng sau khi đã chạy 2 giờ không dừng.

**Lời giải.** (1) Không hoàn lại, xác suất là $(9/12)(8/11)=6/11$. Có hoàn lại, xác suất bằng $(9/12)^2=9/16$. (2) Không có lần dừng trong $t$ giờ có xác suất $e^{-0{,}2t}$. Xác suất có điều kiện bằng $e^{-0{,}2(5)}/e^{-0{,}2(2)}=e^{-0{,}6}=0{,}54881$. Tính chất này phụ thuộc vào mô hình tốc độ không đổi. Một thiết bị hao mòn theo tuổi có thể cần mô hình thời gian sống khác. Dùng hàm `binomial_range` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py) để vẽ bằng tay vài điểm trên đường xác suất nhận theo $p$.

## Bài 3. Sự phụ thuộc, trung bình mẫu và định lý giới hạn trung tâm

### Hai tín hiệu trên cùng một sản phẩm

Hai đầu dò kiểm tra hai bề mặt của một sản phẩm. Đặt $X,Y$ bằng 1 nếu đầu dò tương ứng báo lỗi, bằng 0 trong trường hợp còn lại. Giả sử các xác suất đồng thời của $(X,Y)=(0,0),(1,0),(0,1),(1,1)$ lần lượt bằng $0{,}90$, $0{,}03$, $0{,}05$, $0{,}02$. Lấy tổng theo một chỉ số cho các xác suất biên $P(X=1)=0{,}05$ và $P(Y=1)=0{,}07$. Nếu hai đầu dò độc lập, xác suất cùng báo phải bằng $0{,}05(0{,}07)=0{,}0035$. Giá trị quan sát trong mô hình lớn hơn nhiều.

Hiệp phương sai được định nghĩa bởi $E[(X-E(X))(Y-E(Y))]$. Khai triển tích và dùng tính tuyến tính của kỳ vọng cho

$$
\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y),\qquad
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y).
$$

Tích $XY$ bằng 1 đúng lúc cả hai cùng báo. Thay số thu được hiệp phương sai $0{,}0165$, kỳ vọng số cảnh báo trên mỗi sản phẩm $0{,}12$ và phương sai $0{,}1456$. Nếu bỏ qua sự phụ thuộc, phương sai bị giảm đi $0{,}033$. Với biến ngẫu nhiên tổng quát, hiệp phương sai bằng không chỉ cho biết quan hệ tuyến tính đã mất. Chẳng hạn, nếu $U$ có phân phối đều trên $[-1,1]$, thì $E(U)=E(U^3)=0$ và $\operatorname{Cov}(U,U^2)=0$, dù biết $U$ sẽ xác định được $U^2$.

### Lấy trung bình của nhiều quan sát

Cho $W_1,\ldots,W_n$ độc lập, cùng phân phối với trung bình $\mu$ và phương sai hữu hạn $\sigma^2>0$. Khi đó $\bar W=n^{-1}\sum_i W_i$ có kỳ vọng $\mu$ và phương sai $\sigma^2/n$. Định lý giới hạn trung tâm cho biết $\sqrt n(\bar W-\mu)/\sigma$ hội tụ theo phân phối đến chuẩn tắc khi $n$ tăng. Nếu từng $W_i$ đã chuẩn, phân phối chuẩn của trung bình là chính xác với mọi $n$. Với phân phối lệch hoặc chứa các giá trị cực hiếm, cần xem xét chất lượng xấp xỉ ở cỡ mẫu và vùng xác suất đang dùng.

Giả sử khối lượng các gói độc lập, trung bình 500 g và độ lệch chuẩn 4 g. Với $n=64$, sai số chuẩn của trung bình là $4/\sqrt{64}=0{,}5$ g. Mốc 501 g cách trung bình hai sai số chuẩn. Xấp xỉ chuẩn cho $P(\bar W>501)\approx 1-\Phi(2)=0{,}02275$, với $\Phi$ là hàm phân phối chuẩn tắc. Nếu mẫu gồm nhiều gói liên tiếp sau cùng một lần chỉnh máy, cần xét thêm thành phần hiệp phương sai giữa các gói.

### Bài tập và lời giải

1. Trở lại ví dụ hai đầu dò. Tính xác suất ít nhất một báo động và so với kỳ vọng tổng số báo động trên một sản phẩm. Vì sao chúng khác nhau?
2. Mười sáu phép đo có độ lệch chuẩn 2 g mỗi phép. Mọi cặp phép đo khác nhau có cùng hệ số tương quan $0{,}1$. Tính sai số chuẩn của trung bình.

**Lời giải.** (1) Xác suất ít nhất một báo động là $1-0{,}90=0{,}10$. Kỳ vọng tổng là $0{,}12$ vì sự kiện hai đầu dò cùng báo, xác suất $0{,}02$, đóng góp thêm một cảnh báo. (2) Viết phương sai của tổng rồi chia cho $16^2$. Có 16 số hạng phương sai bằng 4 và $16(15)$ số hạng hiệp phương sai bằng $0{,}4$. Do đó $\operatorname{Var}(\bar W)=4[1+15(0{,}1)]/16=0{,}625$ g$^2$, cho sai số chuẩn $0{,}791$ g. Với giả thiết độc lập, con số chỉ là $0{,}5$ g. Đối chiếu mô hình hai chỉ báo bằng hàm `paired_flags` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py).

## Bài 4. Ước lượng và độ chính xác của phép đo

### Vì sao phải ước lượng cả độ phân tán?

Để hiệu chuẩn trục, kỹ sư đo đường kính một số chi tiết và dùng $\bar x$ ước lượng trung bình quá trình $\mu$. Giá trị này phụ thuộc vào mẫu được rút. Với các quan sát độc lập, cùng phân phối và phương sai hữu hạn, $\bar X$ là ước lượng không chệch của $\mu$. Để ước lượng $\sigma^2$, dùng $S^2=\sum_i(X_i-\bar X)^2/(n-1)$ khi $n\ge2$. Có thể hiểu mẫu số bằng cách viết

$$
\sum_{i=1}^{n}(X_i-\bar X)^2=
\sum_{i=1}^{n}(X_i-\mu)^2-n(\bar X-\mu)^2.
$$

Kỳ vọng của vế phải bằng $n\sigma^2-\sigma^2$. Sai số chuẩn ước lượng của trung bình là $s/\sqrt n$, nhỏ hơn độ lệch chuẩn của từng chi tiết khi $n>1$. Hai đại lượng có cùng đơn vị nhưng trả lời hai câu hỏi khác nhau trong kiểm soát kích thước.

### Khoảng Student cho trung bình

Với mẫu ngẫu nhiên độc lập từ tổng thể chuẩn, khi $\sigma$ chưa biết, đại lượng $T=(\bar X-\mu)/(S/\sqrt n)$ có phân phối Student với $n-1$ bậc tự do. Từ $P(-t_{1-\alpha/2,n-1}\le T\le t_{1-\alpha/2,n-1})=1-\alpha$, giải bất đẳng thức theo $\mu$ cho khoảng

$$
\bar x\ \pm\ t_{1-\alpha/2,n-1}\frac{s}{\sqrt n}.
$$

Năm đường kính đo được lần lượt là 50,1; 49,9; 50,0; 50,2 và 49,8 mm. Trung bình là 50,000 mm, tổng bình phương sai lệch là 0,10 mm$^2$, nên $s=\sqrt{0{,}10/4}=0{,}1581$ mm. Với $t_{0{,}975,4}=2{,}7764$, khoảng tin cậy 95% là $[49{,}8037;\,50{,}1963]$ mm. Nếu lặp lại toàn bộ quy trình lấy mẫu đúng giả thiết, khoảng 95% số khoảng xây dựng theo quy tắc này sẽ chứa trung bình thật. Muốn đánh giá từng chi tiết có đáp ứng dung sai hay không, cần mô tả thêm độ phân tán của các kích thước cá thể.

### Khoảng cho một tỷ lệ

Với $k$ lỗi qua $n$ thử nghiệm Bernoulli độc lập cùng xác suất, ước lượng điểm là $\hat p=k/n$. Khi ít lỗi, khoảng đối xứng quanh $\hat p$ có thể vượt ra ngoài $[0,1]$. Khoảng Wilson xuất phát từ việc tìm các $p$ thỏa $|\hat p-p|\le z\sqrt{p(1-p)/n}$, với $z$ là phân vị chuẩn hai phía. Giải bất phương trình bậc hai cho hai đầu mút

$$
\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

Với 2 lỗi trong 20 phép kiểm, $\hat p=0{,}10$ và khoảng Wilson 95% xấp xỉ $[0{,}0279;\,0{,}3010]$. Độ rộng phản ánh việc quan sát chỉ hai lỗi. Đây là một phương pháp dựa trên xấp xỉ chuẩn của thống kê điểm, nên mức bao phủ thực tế có thể khác 95%.

### Bài tập và lời giải

1. Mười sáu mẫu độc lập từ một quá trình chuẩn có trung bình mẫu 12,4 mm và độ lệch chuẩn mẫu 0,8 mm. Lập khoảng 95% với $t_{0{,}975,15}=2{,}131$.
2. Độ lệch chuẩn đã biết bằng 1,2 mm. Cần ít nhất bao nhiêu quan sát độc lập để khoảng chuẩn 95% có sai số biên không quá 0,3 mm, nếu mô hình chuẩn phù hợp?

**Lời giải.** (1) Sai số biên là $2{,}131(0{,}8)/4=0{,}4262$ mm. Khoảng tương ứng là $[11{,}9738;\,12{,}8262]$ mm. (2) Giải $1{,}96(1{,}2)/\sqrt n\le0{,}3$ được $n\ge61{,}4656$. Làm tròn lên thành 62. Nếu 1,2 chỉ là giá trị ước lượng sơ bộ, thiết kế cỡ mẫu này phụ thuộc vào độ chính xác của giá trị đó. Hai hàm `mean_interval` và `wilson_interval` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py) tính lại các khoảng từ dữ liệu.

## Bài 5. Kiểm định tỷ lệ lỗi và hồi quy tuyến tính

### Một quy tắc quyết định trước khi mở mẫu

Bộ phận kiểm soát chất lượng muốn phát hiện tỷ lệ lỗi cao hơn 5%. Đặt $H_0:p\le0{,}05$ và $H_1:p>0{,}05$. Quy định lấy đúng 20 chi tiết độc lập, mỗi chi tiết cùng xác suất lỗi $p$. Nếu $X$ là số lỗi, bằng chứng chống $H_0$ tăng theo $X$. Với ngưỡng bác bỏ $c$, xác suất báo động nhầm lớn nhất dưới $H_0$ đạt tại $p=0{,}05$, bởi xác suất đuôi $P_p(X\ge c)$ tăng theo $p$.

Tại $p=0{,}05$, đuôi từ 3 lỗi là $0{,}075484$, còn đuôi từ 4 lỗi là $0{,}015902$. Vậy để khống chế sai lầm loại I ở mức 5%, có thể bác bỏ khi $X\ge4$. Do $X$ rời rạc, mức thực tế chỉ bằng 1,59% ở biên. Nếu quan sát đúng 4 lỗi, giá trị $p$ của kiểm định một phía là

$$
P_{0{,}05}(X\ge4)=\sum_{j=4}^{20}\binom{20}{j}(0{,}05)^j(0{,}95)^{20-j}=0{,}015902.
$$

Con số này mô tả xác suất thấy ít nhất bốn lỗi tại biên của giả thuyết. Để đánh giá khả năng phát hiện một quá trình xấu cụ thể, thay tỷ lệ mới vào cùng vùng bác bỏ. Khi $p=0{,}20$, xác suất phát hiện là $0{,}588551$. Khoảng 41,1% số mẫu vẫn lọt qua dù quá trình đã lên mức lỗi 20%.

### Khi biến giải thích là đại lượng liên tục

Một phép hiệu chuẩn thu $x=(1,2,3,4,5)$ V và độ dịch chuyển $y=(4,5,7,8,11)$ µm. Xét mô hình $Y_i=\beta_0+\beta_1x_i+\varepsilon_i$ với $x_i$ xem như đã biết chính xác và $E(\varepsilon_i\mid x_i)=0$. Phương pháp bình phương tối thiểu chọn $b_0,b_1$ để cực tiểu hóa $\sum_i(y_i-b_0-b_1x_i)^2$. Đặt hai đạo hàm riêng bằng không. Phương trình thứ nhất cho $b_0=\bar y-b_1\bar x$. Thế vào phương trình thứ hai thu được

$$
b_1=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\qquad S_{xx}=\sum_i(x_i-\bar x)^2>0.
$$

Ở ví dụ, $\bar x=3$, $\bar y=7$, $S_{xx}=10$, tử số là 17. Đường hiệu chuẩn là $\hat y=1{,}9+1{,}7x$. Mỗi volt tăng thêm ứng với mức tăng dự đoán 1,7 µm trong khoảng đã hiệu chuẩn. Tổng bình phương dư $SSE=1{,}10$. Nếu các sai số độc lập, chuẩn và cùng phương sai, sai số chuẩn ước lượng của hệ số góc là $\sqrt{SSE/[(n-2)S_{xx}]}=0{,}1915$ µm/V. Với $t_{0{,}975,3}=3{,}1824$, khoảng 95% của $\beta_1$ là $[1{,}0906;\,2{,}3094]$ µm/V. Khoảng này loại giá trị 0, tương ứng với việc bác bỏ $H_0:\beta_1=0$ trong kiểm định hai phía ở mức 5%. Với chỉ năm điểm, cần xem đồ thị phần dư, điều kiện đo và các lần đo lặp để đánh giá tính hợp lý của mô hình.

### Bài tập và lời giải

1. Nếu quan sát ba lỗi trong kế hoạch lấy mẫu trên, người vận hành sẽ quyết định gì? Việc chấp nhận lô theo quy tắc này cho phép kết luận gì về tỷ lệ thật?
2. Tính giá trị dự đoán tại 4 V và phần dư của quan sát tương ứng. Vì sao cần thận trọng khi dùng đường thẳng để dự đoán tại 10 V?

**Lời giải.** (1) Với ba lỗi, giá trị $p=0{,}075484>0{,}05$, nên mẫu chưa cho đủ bằng chứng để bác bỏ $H_0$. Lực kiểm định vừa tính cho thấy một tỷ lệ thật cao hơn ngưỡng vẫn có thể dẫn tới quyết định này. (2) Tại 4 V, $\hat y=8{,}7$ µm, phần dư $y-\hat y=8-8{,}7=-0{,}7$ µm. Mức 10 V nằm ngoài khoảng 1–5 V đã khảo sát. Chẳng hạn, sự bão hòa của đầu dò có thể làm thay đổi hệ số góc ở vùng này. Dùng `binomial_range` để khảo sát lực kiểm định và `fit_line` để kiểm tra các hệ số trong [mã thực hành](../labs/01_xac_suat_thong_ke.py).

### Từ một xác suất đến thời điểm phát tín hiệu

Xác suất chỉ báo bằng 1 ở mỗi lần đo là 10%. Nếu biểu đồ chỉ phát tín hiệu sau hai lần liên tiếp như vậy, trạng thái còn phụ thuộc vào lần đo trước. Hãy giải thích vì sao xác suất của một cặp bằng 0,01 dưới giả thiết độc lập, nhưng từ lúc khởi động phải đợi trung bình 110 lần đo. [Tính phân phối của thời điểm phát tín hiệu](vi/11-monitoring-and-feedback.md)
