# Tối ưu hóa cho học máy

Kỹ sư thử nghiệm dùng các số đo độ dịch chuyển để xây dựng đường hiệu chuẩn. Kỹ sư chất lượng dùng các lô đã gắn nhãn để ước lượng xác suất sản phẩm lỗi. Cả hai cùng cực tiểu hóa một hàm số. Đại lượng cần dự đoán, độ cong của hàm, ý nghĩa các hệ số và dữ liệu cần để chấp nhận mô hình lại khác nhau. Hai bộ số liệu nhỏ dưới đây cho phép tính tay nghiệm, kiểm tra điều kiện tối ưu và nhận biết chỗ sai khi đối chiếu phần mềm. [Mã thực hành](../../labs/en/06_optimisation_for_learning.py)

## 1. Rủi ro thực nghiệm, gradient và độ cong

Gọi $(x_i,y_i)$ là đầu vào và kết quả đo của quan sát thứ $i$, $f_\theta(x)$ là dự đoán với vectơ tham số $\theta$. Một bài toán cực tiểu hóa rủi ro thực nghiệm có dạng

$$
\min_\theta F(\theta)=\frac{1}{n}\sum_{i=1}^{n}\ell(f_\theta(x_i),y_i)+\lambda R(\theta).
$$

Số hạng thứ nhất đo tổn thất trên dữ liệu, số hạng thứ hai biểu thị mức ưu tiên giữa các bộ tham số. Hệ số $1/n$ có ý nghĩa khi triển khai. Nếu chuyển từ trung bình sang tổng mà vẫn giữ nguyên $\lambda$, cường độ phạt tương đối so với dữ liệu giảm $n$ lần. Hệ số chặn thường được để tự do vì nó có cùng đơn vị với đại lượng đầu ra. Khi đó thay đổi gốc của thang đo không làm thay đổi hệ số góc đã khớp. Khi báo cáo nghiệm, cần nêu cả quy ước chia cho $n$, hạng được phạt và các đơn vị.

Với điểm số affine $z_i=r_i^\top\theta$, trong mô hình một đặc trưng ta có $r_i=(1,x_i)^\top$. Gọi $d_i$ là đạo hàm của tổn thất theo $z_i$. Quy tắc dây chuyền cho gradient theo tham số bằng $d_ir_i$. Nếu đạo hàm cấp hai theo điểm số là $h_i$, đóng góp vào ma trận Hessian là $h_ir_ir_i^\top$. Gradient tổng hợp các vectơ đặc trưng với trọng số do sai số từng quan sát quyết định. Hessian là tổng có trọng số các tích ngoài. Với $h_i\ge0$, mọi hướng $v$ đều thỏa

$$
v^\top H v=\frac1n\sum_i h_i(r_i^\top v)^2\ge0.
$$

Bất đẳng thức chứng minh tính lồi theo các tham số tuyến tính và chỉ ra thông tin nào dữ liệu không cung cấp. Nếu $r_i^\top v=0$ với mọi $i$, dịch chuyển theo $v$ giữ nguyên mọi điểm số. Với mô hình phi tuyến theo tham số, Hessian còn chứa đạo hàm cấp hai của chính điểm số, nên không thể suy tính lồi chỉ từ các tích ngoài.

Gọi $g=\nabla F(\theta)$ và $H=\nabla^2 F(\theta)$. Khi thay đổi $\theta$ một lượng $\Delta$, mô hình bậc nhất cho giá trị $F(\theta)+g^\top\Delta$. Mô hình bậc hai thêm $\tfrac12\Delta^\top H\Delta$. Nếu $H$ xác định dương, nghiệm cực tiểu không ràng buộc của mô hình cục bộ thỏa $H\Delta=-g$. Trong nhiều chiều nên giải hệ tuyến tính hoặc hệ xấp xỉ thay vì lập nghịch đảo. Nếu độ cong thay đổi đáng kể trên đoạn bước đi, một bước Newton tính đúng cho mô hình bậc hai vẫn có thể cần rút ngắn hoặc tìm bước theo đường thẳng.

## 2. Bình phương tối thiểu, tính nhận dạng và điều kiện số

### Hiệu chuẩn độ dịch chuyển có nghiệm tường minh

Ba mức điều chỉnh so với mức danh định là $x=(-1,0,1)$, không thứ nguyên. Đồng hồ cho các độ dịch chuyển $y=(1,2,4)$ micromét. Khớp đường $a+wx$ bằng nửa trung bình bình phương sai số

$$
L(a,w)=\frac{1}{2n}\sum_i (a+wx_i-y_i)^2,\qquad n=3.
$$

Hệ số $a$ tính bằng micromét, $w$ bằng micromét trên một đơn vị điều chỉnh. Với ma trận $X$ có hàng thứ $i$ là $(1,x_i)$, ta có $\nabla L=X^\top(X\theta-y)/n$ và $H=X^\top X/n$. Điều kiện dừng $X^\top X\theta=X^\top y$ nói rằng vectơ phần dư trực giao với mọi cột của $X$. Vectơ dự đoán là hình chiếu trực giao của $y$ lên không gian cột, do đó duy nhất cả khi có nhiều vectơ tham số cùng cho một dự đoán. Bản thân bộ tham số duy nhất khi và chỉ khi $X$ có hạng cột đầy đủ.

Ở đây $\sum_i x_i=0$, nên hai phần tử đường chéo của $H$ là $1$ và $2/3$, còn ngoài đường chéo là 0. Vế phải $X^\top y/n=(7/3,1)^\top$. Suy ra $(a,w)=(7/3,3/2)$. Phần dư lấy theo quy ước dự đoán trừ quan sát là $(-1/6,1/3,-1/6)$ micromét. Tổng phần dư bằng 0, tích vô hướng của nó với $x$ cũng bằng 0. Hai phép thử này kiểm tra nghiệm mà không cần tin vào thông báo hội tụ của bộ giải. Tổng bình phương phần dư bằng $1/6$, nên $L=1/36$. Muốn đánh giá dự đoán ở vị trí khác ba mức đã đo, vẫn cần số đo bổ sung.

### Cùng dữ liệu, đổi đơn vị

Đặt $x'=1000x$ và $w'=w/1000$. Dự đoán không đổi ở tất cả các hàng, nhưng ma trận Hessian theo $(a,w')$ có đường chéo $1$ và $2\,000\,000/3$. Số điều kiện phổ, tức tỷ số trị riêng lớn nhất trên nhỏ nhất, từ $1{,}5$ tăng lên khoảng $666\,666{,}67$. Chọn bước gradient bằng nghịch đảo trị riêng lớn nhất thì bước chỉ cỡ $1{,}5\times10^{-6}$. Sai số của hệ số chặn ở mỗi vòng chỉ nhân với $1-1{,}5\times10^{-6}$, rất gần 1. Hàm mục tiêu thay đổi ít có thể do tỷ lệ tọa độ quá chênh lệch, ngay khi hệ số chặn còn xa giá trị đúng.

Trừ trung bình của từng đặc trưng sẽ khử các tích chéo với hệ số chặn. Co giãn cột giúp cân bằng độ cong, nhưng hai cột tương quan rất mạnh vẫn có thể làm thiết kế gần suy biến. Các trị riêng dương của $X^\top X/n$ bằng bình phương giá trị kỳ dị tương ứng của $X$ chia cho $n$. Với thiết kế đủ hạng cột, lập hệ phương trình chuẩn do đó bình phương số điều kiện phổ của thiết kế. Phân tích QR giải trực tiếp bình phương tối thiểu. Phân tích giá trị kỳ dị (SVD) còn chỉ ra các hướng được nhận dạng yếu. Mã thực hành dùng các mômen đã định tâm vì bài toán mẫu chỉ có một đặc trưng.

## 3. Điều chuẩn ridge

Thêm hạng phạt $\lambda w^2/2$ và giữ hệ số chặn tự do. Với mỗi $w$, lấy đạo hàm theo $a$ cho $a=\bar y-w\bar x$. Thế trở lại hàm mục tiêu rồi lấy đạo hàm theo $w$ cho

$$
(h+\lambda)w=c,\qquad
h=\frac1n\sum_i(x_i-\bar x)^2,\qquad
c=\frac1n\sum_i(x_i-\bar x)(y_i-\bar y).
$$

Vì vậy $w=c/(h+\lambda)$ và $a=\bar y-w\bar x$. Nếu $\lambda>0$, hệ số góc vẫn duy nhất khi đầu vào không đổi. Lúc đó $c=0$ và ridge chọn $w=0$. Khi $h>0$, độ lớn của hệ số bình phương tối thiểu bị co theo hệ số $h/(h+\lambda)$. Hướng có độ cong dữ liệu yếu nhận được phần tăng độ cong tương đối lớn hơn. Với nhiều đặc trưng đã định tâm, ma trận trên các hệ số góc là $X_c^\top X_c/n+\lambda I$, tức mỗi trị riêng tăng $\lambda$.

Ở ví dụ hiệu chuẩn, $h=2/3$, $c=1$, $\bar x=0$. Chọn $\lambda=1/3$ cho $w=1$ và $a=7/3$. Tổng bình phương phần dư là $2/3$, suy ra tổn thất dữ liệu $1/9$. Hạng phạt $1/6$ đưa hàm mục tiêu đến $5/18$. Tại nghiệm bình phương tối thiểu thông thường, cùng hàm có phạt bằng $1/36+(1/3)(3/2)^2/2=29/72$, lớn hơn $5/18=20/72$. Nghiệm ridge có lỗi huấn luyện cao hơn nhưng thực hiện đúng bài toán mà ta đã đặt ra. Chỉ có thể so sánh chất lượng tối ưu khi đánh giá các nghiệm bằng cùng một hàm mục tiêu.

Nếu đặt $x'=1000x$, muốn giữ nguyên mức phạt phải dùng hệ số $10^6\lambda$ trên $(w')^2/2$. Một lựa chọn khác là tính tâm và tỷ lệ trên tập huấn luyện, dùng các hằng số đó để biến đổi dữ liệu đến sau, rồi phạt theo tọa độ chuẩn hóa. Giá trị $\lambda$ quyết định đánh đổi giữa khớp và co hệ số. Nên lựa chọn trên các lượt vận hành riêng, sắp hoặc nhóm theo cách dữ liệu sẽ xuất hiện khi triển khai.

## 4. Tổn thất logistic và entropy chéo

### Từ hàm hợp lý đến gradient

Xét ví dụ khác gồm bốn lô có $x=(-1,0,1,2)$ và nhãn lỗi $y=(0,0,1,1)$. Mô hình Bernoulli cho xác suất lỗi có điều kiện $p_i=\sigma(z_i)$, với $z_i=a+wx_i$ và $\sigma(z)=1/(1+e^{-z})$. Âm logarit hàm hợp lý của quan sát $y_i$ bằng

$$
\ell(z_i,y_i)=-y_i\log p_i-(1-y_i)\log(1-p_i)=\log(1+e^{z_i})-y_i z_i.
$$

Trung bình các giá trị này là entropy chéo nhị phân. Khi mô hình rất tự tin nhưng dự đoán sai, xác suất cấp cho lớp thật gần 0 và tổn thất lớn. Nếu biến xác suất thành nhãn quá sớm sẽ mất thông tin cần để ước lượng. Việc đặt ngưỡng cuối cùng còn phụ thuộc chi phí bỏ sót và chi phí báo sai.

Đạo hàm theo điểm số là $p_i-y_i$ và đạo hàm cấp hai là $p_i(1-p_i)$. Do đó $\nabla L=X^\top(p-y)/n$ và $H=X^\top W X/n$, với $W$ chéo, $W_{ii}=p_i(1-p_i)\le1/4$. Khi trị tuyệt đối của logit rất lớn, độ cong nhỏ ngay cả khi mô hình chắc chắn về một kết quả sai. Tính thẳng $e^z$ dễ tràn số, còn làm tròn $p$ thành 0 hoặc 1 trước khi lấy logarit cho tổn thất vô hạn. Đặt $t=z$ nếu $y=0$, $t=-z$ nếu $y=1$. Tổn thất được tính ổn định qua $\max(0,t)+\log(1+e^{-|t|})$, dùng hàm log1p để tính số hạng thứ hai khi đối số nhỏ.

### So sánh một bước gradient và một bước Newton

Tại $(a,w)=(0,0)$, cả bốn xác suất bằng $1/2$. Entropy chéo trung bình bằng $\log 2\approx0{,}693147$. Cộng các phần dư nhân với vectơ đặc trưng cho $g=(0,-1/2)^\top$. Hessian là

$$
H=\begin{pmatrix}1/4&1/8\\1/8&3/8\end{pmatrix}.
$$

Bước gradient độ dài 1 cho $(0,0{,}5)$ và tổn thất $0{,}488641$. Giải $H\Delta=-g$ cho bước Newton $(-0{,}8,1{,}6)$, tổn thất còn $0{,}228968$. Thành phần bước theo hệ số chặn khác 0 dù thành phần gradient tương ứng bằng 0, do các phần tử ngoài đường chéo của Hessian. Hai kết quả chỉ mô tả bước đầu với cùng quy ước chia trung bình. Để đánh giá hiệu quả thuật toán phải tính thêm chi phí mỗi bước và các vòng sau.

Bộ điểm $x-0{,}5$ phân tách đúng toàn bộ bốn nhãn. Nhân cả hệ số góc và chặn của nó với $t>0$ giữ nguyên nhãn ở ngưỡng 0 của điểm số. Khi $t\to\infty$, entropy chéo tiến về 0. Không có bộ hệ số hữu hạn nào đạt 0 vì sigmoid của số hữu hạn nằm hẳn trong $(0,1)$. Bộ giải vì vậy có thể tiếp tục tăng chuẩn hệ số sau khi độ chính xác phân lớp đã đạt 100%. Hạng phạt toàn phương dương trên hệ số góc cùng sự hiện diện của cả hai lớp đảm bảo nghiệm hữu hạn trong ví dụ này. Trong sản xuất, cần kiểm tra thêm các lô có nhãn, nhất là gần ranh giới, trước khi kết luận có phân tách.

## 5. Gradient ngẫu nhiên và thiết kế lấy mẫu

Cho $F(\theta)=n^{-1}\sum_i\ell_i(\theta)$. Chọn chỉ số $I$ đều trên các bản ghi. Nếu lần rút mới độc lập với việc tính $\theta$, thì $E[\nabla\ell_I(\theta)\mid\theta]=\nabla F(\theta)$. Tính không chệch này nói về hàm mục tiêu trên tập huấn luyện hữu hạn. Nhiều chi tiết có tương quan lấy từ một lượt máy vẫn có thể đại diện kém cho một lượt mới. Khi xác suất chọn là $q_i>0$ không đồng đều, ước lượng không chệch cho mục tiêu trung bình đều là $\nabla\ell_i(\theta)/(nq_i)$. Lấy mẫu lô lỗi nhiều hơn mà không sửa trọng số làm đổi mục tiêu, do đó có thể đổi cả tính hiệu chuẩn của xác suất đầu ra.

Ở bài toán bình phương tối thiểu, xuất phát tại $(0,0)$, các đạo hàm theo hệ số góc trên ba bản ghi là $1,0,-4$. Trung bình bằng $-1$, khớp gradient toàn bộ. Phương sai khi rút một bản ghi đều tại tham số cố định là $[(1+1)^2+(0+1)^2+(-4+1)^2]/3=14/3$. Nếu rút hai lần độc lập có hoàn lại, phương sai của trung bình bằng $7/3$. Nếu rút hai bản ghi khác nhau không hoàn lại, ba giá trị trung bình của ba cặp là $0{,}5,-1{,}5,-2$, có phương sai $7/6$. Hai lô nhỏ có cùng kích thước nhưng quy tắc lấy mẫu tạo ra mức nhiễu khác nhau.

Cập nhật $\theta_{k+1}=\theta_k-\alpha_k g_k$ cân bằng chi phí tính và nhiễu. Với bước cố định dương, gradient ngẫu nhiên vẫn có thể dịch chuyển tham số khi gradient toàn bộ đã gần 0. Ở nghiệm bình phương tối thiểu trong ví dụ, một số phần dư còn khác 0 nên một số gradient riêng lẻ còn khác 0. Giảm dần bước giúp hạn chế dao động cuối quá trình. Các điều kiện $\sum_k\alpha_k=\infty$ và $\sum_k\alpha_k^2<\infty$ xuất hiện trong những định lý hội tụ có thêm giả thiết về nhiễu, tính chính quy của mục tiêu và sự ổn định. Khi chạy hữu hạn cần ghi ngân sách, quy tắc dừng và độ nhạy với hạt giống. Nếu chi phí tăng theo cỡ lô, hãy so tại cùng tổng số bản ghi đã xử lý.

## 6. Hạng phạt không trơn và bước gần kề

Hạng phạt trị tuyệt đối có thể đưa hệ số về đúng 0. Với $F(a,w)=L(a,w)+\lambda|w|$, đạo hàm của $|w|$ bằng 1 khi $w>0$ và $-1$ khi $w<0$. Ở 0, dưới vi phân lồi là cả đoạn $[-1,1]$. Sau khi thay hệ số chặn tối ưu vào, điều kiện dừng cho hệ số góc là $0\in hw-c+\lambda\partial|w|$. Khi $|c|\le\lambda$, điều kiện thỏa tại 0. Với $h>0$, nghiệm viết được bằng toán tử ngưỡng mềm

$$
w^*=\frac{S_\lambda(c)}{h},\qquad S_\tau(v)=\operatorname{sign}(v)\max\{|v|-\tau,0\},\quad h>0.
$$

Với $h=2/3,c=1,\lambda=0{,}5$, hệ số góc bằng $0{,}5/(2/3)=0{,}75$. Khi $\lambda\ge1$, hệ số trở thành 0. Đầu vào đã định tâm nên hệ số chặn luôn bằng $7/3$. Ridge với hạng phạt hữu hạn cho hệ số góc khác 0 khi $c\ne0$, còn trị tuyệt đối có ngưỡng loại hữu hạn. Việc một hệ số bằng 0 phản ánh bộ dữ liệu, đơn vị và mức phạt đang dùng. Muốn nhận định một cảm biến có ích gì về vật lý, cần thêm dữ liệu và một thí nghiệm thích hợp.

Bước gradient gần kề (proximal gradient) đi theo gradient của phần trơn, sau đó giải một bài toán nhỏ cho phần không trơn. Đặt $v=w-\alpha\nabla_w L(a,w)$, cực tiểu hóa $\tfrac12(u-v)^2+\alpha\lambda|u|$ theo $u$. Nếu $v>\alpha\lambda$, nhánh dương cho $u=v-\alpha\lambda$. Nếu $v<-\alpha\lambda$, nhánh âm cho $u=v+\alpha\lambda$. Trong khoảng giữa, dưới vi phân của mục tiêu ở 0 chứa 0. Vậy $u=S_{\alpha\lambda}(v)$. Hệ số chặn nhận bước gradient thông thường. Với $L$ lồi khả vi và gradient Lipschitz có hằng số $L_{\mathrm{grad}}$, một điều kiện đủ để bảo đảm giảm mục tiêu là $0<\alpha\le1/L_{\mathrm{grad}}$.

Ở $a=7/3,w=0$, chọn $\lambda=0{,}5,\alpha=1$, phù hợp với trị riêng lớn nhất của Hessian bằng 1. Gradient trơn theo hệ số góc bằng $-1$, nên $v=1$ và hệ số sau bước đầu bằng $0{,}5$. Gradient tiếp là $(2/3)(0{,}5)-1=-2/3$. Từ giá trị thử $7/6$, ngưỡng mềm cho $2/3$, tiến gần $0{,}75$. Ở nghiệm $w=0{,}75$, gradient trơn vẫn bằng $-0{,}5$, nhưng bước gần kề trả về đúng hệ số hiện tại. Chỉ theo dõi chuẩn gradient phần trơn có thể dẫn đến chẩn đoán nhầm rằng thuật toán chưa hội tụ.

## 7. Kiểm tra hội tụ số và hiệu năng dự đoán

Kiểm tra đạo hàm theo hướng bằng cách so $g^\top d$ với $[F(\theta+\epsilon d)-F(\theta-\epsilon d)]/(2\epsilon)$. Giữ nguyên dữ liệu và trạng thái mô hình cho hai lần tính. Nếu đạo hàm cấp ba bị chặn dọc đường xét thì sai số cắt cụt có bậc $\epsilon^2$. Tuy nhiên, khi $\epsilon$ quá nhỏ, phép trừ hai số gần nhau làm mất chữ số có nghĩa. Nên thử nhiều bước. Ở $(a,w)=(0{,}2,-0{,}4)$ và $d=(0{,}6,-0{,}8)$ trong ví dụ logistic, $\epsilon=10^{-5}$ cho kết quả $0{,}49736058$ theo cả hai cách tới tám chữ số thập phân. Đây là kiểm tra một hướng, tại một điểm. Cần thử thêm tham số, hướng và các đầu vào đặc biệt. Tại điểm gãy không trơn, dùng điều kiện dưới gradient hoặc kiểm tra phép gần kề.

Trong tối ưu trơn không ràng buộc, ghi giá trị mục tiêu, chuẩn gradient toàn bộ, bước và mức đổi tham số. Khi có ràng buộc, ghi thêm mức vi phạm tính khả thi và phần dư điều kiện dừng hoặc ánh xạ gradient chiếu. Với hạng phạt L1, gọi $T_\alpha$ là ánh xạ cập nhật. Dùng $G_\alpha(\theta)=(\theta-T_\alpha(\theta))/\alpha$; ánh xạ bằng 0 thỏa điều kiện dừng bậc nhất cho mục tiêu lồi hợp thành. Theo dõi phần dữ liệu và phần phạt riêng. Nếu tham số gần như không đổi trong khi phần dư điều kiện dừng còn lớn, hãy kiểm tra bước và đơn vị.

Để đánh giá dự đoán, dành nguyên lô hoặc lượt máy tương lai cho đánh giá nếu triển khai đòi hỏi dự đoán ở lượt mới. Giả sử lần đo sau tại $x=2$ cho kết quả 4 µm. Bình phương tối thiểu dự đoán $16/3$ µm, sai số bình phương $16/9$ µm². Ridge với $\lambda=1/3$ dự đoán $13/3$ µm, sai số $1/9$ µm². Cả hai bài toán huấn luyện đều đã được giải đúng. Một điểm mới minh họa cách tính sai số ngoài mẫu, chưa đủ xác lập thứ hạng tin cậy. Nếu điểm này tham gia chọn $\lambda$, nó đã trở thành dữ liệu xác thực và cần một tập mới để so sánh độc lập.

## Bài tập có lời giải

1. **Đầu vào không đổi.** Tất cả phép đo dùng $x=2$, số đo trung bình là 6 µm. Hãy mô tả nghiệm bình phương tối thiểu và nghiệm ridge khi không phạt hệ số chặn. **Lời giải.** Tất cả dự đoán bằng $a+2w$. Tổng bình phương sai số đạt cực tiểu ở trung bình mẫu, nên mọi điểm trên $a+2w=6$ đều tối ưu. Hạng phạt dương theo hệ số góc chọn $w=0,a=6$. Lặp lại nhiều lần tại cùng mức giúp ước lượng trung bình ở mức ấy nhưng không nhận dạng được hệ số góc tự do.
2. **Đổi đơn vị.** Với $x'=1000x$, tìm hệ số phạt tương đương cho ridge $\lambda=1/3$ và cho L1 $\lambda=0{,}5$. **Lời giải.** Do $w'=w/1000$, đẳng thức $\lambda'(w')^2/2=\lambda w^2/2$ cho $\lambda'=10^6/3$. Với $\lambda'|w'|=\lambda|w|$ ta được $\lambda'=500$. Hai hạng phạt biến đổi theo hai lũy thừa khác nhau.
3. **Dự đoán logistic sai với độ tự tin cao.** Chi tiết tốt ($y=0$) nhận logit $z=1000$. Tính gần đúng tổn thất, đạo hàm và độ cong. **Lời giải.** Tổn thất ổn định bằng $1000+\log(1+e^{-1000})\approx1000$. Đạo hàm theo điểm số $\sigma(1000)-0\approx1$, độ cong $\sigma(1000)(1-\sigma(1000))\approx0$. Độ cong rất nhỏ vẫn có thể đi kèm tổn thất lớn và đạo hàm đáng kể.
4. **Rút mẫu không đều.** Tại tham số đầu của bài hiệu chuẩn, ba cặp $(-1,1),(0,2),(1,4)$ được chọn với xác suất $(1/4,1/4,1/2)$. Tìm kỳ vọng gradient theo hệ số góc trước và sau hiệu chỉnh. **Lời giải.** Giá trị chưa sửa có kỳ vọng $(1/4)(1)+(1/4)(0)+(1/2)(-4)=-7/4$. Nhân với $1/(3q_i)$ cho ba giá trị có thể $4/3,0,-8/3$. Kỳ vọng bằng $1/3-4/3=-1$, đúng với gradient trung bình đều.
5. **Đánh giá một bước L1.** Tại $a=7/3,w=0{,}5$, tính thành phần hệ số góc của ánh xạ gradient gần kề với $\alpha=1,\lambda=0{,}5$. **Lời giải.** Hệ số bước kế là $2/3$, nên ánh xạ bằng $0{,}5-2/3=-1/6$. Tại $w=0{,}75$ ánh xạ bằng 0. Chênh lệch hệ số biểu thị bước còn lại, còn chênh lệch tổn thất đo một đại lượng khác.
6. **Sai quy ước chuẩn hóa.** Chương trình dùng tổng ba nửa bình phương sai số và cộng $\lambda w^2/2$ với $\lambda=1/3$ vốn chọn cho trung bình. Tính hệ số góc trả về. **Lời giải.** Chia toàn bộ mục tiêu cho ba không đổi nghiệm. Hệ số phạt hiệu dụng trong quy ước trung bình thành $1/9$. Vì vậy $w=1/(2/3+1/9)=9/7$ thay vì 1. Muốn dùng dạng tổng mà vẫn có nghiệm ridge ban đầu, phải nhân hạng phạt ban đầu với ba.
