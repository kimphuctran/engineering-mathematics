# Cơ sở toán học của Human-Centered Learning Mechanics

Một mô hình phân loại rung động của động cơ công nghiệp vẫn cho đúng các điểm dự báo như hôm qua, dù thể tích mà các đặc trưng bên trong chiếm giữ đã giảm một nửa. Kỹ sư bảo trì có nên chấp nhận bản cập nhật? Một mô hình khác có độ chính xác trung bình cao hơn nhưng bỏ sót nhiều hư hỏng hơn ở chế độ tốc độ thấp. Có nên đưa mô hình thứ hai vào vận hành? Câu hỏi đầu tiên liên quan đến những thay đổi mà phép đo có thể nhận ra. Câu hỏi thứ hai đòi hỏi xác định những điều kiện vận hành mà quy tắc chấp nhận cần bảo vệ. Muốn trả lời bằng toán học, ta phải chỉ rõ đại lượng quan sát được, phân phối trong vận hành và quy tắc ra quyết định.

Hai công trình của Kim Phuc Tran là điểm tựa cho chương này. Trong nghiên cứu giám sát quá trình bằng thống kê, Tran và cộng sự xây dựng biểu đồ kiểm soát cho dữ liệu thành phần và đánh giá độ dài loạt chạy bằng xấp xỉ chuỗi Markov. Trong bản tiền ấn phẩm năm 2026 về Human-Centered Learning Mechanics (HCLM), Tran khảo sát những thay đổi của biểu diễn mà người sử dụng có thể quan sát, thực hiện và chấp nhận theo những giới hạn rủi ro đã chọn. Đặt hai công trình cạnh nhau có ích cho việc học toán kỹ thuật. Người kỹ sư bắt đầu bằng việc xác định đối tượng quan sát và biến cố cần quan tâm, rồi mới suy ra quyết định mà chứng cứ hiện có cho phép. Các ví dụ số dưới đây được xây dựng riêng cho giáo trình. [Tran và cộng sự, 2018](https://doi.org/10.1002/qre.2260) · [Tran, 2026, arXiv v4](https://arxiv.org/abs/2605.22940v4)

## Từ giám sát quá trình đến thời gian chờ báo động

Trong giám sát quá trình bằng thống kê (*statistical process monitoring*, SPM), thứ tự thời gian của các quan sát có ý nghĩa. Kiểm soát quá trình bằng thống kê (*statistical process control*, SPC) sử dụng những công cụ như biểu đồ kiểm soát để nhận biết dấu hiệu quá trình đã thay đổi so với trạng thái tham chiếu ổn định. Giới hạn kiểm soát được hiệu chỉnh theo phân phối tham chiếu. Giới hạn kỹ thuật do yêu cầu của ứng dụng quyết định. Một điểm vượt giới hạn kiểm soát là căn cứ để điều tra. Sản phẩm vi phạm giới hạn kỹ thuật có thể gây hậu quả ngay cả khi quá trình đã ổn định suốt nhiều tháng.

Xét một biểu đồ có trạng thái bình thường 0, trạng thái cảnh báo 1 và một trạng thái hấp thụ khi phát báo động. Giả sử ma trận xác suất chuyển sau một quan sát, chỉ tính hai trạng thái chưa báo động, bằng

$$
Q=\begin{pmatrix}0.94&0.04\\0.15&0.75\end{pmatrix}.
$$

Tổng mỗi hàng nhỏ hơn một. Phần xác suất còn thiếu là xác suất phát báo động ở lần quan sát kế tiếp, bằng 0,02 khi đang ở trạng thái 0 và 0,10 khi đang ở trạng thái 1. Gọi $T$ là số quan sát từ hiện tại đến lần báo động đầu tiên, tính cả quan sát gây báo động. Đặt $t_i=\mathbb E[T\mid X_0=i]$, trong đó $X_0$ là trạng thái khởi đầu. Lấy kỳ vọng theo kết quả của lần quan sát đầu tiên cho $t_i=1+\sum_jQ_{ij}t_j$. Nếu báo động ngay ở lần đó, ta đã dùng một quan sát và số quan sát còn chờ bằng không. Tổng mỗi hàng của $Q$ không vượt 0,98 nên xác suất chưa có báo động sau $k$ bước không vượt $0.98^k$. Vì thế hai kỳ vọng hữu hạn và hệ phương trình có nghiệm duy nhất. Giải hệ cho $t_0=290/9$, $t_1=70/3$. Nếu lấy nghịch đảo xác suất báo động ban đầu ở trạng thái 0, ta thu được 50. Sai lệch xuất hiện vì biểu đồ có thể chuyển sang trạng thái cảnh báo trước khi báo động.

Khi giám sát một mô hình đang học, cần phân biệt xác suất báo động ở trạng thái hiện tại, số kỳ quan sát trung bình cho đến báo động đầu tiên (*average run length*, ARL) và xác suất chấp nhận một mô hình có rủi ro vượt giới hạn. Ba đại lượng này trả lời ba câu hỏi khác nhau. Nếu quy định vận hành yêu cầu giữ nguyên mô hình và xem lại các lần chạy động cơ sau khi có báo động, quy định đó phải được viết vào thiết kế. Riêng số kỳ chờ trung bình chưa xác định được hành động tiếp theo.

## Lý thuyết thông tin và hình học ma trận: đại lượng nào đã giảm?

Gọi $z_i\in\mathbb R^p$ là vectơ đặc trưng thu được từ bản ghi kiểm tra thứ $i$. Xếp $m\geq2$ vectơ hàng $z_i^\top$ thành ma trận $Z$. Ký hiệu $\bar z$ là vectơ trung bình mẫu. Ta định nghĩa ma trận hiệp phương sai mẫu $C$ và đại lượng vô hướng $H_\nu$ như sau.

$$
C=\frac{1}{m-1}\sum_{i=1}^{m}(z_i-\bar z)(z_i-\bar z)^\top,\qquad
H_\nu=\frac{1}{2p}\log\det(I_p+C/\nu).
$$

Ở đây $\nu>0$ là phương sai nhiễu tham chiếu cố định, cùng đơn vị với các trị riêng của $C$. Ký hiệu $I_p$ là ma trận đơn vị cấp $p$ và $\log$ là lôgarit tự nhiên. Khi các đặc trưng ban đầu có đơn vị vật lý khác nhau, cần nêu cách chuẩn hoá trước khi giả thiết nhiễu có cùng phương sai theo mọi hướng. Giữ cố định quy ước này giúp ta so sánh hai mô hình. Nếu tất cả các đặc trưng được nhân với ba thì $C$ tăng chín lần. Nhân cả $\nu$ với chín sẽ giữ $H_\nu$ nguyên vẹn. Giữ nguyên giá trị cũ của $\nu$ sẽ làm thay đổi tỷ số tín hiệu trên nhiễu mà ta ngầm sử dụng.

Gọi $\lambda_1,\ldots,\lambda_p$ là các trị riêng của $C$. Tổng $pH_\nu$ bằng $\frac12\sum_j\log(1+\lambda_j/\nu)$. Công thức này có cách hiểu chính xác trong lý thuyết thông tin. Cho một vectơ đặc trưng Gaussian có hiệp phương sai tổng thể $C$ đi qua một kênh cộng nhiễu Gaussian độc lập, có phương sai $\nu$ trên mỗi toạ độ. Tổng trên bằng thông tin tương hỗ giữa vectơ đặc trưng và quan sát có nhiễu. Có thể chứng minh bằng cách lấy entropy vi phân của đầu ra trừ entropy vi phân của nhiễu. Với cùng hiệp phương sai, phân phối Gaussian cho entropy đầu ra lớn nhất, nên biểu thức cũng là một cận trên đối với các phân phối đầu vào tổng quát. Nếu thay hiệp phương sai tổng thể bằng hiệp phương sai tính trên một lô dữ liệu, ta thu được một thống kê mô tả lô đó. Muốn biết tần suất bỏ sót hư hỏng vẫn phải quan sát kết quả dự báo và trạng thái hư hỏng thực.

Xét hai đặc trưng không thứ nguyên có $C_{11}=4$, $C_{12}=C_{21}=2$ và $C_{22}=3$. Tầng đầu ra chỉ dùng đặc trưng thứ nhất để tính điểm cho động cơ. Nhân đặc trưng thứ hai với $\gamma$ và giữ nguyên tầng đầu ra. Điểm dự báo được giữ nguyên trên từng bản ghi. Với $\nu=1$, ta tính được định thức bằng phép nhân thông thường.

$$
\det(I_2+C_\gamma)=5(1+3\gamma^2)-4\gamma^2=5+11\gamma^2.
$$

Trước khi thay đổi, $H_1=\log(16)/4$. Đặt $\gamma=0$ cho $H_1=\log(5)/4$. Như vậy đại lượng này đã giảm $\log(16/5)/4\approx0{,}2908$ nat trên mỗi toạ độ, trong khi mọi điểm dự báo đều giữ nguyên. Tại sao giá trị sau cùng là nhỏ nhất trong *mọi* biểu diễn hai chiều giữ nguyên toạ độ thứ nhất? Gọi $v$ là phương sai của một toạ độ thứ hai thay thế bất kỳ và $c$ là hiệp phương sai của nó với toạ độ thứ nhất. Bất đẳng thức Cauchy–Schwarz cho $c^2\leq4v$. Do đó $5(1+v)-c^2\geq5+v\geq5$. Chọn toạ độ thứ hai là hằng số sẽ đạt dấu bằng. Đây là chứng minh sơ cấp trong hai chiều của bài toán tìm mức thấp nhất khi tầng đầu ra được giữ cố định. Bản HCLM dùng phần bù Schur có chính quy hoá để phân tích trường hợp tổng quát. Nếu bộ phận chẩn đoán khác còn đọc toạ độ thứ hai, ta phải đưa cả đầu ra chẩn đoán đó vào yêu cầu bảo toàn. [HCLM, mục 3](https://arxiv.org/html/2605.22940v4#S3)

## Hình học vi phân và điều khiển phản hồi: thay đổi nào quan sát được?

Gọi $\theta$ là vectơ tham số có thể huấn luyện. Gom các điểm dự báo muốn theo dõi thành $F(\theta)$ và ký hiệu ma trận Jacobi của ánh xạ này là $J$. Tính khả vi cho $F(\theta+\eta w)=F(\theta)+\eta Jw+o(\eta)$ khi bước $\eta$ đủ nhỏ. Mọi hướng $w$ thoả $Jw=0$ đều giữ nguyên các điểm đã chọn đến bậc nhất. Kết luận gắn với tập quan sát đã khai báo. Ở ví dụ trước, cấu trúc tuyến tính của tầng đầu ra giúp ta chứng minh được một tính chất mạnh hơn: sự bằng nhau chính xác cho mọi mức co $\gamma$.

Chọn ma trận đối xứng xác định dương $M$ để đo độ lớn của vận tốc cập nhật theo công thức $\|w\|_M^2=w^\top Mw$. Các vận tốc quan sát được tạo thành phần bù trực giao theo $M$ của không gian nghiệm $\ker J$. Muốn tính phép chiếu tương ứng, hãy tìm vectơ ngắn nhất cho cùng đạo hàm quan sát được với vận tốc đề xuất $w$.

$$
\min_u \tfrac12u^\top Mu \quad\text{với điều kiện } Ju=Jw.
$$

Điều kiện dừng cho $Mu=J^\top y$, với $y$ là vectơ nhân tử. Thế vào phương trình ràng buộc, ta thu được phép chiếu $P=M^{-1}J^\top(JM^{-1}J^\top)^\dagger J$, trong đó dấu $\dagger$ ký hiệu nghịch đảo giả Moore–Penrose. Các phép đo trùng lặp có thể khiến ma trận giữa trở nên suy biến. Bài toán vẫn chỉ có một vectơ nghiệm vì hàm mục tiêu lồi nghiêm ngặt. Khi tính bằng số, dung sai để xác định hạng ma trận có thể quyết định việc giữ hay loại một hướng ít tác động lên quan sát. Vì vậy phải lưu cả ma trận xác định metric, tập mẫu dùng để quan sát và dung sai.

Gọi $L(\theta)$ là hàm mất mát của nhiệm vụ, $H(\theta)$ là thống kê biểu diễn đã chọn. Hai gradient tương ứng là $g$ và $h$. Trong hệ toạ độ Euclid, vận tốc tham chiếu bằng $-g$. Khi mọi hướng đều được phép, hệ số phản hồi vô hướng $\beta\geq0$ bổ sung vận tốc $-\beta h$. Chọn $g=(2,0)^\top$ và $h=(-1,2)^\top$. Theo vận tốc $w=-g-\beta h$, các đạo hàm theo hướng là

$$
g^\top w=-4+2\beta,\qquad h^\top w=2-5\beta.
$$

Kỹ sư yêu cầu bảo toàn ít nhất ba phần tư tốc độ giảm mất mát ban đầu và giảm đại lượng thông tin ít nhất $1/4$ đơn vị mỗi đơn vị thời gian học. Hai yêu cầu trở thành $-4+2\beta\leq-3$ và $2-5\beta\leq-1/4$. Vậy $9/20\leq\beta\leq1/2$. Lấy $\beta=0{,}48$, hai đạo hàm lần lượt bằng $-3{,}04$ và $-0{,}40$. Tăng hệ số quá mức sẽ vi phạm tốc độ giảm mất mát mà kỹ sư đã yêu cầu.

Bây giờ chọn $F(\theta)=\theta_1$. Phần can thiệp theo thông tin chỉ còn thành phần nằm ngang $Ph=(-1,0)^\top$. Vận tốc tham chiếu $-g$ giữ nguyên. Tốc độ thay đổi thông tin trở thành $2-\beta$, nên $\beta$ phải đạt ít nhất $9/4$, trong khi ràng buộc nhiệm vụ vẫn cho $\beta\leq1/2$. Hai kết quả khác nhau có lý do vật lý. Bộ điều khiển thứ nhất đạt phần lớn mức nén bằng cách di chuyển theo toạ độ mà các phép đo chưa từng quan sát. Với bộ điều khiển thứ hai, miền hệ số chấp nhận được đã rỗng. Người vận hành có thể xem xét lại yêu cầu, bổ sung phép đo có cơ sở hoặc giữ nguyên mô hình đang được phép sử dụng.

### Phép tính biến phân và vận tải tối ưu: phân phối của các mô hình đã học

Huấn luyện cùng một tham số hiệu chuẩn vô hướng nhiều lần với các nguồn nhiễu độc lập. Một quỹ đạo cho biết một kết quả, còn mật độ $\rho(t,x)$ mô tả phân phối của giá trị tham số $x$ qua các lần lặp. Trong bản HCLM tháng 5 năm 2026, Tran xét động lực học ở cấp độ phân phối này. Cấu trúc hình học xuất phát từ vận tải tối ưu. Bình phương khoảng cách Wasserstein giữa hai phân phối có mômen cấp hai hữu hạn là giá trị nhỏ nhất của $\mathbb E[(X-Y)^2]$ trên tất cả các phân phối chung nhận hai phân phối đã cho làm phân phối biên. Chi phí dịch chuyển khối lượng xác suất do đó phụ thuộc vào quãng đường dịch chuyển. [HCLM v1, mục 6.4](https://arxiv.org/html/2605.22940v1#S6.SS4) · [Jordan, Kinderlehrer và Otto, 1998](https://doi.org/10.1137/S0036141096303359)

Chọn hàm thế cố định $U(x)=ax^2/2$ với $a>0$ và hệ số khuếch tán $D>0$. Với mật độ trơn, dương và có tích phân bằng một, xét năng lượng tự do $\mathcal F[\rho]$ cùng dòng xác suất $j$ sau đây.

$$
\mathcal F[\rho]=\int_{\mathbb R}(U\rho+D\rho\log\rho)\,dx,\qquad
j=-\rho\,\partial_x(U+D\log\rho).
$$

Định luật bảo toàn $\partial_t\rho=-\partial_xj$ cho phương trình Fokker–Planck $\partial_t\rho=\partial_x(ax\rho)+D\partial_{xx}\rho$. Hai số hạng mô tả chuyển động trôi về điểm không và sự lan rộng do khuếch tán. Giả sử các tích phân hữu hạn và các đại lượng giảm đủ nhanh ở vô cực để các số hạng biên triệt tiêu. Lấy đạo hàm của $\mathcal F$ dọc quỹ đạo phân phối rồi tích phân từng phần, ta được $d\mathcal F/dt=-\int\rho\,|\partial_x(U+D\log\rho)|^2\,dx\leq0$. Năng lượng tự do của phân phối giảm dù một quỹ đạo ngẫu nhiên riêng lẻ có thể tăng thế năng sau một bước. Tại mật độ dừng có dòng xác suất bằng không, $U+D\log\rho$ là hằng số. Chuẩn hoá mật độ cho phân phối Gaussian có trung bình bằng không và phương sai $D/a$. Chọn $D=0{,}02$ và $a=0{,}5$ cho phương sai 0,04 đúng bằng kết quả ở chương giám sát quá trình phía trước.

Ở đây entropy xuất hiện trong hai phép đo. Tích phân $\int\rho\log\rho$ bằng đối của entropy vi phân của phân phối **trên các giá trị tham số**. Đại lượng $H_\nu$ ở phần trên tóm tắt hiệp phương sai **trên những đầu vào dùng để quan sát**, khi tham số được giữ cố định. Hai phép tính cần hai thí nghiệm lấy mẫu khác nhau. Đo đại lượng thứ hai trên một mô hình đã huấn luyện chưa đủ để suy ra đại lượng thứ nhất. Bản HCLM tháng 12 đặt thêm yêu cầu riêng cho thay đổi dự báo quan sát được và các rủi ro cần bảo vệ.

## Tối ưu lồi và lý thuyết điều khiển: giới hạn có cùng thoả được không?

Sau khi tuyến tính hoá cục bộ, nhiều yêu cầu trên cùng vận tốc có dạng $d_j^\top w\leq b_j$. Vectơ $d_j$ là gradient. Vế phải có đơn vị biến thiên của đại lượng được xét trên một đơn vị thời gian học. Chẳng hạn, một điều kiện hạn chế tốc độ tăng mất mát do bỏ sót hư hỏng ở tốc độ thấp, còn điều kiện khác buộc mất mát trung bình phải giảm. Ta có thể chứng minh các điều kiện xung đột bằng cách tổ hợp chúng với trọng số không âm. Giả sử cơ cấu tác động vô hướng $u$ chịu hai ràng buộc đã chuẩn hoá $u\leq0{,}1$ và $-u\leq-0{,}3$. Lấy trung bình hai bất đẳng thức sẽ cho $0\leq-0{,}1$, một mâu thuẫn. Hơn nữa, với bất kỳ $u$ nào, mức vi phạm lớn nhất trong hai hàng cũng ít nhất bằng $0{,}1$ vì trung bình đại số hai mức vi phạm luôn bằng $0{,}1$. Tại $u=0{,}2$, cả hai đều bằng $0{,}1$. Vậy đây là giá trị vi phạm nhỏ nhất có thể đạt, kể cả khi biên độ tác động không bị hạn chế. Khi mỗi hàng đo một đại lượng khác đơn vị, cần ấn định trước hệ số dương chuẩn hoá từng hàng. Phép lập luận hình học này là cơ sở để hiểu chứng nhận minimax trong HCLM. [HCLM, mục 4](https://arxiv.org/html/2605.22940v4#S4) · [Boyd và Vandenberghe, *Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/)

Một bảo đảm trên đạo hàm cần được kiểm tra lại với bước cập nhật hữu hạn. Xét trạng thái một chiều $s=0{,}8$, rủi ro $R(s)=s^2$, giới hạn bằng 1 và vận tốc $w=-4$. Rủi ro ban đầu bằng 0,64, đạo hàm theo hướng bằng $2sw=-6{,}4$. Với bước $\eta=0{,}5$, trạng thái mới bằng $-1{,}2$ và rủi ro tăng lên 1,44. Khai triển hàm bậc hai cho giá trị chính xác sau một bước là $0{,}64-6{,}4\eta+16\eta^2$. Khoảng độ dài bước không âm thoả giới hạn là $[0,\,0{,}45]$. Ở $\eta=0{,}45$, quỹ đạo chạm phía đối diện của miền cho phép. Độ cong có thể quyết định kết quả dù đạo hàm ban đầu hướng mạnh vào trong miền.

Với rủi ro khả vi tổng quát, giả sử gradient là $K$-Lipschitz trên cả đoạn cập nhật theo metric Euclid. Giả sử thêm sai số theo chuẩn của gradient đo được $\hat q$ không quá $\varepsilon$. Lấy tích phân đạo hàm theo hướng dọc đoạn cập nhật rồi dùng bất đẳng thức Cauchy–Schwarz, ta được

$$
R(\theta+\eta w)\leq R(\theta)+\eta\hat q^\top w+
\eta\varepsilon\|w\|+\tfrac12 K\eta^2\|w\|^2.
$$

Nếu vế phải thấp hơn ngưỡng đã khai báo thì bước cập nhật thoả ngưỡng theo các giả thiết trên. Khi giá trị rủi ro hiện tại cũng được ước lượng từ dữ liệu có nhiễu, cần cộng thêm biên sai số riêng cho giá trị đầu. Sai số gradient, sai số rủi ro ban đầu và độ cong có đơn vị khác nhau, tác động qua những số hạng khác nhau. Người vận hành có thể nhận ra số hạng nào đang ngăn việc chấp nhận và cân nhắc giảm bước hoặc cải thiện phép đo.

### Theo dõi một giới hạn thay đổi theo thời gian

Điều khiển phản hồi có thêm yếu tố thời gian khi người giám sát thay đổi giới hạn. Gọi $R(t)$ là rủi ro dọc quỹ đạo có điều khiển, $\tau(t)$ là giới hạn trên khả vi và $e(t)=R(t)-\tau(t)$ là độ vượt ngưỡng có dấu. Giả sử bộ điều khiển duy trì $\dot e(t)\leq-k e(t)$ trên toàn khoảng xét với hằng số $k>0$. Nhân hai vế với $\exp(kt)$ rồi xét đạo hàm của tích $\exp(kt)e(t)$. Đạo hàm này không dương nên

$$
e(t)\leq e(0)\exp(-kt).
$$

Nếu trạng thái ban đầu nằm ngay tại hoặc dưới giới hạn, rủi ro tiếp tục nằm trong giới hạn chừng nào điều kiện đạo hàm còn được duy trì. Nếu bắt đầu ở phía trên, cận trên sẽ giảm theo hàm mũ nhưng có thể còn dương tại mọi thời điểm hữu hạn. Phép so sánh một phía cũng cho phép rủi ro giảm nhanh hơn nhiều so với đường biên. Để xác định chính xác thời điểm cắt ngưỡng hoặc giới hạn sai số theo cả hai phía cần thêm thông tin.

Chẳng hạn, giả sử $e=-0{,}04$ và $k=2$ mỗi giờ. Khi giới hạn giữ nguyên, tại thời điểm đó điều kiện đạo hàm cho phép rủi ro tăng với tốc độ tối đa 0,08 đơn vị mỗi giờ. Nếu người giám sát siết giới hạn với tốc độ 0,10 đơn vị mỗi giờ, vẫn ở đúng trạng thái ấy, rủi ro phải thoả $\dot R\leq-0{,}02$ đơn vị mỗi giờ. Giá trị rủi ro đo được vẫn như trước. Sự khác nhau nằm ở phần biên độ mà quy định sẽ dành cho vận hành trong thời gian sắp tới. Đó là lý do phải đưa đạo hàm của giới hạn vào điều kiện điều khiển. [HCLM, mục 4](https://arxiv.org/html/2605.22940v4#S4)

## Học thống kê: bằng chứng nào đủ để đưa mô hình vào sử dụng?

Giả sử đã cố định mô hình trước khi đánh giá trên một tập mới gồm những lần chạy động cơ tốc độ thấp có hư hỏng, được lấy độc lập từ tổng thể vận hành cần bảo vệ. Với mỗi lần chạy, ghi 1 nếu mô hình bỏ sót hư hỏng, ghi 0 trong trường hợp còn lại. Gọi $p$ là xác suất bỏ sót có điều kiện và $K_n$ là số lần bỏ sót trong $n$ lần chạy. Với xác suất chung $p$ và giả thiết độc lập, $\Pr_p(K_n=0)=(1-p)^n$. Nếu quan sát được đúng không lần bỏ sót nào, cận trên nhị thức chính xác một phía ở mức tin cậy 95% là $1-0.05^{1/n}$. Với $n=100$, cận khoảng 0,0295, còn vượt quá mức yêu cầu 0,02. Với $n=149$, cận giảm còn khoảng 0,0199. Nếu được phép lấy thêm mẫu bất cứ khi nào cận hiện tại chưa đạt, ta phải dùng một phương pháp suy luận tuần tự phù hợp. Một trăm cửa sổ tín hiệu chồng lấn trên cùng một lần chạy không cung cấp một trăm phép thử độc lập.

Lý thuyết thông tin còn phân biệt hai thí nghiệm lấy mẫu. Với một bộ mã hoá đã cố định, hiệp phương sai đặc trưng tính trên các đầu vào mới cho biết đầu ra biến thiên ra sao từ mẫu này sang mẫu khác. Trên những *tập huấn luyện* được lấy lặp lại, bộ dự báo lại có thể chứa thông tin cho biết nó đã học trên tập nào. Xét một phản ví dụ. Lấy các đặc trưng độc lập từ cùng một phân phối liên tục. Gán nhãn nhị phân bằng các lần tung đồng xu cân đối độc lập với nhau và độc lập với toàn bộ các đặc trưng. Thuật toán ghi nhớ nhãn ở từng giá trị đặc trưng đã gặp và dự báo 0 ở mọi giá trị khác. Gần như chắc chắn sai số huấn luyện bằng không. Xác suất một đặc trưng mới trùng với một giá trị đã lưu bằng không, nên sai số trên mẫu mới bằng $1/2$. Với một mô hình đã huấn luyện, đầu ra cho đặc trưng mới gần như chắc chắn là hằng số. Như vậy, hiệp phương sai đầu ra bằng không vẫn đi cùng chênh lệch sai số tổng quát hoá bằng một nửa. Để áp dụng cận tổng quát hoá dựa trên lý thuyết thông tin, cần biện minh cho mô hình kênh nối toàn bộ mẫu huấn luyện với bộ dự báo cuối cùng. [Xu và Raginsky, 2017](https://proceedings.neurips.cc/paper/2017/hash/ad71c82b22f4f65b9398f76d8be4c615-Abstract.html) · [HCLM, mục 4](https://arxiv.org/html/2605.22940v4#S4)

## Bài tập có lời giải

1. **Thêm một quyết định kỹ thuật.** Một nhóm chẩn đoán còn sử dụng đầu ra $z_1+2z_2$. Trong ví dụ hai đặc trưng, những phép co nào giữ nguyên *cả hai* đầu ra trên mọi vectơ đặc trưng? **Lời giải.** Xếp hai hàng $(1,0)$ và $(1,2)$ thành ma trận có định thức bằng 2. Không gian nghiệm của ánh xạ tuyến tính kết hợp chỉ chứa vectơ không. Phép co làm thay đổi đầu ra thứ hai một lượng $2(\gamma-1)z_2$, nên chỉ $\gamma=1$ thoả cho mọi vectơ đặc trưng. Việc đưa thêm người sử dụng tín hiệu vào đặc tả đã làm thay đổi kết quả toán học.

2. **Hàm nhiệm vụ và tập quan sát khác nhau.** Cho $g=(1,1)^\top$, $h=(1,-2)^\top$, $F(\theta)=\theta_1$, $M=I_2$. Tính hai đạo hàm theo $w=-g-\beta Ph$. **Lời giải.** Ta có $g^\top h=-1$, $g^\top Ph=1$ và $h^\top Ph=1$. Kết quả là $g^\top w=-2-\beta$ và $h^\top w=1-\beta$. Trong tốc độ thay đổi thông tin cần giữ số hạng chưa chiếu $-h^\top g$ do hướng nhiệm vụ tạo ra. Trong tốc độ thay đổi mất mát, số hạng tương tác lại dùng $-g^\top Ph$. Hai số hạng có thể khác dấu khi phép đo chưa bao quát các đầu ra tham gia hàm mất mát.

3. **Đổi quy ước nhiễu.** Đổi đơn vị làm mọi giá trị đặc trưng động cơ tăng năm lần, đồng thời chia các hệ số đầu ra cho năm. Hãy chọn phương sai tham chiếu để giữ cả điểm dự báo lẫn hàm hiệp phương sai. **Lời giải.** Việc chia các hệ số đầu ra cho năm giữ nguyên mọi điểm dự báo. Hiệp phương sai tăng 25 lần, nên cần chọn phương sai tham chiếu $25\nu$. Nếu giữ $\nu$ cũ, phép tính sẽ ngầm coi tỷ số tín hiệu trên nhiễu tăng 25 lần dù thiết bị vẫn như trước.

4. **Kiểm tra một kết luận thống kê.** Một sinh viên dùng chính 149 lần chạy để chỉnh ngưỡng đến khi không bỏ sót trường hợp nào. Có thể lấy cận 0,0199 ở trên làm căn cứ cho phép vận hành không? **Lời giải.** Ngưỡng vừa chỉnh là một hàm của kết quả trên 149 lần chạy. Xác suất không bỏ sót lần nào đối với một ứng viên đã cố định trước không còn mô tả quy trình chọn ngưỡng đó. Hãy cố định ngưỡng rồi đánh giá trên các lần chạy độc lập mới, hoặc chứng minh một cận đồng thời cho toàn bộ họ ngưỡng đã khai báo. Cần ghi rõ nguồn gốc tổng thể có hư hỏng và ai đã ấn định rủi ro chấp nhận được. Cả hai là dữ kiện của quyết định kỹ thuật.
