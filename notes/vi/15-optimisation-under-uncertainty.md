# Chọn mô hình tối ưu khi dữ liệu có thể thay đổi

Kế hoạch sản xuất danh định coi các hệ số là đã biết. Trong thực tế có ba khó khăn khác nhau. Một hiệu chỉnh dự kiến có thể đi quá xa điểm đã hiệu chuẩn. Thời gian gia công có thể dao động trong miền dung sai mà chưa đủ dữ liệu để gán phân phối xác suất. Nhu cầu chưa biết lúc đặt công suất, nhưng có thể quan sát trước khi phải đặt hàng khẩn. Mỗi tình huống dẫn đến một mô hình khác nhau. Trong từng bài, hãy xác định thông tin có tại lúc quyết định, hành động nào được phép phụ thuộc vào thông tin đến sau và bằng chứng nào sẽ buộc ta xem lại mô hình.

## Bài 31. Quy hoạch toàn phương, phép chiếu và mô hình phi tuyến cục bộ

Hai biến điều khiển đã được quy đổi sang đơn vị hiệu chuẩn không thứ nguyên. Một thuật toán học đề nghị $a=(3,1)$, nhưng kỹ sư yêu cầu $x+y\leq2$ và $x,y\geq0$. Với cùng bình phương độ lệch khỏi đề nghị, độ lệch của biến thứ hai bị phạt gấp bốn lần. Cần tìm điểm khả thi gần đề nghị nhất theo một metric đã quy định. Bài toán quy hoạch toàn phương lồi chặt là

$$
\min_{x,y}\ \tfrac12(x-3)^2+2(y-1)^2,\qquad
x+y\leq2,\quad x,y\geq0.
$$

Nghiệm không ràng buộc $(3,1)$ nằm ngoài miền khả thi. Thử nghiệm trên biên tài nguyên với cả hai tọa độ dương. Đặt nhân tử $\lambda\geq0$ cho $x+y-2$. Điều kiện dừng cho $x=3-\lambda$, $y=1-\lambda/4$. Bắt tổng bằng 2 suy ra $\lambda=8/5$, nên $(x,y)=(7/5,3/5)$ với giá trị mục tiêu $8/5$. Hai biến dương, ràng buộc tổng chặt và điều kiện bù trừ thỏa mãn. Đây là điều kiện đủ do mục tiêu lồi và các ràng buộc afin. Tính lồi chặt cho nghiệm duy nhất. Chiếu theo khoảng cách Euclid sẽ cho $(2,0)$. Phép chiếu có trọng số giữ lại nhiều hơn ở biến thứ hai vì thay đổi nó tốn kém hơn.

Khi ngân sách đổi thành $b$ gần 2, đạo hàm của giá trị cực tiểu theo ngân sách bằng $-\lambda$. Dấu âm có ý nghĩa: nới ràng buộc trong bài toán cực tiểu không làm chi phí tối ưu tăng. Tại $b=2$, thêm 0,01 đơn vị ngân sách làm giảm chi phí hiệu chỉnh xấp xỉ 0,016. Có thể kiểm tra chính xác trên đoạn mà hai biến còn dương và ràng buộc tổng còn chặt. Từ $4-5\lambda/4=b$, tính được giá trị tối ưu $2(4-b)^2/5$. Đạo hàm tại 2 là $-8/5$. Khi $b\geq4$, đề nghị ban đầu đã khả thi và chi phí tối ưu bằng 0.

**Từ quy hoạch toàn phương đến quy hoạch toàn phương tuần tự.** Giả sử có thêm giới hạn phi tuyến $g(x,y)=x^2+y-2\leq0$. Quanh điểm hiện tại $v$, bài toán con của phương pháp quy hoạch toàn phương tuần tự (SQP) dùng mô hình toàn phương cục bộ của mục tiêu hoặc hàm Lagrange, cùng điều kiện tuyến tính hóa $g(v)+\nabla g(v)^\top d\leq0$ cho bước $d$. Chọn $v=(1,1)$ trên biên. Hướng $d=(0{,}2,-0{,}4)$ thỏa điều kiện tuyến tính hóa với dấu bằng, nhưng $g(v+d)=0{,}04$. Thậm chí $g(v+td)=0{,}04t^2>0$ với mọi $t>0$. Chỉ chia đôi bước *tiếp tuyến* sẽ không lấy lại tính khả thi trong ví dụ này. Hiệu chỉnh bậc hai thành $d_y=-0{,}44$ đưa bước đầy đủ trở lại đúng biên, hoặc thuật toán có thể tìm hướng đi sâu vào trong miền. Khi HCLM bảo vệ một đại lượng rủi ro, kiểm tra sau bước hữu hạn cũng phải tính đến độ cong. Một bước đạt yêu cầu hình học vẫn cần dữ liệu thích hợp để khẳng định rủi ro khi vận hành.

**Bài tập.** Đổi hai trọng số thành $(1,1)$. Tìm điểm gần nhất và kiểm tra xem nghiệm theo trọng số cũ có còn tối ưu không. **Lời giải.** Chiếu Euclid lên biên tổng bằng cách trừ 1 ở mỗi tọa độ, thu được $(2,0)$. Nửa bình phương khoảng cách bằng 1. Tại $(1{,}4,0{,}6)$ giá trị theo Euclid là 1,36. Đổi metric không đổi tính khả thi nhưng có thể đổi nghiệm tối ưu.

## Bài 32. Tối ưu hóa vững và ngân sách bất định

Ràng buộc giờ máy danh định là $2x+y\leq10$. Khi điều kiện bất lợi, mỗi tấn A có thể tiêu hao thêm tối đa nửa giờ, mỗi tấn B thêm một giờ. Nhóm kỹ thuật cam kết rằng các sai lệch đồng thời nằm trong miền $0\leq z_1,z_2\leq1$ và $z_1+z_2\leq1$. Bất đẳng thức cuối quy định ngân sách bất định. Với một phương án sản lượng không âm đã cho, mức tăng nhu cầu máy lớn nhất bằng

$$
\max_{z_1,z_2\geq0,\ z_1+z_2\leq1}
(0.5x)z_1+yz_2=\max(0.5x,y).
$$

Có thể dồn toàn bộ ngân sách vào hệ số lớn hơn, nên cận đạt được. Ràng buộc vững $2x+y+\max(0{,}5x,y)\leq10$ tương đương đồng thời thỏa $(5/2)x+y\leq10$ và $2x+2y\leq10$. Ràng buộc kiểm tra vẫn là $x+2y\leq8$. Phương án danh định $(4,2)$ cần tới 12 giờ máy trong một trường hợp bất lợi được phép. Giao của hai hàng mới là $(10/3,5/3)$ với lãi góp $70/3$ và dùng $20/3$ giờ kiểm tra. Nhân hai hàng vững lần lượt với $2/3$ và $5/3$ rồi cộng cho $5x+4y\leq70/3$. Đây là chứng chỉ tối ưu toàn cục. So với lãi danh định 28, ta chấp nhận giảm $14/3$ để bảo đảm khả thi trên toàn bộ miền sai lệch đã cam kết.

Nếu cả hai hệ số đều có thể đồng thời đạt giá trị bất lợi nhất, ngân sách phải cho phép $(1,1)$. Hàng nguồn lực lúc đó là $(5/2)x+2y\leq10$, kéo theo $5x+4y\leq20$. Phương án $(4,0)$ khả thi và đạt 20. Chênh lệch giữa $70/3$ và 20 chỉ ra điều đáng đo ngoài xưởng: hai công đoạn có thực sự đồng thời chậm lại không? Tập bất định mô tả những tổ hợp được phép. Muốn gán xác suất vượt ra ngoài tập ấy cần thêm căn cứ thống kê. Mô hình Bertsimas–Sim mở rộng cách đặt ngân sách cho nhiều hệ số; hai hàng vừa suy ra là trường hợp cơ bản có hai hệ số. [Bertsimas và Sim, 2004](https://doi.org/10.1287/opre.1030.0065)

**Bài tập.** Vẫn giữ ngân sách một độ lệch nhưng cho phép 12 giờ máy. Phương án danh định $(4,2)$ có qua các phép kiểm tra vững không? **Lời giải.** Hai hàng vững đều bằng 12, còn khâu kiểm tra dùng đủ tám giờ. Nhân hai hàng với các trọng số không âm như trên cho cận $12(7/3)=28$, đạt tại phương án này. Trong ví dụ, dự trữ hai giờ vừa đủ khôi phục cơ cấu sản lượng ban đầu.

## Bài 33. Quy hoạch hai giai đoạn, tổn thất kỳ vọng và rủi ro đuôi

Trước ca, đặt trước $q\in[0,12]$ đơn vị công suất hoàn tất với giá 2 mỗi đơn vị. Sau khi quan sát nhu cầu $D$, có thể mua công suất khẩn với giá 5 cho mỗi đơn vị còn thiếu. Công suất đặt thừa không thu hồi được giá trị. Giả sử $D$ nhận các giá trị 4, 8, 12 với xác suất 0,5, 0,3 và 0,2. Quyết định giai đoạn đầu phải dùng cùng một $q$ cho mọi kịch bản. Ở giai đoạn hai, các lượng mua thêm $y_d$ được phép phụ thuộc vào nhu cầu đã quan sát. Bài toán quy hoạch tuyến tính tương đương có mục tiêu $2q+5\sum_d p_d y_d$ và các ràng buộc $y_d\geq d-q$, $y_d\geq0$. Vì mua khẩn có chi phí dương nên $y_d=(d-q)_+$, với $(u)_+=\max(u,0)$.

Giữa hai mức nhu cầu kế tiếp, hệ số góc của chi phí kỳ vọng là $2-5\Pr(D>q)$. Khi $q<4$ hệ số bằng $-3$, từ 4 đến 8 bằng $-0{,}5$, còn từ 8 đến 12 bằng $1$. Vì thế đặt trước tám đơn vị cực tiểu hóa kỳ vọng chi phí. Nếu chọn riêng $q=d$ cho từng kịch bản, nhà phân tích đang tính mốc so sánh khi có thông tin hoàn hảo. Chi phí kỳ vọng của mốc này là $2\mathbb E[D]=13{,}6$. Người phải đặt trước khi biết nhu cầu sẽ chi 20. Trong mô hình đã đặt ra, biết trước chính xác nhu cầu đáng giá tối đa 6,4 đơn vị mỗi ca.

| $q$ | $C(q,4)$ | $C(q,8)$ | $C(q,12)$ | $\mathbb E[C]$ | $\mathrm{CVaR}_{0.8}(C)$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 28 | 48 | 22 | 48 |
| 8 | 16 | 16 | 36 | 20 | 36 |
| 12 | 24 | 24 | 24 | 24 | 24 |

Cột cuối là chi phí trung bình trong 20% kết quả xấu nhất. Khi phân phối có khối xác suất tại phân vị, chỉ lấy phần khối cần thiết để đủ khối lượng đuôi. Ở đây riêng kịch bản nhu cầu cao nhất đã có xác suất 0,2. Với phân phối tổn thất hữu hạn $C_d$ tổng quát, đặt ngưỡng $t$ cùng đơn vị với chi phí và các biến vượt ngưỡng $u_d\geq C_d-t$, $u_d\geq0$. Công thức Rockafellar–Uryasev cho giá trị rủi ro có điều kiện là

$$
\mathrm{CVaR}_\alpha(C)=\min_t\left[t+\frac{1}{1-\alpha}\sum_d p_d(C_d-t)_+\right],\qquad 0<\alpha<1.
$$

Cực tiểu hóa kỳ vọng dẫn tới đặt trước 8, còn cực tiểu hóa tiêu chuẩn đuôi trên dẫn tới đặt 12. Người quản lý cũng có thể phát biểu một yêu cầu trung gian, chẳng hạn $\mathrm{CVaR}_{0{,}8}\leq30$. Trên đoạn $8\leq q\leq12$, chi phí xấu nhất là $2q+5(12-q)=60-3q$. Ràng buộc đuôi đòi $q\geq10$. Chi phí kỳ vọng trên đoạn này là $12+q$, nên phương án khả thi rẻ nhất đặt 10, đạt kỳ vọng 22 và tổn thất đuôi 30. Đặt giới hạn đuôi giúp diễn giải sự đánh đổi giữa ca thông thường và ca đặc biệt bất lợi. Giá trị vẫn phụ thuộc vào xác suất kịch bản; việc ước lượng các xác suất ấy là một bài toán riêng. [Rockafellar và Uryasev, 2000](https://doi.org/10.21314/JOR.2000.038)

**Bài tập.** Thay giới hạn cứng bằng mục tiêu có trọng số $(1-\lambda)\mathbb E[C]+\lambda\mathrm{CVaR}_{0{,}8}$ với $0\leq\lambda\leq1$. Khi nào quyết định đổi? **Lời giải.** Trên đoạn từ 8 đến 12, hệ số góc là $(1-\lambda)-3\lambda=1-4\lambda$. Dưới 8, cả kỳ vọng và tổn thất đuôi đều giảm khi tăng $q$. Vì vậy tối ưu là 8 khi $\lambda<1/4$, là 12 khi $\lambda>1/4$, còn khi bằng $1/4$ thì mọi phương án từ 8 đến 12 có cùng giá trị. Khi báo cáo một phương án dung hòa cần công bố trọng số hoặc giới hạn đã sử dụng.

**Thực hành.** Chạy [chương trình quy hoạch](../../labs/en/14_planning_methods.py). Trước khi so sánh số liệu, hãy đối chiếu câu hỏi của hai mô hình. Phương án vững bảo đảm khả thi trên một tập sai lệch đã chỉ rõ. Phương án hai giai đoạn đặt công suất trước khi biết nhu cầu rồi chấp nhận chi phí ứng phó sau khi quan sát. Cùng dùng được bộ giải tuyến tính nhưng chúng trả lời hai câu hỏi khác nhau.
