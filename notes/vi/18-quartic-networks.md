# Chuyên đề nghiên cứu. Làm sao chứng minh một mạng bậc bốn ghép cặp đã đạt cực tiểu toàn cục?

**Ghi chú của tác giả.** Tôi phát triển hướng nghiên cứu này trong giai đoạn 2009–2018. Tôi hoàn thiện bản thảo nghiên cứu trong năm 2026. Phiên bản đầu tiên được gửi lên arXiv ngày 16 tháng 12 năm 2026. Câu hỏi của công trình nối hai nội dung trong giáo trình. Phương pháp Newton cho ta một trạng thái cân bằng ứng viên. Một cận dưới toàn cục cho biết còn có thể tìm được trạng thái tốt hơn bao nhiêu. Ví dụ hai nút dưới đây được xây dựng riêng cho ấn bản này. [Kim Phuc Tran, arXiv:2612.26112v1](https://arxiv.org/abs/2612.26112v1)

### Hai chuyển vị tại một nút

Xét hai dải vật liệu lắp đối nhau với chuyển vị có dấu $x_i^+$ và $x_i^-$. Đặt $h_i=(x_i^++x_i^-)/2$ là chuyển vị chung và $t_i=(x_i^+-x_i^-)/2$ là nửa chênh lệch chuyển vị. Nếu cả hai số đo cùng tăng một lượng, chỉ $h_i$ thay đổi. Lực đối hướng tác động lên $t_i$, còn liên kết với nút lân cận truyền chuyển vị $h_i$. Từ cách phân chia này nảy sinh câu hỏi cần giữ những biến nào trong một chứng chỉ thưa.

Chọn hai nút giống nhau với hệ số $a=d=1$, $b=2$ trong phương trình (1) của bản thảo. Chọn ma trận tương tác có cả bốn phần tử bằng một phần hai. Trong hệ tọa độ đã chuẩn hóa, năng lượng của một nút và năng lượng toàn mạng lần lượt là

$$
P(h,t)=\tfrac12 h^4+3h^2t^2+\tfrac12 t^4+h^2+t^2-4t,
$$

$$
E=P(h_1,t_1)+P(h_2,t_2)-\tfrac12(h_1+h_2)^2.
$$

### Một trạng thái cân bằng có thể chứng minh được

Khi $h_1=h_2=0$, cả hai nút đều có chuyển vị chung bằng không. Trên lát cắt đó, năng lượng tại mỗi nút là $f(t)=t^4/2+t^2-4t$. Đạo hàm bằng $2(t^3+t-2)$ nên $t=1$ là điểm dừng. Cho cả hai nút ở trạng thái này, ta được $E=-5$. Giá trị tại một điểm khả thi là **cận trên** của cực tiểu. Để chứng minh bài toán bốn biến thực sự đạt giá trị ấy, trước hết phân tích

$$
f(t)+\tfrac52=\tfrac12(t^2-1)^2+2(t-1)^2.
$$

Gom các hạng theo hai chuyển vị chung, ta được một đồng nhất thức đúng trên toàn không gian:

$$
E+5=\tfrac12(h_1-h_2)^2+\sum_{i=1}^{2} S(h_i,t_i),
$$

$$
S(h,t)=\tfrac12(h^2)^2+3(ht)^2+\tfrac12(t^2-1)^2+2(t-1)^2.
$$

Mọi hệ số ở vế phải đều dương. Do đó $E\geq-5$ với mọi chuyển vị thực. Muốn có dấu bằng, các bình phương của $h_i^2$ buộc $h_i=0$ và bình phương cuối buộc $t_i=1$. Như vậy ta có cả cận dưới toàn cục lẫn một điểm khả thi duy nhất đạt cận. Chứng chỉ của mỗi nút dùng hai biến. Hạng trên cạnh chỉ dùng hai chuyển vị chung. Nếu phương án tốt nhất ta tìm được mới có năng lượng $-1$, khoảng $[-5,-1]$ sẽ cho biết còn có thể cải thiện tối đa bao nhiêu.

### Khi cận dưới thưa còn cách giá trị tối ưu

Trên mạng lớn hơn, các nút có thể có năng lượng khác nhau. Trong lớp mạng liên thông mà bản thảo xét, có thể đổi dấu nhất quán các chuyển vị chung để đưa tương tác về dạng hút. Sau khi khử nửa chênh lệch chuyển vị tại từng nút, ta được một hàm theo $p_i=h_i^2$. Thay hàm này bằng bao lồi dưới cho một cận có thể tính được. Nếu nghiệm thư giãn rơi vào đoạn mà bao lồi thấp hơn hẳn năng lượng tại nút, cận dưới có thể còn cách cực tiểu thực.

Mục 3 của bản thảo đặt câu hỏi nên dùng ba biến nào trên một cạnh. Gọi $\theta_i$ là độ dốc của bao lồi dưới tại điểm không và $J$ là ma trận tương tác sau khi đổi dấu. Nếu $\operatorname{diag}(\theta)-J$ nửa xác định dương, cận cơ sở đã đạt giá trị tối ưu. Trong trường hợp còn lại, ma trận có ít nhất một trị riêng âm và Định lý 2 cho một nghiệm thư giãn duy nhất, dương ở mọi thành phần. Xét trường hợp này và gọi $\hat p_i>0$ là bình phương biên độ của nghiệm thư giãn và $q_i$ là điểm đoạn thẳng của bao lồi tại nút gặp nhánh cong. Tính $v_i=\max(1,q_i/\hat p_i)-1$. Khối ứng với cạnh có hướng $i\to j$ giữ $(h_i,h_j,t_j)$. Với các giả thiết của định lý, riêng khối này làm cận dưới tăng nghiêm ngặt khi và chỉ khi $v_i<v_j$. Chiều của cạnh trong chứng chỉ xác định đầu nào cung cấp nửa chênh lệch chuyển vị. Nó không quy định chiều của lực vật lý. Sau khi cận tăng, vẫn có thể còn một khoảng cách tới cực tiểu. [Mục 3, Định lý 4](https://arxiv.org/html/2612.26112v1#S3)

### Bước Newton và giá trị hàm mục tiêu

Trở lại một nút với $h=0$. Để tìm điểm dừng, áp dụng Newton cho $r(t)=t^3+t-2$. Công thức cập nhật là $t_{\mathrm{new}}=t-r(t)/(3t^2+1)$. Từ điểm $0$, bước đầy đủ đưa $t$ đến $2$. Dù độ cong dương ở mọi điểm, năng lượng lại tăng từ $f(0)=0$ lên $f(2)=4$. Đi nửa bước thì đến $t=1$ và $f(1)=-5/2$. Tính hướng Newton, chọn độ dài bước và chứng minh tối ưu toàn cục là ba phép tính riêng. Mục 5 của bản thảo so sánh một phép lặp Newton ghép cặp với một phép lặp dựa trên phân rã hiệu hai hàm lồi, dưới các giả thiết cụ thể về hệ số và điểm khởi tạo. Ví dụ một biến cho thấy tại sao phải nêu các giả thiết ấy khi so sánh thuật toán.

### Bài tập có lời giải

1. Chỉ làm dịch chuyển thành phần chung ở nút 1. Đặt $(h_1,h_2,t_1,t_2)=(1,0,1,1)$. Còn có thể giảm bao nhiêu năng lượng? **Lời giải.** Bình phương trên cạnh đóng góp $1/2$, nút 1 đóng góp $1/2+3$ và các hạng ở nút 2 bằng không. Do đó $E+5=4$, tức $E=-1$. Đưa hệ về nghiệm tối ưu đã chứng minh giúp giảm đúng bốn đơn vị năng lượng.
2. Giả sử bài toán thư giãn của một trường hợp khác thỏa giả thiết định lý cho $(q_i,\hat p_i)=(1,2)$ và $(q_j,\hat p_j)=(3,2)$. Nên giữ biến chênh lệch của đầu nào? **Lời giải.** Hai chỉ số lần lượt bằng $0$ và $1/2$. Giữ $t_j$ cùng hai chuyển vị chung. Định lý bảo đảm khối $i\to j$ làm cận tăng nghiêm ngặt. Chỉ hai tỉ số này chưa cho biết cận tăng bao nhiêu.
3. Tại $t=0$, phương pháp hạ gradient đối với năng lượng của một nút cho $t_{\mathrm{new}}=0-\eta f'(0)=4\eta$. Chọn tốc độ học nào để đến cực tiểu sau một bước? **Lời giải.** Chọn $\eta=1/4$. Nếu lấy $\eta=1/2$, bước đi đến $2$ và năng lượng tăng. Với hàm năng lượng khác, cần tính lại gradient rồi kiểm tra bước đã chọn.

[Bài thực hành Python](../../labs/en/18_quartic_networks.py) tính riêng năng lượng và chứng chỉ bằng số hữu tỉ chính xác. Đồng nhất thức ở trên chứng minh kết quả cho mọi đầu vào thực. Phép thử trên hữu hạn điểm giúp phát hiện lỗi dấu hoặc lỗi chép công thức khi lập trình.
