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

### Từ bằng chứng đến quyết định xử lý

Gọi $q(x)=P(D\mid X=x)$ là xác suất một chi tiết có lỗi sau khi quan sát $x$. Chuyển nhầm một chi tiết tốt sang công đoạn sửa chữa tốn $C_{\mathrm{FP}}$; cho qua một chi tiết lỗi tốn $C_{\mathrm{FN}}$. Hai quyết định đúng có tổn thất bằng không trong mô hình này. Sau cùng một quan sát, tổn thất kỳ vọng nếu chuyển sửa là $C_{\mathrm{FP}}[1-q(x)]$, còn nếu cho qua là $C_{\mathrm{FN}}q(x)$. Với hai chi phí dương, giải bất phương trình so sánh hai vế cho ngưỡng

$$
q(x)\ge \frac{C_{\mathrm{FP}}}{C_{\mathrm{FP}}+C_{\mathrm{FN}}}.
$$

Tại dấu bằng có thể chọn bất kỳ phương án nào. Lấy kỳ vọng toàn phần theo các nhóm quan sát cho thấy chọn tổn thất nhỏ nhất trong mỗi nhóm cũng làm nhỏ nhất tổng tổn thất. Điều kiện ở đây là quyết định đối với mỗi chi tiết có thể đưa ra riêng rẽ. Nếu một ca chỉ còn hai chỗ sửa, hiệu số giữa hai tổn thất kỳ vọng chính là lợi ích của việc dùng một chỗ sửa. Phải đưa những lợi ích ấy vào mô hình phân bổ nguồn lực của phần tối ưu hóa.

Gọi $g_1,g_0$ lần lượt là hàm khối xác suất, hoặc mật độ trên cùng một thang đo, của quan sát trong hai lớp lỗi và tốt. Ở nơi $g_0(x)>0$, tỷ số khả dĩ $\Lambda(x)=g_1(x)/g_0(x)$ nhân với tỷ số cược tiên nghiệm $\pi/(1-\pi)$ để cho tỷ số cược hậu nghiệm $q/(1-q)$. Với $0<\pi<1$, quy tắc trên tương đương với $\Lambda(x)\ge (C_{\mathrm{FP}}/C_{\mathrm{FN}})(1-\pi)/\pi$. Như vậy đặc tính cảm biến, tỷ lệ lỗi đầu vào và chính sách chi phí tác động vào ba thành phần có thể kiểm tra riêng.

### Chuyển bộ phân loại ảnh sang dây chuyền ít lỗi

Một nhóm phát triển làm cân bằng dữ liệu để chi tiết lỗi chiếm một nửa mẫu hiệu chuẩn. Trong nhóm ảnh có điểm cao, xác suất lỗi là 0,80. Tỷ số cược hậu nghiệm bằng 4, còn tỷ số cược tiên nghiệm bằng 1, nên tỷ số khả dĩ của cả nhóm bằng 4. Giả thiết chuyển giao là xác suất rơi vào nhóm điểm cao **trong từng lớp thực** vẫn như cũ. Trên dây chuyền mới có tỷ lệ lỗi 2%, tỷ số cược trở thành $4(0{,}02/0{,}98)$, ứng với xác suất $0{,}08/(0{,}98+0{,}08)=0{,}07547$. Đây là trường hợp thay đổi tỷ lệ lớp (*label shift*).

Với chi phí chuyển nhầm bằng 3 và chi phí bỏ sót bằng 50, ngưỡng là $3/53=0{,}05660$. Đối với một chi tiết có điểm cao, chuyển sửa tốn trung bình 2,7736 đơn vị còn cho qua tốn 3,7736. Nếu tỷ lệ lỗi giảm tiếp còn 0,5%, xác suất lỗi trong cùng nhóm chỉ còn $0{,}02/(0{,}995+0{,}02)=0{,}01970$ và quyết định đảo chiều.

Kiểm tra bằng số đếm: giả sử 60% chi tiết lỗi và 15% chi tiết tốt cho điểm cao. Trong 10.000 chi tiết tại tỷ lệ lỗi 2%, nhóm điểm cao có trung bình 120 lỗi và 1.470 tốt; nhóm còn lại có 80 lỗi và 8.330 tốt. Chuyển sửa riêng nhóm điểm cao cho tổn thất $1470(3)+80(50)=8410$, còn cho qua tất cả tốn $200(50)=10000$. Mức tiết kiệm 1.590 đúng bằng một đơn vị cho mỗi chi tiết trong nhóm điểm cao. Khi đổi nguồn sáng, vết xước trên chi tiết tốt có thể hiện rõ hơn và làm thay đổi tỷ lệ 15%. Cần kiểm tra hai tần suất trong lớp bằng một mẫu mới có nhãn trước khi áp dụng phép đổi tỷ lệ. [Đối chiếu với hàm prior_shift_posterior](../labs/en/01_probability_and_statistics.py)

### Bài tập và lời giải

1. Dây chuyền đổi nhà cung cấp. Tỷ lệ lỗi đầu vào tăng lên 4%, các đặc tính cảm biến giữ nguyên. Hãy dự đoán tỷ lệ lỗi trong khay loại mới.
2. Trở lại tỷ lệ đầu vào 1%. Một chi tiết làm hai phép đo đều có báo động. Tính xác suất lỗi dưới giả thiết độc lập có điều kiện, rồi xét trường hợp phần mềm chỉ sao chép kết quả lần đo thứ nhất.

**Lời giải.** (1) Trong 10 000 chi tiết, số báo động thật kỳ vọng là $400(0{,}95)=380$, số báo động nhầm là $9600(0{,}03)=288$. Tỷ lệ cần tìm là $380/668=56{,}89\%$. (2) Với hai phép đo độc lập có điều kiện, thay $s,f$ bằng $s^2,f^2$, được $91{,}01\%$. Với bản sao, biến cố hai báo động trùng với chính biến cố $A$, nên kết quả vẫn là $24{,}23\%$. Trong [chương trình thực hành](../labs/01_xac_suat_thong_ke.py), thay đổi đối số đầu tiên của hàm `posterior_alarm` để khảo sát ảnh hưởng của tỷ lệ lỗi đầu vào.

### Bài tập mở rộng và lời giải

3. Trong mẫu phát triển có 25% lỗi, một nhóm điểm có xác suất lỗi 0,90. Trên dây chuyền có 1% lỗi, giá chuyển nhầm là 5 và giá bỏ sót là 15. Giả thiết tần suất trong lớp không đổi. **Lời giải.** Tỷ số khả dĩ là $9/(1/3)=27$. Tỷ số cược mới là $27/99$, nên xác suất lỗi bằng $27/126=0{,}21429$, dưới ngưỡng $5/20$. Cho qua tốn 3,2143 đơn vị, thấp hơn 3,9286 nếu chuyển sửa.
4. Xác suất tiên nghiệm của ba trạng thái bình thường, lẫn phoi và mòn ổ là 0,90; 0,08; 0,02. Xác suất cảnh báo tương ứng là 0,04; 0,60; 0,90. Nếu tổn thất khi lẫn phoi và mòn ổ bằng 12 và 40, một can thiệp hoàn hảo sau cảnh báo đáng giá bao nhiêu? **Lời giải.** Ba xác suất đồng thời với cảnh báo là 0,036; 0,048; 0,018. Chia từng số cho tổng 0,102 cho các hậu nghiệm $6/17,8/17,3/17$. Tổn thất tránh được bằng $216/17\approx12{,}71$ đơn vị mỗi cảnh báo. Giá cố định của can thiệp phải được so với con số đó.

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

### Lấy mẫu không hoàn lại trên lô hữu hạn

Khay có $N=40$ van, trong đó đúng $K=8$ van lỗi. Lấy ngẫu nhiên $n=5$ van và chỉ nhận khay khi cả năm van đều tốt. Xác suất nhận là $\binom{32}{5}/\binom{40}{5}=0{,}30604$. Nếu lấy độc lập với xác suất lỗi $p=K/N=0{,}2$, xác suất nhận sẽ là $0{,}8^5=0{,}32768$. Sau mỗi lần rút một van tốt mà không trả lại, tỷ lệ lỗi còn trong khay tăng lên.

Gọi $I_i$ là chỉ báo van ở lần rút thứ $i$ có lỗi. Do đối xứng, $E I_i=p$. Với $i\ne j$, phép đếm cặp có thứ tự cho $E(I_iI_j)=K(K-1)/[N(N-1)]$, nên $\operatorname{Cov}(I_i,I_j)=-p(1-p)/(N-1)$. Khai triển phương sai của $X=\sum_i I_i$ với $n(n-1)$ số hạng hiệp phương sai ngoài đường chéo thu được

$$
\operatorname{Var}(X)=np(1-p)\frac{N-n}{N-1}.
$$

Hệ số hiệu chỉnh hữu hạn bằng $35/39$ ở khay van. Phương sai số van lỗi là 0,71795 thay vì 0,8 như mô hình nhị thức. Nếu đo hết khay, $X=K$ chắc chắn và phương sai bằng 0. Khi rút một lô nhỏ để huấn luyện từ một bộ dữ liệu có nhãn cố định, cùng công thức mô tả số phần tử của một lớp trong lô nhỏ. Biến động giữa các lô sản xuất mới cần một mô hình khác cho tỷ lệ lỗi.

### Đếm số lần dừng, đo thời gian chờ và tính xác suất đạt dung sai

Trong một quá trình Poisson thuần nhất với cường độ $r$, số sự kiện trong các khoảng không giao nhau độc lập và $N(t)$ có phân phối Poisson trung bình $rt$. Gọi $T$ là thời gian từ đầu khoảng đến sự kiện đầu tiên. Hai biến cố $T>t$ và $N(t)=0$ trùng nhau. Do đó $P(T>t)=e^{-rt}$, mật độ của $T$ là $re^{-rt}$ trên $t\ge0$, và $E(T)=\int_0^\infty e^{-rt}\,dt=1/r$. Lấy tỷ số $P(T>s+t)/P(T>s)$ chứng minh tính không nhớ. Nếu phương sai số lần dừng theo các cửa sổ lớn hơn nhiều so với trung bình, cần xét cường độ biến thiên theo ca hoặc các sự kiện xảy ra thành cụm trước khi dùng mô hình.

Với đường kính $W=\mu+\sigma Z$, $Z$ chuẩn tắc và $\sigma>0$, xác suất rơi vào khoảng dung sai $[a,b]$ bằng $\Phi((b-\mu)/\sigma)-\Phi((a-\mu)/\sigma)$. Nếu $\mu=10$ mm và $\sigma=0{,}05$ mm, xác suất nằm giữa 9,90 và 10,10 mm bằng $\Phi(2)-\Phi(-2)=0{,}95450$. Gộp sản phẩm của hai máy có trung bình khác nhau có thể làm phân phối có hai đỉnh. Lúc ấy biết đúng phương sai gộp vẫn chưa đủ để dùng bảng chuẩn tính tỷ lệ ngoài dung sai.

### Học xác suất hỏng từ nhãn nhị phân

Trong 12 lần khởi động độc lập ở cùng chế độ có ba lần hỏng. Mã hóa hỏng là $y_i=1$ và dự báo cùng một xác suất $q$ cho mọi lần. Xác suất quan sát đúng chuỗi nhãn đã ghi là $L(q)=\prod_iq^{y_i}(1-q)^{1-y_i}=q^3(1-q)^9$. Nếu chỉ quan sát tổng số lần hỏng, có thêm thừa số $\binom{12}{3}$ độc lập với $q$. Lấy âm logarit tự nhiên của hàm hợp lý rồi chia cho số quan sát. Kết quả là tổn thất entropy chéo nhị phân trung bình trên một lượt.

$$
H(q)=-\tfrac{3}{12}\log q-\tfrac{9}{12}\log(1-q).
$$

Đạo hàm $H'(q)=(q-0{,}25)/[q(1-q)]$ âm trước $0{,}25$ và dương sau điểm đó. Giá trị $q=0{,}25$ là nghiệm cực tiểu duy nhất. Với ba dự báo $q=0{,}10;0{,}25;0{,}50$, tổn thất lần lượt là 0,65467; 0,56234; 0,69315. Dự báo xác suất hỏng bằng 0 chịu tổn thất vô hạn khi gặp một lần hỏng. Nếu xác suất phụ thuộc đặc trưng, thay từng $q$ bằng $q_i$ trong tích. Cách viết khả năng này cần các nhãn độc lập có điều kiện theo đặc trưng; mười ảnh cắt từ cùng chi tiết thường chia sẻ một nguồn lỗi. Thay một lần khởi động tốt bằng một lần hỏng, hãy kiểm tra nghiệm mới $4/12$ bằng [hàm bernoulli_log_loss](../labs/en/01_probability_and_statistics.py).

### Bài tập và lời giải

1. Một lô gồm 12 chi tiết, đúng 3 chi tiết lỗi. Lấy ngẫu nhiên hai chi tiết không hoàn lại. Tính xác suất cả hai đều đạt và so với mô hình rút có hoàn lại.
2. Giả sử các lần dừng tạo thành quá trình Poisson thuần nhất với tốc độ $0{,}2$ lần/giờ. Tính xác suất máy chạy thêm 3 giờ không dừng sau khi đã chạy 2 giờ không dừng.

**Lời giải.** (1) Không hoàn lại, xác suất là $(9/12)(8/11)=6/11$. Có hoàn lại, xác suất bằng $(9/12)^2=9/16$. (2) Không có lần dừng trong $t$ giờ có xác suất $e^{-0{,}2t}$. Xác suất có điều kiện bằng $e^{-0{,}2(5)}/e^{-0{,}2(2)}=e^{-0{,}6}=0{,}54881$. Tính chất này phụ thuộc vào mô hình tốc độ không đổi. Một thiết bị hao mòn theo tuổi có thể cần mô hình thời gian sống khác. Dùng hàm `binomial_range` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py) để vẽ bằng tay vài điểm trên đường xác suất nhận theo $p$.

### Bài tập mở rộng và lời giải

3. Máy dừng theo quá trình Poisson với cường độ 0,5 lần/giờ. Tính xác suất có từ hai lần dừng trong bốn giờ và xác suất lần dừng đầu tiên xảy ra trong khoảng đó. **Lời giải.** Trung bình số lần dừng là 2. Ta được $P(N\ge2)=1-e^{-2}(1+2)=0{,}59399$ và $P(N\ge1)=1-e^{-2}=0{,}86466$. Hiệu giữa hai xác suất bằng $2e^{-2}$, đúng bằng xác suất chỉ có một lần dừng.
4. Đường kính trung bình tăng lên 10,05 mm do dao mòn, độ lệch chuẩn vẫn là 0,05 mm. Bao nhiêu trục trong số 1.000 trục dự kiến bị loại theo dung sai trên? **Lời giải.** Hai giới hạn chuẩn hóa bằng $-3$ và $1$. Tỷ lệ đạt là $\Phi(1)-\Phi(-3)=0{,}83999$, nên số trục bị loại trung bình xấp xỉ 160. Tính kỳ vọng chỉ cần tính tuyến tính. Muốn dùng phân phối nhị thức cho chính số lượng này còn cần giả thiết độc lập và cùng xác suất đạt.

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

### Tách biến thiên trong chế độ và giữa các chế độ vận hành

Gọi $G$ là chế độ, $w_g=P(G=g)$, $\mu_g=E(Y\mid G=g)$ và $\sigma_g^2=\operatorname{Var}(Y\mid G=g)$. Theo kỳ vọng toàn phần, $\mu=\sum_g w_g\mu_g$. Ở chế độ $g$, viết $Y-\mu=(Y-\mu_g)+(\mu_g-\mu)$. Bình phương rồi lấy kỳ vọng có điều kiện làm số hạng chéo triệt tiêu. Lấy trung bình theo chế độ cho công thức phương sai toàn phần:

$$
\operatorname{Var}(Y)=\sum_g w_g\sigma_g^2+\sum_g w_g(\mu_g-\mu)^2.
$$

Thiết bị chạy tải ổn định trong 75% thời gian, với điểm rung có trung bình 20 và phương sai 1. Ở tải cao, các giá trị tương ứng là 24 và 9. Trung bình toàn bộ là 21, thành phần phương sai trong chế độ là $0{,}75(1)+0{,}25(9)=3$; thành phần giữa chế độ bằng $0{,}75(20-21)^2+0{,}25(24-21)^2=3$. Một quan sát tại thời điểm ngẫu nhiên có phương sai 6.

Bốn số đo trong cùng một cửa sổ dùng chung $G$. Nếu các phép đo độc lập có điều kiện theo $G$, phương sai của trung bình cửa sổ là $3/4+3=3{,}75$. Nếu lấy một số đo trong mỗi cửa sổ của bốn chế độ được chọn độc lập, kết quả là $6/4=1{,}5$. Trong trường hợp đầu, lấy mẫu dày hơn chỉ giảm số hạng thứ nhất. Vì thế trong kiểm chứng mô hình công nghiệp, hàng nghìn bản ghi từ ba máy chưa chắc đại diện tốt cho một quần thể nhiều máy.

### Luật số lớn và thang dao động của trung bình

Với $n$ quan sát độc lập cùng phân phối, phương sai hữu hạn $\sigma^2$, bất đẳng thức Chebyshev cho

$$
P(|\bar W-\mu|\ge\epsilon)\le\frac{\sigma^2}{n\epsilon^2},\qquad \epsilon>0.
$$

Chứng minh bằng cách xét $(\bar W-\mu)^2$. Trên biến cố bên trái, đại lượng không âm này ít nhất bằng $\epsilon^2$, nên kỳ vọng của nó ít nhất bằng $\epsilon^2$ nhân xác suất biến cố. Thay $E[(\bar W-\mu)^2]=\sigma^2/n$ cho kết quả. Khi $n$ tăng, cận tiến về 0 với mọi dung sai cố định, chứng minh một dạng luật số lớn yếu. Định lý giới hạn trung tâm còn mô tả hình dạng dao động trên thang $1/\sqrt n$. Nếu cân lệch 2 g một cách hệ thống, cả hai kết quả đều áp dụng quanh trung bình bị lệch. Đo nhiều chỉ làm sai lệch đó hiện ra chính xác hơn.

### Hiệp phương sai của hai đặc trưng trong mô hình học

Hai đặc trưng đã trừ trung bình $X,Z$ có phương sai 4 và 9, hiệp phương sai 3. Đặt $V=(X,Z)^\top$, ma trận hiệp phương sai $\Sigma$ là ma trận đối xứng. Khai triển bình phương của tổng có trọng số cho $\operatorname{Var}(a^\top V)=a^\top\Sigma a$. Vì phương sai không âm với mọi $a$, $\Sigma$ nửa xác định dương. Với bộ dự báo $2X-Z$, phương sai là $4(4)+9-4(3)=13$. Bỏ hai số hạng ngoài đường chéo sẽ cho 25.

Chia $X$ cho 2 và $Z$ cho 3 làm hai phương sai bằng 1. Hiệp phương sai mới bằng $3/(2\cdot3)=0{,}5$. Hướng chuẩn hóa $(1,1)/\sqrt2$ có phương sai 1,5, hướng $(1,-1)/\sqrt2$ có phương sai 0,5. Hướng thứ nhất giải thích 75% tổng phương sai chuẩn hóa, nhưng phép tính chưa dùng nhãn chất lượng nên chưa cho biết khả năng dự báo lỗi. Khi tách dữ liệu huấn luyện và kiểm chứng, ước lượng hệ số chuẩn hóa chỉ trên tập huấn luyện. Nếu trung bình và độ lệch chuẩn huấn luyện là 20 và 2 thì số đọc 24 ở ca tiếp theo cần được mã thành 2. Trừ trung bình của chính ca kiểm chứng có thể làm mất dịch chuyển cần phát hiện. [Thực hành tách phương sai theo chế độ](../labs/en/01_probability_and_statistics.py)

### Bài tập và lời giải

1. Trở lại ví dụ hai đầu dò. Tính xác suất ít nhất một báo động và so với kỳ vọng tổng số báo động trên một sản phẩm. Vì sao chúng khác nhau?
2. Mười sáu phép đo có độ lệch chuẩn 2 g mỗi phép. Mọi cặp phép đo khác nhau có cùng hệ số tương quan $0{,}1$. Tính sai số chuẩn của trung bình.

**Lời giải.** (1) Xác suất ít nhất một báo động là $1-0{,}90=0{,}10$. Kỳ vọng tổng là $0{,}12$ vì sự kiện hai đầu dò cùng báo, xác suất $0{,}02$, đóng góp thêm một cảnh báo. (2) Viết phương sai của tổng rồi chia cho $16^2$. Có 16 số hạng phương sai bằng 4 và $16(15)$ số hạng hiệp phương sai bằng $0{,}4$. Do đó $\operatorname{Var}(\bar W)=4[1+15(0{,}1)]/16=0{,}625$ g$^2$, cho sai số chuẩn $0{,}791$ g. Với giả thiết độc lập, con số chỉ là $0{,}5$ g. Đối chiếu mô hình hai chỉ báo bằng hàm `paired_flags` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py).

### Bài tập mở rộng và lời giải

3. Hai chế độ có xác suất 0,6 và 0,4; trung bình tương ứng 4 và 9; phương sai 4 và 9. So sánh phương sai của trung bình mười phép đo cùng chế độ với mười phép đo có chế độ chọn lại độc lập. **Lời giải.** Trung bình chung là 6. Phương sai trong và giữa chế độ đều bằng 6. Hai thiết kế cho $6/10+6=6{,}6$ và $12/10=1{,}2$. Lấy mẫu bootstrap từng bản ghi trong một chế độ không tái tạo được thành phần giữa các chế độ.
4. Khối lượng mỗi gói có độ lệch chuẩn 4 g. Cần bao nhiêu gói độc lập cùng phân phối để xác suất trung bình lệch ít nhất 1 g không quá 0,05? **Lời giải.** Cận Chebyshev là $16/n$, do đó 320 gói là đủ. Nếu có mô hình chuẩn chính xác, điều kiện $1{,}96(4)/\sqrt{n}\le1$ cho $n=62$ sau khi làm tròn lên. Cỡ mẫu nhỏ hơn đi cùng giả thiết mạnh hơn về hình dạng phân phối.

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

### Ước lượng hợp lý cực đại và sai số bình phương

Tham số $p$ mô tả quần thể. Quy tắc $\hat p=K/n$ là một biến ngẫu nhiên trước khi lấy mẫu, còn số $k/n$ tính sau quan sát là giá trị ước lượng. Với các phép thử Bernoulli độc lập cùng xác suất, log-hợp lý bỏ qua hằng số là $\ell(p)=k\log p+(n-k)\log(1-p)$. Nếu $0<k<n$, giải $k/p-(n-k)/(1-p)=0$ cho $\hat p=k/n$. Đạo hàm bậc hai âm trong $(0,1)$ nên nghiệm là cực đại duy nhất. Khi $k=0$ hoặc $k=n$, nghiệm nằm ở biên.

Tính tuyến tính cho $E\hat p=p$ và tính độc lập cho $\operatorname{Var}(\hat p)=p(1-p)/n$. Với ước lượng $T$ có mômen bậc hai hữu hạn, tách $T-\theta=(T-ET)+(ET-\theta)$ rồi bình phương sẽ được $E[(T-\theta)^2]=\operatorname{Var}(T)+(ET-\theta)^2$. Xét ước lượng làm trơn $(K+1)/(n+2)$. Độ chệch bằng $(1-2p)/(n+2)$, phương sai bằng $np(1-p)/(n+2)^2$. Nếu $n=4,p=0{,}5$, độ chệch bằng 0 và phương sai là $1/36$ thay vì $1/16$. Nhưng khi $p=0$, $K/n$ luôn cho đúng 0 còn ước lượng làm trơn có sai số bình phương $1/36$. Đánh giá một ước lượng phải kèm giá trị tham số hoặc miền tham số và hàm tổn thất.

### Một dự báo xác suất 20% có được hiệu chuẩn tốt?

Giữ cố định mô hình đã gán dự báo 0,20 cho mọi chi tiết trong một nhóm. Trên 40 chi tiết mới độc lập có 12 chi tiết hỏng. Tỷ lệ quan sát là 0,30, độ lệch hiệu chuẩn quan sát bằng 0,10. Khoảng Wilson 95% cho tỷ lệ nhóm là $[0{,}18075;0{,}45430]$; trừ dự báo cố định cho khoảng của độ lệch $[-0{,}01925;0{,}25430]$. Nếu dung sai kỹ thuật yêu cầu độ lệch tuyệt đối tối đa 0,05, việc khoảng chứa 0 vẫn chưa đủ để xác nhận yêu cầu. Khoảng còn chứa những sai lệch lớn hơn dung sai.

Điểm Brier là trung bình của $(y_i-q)^2$. Ở đây $[12(1-0{,}20)^2+28(0-0{,}20)^2]/40=0{,}22$. Đặt $\hat p=\sum_i y_i/n$, khai triển quanh $\hat p$ cho

$$
\frac1n\sum_i(y_i-q)^2=\hat p(1-\hat p)+(\hat p-q)^2.
$$

Giá trị 0,22 gồm độ biến thiên nhãn $0{,}30(0{,}70)=0{,}21$ và bình phương độ lệch 0,01. Cập nhật $q$ thành 0,30 giảm điểm trên mẫu này xuống 0,21 nhưng đã dùng cùng dữ liệu để chọn dự báo. Sau khi cập nhật phải dành dữ liệu mới để đo hiệu năng. Nếu một đợt độc lập khác ghi 56 lỗi trong 200 chi tiết nhận cùng dự báo 0,20, khoảng Wilson mới là $[0{,}22237;0{,}34592]$. Dù tỷ lệ 0,28 gần dự báo hơn 0,30, khoảng mới hẹp đến mức không chứa 0,20.

### Chọn đối tượng cho phát biểu về độ bất định

Trước khi tính khoảng, chỉ rõ đơn vị lấy mẫu, quần thể đích và đại lượng cần ước lượng. Khoảng cho trung bình đường kính khác khoảng dự báo một trục mới. Khoảng cho tỷ lệ hỏng của một nhóm điểm số phải gắn với một mô hình và ranh giới nhóm đã ấn định. Nếu chọn nhóm có độ lệch lớn nhất sau khi xem nhãn, mức bao phủ danh nghĩa của riêng một nhóm chưa kiểm soát được phát hiện đã qua lựa chọn. Tương tự, các khung hình kế tiếp của cùng một sản phẩm không tạo thành số sản phẩm độc lập tương ứng. [Tính điểm Brier và khoảng Wilson bằng calibration_group](../labs/en/01_probability_and_statistics.py)

### Bài tập và lời giải

1. Mười sáu mẫu độc lập từ một quá trình chuẩn có trung bình mẫu 12,4 mm và độ lệch chuẩn mẫu 0,8 mm. Lập khoảng 95% với $t_{0{,}975,15}=2{,}131$.
2. Độ lệch chuẩn đã biết bằng 1,2 mm. Cần ít nhất bao nhiêu quan sát độc lập để khoảng chuẩn 95% có sai số biên không quá 0,3 mm, nếu mô hình chuẩn phù hợp?

**Lời giải.** (1) Sai số biên là $2{,}131(0{,}8)/4=0{,}4262$ mm. Khoảng tương ứng là $[11{,}9738;\,12{,}8262]$ mm. (2) Giải $1{,}96(1{,}2)/\sqrt n\le0{,}3$ được $n\ge61{,}4656$. Làm tròn lên thành 62. Nếu 1,2 chỉ là giá trị ước lượng sơ bộ, thiết kế cỡ mẫu này phụ thuộc vào độ chính xác của giá trị đó. Hai hàm `mean_interval` và `wilson_interval` trong [mã thực hành](../labs/01_xac_suat_thong_ke.py) tính lại các khoảng từ dữ liệu.

### Bài tập mở rộng và lời giải

3. Hai mẫu độc lập có chung xác suất lỗi gồm 3 lỗi trên 10 và 8 lỗi trên 40. Hãy gộp chúng, rồi xét trường hợp hai ca có tỷ lệ khác nhau. **Lời giải.** Hàm hợp lý chung tỷ lệ với $p^{11}(1-p)^{39}$ nên cực đại tại $11/50=0{,}22$. Trung bình không trọng số của hai tỷ lệ là 0,25 vì đã cho mẫu 10 chi tiết trọng số bằng mẫu 40. Nếu hai tỷ lệ khác nhau, ước lượng riêng là 0,30 và 0,20. Muốn quy về một tỷ lệ vận hành phải biết trọng số hai ca khi triển khai.
4. Năm mươi phép thử độc lập trên cùng cấu hình đều không hỏng. Lập cận trên một phía 95% cho xác suất hỏng và tìm cỡ mẫu đủ để cận xuống 1% khi vẫn không có lỗi. **Lời giải.** Giải $(1-p_U)^n=0{,}05$ cho $p_U=1-0{,}05^{1/n}$. Với $n=50$ thu được 0,05816. Điều kiện $n\ge\log(0{,}05)/\log(0{,}99)=298{,}073\ldots$ cho tối thiểu 299 lượt. Cấu hình phải được ấn định trước khi dùng các lượt này để kiểm chứng.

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

### Vì sao hệ số góc thay đổi giữa các lần hiệu chuẩn?

Trong mô hình tuyến tính $Y_i=\beta_0+\beta_1 x_i+\varepsilon_i$ với các mức $x_i$ cố định, đặt $S_{xx}=\sum_i(x_i-\bar x)^2>0$. Thế mô hình vào công thức hệ số góc bình phương tối thiểu và dùng $\sum_i(x_i-\bar x)=0$, ta có

$$
b_1=\beta_1+\frac{\sum_i(x_i-\bar x)\varepsilon_i}{S_{xx}}.
$$

Nếu sai số có kỳ vọng điều kiện bằng 0, ước lượng không chệch với các mức đã chọn. Nếu sai số không tương quan và cùng phương sai $\sigma^2$, ta có $\operatorname{Var}(b_1)=\sigma^2/S_{xx}$. Trải các mức điện áp xa hơn làm tăng độ chính xác của hệ số góc khi quan hệ thực còn tuyến tính. Giả thiết chuẩn cần cho khoảng Student chính xác trong mẫu nhỏ; phép tính hệ số vẫn thực hiện được không cần giả thiết ấy.

Phần dư $e_i=y_i-b_0-b_1x_i$ thỏa $\sum_i e_i=0$ và $\sum_i x_i e_i=0$ theo phương trình chuẩn. Điều này tự động triệt tiêu tương quan tuyến tính giữa phần dư và $x$ khi hai phương sai dương. Với $x=(-1,0,1)$ và $y=(1,0,1)$, đường thẳng ước lượng là hằng số $2/3$, phần dư $(1/3,-2/3,1/3)$ vẫn có hình chữ U. Trong ví dụ năm mức điện áp, $S_{yy}=30$, tương quan mẫu bằng $17/\sqrt{10(30)}=0{,}9815$ và $R^2=1-1{,}10/30=0{,}9633$. Những con số này mô tả năm quan sát dùng để khớp.

### Dự báo trung bình, dự báo cá thể và kiểm tra trên linh kiện mới

Tại điện áp $x_0$, trung bình ước lượng là $\hat y_0=\bar y+b_1(x_0-\bar x)$. Do trọng số trong công thức hệ số góc có tổng bằng 0 nên $\bar y$ và $b_1$ có hiệp phương sai bằng 0 khi sai số không tương quan và cùng phương sai. Đặt $h_0=1/n+(x_0-\bar x)^2/S_{xx}$ và $s=\sqrt{SSE/(n-2)}$. Sai số chuẩn của trung bình khớp bằng $s\sqrt{h_0}$. Một phép đo tương lai có thêm sai số riêng độc lập, nên sai số chuẩn dự báo là $s\sqrt{1+h_0}$.

Tại 4 V, dự báo bằng 8,7 µm, $s=\sqrt{1{,}10/3}=0{,}6055$ µm và $h_0=0{,}30$. Giả sử sai số độc lập, có phân phối chuẩn và phương sai không đổi, hệ số Student với ba bậc tự do là 3,1824. Khoảng tin cậy 95% cho đáp ứng trung bình là $8{,}7\pm3{,}1824(0{,}33166)$, tức $[7{,}6445;9{,}7555]$ µm. Khoảng dự báo 95% cho một phép đo là $8{,}7\pm3{,}1824(0{,}69041)$, tức $[6{,}5028;10{,}8972]$ µm.

Giữ đường thẳng cố định trước khi đo hai linh kiện mới tại 2 và 4 V. Dự báo là 5,3 và 8,7 µm, kết quả đo là 6 và 9 µm. Sai số bình phương trung bình kiểm tra bằng $[(6-5{,}3)^2+(9-8{,}7)^2]/2=0{,}29$ µm². Trên dữ liệu khớp, $SSE/5=0{,}22$ µm² là sai số bình phương trung bình, còn $SSE/3$ là ước lượng phương sai sau khi đã khớp hai hệ số. Khi lập tập kiểm tra cần giữ tất cả các ảnh của cùng linh kiện ở cùng một phía. Nếu mục tiêu là ca tương lai, cả tham số chuẩn hóa đặc trưng cũng phải được tính từ các ca có trước. [Thực hành kiểm định, dự báo và so sánh cặp](../labs/en/01_probability_and_statistics.py)

### Bài tập và lời giải

1. Nếu quan sát ba lỗi trong kế hoạch lấy mẫu trên, người vận hành sẽ quyết định gì? Việc chấp nhận lô theo quy tắc này cho phép kết luận gì về tỷ lệ thật?
2. Tính giá trị dự đoán tại 4 V và phần dư của quan sát tương ứng. Vì sao cần thận trọng khi dùng đường thẳng để dự đoán tại 10 V?

**Lời giải.** (1) Với ba lỗi, giá trị $p=0{,}075484>0{,}05$, nên mẫu chưa cho đủ bằng chứng để bác bỏ $H_0$. Lực kiểm định vừa tính cho thấy một tỷ lệ thật cao hơn ngưỡng vẫn có thể dẫn tới quyết định này. (2) Tại 4 V, $\hat y=8{,}7$ µm, phần dư $y-\hat y=8-8{,}7=-0{,}7$ µm. Mức 10 V nằm ngoài khoảng 1–5 V đã khảo sát. Chẳng hạn, sự bão hòa của đầu dò có thể làm thay đổi hệ số góc ở vùng này. Dùng `binomial_range` để khảo sát lực kiểm định và `fit_line` để kiểm tra các hệ số trong [mã thực hành](../labs/01_xac_suat_thong_ke.py).

### Bài tập mở rộng và lời giải

3. Phần dư của mô hình A trên bốn linh kiện mới là $(1,2,0,3)$ và của B là $(1,1,2,1)$ µm. So sánh trên cùng linh kiện. **Lời giải.** Sai số bình phương trung bình của A và B là 3,50 và 1,75 µm². Hiệu tổn thất B trừ A là $(0,-3,4,-8)$, trung bình $-1{,}75$ µm². Độ lệch chuẩn mẫu của bốn hiệu là 5,058, sai số chuẩn của trung bình là $5{,}058/\sqrt4=2{,}529$ µm² nếu các linh kiện độc lập. B có lợi hơn về trung bình mẫu dù dấu lợi ích thay đổi theo linh kiện.
4. Thử mười cấu hình bằng mười kiểm định độc lập. Khi cả mười giả thuyết gốc đều đúng, mỗi kiểm định bác bỏ nhầm với xác suất 0,05. Xác suất có ít nhất một lần bác bỏ nhầm bằng bao nhiêu? **Lời giải.** Tính qua biến cố bổ sung được $1-0{,}95^{10}=0{,}40126$. Khi các kiểm định phụ thuộc, bất đẳng thức hợp cho xác suất trên không quá tổng các mức. Chọn mức 0,005 cho từng kiểm định giữ tổng ở 0,05. Công suất trước một sai lệch cụ thể cần được tính riêng.

### Từ một xác suất đến thời điểm phát tín hiệu

Xác suất chỉ báo bằng 1 ở mỗi lần đo là 10%. Nếu biểu đồ chỉ phát tín hiệu sau hai lần liên tiếp như vậy, trạng thái còn phụ thuộc vào lần đo trước. Hãy giải thích vì sao xác suất của một cặp bằng 0,01 dưới giả thiết độc lập, nhưng từ lúc khởi động phải đợi trung bình 110 lần đo. [Tính phân phối của thời điểm phát tín hiệu](vi/11-monitoring-and-feedback.md)
