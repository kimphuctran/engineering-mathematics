# Có thể học được gì từ hai kênh cảm biến?

Một dây chuyền phủ bề mặt dùng hai kênh quang học để phát hiện lô sản xuất cần gia công lại. Cả hai kênh đều phản ứng với độ nhám bề mặt và độ ẩm vật liệu. Kỹ sư hiệu chuẩn bắt đầu từ một cặp số đo rồi ước lượng độ lệch của hai đại lượng nguồn. Kỹ sư học máy đưa các ước lượng vào bộ phân loại. Kỹ sư chất lượng quyết định giữ lại lô nào để kiểm tra. Ba phép tính sử dụng ba đối tượng toán học khác nhau. Phép nghịch đảo đưa số đo về tọa độ nguồn. Đạo hàm biến thay đổi trọng số thành thay đổi tổn thất ở lân cận điểm đang xét. Xác suất có điều kiện cùng bảng chi phí cho biết tổn thất kỳ vọng của mỗi hành động. Trong tình huống tổng hợp này, các đại lượng đều được đổi thang theo chuẩn hiệu chuẩn cố định. Mỗi bài nêu rõ đại lượng nào được giữ cố định và quan sát nào có thể kiểm chứng kết luận.

## Bài 34. Giá trị suy biến, hướng nhận dạng được và phép nghịch đảo có chính quy hóa

### Tổ hợp nào của hai nguồn được đo tốt?

Gọi $x=(x_1,x_2)^\top$ là các độ lệch của hai nguồn so với điểm vận hành danh định, tính theo đơn vị tham chiếu. Giá trị âm biểu thị mức thấp hơn điểm danh định. Thiết bị cho số đo $y=Ax+\varepsilon$ với sai số đo cộng $\varepsilon$. Thí nghiệm hiệu chuẩn với các thay đổi có kiểm soát cho

$$
A=\frac14\begin{pmatrix}5&3\\3&5\end{pmatrix},\qquad
u_+=\frac{(1,1)^\top}{\sqrt 2},\qquad u_-=\frac{(1,-1)^\top}{\sqrt 2}.
$$

Nhân $A$ với từng vectơ đơn vị. Một thay đổi chung $u_+$ được nhân với 2, còn một thay đổi theo hướng chênh lệch $u_-$ được nhân với $1/2$. Vì hai hướng trực chuẩn, ta đã xác định được phân rã giá trị suy biến $A=U\operatorname{diag}(2,1/2)U^\top$ với $U=[u_+,u_-]$. Các vectơ suy biến trái và phải trùng nhau vì $A$ trong ví dụ đối xứng xác định dương. Với thiết bị phối trộn tổng quát, các vectơ phải thuộc không gian nguồn, các vectơ trái thuộc không gian số đo. Số điều kiện bằng $2/(1/2)=4$, cho cận độ nhạy tương đối theo hướng bất lợi nhất. Riêng với nhiễu tuyệt đối theo hướng chênh lệch, phép nghịch đảo nhân độ dài Euclid của nhiễu với đúng 2.

Giả sử thiết bị báo $(3,1)^\top$. Nửa tổng hai số đo bằng 2 và nửa hiệu bằng 1. Để trở về tọa độ nguồn, chia hai giá trị này lần lượt cho 2 và $1/2$, được nửa tổng 1 và nửa hiệu 2. Vì vậy $x=(3,-1)^\top$ khớp hoàn toàn với số đo. Nếu đo lặp cho thêm sai số $(0{,}1,-0{,}1)^\top$, ước lượng nguồn thay đổi $(0{,}2,-0{,}2)^\top$. Sai số cùng độ dài nhưng theo hướng $(0{,}1,0{,}1)^\top$ chỉ làm nguồn thay đổi $(0{,}05,0{,}05)^\top$. Việc báo cáo duy nhất phần dư sau khi khớp sẽ bỏ qua khác biệt theo hướng này.

### Hai cách xử lý hướng đo yếu

Phân rã SVD cắt ngưỡng chỉ nghịch đảo những giá trị suy biến lớn hơn hoặc bằng ngưỡng đã công bố. Chọn ngưỡng 1 sẽ giữ đáp ứng chung và bỏ đáp ứng chênh lệch. Ta được $\hat x=(1,1)^\top$, số đo dự báo $(2,2)^\top$ và bình phương chuẩn phần dư bằng 2. Việc đặt thành phần chênh lệch bằng 0 là quy ước tái tạo. Trong thí nghiệm ban đầu thiết bị thực sự vẫn có đáp ứng với chênh lệch. Hạng số sử dụng ở đây phụ thuộc vào thang nhiễu chấp nhận được và ngưỡng ta chọn.

Hồi quy ridge cực tiểu hóa $\|Ax-y\|_2^2+\lambda\|x\|_2^2$, với $\lambda>0$ phạt độ lệch của nguồn so với mức danh định. Xét một tọa độ suy biến có giá trị suy biến $s$, tọa độ đo $z$ và hệ số nguồn chưa biết $t$. Bài toán theo tọa độ là cực tiểu hóa $(st-z)^2+\lambda t^2$. Cho đạo hàm bằng 0, ta thu được nghiệm duy nhất và số đo được tái tạo

$$
\hat t=\frac{s}{s^2+\lambda}z,\qquad
\widehat z=s\hat t=\frac{s^2}{s^2+\lambda}z.
$$

Tại $\lambda=1$, hai hệ số lọc trên tọa độ đo là $4/5$ và $1/5$. Nửa tổng và nửa hiệu của các số đo dự báo trở thành $8/5$ và $1/5$. Nguồn tái tạo có nửa tổng $4/5$ và nửa hiệu $2/5$, nên $\hat x=(6/5,2/5)^\top$. Cặp số đo dự báo là $(9/5,7/5)^\top$. Bình phương chuẩn phần dư và bình phương chuẩn nguồn đều bằng $8/5$. Khi cần khôi phục một chênh lệch vật liệu có thật, phải đánh giá độ chệch do bộ lọc gây ra theo hướng đó. Khi cần kết quả ổn định qua nhiều lần đo, phương sai do nhiễu lại quan trọng. Những mẫu chuẩn có giá trị nguồn được xác định độc lập cho phép đo cả hai đại lượng trong dải vận hành.

### Bài tập có lời giải

1. **Mất hẳn một hướng.** Thay giá trị suy biến nhỏ hơn bằng 0, giữ nguyên hai cơ sở và số đo. Những nghiệm nào cực tiểu hóa bình phương chuẩn phần dư? **Lời giải.** Tại điểm tối ưu, số đo dự báo chỉ có thể là $(2,2)^\top$. Mọi nguồn $(1+a,1-a)^\top$ đều cho dự báo này. Bình phương chuẩn của nguồn bằng $2+2a^2$, nên quy ước chuẩn nhỏ nhất chọn $a=0$. Đo lặp cùng đại lượng, dù hoàn toàn không có nhiễu, cũng không xác định được $a$.
2. **Giải thích hệ số phạt bằng thống kê.** Giả sử các tọa độ nhiễu là Gauss độc lập, trung bình 0, phương sai $\tau^2$. Nguồn độc lập với nhiễu, có phân phối tiên nghiệm Gauss đẳng hướng, trung bình 0 và phương sai $\rho^2$ trên mỗi tọa độ. **Lời giải.** Bỏ các hằng số, âm log mật độ hậu nghiệm bằng $\|Ax-y\|^2/(2\tau^2)+\|x\|^2/(2\rho^2)$. Điểm cực đại mật độ hậu nghiệm là nghiệm ridge với $\lambda=\tau^2/\rho^2$. Nếu nhiễu tương quan hoặc tiên nghiệm ưu tiên một số hướng, các dạng toàn phương cũng phải thay đổi.
3. **Định lượng đánh đổi.** Nhiễu đo theo hướng chênh lệch có phương sai $0{,}04$. So sánh phép nghịch đảo thông thường và ridge với $\lambda=1$. **Lời giải.** Nghịch đảo thông thường nhân nhiễu chênh lệch với 2, nên phương sai bằng $0{,}16$. Ridge nhân với $(1/2)/(1/4+1)=0{,}4$, cho phương sai $0{,}0064$. Với hệ số chênh lệch thật cố định là $t$, kỳ vọng của ước lượng ridge bằng $0{,}2t$. Muốn so sánh sai số bình phương trung bình cần cộng bình phương độ chệch $0{,}64t^2$ vào phương sai này.

## Bài 35. Đạo hàm ma trận qua bộ phân loại hai lớp

### Lấy đạo hàm của đúng đại lượng được tối ưu

Ở một lô khác, vectơ nguồn đã tái tạo và đổi thang là $x=(1,-1)^\top$. Giữ cố định phép nghịch đảo dùng để tạo $x$. Bộ phân loại hai lớp tính kích hoạt ẩn $h=\tanh(Wx+b)$ theo từng phần tử, điểm số trước softmax $z=Vh+c$ và xác suất $p_k=e^{z_k}/\sum_j e^{z_j}$. Lớp 1 chỉ lô cần gia công lại, lớp 0 chỉ lô đạt. Với ví dụ có chỉ số lớp thật $t$, tổn thất entropy chéo là $L=\log\sum_j e^{z_j}-z_t$. Hai vectơ hệ số chệch $b,c$ đều khởi tạo bằng 0 và cùng được huấn luyện. Khi lập trình, trừ điểm số lớn nhất trước khi tính hàm mũ, rồi cộng bù khi tính log của tổng các hàm mũ. Xác suất giữ nguyên khi mọi điểm số được cộng cùng một hằng số.

Lấy lớp thật là 1 và chọn các trọng số sau. Tất cả logarithm dùng cơ số tự nhiên.

$$
W=\begin{pmatrix}\log(3)/4&-\log(3)/4\\0&0\end{pmatrix},\qquad
V=\begin{pmatrix}0&0\\2\log(3)&1\end{pmatrix}.
$$

Ta có $Wx=(\log(3)/2,0)^\top$. Dùng $\tanh(s)=(e^{2s}-1)/(e^{2s}+1)$ được $h=(1/2,0)^\top$. Các điểm số là $(0,\log 3)^\top$, nên $p=(1/4,3/4)^\top$ và $L=\log(4/3)\approx0{,}287682$. Đây là đầu ra của mô hình trên một lô. Để diễn giải nó thành tần suất gia công lại trong sản xuất, cần thêm dữ liệu lô có nhãn thật.

### Truyền nhiễu về phía trước và lan truyền đạo hàm ngược về đầu vào

Ký hiệu $e_t$ là vectơ nhãn chỉ có một phần tử bằng 1 ở lớp thật. Lấy đạo hàm của log tổng các hàm mũ cho gradient theo điểm số $\delta=p-e_t$. Khi các tham số cùng biến thiên, $dz=(dV)h+V\,dh+dc$ và $dh=\operatorname{diag}(1-h_i^2)((dW)x+db)$. Dùng tích vô hướng Frobenius $\langle A,B\rangle_F=\sum_{ij}A_{ij}B_{ij}$ để đọc gradient ma trận từ $dL=\delta^\top dz$. Thu các hệ số đứng trước từng $dV_{ij}$ và $dW_{ij}$, ta được

$$
\nabla_V L=\delta h^\top,\qquad
g=(V^\top\delta)\odot(1-h^2),\qquad
\nabla_W L=g x^\top,\qquad \nabla_b L=g,\quad \nabla_c L=\delta.
$$

Ký hiệu $\odot$ chỉ phép nhân từng phần tử, và bình phương của $h$ cũng được lấy từng phần tử. Tích ngoài cho gradient cùng kích thước với ma trận tham số, kể cả khi số nút ẩn khác số lớp đầu ra. Thay số vào được $\delta=(1/4,-1/4)^\top$, $g=(-3\log(3)/8,-1/4)^\top$ và hai hàng của $\nabla_V L$ lần lượt là $(1/8,0)$ và $(-1/8,0)$. Nút ẩn thứ hai có kích hoạt bằng 0 trên bản ghi này, nên gradient theo các trọng số đi ra từ nó bằng 0. Trọng số đi vào nút vẫn có thể thay đổi vì đạo hàm kích hoạt tại đây bằng 1 và hệ số nối ra vẫn xuất hiện trong $V^\top\delta$.

### Thực hiện một bước hạ gradient

Lan truyền ngược đã cung cấp sai số đầu ra $\delta$ và sai số lớp ẩn $g$. Hạ gradient dùng các đạo hàm này để cập nhật tham số. Với tốc độ học $\eta=0{,}1$, cập nhật đồng thời theo $\theta'=\theta-\eta\nabla_\theta L$, trong đó mọi gradient đều tính tại cùng bộ trọng số trước bước cập nhật. Chẳng hạn, $W_{11}$ (nút ẩn đầu tiên, đầu vào đầu tiên) tăng từ $\log(3)/4$ lên $\log(3)/4+0{,}1(3\log(3)/8)\approx0{,}315851$. Các tham số mới, làm tròn khi trình bày, là

$$
W'=\begin{pmatrix}0{,}315851&-0{,}315851\\0{,}025&-0{,}025\end{pmatrix},\quad
V'=\begin{pmatrix}-0{,}0125&0\\2{,}209725&1\end{pmatrix},
$$

$$
b'=\binom{0{,}041198}{0{,}025},\quad c'=\binom{-0{,}025}{0{,}025}.
$$

Truyền lại cùng $x$ qua mạng bằng các tham số mới chưa làm tròn. Xác suất gia công lại tăng từ $0{,}75$ lên $0{,}806753$ và tổn thất của lớp quan sát được giảm từ $0{,}287682$ xuống $0{,}214738$. Ví dụ chỉ có một bản ghi huấn luyện. Khi mục tiêu thực nghiệm lấy trung bình nhiều bản ghi, một cập nhật tính từ một bản ghi lấy ngẫu nhiên là một bước hạ gradient ngẫu nhiên. Tổn thất trên bản ghi vừa chọn có thể giảm trong khi tổn thất trung bình trên các bản ghi còn lại tăng.

### Kiểm tra toàn bộ vi phân theo một hướng đã chọn

Giữ $V$ và hai hệ số chệch cố định, chọn $D=\operatorname{diag}(1,-1)$. Viết $L(W)$ cho tổn thất khi các đại lượng khác đã được cố định. Vi phân dự báo $\langle\nabla_W L,D\rangle_F=-3\log(3)/8-1/4\approx-0{,}66197961$. Thay đổi đồng thời hai phần tử đã chọn. Thương sai phân trung tâm $[L(W+sD)-L(W-sD)]/(2s)$ bằng $-0{,}66203775$ tại $s=0{,}01$ và $-0{,}66197961$ tại $s=0{,}0001$. Với tổn thất trơn, sai số xấp xỉ có bậc $s^2$. Khi $s$ quá nhỏ, sai số làm tròn có thể chiếm ưu thế. Một hướng duy nhất có thể bỏ sót sai số lập trình trực giao với nó. Hãy thử thêm từng phần tử riêng và các hướng thay đổi ở ma trận $V$ để phát hiện những sai lệch khác.

### Bài tập có lời giải

1. **Độ nhạy đối với đầu vào hiệu chuẩn.** Tính gradient theo đầu vào. **Lời giải.** Cùng vi phân ở trên cho $\nabla_x L=W^\top g=(-3(\log 3)^2/32,3(\log 3)^2/32)^\top$. Thay đổi chung của hai nguồn có hiệu ứng bậc nhất bằng 0 tại đây. Thay đổi theo hướng chênh lệch ảnh hưởng đến tổn thất, trong khi Bài 34 cho biết phép đo hướng đó tương đối nhạy với nhiễu.
2. **Tìm độ cong theo điểm số.** Lấy đạo hàm softmax theo điểm số trước softmax. **Lời giải.** Phần tử $(i,j)$ bằng $p_i(\mathbf 1_{i=j}-p_j)$. Hessian của $L$ theo các điểm số là $\operatorname{diag}(p)-pp^\top$, ở đây bằng $(3/16)\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$. Hai trị riêng là 0 và $3/8$. Hướng có trị riêng 0 cộng cùng một hằng số cho hai điểm số.
3. **Nút ẩn bão hòa.** Giữ cố định đạo hàm truyền về từ phía đầu ra. So sánh gradient đi vào một nút $\tanh$ khi kích hoạt bằng $0{,}5$ và $0{,}99$. **Lời giải.** Các hệ số đạo hàm là $1-0{,}5^2=0{,}75$ và $1-0{,}99^2=0{,}0199$. Gradient thứ hai bằng khoảng $0{,}0265$ lần gradient thứ nhất. Qua nhiều lớp liên tiếp, các hệ số nhỏ nhân với nhau có thể làm cập nhật ở những lớp gần đầu vào rất nhỏ.
4. **Từ đạo hàm đến kết luận vận hành.** Kiểm tra gradient thành công có đủ để xác nhận chính sách giữ lô có lợi về chi phí? **Lời giải.** Phép thử kiểm tra vi phân cục bộ của hàm tổn thất đã lập trình tại đầu vào đã chọn. Tổng thể vận hành, kết quả gia công thực tế và chi phí tương đối phải được đo hoặc ấn định riêng trong phép tính tiếp theo.

## Bài 36. Hiệu chuẩn xác suất, quyết định có điều kiện và đánh giá theo lô

### Độ tin cậy khi gộp các điều kiện vận hành

Cố định tiền xử lý, trọng số và quy tắc quyết định trước khi đánh giá. Để tính tay, giả sử xác suất ghi nhận chỉ nhận hai giá trị $1/4$ và $3/4$. Mỗi quan sát trong bảng là một lô được lấy mẫu độc lập và có kết quả tham chiếu. Trong mỗi môi trường, số lô ở hai mức điểm bằng nhau.

| Môi trường | Xác suất đã ghi | Số lô | Số lô cần gia công lại |
|---|---:|---:|---:|
| Khô | $1/4$ | 20 | 4 |
| Khô | $3/4$ | 20 | 12 |
| Ẩm | $1/4$ | 20 | 6 |
| Ẩm | $3/4$ | 20 | 18 |

Khi gộp hai môi trường, các tần suất quan sát được là $10/40=1/4$ và $30/40=3/4$. Tuy nhiên, ở nhóm điểm cao, tần suất riêng từng môi trường là $12/20=0{,}6$ và $18/20=0{,}9$. Đẳng thức khi gộp là kết quả số học trên mẫu này. Mệnh đề tương ứng trong tổng thể là $\mathbb E[Y\mid P]=P$. Một chính sách quan sát cả độ ẩm có thể cần xác suất có điều kiện chi tiết hơn $\mathbb E[Y\mid P,G]$, với $G$ là môi trường. Đại lượng dùng để lấy điều kiện quyết định câu hỏi vận hành mà xác suất trả lời.

Điểm Brier là trung bình của $(Y-p)^2$. Trong một ô có $k$ sự kiện trên $n$ lô, đặt $q=k/n$. Khai triển theo hai giá trị có thể của $Y$ cho

$$
\frac{k(1-p)^2+(n-k)p^2}{n}=q(1-q)+(q-p)^2.
$$

Tần suất thực nghiệm trong ô là giá trị $p$ cực tiểu hóa vế phải. Trên bảng, các xác suất cố định cho điểm Brier $3/16=0{,}1875$. Thay chúng bằng tần suất quan sát riêng của từng môi trường cho $7/40=0{,}175$. Chênh lệch $1/80$ đo mức sai lệch hiệu chuẩn trên mẫu theo bốn ô đã chọn. Việc khớp lại trên chính 80 kết quả dùng để chấm khiến điểm thứ hai lạc quan nếu dùng nó dự báo chất lượng tương lai. Khi đánh giá một mô hình xác suất, hãy giữ riêng toàn bộ các lô hoặc một giai đoạn sản xuất độc lập sau đó. Nếu cùng một lô có nhiều ảnh dùng chung nhãn, hãy xếp chúng cùng phía khi chia mẫu.

### Chọn hành động khi xác suất thực còn bất định

Giữ một lô đạt tốn 2 đơn vị. Cho qua một lô cần gia công lại tốn 1 đơn vị. Quyết định đúng có tổn thất 0. Với xác suất sự kiện $p$, hai chi phí có điều kiện là $2(1-p)$ và $p$. Nếu hòa thì giữ lô, nên ngưỡng quyết định là $2/3$. Quy tắc cố định giữ mọi lô có điểm cao. Tổng chi phí là $2(8+2)+(4+6)=30$ trên 80 lô. Một quy tắc khớp theo bốn tần suất thực nghiệm chỉ giữ các lô điểm cao trong môi trường ẩm và tốn $(4+12)+6+2(2)=26$. Trong môi trường khô, hai chi phí trên mỗi lô lần lượt là $20/40$ và $16/40$. Trong môi trường ẩm, cả hai đều tốn $10/40$. Muốn quyết định thay đổi quy tắc, cần ước lượng độc lập các chi phí có điều kiện cho tỷ trọng môi trường dự kiến trong sản xuất.

Xét bất định ở một mức điểm và một môi trường cố định. Giả sử các lô độc lập trong ô có xác suất sự kiện chung $\theta$. Tiên nghiệm đều $\operatorname{Beta}(1,1)$ và hàm hợp lý nhị thức dẫn tới hậu nghiệm $\operatorname{Beta}(k+1,n-k+1)$. Thật vậy, nhân mật độ tiên nghiệm với $\theta^k(1-\theta)^{n-k}$ cho đúng hai tham số hình dạng này. Ở mức điểm cao, trung bình hậu nghiệm là $13/22$ cho môi trường khô và $19/22$ cho môi trường ẩm. Vì chi phí quyết định tuyến tính theo xác suất sự kiện, chi phí dự báo hậu nghiệm cho một lô mới dùng các giá trị trung bình này. Kết luận phụ thuộc vào giả định các lô trong ô có thể hoán đổi và tiên nghiệm đã chọn. Chụp hai mươi ảnh của cùng một lô vẫn chỉ cung cấp một kết quả gia công cho phép tính.

### Bài tập có lời giải

1. **Thay đổi tỷ trọng vận hành.** Tỷ lệ lô khô tăng lên 80% trong sản xuất tương lai. Giả sử từng ô vẫn có tỷ lệ sự kiện trong bảng và mỗi môi trường vẫn có một nửa số lô đạt điểm cao. **Lời giải.** Do cả hai môi trường đều đưa một nửa số lô vào nhóm điểm cao, giờ đây 80% lô điểm cao nằm trong môi trường khô. Xác suất sự kiện gộp của nhóm là $0{,}8(0{,}6)+0{,}2(0{,}9)=0{,}66$, thấp hơn $2/3$. Quy tắc cố định ban đầu có chi phí kỳ vọng $0{,}8(0{,}5)+0{,}2(0{,}25)=0{,}45$ trên mỗi lô.
2. **Ước lượng xác suất dự báo.** Thêm một lô khô có điểm cao cần gia công lại. Hãy cập nhật xác suất sự kiện cho lô độc lập tiếp theo cùng điều kiện. **Lời giải.** Hậu nghiệm xác suất sự kiện trong ô khô điểm cao là $\operatorname{Beta}(14,9)$. Lấy trung bình xác suất Bernoulli của sự kiện tiếp theo theo hậu nghiệm này cho $14/23$, vẫn dưới ngưỡng $2/3$.
3. **Thiết kế thí nghiệm kiểm chứng.** Có thể so sánh hai quy tắc như thế nào trước khi thay đổi vận hành? **Lời giải.** Cố định cả hai quy tắc, xác định chi phí và các môi trường thuộc phạm vi đánh giá, rồi thu các lô mới có nhãn tham chiếu độc lập. Tính tổn thất của cả hai quy tắc trên cùng từng lô, sau đó tổng hợp chênh lệch theo cặp trong mỗi môi trường và theo tỷ trọng sản xuất dự kiến. Nếu chỉ các lô bị giữ mới được gán nhãn, các lô bị cho qua dù cần gia công lại sẽ vắng mặt trong dữ liệu. Kiểm tra tham chiếu trên một mẫu đại diện các lô cho qua, theo kế hoạch xác định trước, giúp quan sát tổn thất bỏ sót.

Ma trận hiệu chuẩn xác định thay đổi nguồn nào để lại dấu hiệu có thể phân biệt trên cảm biến. Gradient xác định thay đổi trọng số nào được tổn thất huấn luyện ghi nhận ở bậc nhất. Đánh giá theo lô cho thấy khi nào có bằng chứng để thay đổi quyết định vận hành. Có thể dùng ba phép tính này để tiếp cận các câu hỏi về tính quan sát được và kết quả cần bảo vệ trong [chương HCLM](12-hclm-mathematical-foundations.md). Tái lập cả ba ví dụ bằng [chương trình Python dùng thư viện chuẩn](../../labs/en/16_ml_foundations.py).
