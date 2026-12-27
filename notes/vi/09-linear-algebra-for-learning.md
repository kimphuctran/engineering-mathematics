# Cơ sở toán học của học máy

Mô hình dự báo biến một biểu diễn của phép đo thành đầu ra. Trước khi chọn thuật toán, người kĩ sư cần trả lời ba câu hỏi. Dữ liệu cho phép xác định những hướng nào? Đại lượng nào đo sai lệch cần cực tiểu? Các quan sát tương lai mà thí nghiệm muốn đại diện được lấy như thế nào? Chương này giải đáp qua hình học ma trận, giảm số chiều và khả năng khái quát hóa. Có thể tái lập các ví dụ bằng [chương trình thực hành](../../labs/en/09_linear_algebra_for_learning.py).

## Bài 19. Vectơ, phép chiếu và khả năng xác định hệ số hồi quy

### Hàng, cột và đơn vị đo

Ma trận thiết kế $X\in\mathbb R^{n\times d}$ dành một hàng cho mỗi quan sát và một cột cho mỗi đặc trưng. Mỗi phần tử của $Xw$ là dự báo ứng với một hàng. Nếu một cột ghi áp suất theo kPa và đại lượng đích là độ dày theo mm, hệ số của cột đó trong mô hình tuyến tính có đơn vị mm/kPa. Một cột toàn số 1 biểu diễn hệ số chặn. Chuyển vị làm thay đổi ý nghĩa của phép nhân. Chẳng hạn, mỗi phần tử của $X^\top r$ là tích vô hướng giữa vectơ phần dư và một cột đặc trưng. Trước khi lấy đạo hàm, hãy kiểm tra gradient sẽ có cùng số phần tử với vectơ hệ số $w$.

Hai vectơ trực giao khi tích vô hướng của chúng bằng 0. Chiếu vectơ đo $y$ lên không gian cột của $X$ tức là tìm $Xw$ sao cho phần dư $r=y-Xw$ trực giao với mọi cột. Xét một thay đổi $v$ bất kì của vectơ hệ số. Khai triển bình phương cho

$$
\|y-X(w+v)\|_2^2=\|r\|_2^2-2v^\top X^\top r+\|Xv\|_2^2.
$$

Nếu $X^\top r=0$, mọi thay đổi đều giữ nguyên hoặc làm tăng tổn thất. Ngược lại, khi $X^\top r\ne0$, chọn $v$ là một bội dương đủ nhỏ của $X^\top r$. Số hạng giảm có bậc một theo độ lớn của $v$, còn số hạng tăng có bậc hai. Do đó tổn thất giảm. Hệ phương trình chuẩn $X^\top Xw=X^\top y$ đặc trưng chính xác các nghiệm bình phương tối thiểu. Lập luận cũng cho biết khi nào nhiều bộ hệ số cho cùng kết quả. Với mọi $v$ thuộc không gian nhân của $X$, ta có $Xv=0$, nên thay $w$ bằng $w+v$ vẫn cho cùng vectơ dự báo.

### Ví dụ tính tay về hiệu chuẩn

Ba đầu vào hiệu chuẩn là $x=(-1,0,1)$, với đáp ứng đo được $y=(1,2,6)$. Khớp đường thẳng $a+bx$ bằng một cột hằng và một cột ghi giá trị $x$. Tổng $\sum x=0$ nên hai cột trực giao, cho

$$
X^\top X=\begin{pmatrix}3&0\\0&2\end{pmatrix},\qquad
X^\top y=\begin{pmatrix}9\\5\end{pmatrix}.
$$

Suy ra $a=3$, $b=5/2$. Ba giá trị khớp là $(1/2,3,11/2)$ và phần dư là $(1/2,-1,1/2)$. Tổng các phần dư bằng 0, tích vô hướng với $x$ bằng 0 và bình phương chuẩn bằng $3/2$. Với bộ hệ số $(3+u,5/2+v)$, tổng bình phương sai số bằng đúng $3/2+3u^2+2v^2$. Độ cong của tổn thất theo hai hệ số khác nhau vì bình phương độ dài hai cột khác nhau.

Bây giờ thêm đặc trưng $2x$, là bản sao có đổi thang của cột $x$. Phương trình dự báo trở thành $a+(b+2c)x$. Dữ liệu ấn định $a=3$ và $b+2c=5/2$. Hai cặp $(b,c)=(5/2,0)$ và $(1/2,1)$ đều thỏa mãn. Vectơ đáp ứng khớp vẫn duy nhất, nhưng muốn giải thích đóng góp riêng của từng kênh phải có thêm thông tin. Khi hai đặc trưng chỉ gần phụ thuộc tuyến tính, nhiễu đo cũng có thể tạo ra tình trạng mơ hồ tương tự.

### Hướng suy biến và tính điều kiện của bài toán số

Trong phân rã giá trị suy biến $X=U\Sigma V^\top$, ma trận $X$ biến vectơ suy biến phải $v_i$ thành $\sigma_i u_i$. Với $\sigma_i>0$, thành phần của nghiệm có chuẩn nhỏ nhất theo $v_i$ bằng $u_i^\top y/\sigma_i$. Giá trị suy biến nhỏ có thể khuếch đại nhiễu nhỏ của $y$. Ví dụ, nếu $X=\operatorname{diag}(1,0{,}01)$, đổi $y=(1,0{,}01)$ thành $(1,0{,}011)$ sẽ làm hệ số thứ hai tăng từ 1 lên $1{,}1$. Nhiễu đầu vào có độ lớn $0{,}001$, còn hệ số đổi $0{,}1$. Hệ số thiếu ổn định ngay cả khi mô hình vẫn tái tạo tốt các số đo.

Trong số học chính xác, hệ phương trình chuẩn cho một mô tả ngắn gọn về nghiệm. Khi $X$ có hạng cột đầy đủ, số điều kiện phổ của $X^\top X$ bằng $\kappa_2(X)^2$ vì các trị riêng của $X^\top X$ là $\sigma_i^2$. Cách tính qua phân rã QR viết $X=QR$, trong đó các cột của $Q$ trực chuẩn và $R$ là ma trận tam giác, rồi giải $Rw=Q^\top y$. Phân rã SVD cho thấy trực tiếp hạng số và mức khuếch đại nhiễu theo từng hướng khi chọn cường độ chính quy hóa. Cả hai cách đều có thể thực hiện bằng cách giải hệ mà không cần lập ma trận nghịch đảo tường minh.

### Bài tập có lời giải

1. **Dời gốc của đặc trưng.** Thay $x$ bằng $x'=x+10$. **Lời giải.** Thế $x=x'-10$ vào đường đã khớp được $-22+(5/2)x'$. Hệ số chặn đổi nhưng các dự báo giữ nguyên. Nếu mô hình bỏ hệ số chặn, hai cách khớp có thể cho kết quả khác nhau.
2. **Chọn nghiệm có chuẩn nhỏ nhất.** Trong các cặp thỏa $b+2c=5/2$, tìm cực tiểu của $b^2+c^2$. **Lời giải.** Đoạn ngắn nhất từ gốc đến đường thẳng nằm theo pháp tuyến $(1,2)$. Đặt $(b,c)=t(1,2)$, ta có $5t=5/2$ và $(b,c)=(1/2,1)$. Quy ước hình học này chọn một đại diện trong họ các hệ số tương đương.
3. **Tăng trọng số phép đo lặp.** Cho điểm giữa của bộ hiệu chuẩn trọng số gấp đôi hai điểm còn lại. **Lời giải.** Hai cột vẫn trực giao theo tích vô hướng có trọng số. Hệ số chặn là $(1+2(2)+6)/4=11/4$, hệ số góc vẫn là $(6-1)/2=5/2$. Trọng số đã thay đổi tích vô hướng dùng để định nghĩa phép chiếu.

## Bài 20. Hình học hiệp phương sai và thành phần chính

### Từ đám mây quan sát tới một hướng chiếu

Gọi $Z$ là ma trận các quan sát sau khi trừ trung bình theo cột. Đối với tập dữ liệu hữu hạn này, định nghĩa $C=Z^\top Z/n$. Nếu muốn ước lượng hiệp phương sai tổng thể từ mẫu độc lập cùng phân phối với trung bình ước lượng từ mẫu, mẫu số $n-1$ cho ước lượng không chệch quen thuộc. Trong ví dụ này, hai quy ước cho cùng các vectơ riêng. Với vectơ đơn vị $u$, phương sai của các tọa độ chiếu $Zu$ dưới phân phối thực nghiệm là $u^\top Cu$, một đại lượng vô hướng có đơn vị bình phương của đại lượng đo.

Để cực đại hóa $u^\top Cu$ với $\|u\|_2=1$, chéo hóa ma trận đối xứng nửa xác định dương $C$. Trong cơ sở riêng trực chuẩn, viết $u=\sum_i a_i v_i$. Khi đó $u^\top Cu=\sum_i\lambda_i a_i^2$ và $\sum_i a_i^2=1$. Dạng toàn phương là một trung bình có trọng số của các trị riêng, nên giá trị lớn nhất bằng trị riêng lớn nhất, đạt tại một vectơ riêng tương ứng. Cùng hướng đó cực tiểu hóa tổng sai số tái tạo bình phương hạng một vì $\|z-(z^\top u)u\|_2^2=\|z\|_2^2-(z^\top u)^2$. Khi hai trị riêng đầu bằng nhau, có nhiều hướng tối ưu như nhau.

### Hai cảm biến có thành phần biến thiên chung

Bốn cặp số đo đã trừ trung bình từ hai cảm biến cùng đơn vị là $(2,1),(-2,-1),(1,2),(-1,-2)$. Nhân các cột và chia cho bốn, ta được hiệp phương sai thực nghiệm

$$
C=\begin{pmatrix}2{,}5&2\\2&2{,}5\end{pmatrix}.
$$

Hướng chung $(1,1)/\sqrt2$ có trị riêng $4{,}5$, còn hướng chênh lệch $(1,-1)/\sqrt2$ có trị riêng $0{,}5$. Thành phần chung giải thích $4{,}5/(4{,}5+0{,}5)=90\%$ phương sai. Chiếu $(2,1)$ lên hướng này cho tọa độ $3/\sqrt2$ và tái tạo được $(1{,}5,1{,}5)$. Mỗi điểm có sai số tái tạo bình phương bằng $0{,}5$, tổng của bốn điểm bằng 2. Nếu chỉ lưu tọa độ chiếu thì mất thông tin cảm biến nào đo cao hơn.

![Các cặp số đo đã trừ trung bình, hướng biến thiên chung và các điểm tái tạo hạng một.](figures/pca.png)

Giả sử nhãn bằng 1 đúng khi cảm biến thứ nhất cho số đo lớn hơn cảm biến thứ hai. Hai điểm $(2,1)$ và $(1,2)$ có nhãn trái nhau nhưng tọa độ giữ lại hoàn toàn giống nhau. Trong ví dụ này, thành phần chênh lệch, dù phương sai nhỏ, dự báo đúng mọi nhãn. Tỉ lệ phương sai giải thích đo khả năng tái tạo đầu vào. Để đánh giá khả năng phân biệt nhãn, cần một tiêu chí xét cả biến đích. Trong giám sát tình trạng thiết bị, bất đồng nhỏ giữa hai cảm biến dự phòng có thể là dấu hiệu đầu tiên của hỏng hóc.

### Thang đo, rò rỉ dữ liệu và không gian con chính

Nhân kênh thứ hai với mười làm hiệp phương sai thành $\left(\begin{smallmatrix}2{,}5&20\\20&250\end{smallmatrix}\right)$. Thành phần chính tính theo các số đo thô lúc này nghiêng về tọa độ thứ hai. Chuẩn hóa từng kênh là một quyết định kĩ thuật. Phân tích thành phần chính (PCA) trên ma trận tương quan đưa các phương sai biên về 1, hữu ích khi đơn vị số của các kênh được chọn theo quy ước. Ngược lại, chia một kênh ít biến thiên và nhiều nhiễu cho độ lệch chuẩn nhỏ của nó có thể khuếch đại nhiễu. Hãy xác định trung bình, thang đo và hướng chính từ tập huấn luyện, lưu chúng, rồi dùng đúng phép biến đổi đó cho dữ liệu mới.

Với nhiều kênh, giữ $k$ hướng riêng trực chuẩn có trị riêng lớn nhất cho sai số tái tạo bình phương trung bình bằng $\sum_{i>k}\lambda_i$ theo quy ước chia cho $n$. Khi $\lambda_k$ cách xa $\lambda_{k+1}$, không gian con giữ lại thường dễ ước lượng hơn. Khi các trị riêng gần trùng, hướng riêng ước lượng có thể xoay đáng kể giữa hai mẫu. Hai vectơ $u$ và $-u$ mô tả cùng một hướng chính, nên phải thống nhất quy ước dấu trước khi so sánh các hệ số tải có dấu giữa hai lần khớp.

### Bài tập có lời giải

1. **Quy ước không chệch.** Tính lại các trị riêng dùng mẫu số $n-1$. **Lời giải.** Nhân cả hai trị riêng với $4/3$, được 6 và $2/3$. Thành phần chung vẫn giải thích $90\%$ phương sai, các tọa độ chiếu không đổi.
2. **Phát hiện bất đồng.** Một cặp số đo mới sau khi trừ trung bình là $(3,-3)$. Tìm tọa độ theo hướng chung và sai số tái tạo hạng một. **Lời giải.** Tọa độ theo hướng chung bằng 0. Điểm tái tạo là $(0,0)$ và bình phương chuẩn phần dư là 18. Chỉ giám sát độ lớn tọa độ chung sẽ bỏ sót mẫu bất thường này.
3. **Hạng một có đủ?** Sai số tái tạo Euclid bình phương trung bình trên bốn điểm phải nhỏ hơn $0{,}4$. **Lời giải.** Hạng một mất trung bình $0{,}5$ trên mỗi điểm, vượt dung sai. Hạng hai tái tạo chính xác tập huấn luyện đã trừ trung bình. Cần kiểm tra riêng hiệu năng trên điểm mới.

## Bài 21. Rủi ro thực nghiệm, đơn vị thẩm định và tổn thất quyết định

### Đơn vị dự báo là gì?

Gọi $f_\theta$ là một mô hình ứng viên và $\ell(f_\theta(x),y)$ là hàm tổn thất đã chọn. Rủi ro thực nghiệm là tổn thất trung bình trên mẫu hữu hạn. Rủi ro tổng thể là kì vọng của tổn thất dưới một phân phối tương lai được xác định rõ. Nhiều lượt chạy sản xuất độc lập và nhiều cửa sổ chồng lấn trong cùng một lượt xuất phát từ hai cơ chế lấy mẫu khác nhau. Tăng số cửa sổ có thể giúp đo chính xác hơn trong một lượt, trong khi số máy mà nghiên cứu đại diện vẫn như cũ.

Với tổn thất bình phương và cặp mới $(X,Y)$ có mômen bậc hai hữu hạn, đặt $m(X)=E[Y\mid X]$. Khi khai triển $(Y-f(X))^2$ quanh $m(X)$ rồi lấy kì vọng có điều kiện, hạng chéo triệt tiêu vì $E[Y-m(X)\mid X]=0$. Do đó

$$
E[(Y-f(X))^2]=E[\operatorname{Var}(Y\mid X)]+E[(m(X)-f(X))^2].
$$

Số hạng đầu là bất định còn lại khi chỉ biết biểu diễn đầu vào hiện có. Số hạng sau đo sai số xấp xỉ hoặc ước lượng của bộ dự báo đối với hàm trung bình có điều kiện. Thêm một cảm biến có thể thay đổi cả hai thông qua thông tin dùng để lấy điều kiện. Đổi hàm tổn thất cũng thay đổi đại lượng tối ưu. Chẳng hạn, với trị tuyệt đối của sai số, một trung vị có điều kiện sẽ tối ưu.

### Phản ví dụ về thẩm định theo cửa sổ

Bốn lượt chạy tổng hợp có chỉ số $r=0,1,2,3$ và nhãn luân phiên $0,1,0,1$. Mỗi lượt cung cấp hai giá trị đặc trưng rất gần nhau là $r$ và $r+0{,}01$. Huấn luyện bộ phân loại một láng giềng gần nhất bằng giá trị đầu của mỗi lượt và kiểm thử bằng giá trị thứ hai. Mỗi điểm kiểm thử cách một điểm huấn luyện cùng nhãn đúng $0{,}01$. Độ chính xác quan sát được là 4/4.

Bây giờ lần lượt giữ lại toàn bộ một lượt chạy để đánh giá, huấn luyện bằng cả hai giá trị của ba lượt còn lại. Mỗi láng giềng gần nhất đều thuộc lượt liền kề, có nhãn đối lập, nên độ chính xác gộp là 0/8. Phép chia theo lượt đo đúng đại lượng cần biết khi triển khai cho một lượt mới. Sự khác biệt xuất hiện do hai quan sát cùng lượt mang một dấu hiệu nhận dạng riêng của lượt đó. Mô hình khai thác dấu hiệu này ngay cả khi người thiết kế đã loại bỏ cột mã lượt.

Huấn luyện, chọn mô hình và đánh giá cuối cùng có ba vai trò riêng. Trong mỗi lần chia dữ liệu, hãy ước lượng các tham số tiền xử lí bằng phần huấn luyện. Chọn định nghĩa đặc trưng và siêu tham số bằng quy trình phát triển mô phỏng điều kiện triển khai. Sau khi cố định toàn bộ quy tắc, đánh giá một lần trên tập kiểm thử độc lập. Nếu sắp triển khai trên máy mới trong tương lai, có thể cần đồng thời tách theo thời gian và nhóm theo máy. Chia ngẫu nhiên các lượt của cùng vài máy vẫn hướng tới một tổng thể khác với tổng thể máy mới.

### Xác suất, phân loại và hành động

Một dự báo xác suất $p$ cho nhãn nhị phân có thể phục vụ nhiều quyết định. Giả sử xác suất đã được hiệu chuẩn cho tổng thể đích, quyết định đúng có tổn thất 0, báo động giả tốn $c_F>0$ và bỏ sót sự kiện tốn $c_M>0$. Chi phí có điều kiện của hành động là $(1-p)c_F$, còn chờ đợi tốn $pc_M$. Nếu chọn hành động khi hòa, hãy hành động khi $p\ge c_F/(c_F+c_M)$. Với chi phí 1 và 9, ngưỡng bằng $0{,}1$. Để áp dụng ngưỡng chi phí này cho đầu ra mạng nơron, điểm số cần có ý nghĩa xác suất trong tổng thể đang xét.

Xét độ nhạy $0{,}9$, tỉ lệ dương tính giả $0{,}05$ và 10 000 sản phẩm với tỉ lệ sự kiện 2%. Số lượng kì vọng lần lượt là 180 dương tính thật, 20 âm tính giả, 490 dương tính giả và 9 310 âm tính thật. Giá trị dự báo dương chỉ là $180/670\approx26{,}9\%$. Dù cả hai tỉ lệ theo lớp có vẻ tốt, số trường hợp cần kiểm tra vẫn có thể vượt công suất của đội vận hành. Bài tập lớn về kiểm tra minh họa cách đưa giới hạn công suất vào bài toán quyết định.

### Bài tập có lời giải

1. **Chi phí kì vọng.** Với số lượng kì vọng trên, giả sử mỗi lần bỏ sót tốn 9 và báo động giả tốn 1. **Lời giải.** Tổng chi phí kì vọng là $9(20)+490=670$ đơn vị, tức $0{,}067$ trên mỗi sản phẩm. Luôn chờ sẽ tốn $9(200)=1800$. Mức cải thiện phụ thuộc vào chi phí và tỉ lệ sự kiện trong tổng thể đích.
2. **Tiền xử lí một lần cho cả nghiên cứu?** Một nhóm tính trung bình, độ lệch chuẩn và PCA trên toàn bộ dữ liệu trước khi thẩm định chéo. **Lời giải.** Mỗi bản ghi được giữ lại có ảnh hưởng tới chính phép biến đổi dùng cho nó. Trong mỗi lượt thẩm định chéo, chỉ ước lượng ba phép biến đổi trên phần huấn luyện rồi mới áp dụng cho phần thẩm định. Một bộ hiệu chuẩn cố định từ nghiên cứu độc lập trước đó có thể được dùng trực tiếp.
3. **Các lượt dài ngắn khác nhau.** Lượt A có 100 cửa sổ và dự báo đúng 95. Lượt B có mười cửa sổ và đúng năm. **Lời giải.** Tính theo cửa sổ cho độ chính xác $100/110=90{,}9\%$. Nếu lượt tiếp theo có xác suất như nhau thuộc mỗi chế độ và mỗi lượt có trọng số bằng nhau, trung bình theo lượt là $(0{,}95+0{,}5)/2=72{,}5\%$. Việc chọn trọng số phải xuất phát từ đơn vị dự báo.

Có thể tham khảo giáo trình của Deisenroth, Faisal và Ong, *Mathematics for Machine Learning*, đặc biệt các phần phân rã ma trận, hồi quy tuyến tính và phân tích thành phần chính. [Trang sách của các tác giả](https://mml-book.github.io/)

### Có thể nhận dạng gì qua tầng đọc đầu ra?

Không gian nhân ở Bài 19 xuất hiện trở lại khi các cột mô tả biểu diễn mà mô hình học được. Một tầng đọc đầu ra cố định chỉ ràng buộc những tổ hợp đặc trưng mà nó quan sát được. Hãy tính hiệp phương sai trước và sau khi co theo một hướng trong không gian nhân, rồi kiểm tra dự báo nào thay đổi. [Ví dụ tính tay về tầng đọc cố định](12-hclm-mathematical-foundations.md)
