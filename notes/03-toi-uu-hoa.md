# Phần III. Tối ưu hóa trong kỹ thuật

Một kế hoạch tốt phải thoả đồng thời hai yêu cầu. Người vận hành phải thực hiện được kế hoạch với tài nguyên hiện có, và người ra quyết định phải biết mình còn có thể cải thiện kết quả đến đâu. Năm bài dưới đây dùng các mô hình minh hoạ nhỏ để sinh viên tự kiểm tra được cả hai điều bằng tay. Các số liệu là dữ liệu giả định phục vụ giảng dạy. Các phép tính được triển khai trong [mã thực hành phần III](../labs/03_toi_uu_hoa.py).

## Bài 11. Từ mô tả xưởng đến quy hoạch tuyến tính

### Lập mô hình từ đơn vị đo

Một xưởng nhận gia công hai loại vật liệu A và B. Lập kế hoạch theo tấn giúp xưởng có thể nhận một phần đơn hàng. Để xử lý một tấn A, xưởng cần hai giờ máy và một giờ kiểm tra. Một tấn B cần một giờ máy và hai giờ kiểm tra. Mỗi ca có 10 giờ máy khả dụng tính gộp trên các máy và 8 giờ kiểm tra. Lãi góp sau chi phí biến đổi lần lượt là 5 và 4 triệu đồng mỗi tấn. Giả thiết thị trường tiêu thụ hết sản lượng và định mức trên mỗi tấn giữ nguyên trong ca.

Đặt $x,y$ là số tấn A và B. Trên một dòng kế hoạch, nhân định mức tính bằng giờ/tấn với số tấn thực hiện rồi cộng theo tài nguyên. Vế trái và vế phải của cùng một ràng buộc phải cùng đơn vị. Lãi góp của cả ca tính bằng triệu đồng. Bài toán là

$$
\max_{x,y} 5x+4y,\qquad 2x+y\le10,\quad x+2y\le8,\quad x,y\ge0.
$$

Bất đẳng thức cho phép để trống công suất. Dấu bằng sẽ buộc người lập kế hoạch phải sử dụng hết tài nguyên ngay cả khi việc đó gây thiệt hại. Nếu việc mở máy cho A tốn một chi phí cố định dù sản lượng rất nhỏ, biểu thức lãi góp trên sẽ thiếu một thành phần. Một biến nhị phân chỉ việc mở máy sẽ đưa vấn đề sang mô hình nguyên.

### Vì sao có thể xét các đỉnh?

Miền khả thi là một đa giác lồi, bị chặn bởi hai trục và hai đường thẳng. Nếu $z=\theta p+(1-\theta)q$ nằm trên đoạn nối hai kế hoạch, giá trị tại $z$ bằng trung bình có trọng số của hai giá trị ở $p$ và $q$. Vì vậy, ít nhất một đầu đoạn đạt giá trị bằng hoặc lớn hơn tại $z$. Mỗi điểm của đa giác là tổ hợp lồi các đỉnh, nên chỉ cần tìm một đỉnh tốt nhất. Nếu đường cùng mức của mục tiêu song song với một cạnh tối ưu, mọi điểm trên cạnh ấy đều là nghiệm.

Bốn đỉnh theo thứ tự quanh biên là $(0,0),(5,0),(4,2),(0,4)$. Để tìm đỉnh thứ ba, giải đồng thời $2x+y=10$ và $x+2y=8$. Lãi góp tương ứng là $0,25,28,16$. Xưởng chọn **4 tấn A và 2 tấn B**, đạt **28 triệu đồng**. Hai phép thế $2(4)+2=10$ và $4+2(2)=8$ cho thấy hai nguồn lực đều dùng hết. Thử sản xuất riêng loại có lãi góp cao hơn, tức A, chỉ đạt 25 triệu vì xưởng còn thời gian kiểm tra nhưng hết giờ máy.

### Thực hành và bài tập có lời giải

Trong [mã thực hành](../labs/03_toi_uu_hoa.py), hàm `production_vertices` tính các giao điểm bằng số hữu tỉ, còn `production_plan` tính lãi ở từng đỉnh. Trước khi chạy, hãy phác đa giác và vẽ hai đường cùng mức đi qua $(5,0)$ và $(4,2)$.

1. **Một hợp đồng yêu cầu ít nhất 3 tấn B.** Tìm kế hoạch mới. **Lời giải.** Với $3\le y\le4$, ràng buộc kiểm tra cho $x\le8-2y$ và cận này chặt hơn cận giờ máy. Với mỗi $y$, lấy $x=8-2y$ vì hệ số của $x$ dương. Khi đó lãi bằng $40-6y$, lớn nhất tại $y=3$. Kế hoạch $(2,3)$ đạt 22 triệu và dùng 7 giờ máy.
2. **Lãi góp của A tăng lên 8 triệu mỗi tấn.** Xác định tập nghiệm. **Lời giải.** Mục tiêu thành $4(2x+y)$, có cận trên 40. Mọi điểm khả thi trên $2x+y=10$ đều đạt cận này. Đó là đoạn nối $(4,2)$ với $(5,0)$. Xưởng có thể chọn điểm dùng ít giờ kiểm tra nhất là $(5,0)$ nếu muốn giữ dư địa cho đơn hàng khác.

## Bài 12. Đối ngẫu, chứng nhận tối ưu và giá cận biên

### Chuyển từ kế hoạch sản xuất sang định giá nguồn lực

Trở lại định mức và lãi góp ban đầu của Bài 11. Giả sử một bộ phận khác đề nghị mua toàn bộ số giờ máy và kiểm tra với đơn giá $u,v$ triệu đồng/giờ. Nếu $2u+v\ge5$ và $u+2v\ge4$, tài nguyên để gia công mỗi tấn ít nhất cũng được định giá bằng lãi góp của tấn ấy. Do $x,y,u,v$ đều không âm, mọi kế hoạch sản xuất khả thi thoả

$$
5x+4y\le (2u+v)x+(u+2v)y=u(2x+y)+v(x+2y)\le10u+8v.
$$

Chuỗi bất đẳng thức này chính là **đối ngẫu yếu** trong ví dụ. Mỗi cặp giá khả thi cho một chặn trên có thể kiểm tra độc lập. Muốn chặn chặt nhất, ta cực tiểu $10u+8v$ dưới các điều kiện giá vừa nêu. Đây là bài toán đối ngẫu của quy hoạch tuyến tính ở Bài 11.

Để đạt cùng giá trị với kế hoạch $(4,2)$, cả A lẫn B đều được sản xuất nên hai bất đẳng thức đơn giá phải đạt dấu bằng. Giải hệ thu được $u=2$, $v=1$. Giá mua toàn bộ nguồn lực bằng $10(2)+8(1)=28$. Kế hoạch nguyên thuỷ đạt 28 và chặn đối ngẫu cũng bằng 28. Hai con số bằng nhau chứng nhận tối ưu mà người kiểm tra chỉ cần nhân, cộng và kiểm tra các bất đẳng thức. Một nguồn lực dư thừa ở nghiệm tối ưu phải có giá đối ngẫu bằng 0 ở cặp nghiệm tối ưu tương ứng, vì nếu giá dương thì bất đẳng thức cuối sẽ chặt. Một nguồn lực dùng hết vẫn có thể có giá bằng 0.

### Một giờ máy đáng bao nhiêu?

Thay giờ máy bằng $10+\delta$ và giữ nguyên 8 giờ kiểm tra. Nếu hai nguồn lực tiếp tục dùng hết, giải hai phương trình cho

$$
x=4+\frac{2\delta}{3},\qquad y=2-\frac{\delta}{3}.
$$

Hai sản lượng còn không âm khi $-6\le\delta\le6$. Trong khoảng này, kế hoạch vừa tìm cho lãi $28+2\delta$ và cặp giá $(2,1)$ vẫn cho cùng một chặn. Thêm một giờ máy ở mức ban đầu đem lại 2 triệu đồng nếu có thể điều chỉnh cả hai sản lượng. Tăng công suất thêm 7 giờ vượt miền áp dụng. Khi ấy kiểm tra là điểm nghẽn, xưởng sản xuất $(8,0)$ và đạt 40 triệu. Cặp giá $(0,5)$ cho chặn $8(5)=40$, còn ngoại suy từ giá cũ cho 42.

### Thực hành và bài tập có lời giải

Dùng `shadow_certificate` để kiểm tra cặp giá rồi so với `production_plan` trong [mã thực hành](../labs/03_toi_uu_hoa.py). Thử giảm giờ máy từ 10 xuống 4 rồi xuống 3. Ở mức 3 giờ, cặp giá cũ vẫn cho một chặn hợp lệ, nhưng khoảng cách giữa chặn và lãi tối ưu dương.

1. **Xưởng được thuê thêm một giờ kiểm tra với giá 0,7 triệu đồng.** Có nên thuê? **Lời giải.** Công suất thành $(10,9)$, nghiệm mới là $(11/3,8/3)$ với lãi góp 29 trước tiền thuê. Cặp giá $(2,1)$ cho chặn 29. Sau tiền thuê, xưởng còn 28,3 triệu, tăng 0,3 triệu.
2. **Lãi góp mới bằng $(7,3)$.** Tìm một nghiệm và một chứng nhận. **Lời giải.** Sản xuất 5 tấn A cho 35 triệu. Đặt $(u,v)=(7/2,0)$. Khi đó $2u+v=7$ và $u+2v=3{,}5\ge3$. Chặn trên bằng 35, nên $(5,0)$ tối ưu. Ba giờ kiểm tra dư không tạo thêm lãi ở kế hoạch này.

## Bài 13. Tối ưu lồi trơn và phương pháp hạ gradient

### Tổn thất hiệu chỉnh hai kênh đo

Một bàn thử có hai hệ số hiệu chỉnh không thứ nguyên $a,b$. Sau khi chuẩn hoá đơn vị, kênh thứ nhất báo sai lệch $a-3$, kênh thứ hai báo sai lệch $b+1$. Quy trình cân trọng số tổn thất của kênh thứ hai gấp bốn lần kênh thứ nhất. Hàm cần cực tiểu là

$$
f(a,b)=\tfrac12\big[(a-3)^2+4(b+1)^2\big].
$$

Vì đây là tổng các bình phương có trọng số dương, nghiệm duy nhất là $(3,-1)$. Bài toán đủ nhỏ để biết trước đáp số, nhờ đó có thể nghiên cứu diễn biến của thuật toán. Gradient bằng $(a-3,4(b+1))$ và ma trận Hessian là ma trận chéo có phần tử $1,4$. Độ cong lớn nhất $L=4$ khiến cùng một bước dịch chuyển tạo thay đổi gradient nhanh hơn theo phương $b$. Độ cong nhỏ nhất $\mu=1$ cho tính lồi mạnh.

Phương pháp hạ gradient lấy $z_{k+1}=z_k-\alpha\nabla f(z_k)$. Tham số $\alpha$ quyết định độ dài bước. Với hàm có gradient Lipschitz với hằng số $L$, tích phân đạo hàm dọc đoạn $z$ đến $z+s$ cho chặn $f(z+s)\le f(z)+\nabla f(z)^\top s+L\|s\|^2/2$. Đặt $s=-\alpha\nabla f(z)$, ta được

$$
f(z_{k+1})\le f(z_k)-\alpha(1-L\alpha/2)\|\nabla f(z_k)\|^2.
$$

Do đó bước $0<\alpha<2/L$ làm giảm mục tiêu khi gradient khác 0. Chọn $\alpha=1/L$ là một quy tắc thuận tiện khi có cận độ cong đáng tin cậy.

### Theo dõi sai số và chọn tiêu chí dừng

Từ $(0,0)$, bước $\alpha=1/4$ cho gradient đầu $(-3,4)$ và điểm mới $(0{,}75,-1)$. Tổn thất giảm từ $6{,}5$ xuống $2{,}53125$. Bước tiếp đạt $(1{,}3125,-1)$ với tổn thất khoảng $1{,}424$. Kênh thứ hai được chỉnh chính xác sau một bước. Từ phương trình cập nhật suy ra $a_{k+1}-3=(1-\alpha)(a_k-3)$ và $b_{k+1}+1=(1-4\alpha)(b_k+1)$. Ở bước đã chọn, sai số thứ nhất giảm theo hệ số $3/4$ và sai số thứ hai bị triệt tiêu. Dạng đường đồng mức là elip có trục song song với hai kênh.

Nếu máy ghi nhận $\|\nabla f(z_k)\|\le10^{-3}$, công thức gradient cho $\|z_k-(3,-1)\|\le10^{-3}$. Lý do là bình phương chuẩn gradient bằng $(a-3)^2+16(b+1)^2$, ít nhất bằng bình phương khoảng cách đến nghiệm. Với tổn thất lồi mạnh tổng quát, hệ số đổi từ chuẩn gradient sang cận khoảng cách là $1/\mu$. Chỉ nhìn hiệu hai giá trị tổn thất liên tiếp có thể khiến người vận hành dừng sớm khi chọn một bước quá ngắn.

### Thực hành và bài tập có lời giải

Trong [mã thực hành](../labs/03_toi_uu_hoa.py), `gradient_trace` trả cả tọa độ, tổn thất và chuẩn gradient ở từng bước. So sánh vết chạy cho $\alpha=0{,}25$, $0{,}4$ và $0{,}5$ từ cùng điểm ban đầu.

1. **Chọn $\alpha=0{,}4$.** Hai kênh tiến về đích ra sao? **Lời giải.** Hai thừa số sai số là $0{,}6$ và $-0{,}6$. Sau mỗi bước khoảng cách Euclid giảm theo hệ số $0{,}6$, còn sai số kênh thứ hai đổi dấu. Tổn thất giảm theo hệ số $0{,}36$ mỗi bước.
2. **Chọn $\alpha=0{,}5$ và bắt đầu tại $(0,0)$.** Thuật toán có tới nghiệm không? **Lời giải.** Sai số kênh thứ nhất giảm một nửa ở mỗi bước. Sai số kênh thứ hai nhân với $-1$ nên $b$ luân phiên giữa $0$ và $-2$. Tổn thất tiến tới 2 và khoảng cách đến nghiệm tiến tới 1. Đây là hành vi tại biên $2/L$.

## Bài 14. Tối ưu có ràng buộc và điều kiện Karush–Kuhn–Tucker

### Phân bổ lưu lượng có giới hạn tổng

Hai nhánh của một hệ thống làm mát có lưu lượng mong muốn lần lượt 4 và 2 đơn vị chuẩn hoá. Bơm có công suất tổng cộng $D$ đơn vị. Với giả thiết chi phí lệch mục tiêu đối xứng theo hai hướng, ta giải

$$
\min_{x,y}\ J=\tfrac12[(x-4)^2+(y-2)^2],\qquad x+y\le D,\quad x,y\ge0.
$$

Hình học của bài toán là chiếu điểm mục tiêu $(4,2)$ lên tập lưu lượng khả thi. Do tập này lồi, đóng và hàm mục tiêu lồi nghiêm ngặt, khi $D\ge0$ nghiệm tồn tại và duy nhất. Trường hợp $D=4$ đòi hỏi giảm tổng lưu lượng hai đơn vị. Cắt một đơn vị ở mỗi nhánh sẽ chia đều tổn thất biên. Để kiểm tra và áp dụng được ý tưởng khi một nhánh chạm mức không, ta dùng nhân tử Lagrange.

Viết các ràng buộc dưới dạng $g\le0$. Đặt $\lambda,\mu_x,\mu_y\ge0$ lần lượt ứng với $x+y-D,-x,-y$. Hàm Lagrange bằng $\mathcal L=J+\lambda(x+y-D)-\mu_xx-\mu_yy$. Viết đạo hàm riêng theo từng lưu lượng và bổ sung các tích bù, ta được

$$
x-4+\lambda-\mu_x=0,\qquad y-2+\lambda-\mu_y=0,
$$

$$
\lambda(x+y-D)=0,\qquad \mu_x x=0,\qquad \mu_y y=0.
$$

Điều kiện KKT gồm hai dòng trên cùng với tính khả thi của lưu lượng và tính không âm của các nhân tử. Ở bài toán lồi này, nếu tìm được một bộ số thoả tất cả điều kiện thì đã có nghiệm tối ưu toàn cục. Thật vậy, tính dừng cực tiểu hoá hàm Lagrange lồi theo $x,y$. Tại bộ số vừa tìm, tích bù cho $\mathcal L=J$, còn ở mọi lưu lượng khả thi, $\mathcal L\le J$. Ghép hai quan hệ thu được chứng nhận cực tiểu.

### Từ tập ràng buộc hoạt động đến độ nhạy

Khi cả hai nhánh có lưu lượng dương và bơm dùng hết công suất, $\mu_x=\mu_y=0$, nên $x=4-\lambda$, $y=2-\lambda$ và $\lambda=(6-D)/2$. Tại $D=4$ kết quả là $(3,1)$ với $\lambda=1$ và $J=1$. Công thức còn cho lưu lượng khả thi và các nhân tử không âm trên $2\le D\le6$. Trong khoảng này, tổn thất tối thiểu là $J^*(D)=(6-D)^2/4$, nên độ dốc bằng $-\lambda$. Dấu âm phản ánh việc nới công suất có thể làm giảm tổn thất.

Khi $0\le D<2$, công thức hai nhánh sẽ cho $y<0$, trái với giới hạn vật lý. Ta đặt $y=0$, cấp $x=D$ và chọn $\lambda=4-D$, $\mu_x=0$, $\mu_y=2-D$. Khi $D\ge6$, điểm mục tiêu đã khả thi và mọi nhân tử có thể chọn bằng 0. Những mốc $D=2$ và $D=6$ là nơi tập ràng buộc hoạt động thay đổi.

### Thực hành và bài tập có lời giải

Hàm `flow_allocation` trong [mã thực hành](../labs/03_toi_uu_hoa.py) trả cả lưu lượng, ba nhân tử và tổn thất. Dùng kết quả ấy để kiểm tra lần lượt tính dừng, dấu của nhân tử và các tích bù cho ba chế độ công suất.

1. **Giảm $D$ xuống 1.** Tính toàn bộ nghiệm KKT. **Lời giải.** $x=1,y=0,\lambda=3,\mu_x=0,\mu_y=1$, cho $J=13/2$. Tại nhánh thứ hai, $0-2+3-1=0$. Nhân tử dương ở cận dưới phản ánh nhánh này đã đạt giới hạn.
2. **Tăng $D$ từ 4 lên 5.** So sánh mức giảm thực với xấp xỉ bậc nhất. **Lời giải.** Tại $D=5$, $(x,y)=(7/2,3/2)$ và $J=1/4$. Mức giảm thực là $3/4$. Giá cận biên tại 4 dự báo giảm $1$. Trên đoạn mở rộng thêm một đơn vị, nhân tử giảm dần từ $1$ xuống $1/2$, trung bình bằng $3/4$.

## Bài 15. Quyết định nguyên và quy hoạch động cho bài toán ba lô

### Chọn các hạng mục bảo trì

Một xưởng có 7 đơn vị ngân sách cho một đợt bảo trì. Bốn hạng mục A, B, C, D có chi phí tương ứng $(2,3,4,5)$ và điểm lợi ích do bộ phận vận hành ước lượng là $(3,4,7,8)$. Mỗi hạng mục chỉ có ý nghĩa khi hoàn thành trọn vẹn. Giả thiết lợi ích cộng được và các hạng mục không phụ thuộc nhau. Đặt $z_i\in\{0,1\}$ để biểu diễn quyết định nhận một hạng mục, $c_i$ là chi phí và $v_i$ là lợi ích. Mô hình là

$$
\max \sum_{i=1}^{n} v_i z_i,\qquad \sum_{i=1}^{n} c_i z_i\le B,\qquad z_i\in\{0,1\}.
$$

Tỉ số lợi ích/chi phí sắp các hạng mục theo thứ tự C, D, A, B. Chọn C trước còn 3 đơn vị, bỏ qua D vì quá đắt rồi lấy A, cuối cùng đạt 10 điểm. Kế hoạch B và C đạt 11 điểm với đúng ngân sách. Quy tắc tham lam dựa trên tỉ số có thể bỏ lỡ một tổ hợp tốt chỉ vì một quyết định sớm tiêu mất phần ngân sách cần cho hạng mục khác.

### Xây dựng truy hồi và khôi phục danh sách hạng mục

Gọi $F_i(b)$ là lợi ích lớn nhất khi được xét $i$ hạng mục đầu và có tối đa $b$ đơn vị ngân sách nguyên. Với $F_0(b)=0$, nghiệm khi $c_i>b$ bằng $F_{i-1}(b)$. Khi $c_i\le b$, xét hai trường hợp loại hoặc nhận hạng mục thứ $i$ để được

$$
F_i(b)=\max\{F_{i-1}(b),\,F_{i-1}(b-c_i)+v_i\}.
$$

Hai trường hợp bao phủ mọi kế hoạch. Ở trường hợp nhận, sau khi lấy hạng mục $i$, phần còn lại phải là nghiệm tốt nhất trên $i-1$ hạng mục và ngân sách $b-c_i$. Nếu còn một tổ hợp tốt hơn trong phần này, thay nó vào sẽ cải thiện cả kế hoạch, mâu thuẫn với tính tối ưu. Lập luận cũng cho thấy phải đọc từ **hàng trước** để tránh vô tình lấy hạng mục $i$ nhiều lần.

Ở ô cuối cùng, bỏ D cho $F_3(7)=11$ nhờ B và C. Nhận D cũng cho $F_3(2)+8=3+8=11$ nhờ A và D. Nếu quy ước bỏ hạng mục sau khi hai phương án bằng điểm, truy vết từ ô $(4,7)$ sẽ bỏ D, nhận C rồi nhận B. Bảng có $(n+1)(B+1)$ ô, mỗi ô cần số phép toán hằng, nên thời gian và bộ nhớ của cách cài đặt lưu toàn bảng là $O(nB)$. Đây là độ phức tạp giả đa thức vì số chữ số cần để viết $B$ chỉ tăng theo $\log B$. Khi cần đúng danh sách hạng mục, các hàng đã lưu cho phép truy vết trực tiếp.

### Thực hành và bài tập có lời giải

Hàm `maintenance_plan` trong [mã thực hành](../labs/03_toi_uu_hoa.py) trả giá trị tối ưu và một danh sách thoả ngân sách. Nếu xưởng đổi quy ước xử lý hai phương án bằng điểm, chỉ báo cáo giá trị có thể che mất khác biệt quan trọng về lịch can thiệp máy.

1. **Ngân sách tăng lên 8.** Chọn kế hoạch và chứng minh kết quả. **Lời giải.** Bỏ D cho $F_3(8)=11$ vì cả A, B, C cần 9 đơn vị. Nhận D cho $8+F_3(3)=8+4=12$. Vậy chọn B và D. Phần ngân sách tăng từ 7 lên 8 cải thiện một điểm, còn từ 8 lên 9 cho phép lấy C và D, đạt 15 điểm. Lợi ích của từng đơn vị ngân sách biến thiên theo tổ hợp.
2. **Cho phép nhận một phần hạng mục như phép nới lỏng để tính chặn.** Hãy chứng nhận giá trị tối ưu cho $B=7$. **Lời giải.** Trong mô hình phân số, đổi một phần ngân sách từ hạng mục có tỉ số thấp sang hạng mục có tỉ số cao chưa dùng hết sẽ tăng lợi ích. Vì vậy, lấy hết C rồi dùng 3 đơn vị còn lại mua $3/5$ hạng mục D cho giá trị $7+24/5=11{,}8$. Mọi lựa chọn nguyên đều khả thi trong phép nới lỏng và cho điểm nguyên, nên lợi ích không vượt 11. Tổ hợp B và C đạt 11 và khép kín chứng nhận.

### Ý nghĩa kỹ thuật của miền khả thi rỗng

Hướng giảm hàm tổn thất huấn luyện có thể vi phạm một kết quả cần bảo vệ. Viết đạo hàm theo hướng của từng hàm tổn thất cần bảo vệ thành một bất đẳng thức tuyến tính theo bước cập nhật. Lấy giao các bất đẳng thức ấy với giới hạn độ dài bước. Nếu giao rỗng, kỹ sư có cơ sở sửa yêu cầu hoặc giữ mô hình hiện hành. [Tính khoảng khả thi của bước cập nhật HCLM](vi/12-hclm-mathematical-foundations.md)
