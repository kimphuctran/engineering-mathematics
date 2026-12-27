# Quy hoạch tuyến tính và quy hoạch nguyên trong xưởng dệt

Trưởng xưởng cần trả lời ba câu hỏi. Lãi góp lớn nhất trong một ca là bao nhiêu? Một giờ máy tăng thêm đáng giá bao nhiêu? Nếu chỉ được nhận đơn theo lô nguyên, liệu phương án tính theo sản lượng liên tục có thực hiện được? Ta giữ nguyên bộ số liệu qua các bước để thấy khi nào một chứng minh tối ưu còn dùng được và khi nào phải lập lại mô hình. Số liệu phục vụ giảng dạy. Lãi góp tính bằng triệu đồng, nguồn lực tính theo giờ trong một ca, sản lượng ban đầu tính theo tấn. Bài 11–12 đã giới thiệu mô hình và bài toán đối ngẫu. Ở đây ta tự dựng thuật toán, chẩn đoán mô hình lỗi, tìm khoảng hiệu lực của giá đối ngẫu và đổi loại biến quyết định.

## Bài 27. Phương pháp đơn hình, từ nguồn lực đến chứng chỉ tối ưu

Gọi $x,y$ là số tấn sản phẩm A và B. Mỗi cột của ma trận nguồn lực cho số giờ máy và giờ kiểm tra cần dùng cho một tấn. Giả thiết sản lượng chia nhỏ được, định mức cố định và hàng tồn cuối ca chưa gây thêm chi phí. Đưa vào hai biến bù $s_1,s_2$ tính bằng giờ. Chúng vừa là công suất chưa sử dụng, vừa cho một cơ sở khả thi ban đầu.

$$
\max z=5x+4y,\qquad
2x+y+s_1=10,\quad x+2y+s_2=8,\qquad x,y,s_1,s_2\geq0.
$$

Tại đỉnh ban đầu $x=y=0$, hai biến bù lần lượt bằng 10 và 8. Chọn $x$ vào cơ sở. Khi giữ $y=0$, tăng một tấn A tiêu hao hai giờ máy và một giờ kiểm tra. Phép thử tỉ số cho $\min(10/2,8/1)=5$. Biến bù $s_1$ về 0 trước và ra khỏi cơ sở. Giải phương trình thứ nhất theo $x$ rồi thế vào các phương trình còn lại, ta có bảng biểu diễn sau bước xoay thứ nhất.

$$
x=5-\tfrac12 y-\tfrac12s_1,\qquad
s_2=3-\tfrac32 y+\tfrac12s_1,\qquad z=25+\tfrac32 y-\tfrac52s_1.
$$

Cho hai biến ngoài cơ sở bằng 0, ta được $(x,y)=(5,0)$ và $z=25$. Hệ số $3/2$ của $y$ là chi phí giảm theo quy ước dấu của bảng cực đại hóa này. Trên biên công suất máy, mỗi tấn B thay thế nửa tấn A nên lãi tăng $4-5/2=3/2$. Giờ kiểm tra còn lại chỉ cho tăng $3/(3/2)=2$ tấn, trong khi điều kiện $x\geq0$ cho phép tăng tới mười tấn. Do đó $s_2$ ra, $y$ vào cơ sở. Sau bước xoay thứ hai,

$$
x=4-\tfrac23s_1+\tfrac13s_2,\qquad
y=2+\tfrac13s_1-\tfrac23s_2,\qquad z=28-2s_1-s_2.
$$

Mọi phương án khả thi có hai biến bù không âm. Đẳng thức cuối chặn lãi góp của mọi phương án bởi 28, đạt tại $(4,2)$. Về mặt kinh tế, nhân ràng buộc giờ máy với hai rồi cộng ràng buộc giờ kiểm tra sẽ chặn đúng tổng lãi. Cặp $(2,1)$ là phương án đối ngẫu khả thi và cho cùng giá trị. Để kiểm tra kết quả từ phần mềm, hãy tính lại sai số ràng buộc, tính khả thi đối ngẫu và khe hở đối ngẫu theo đơn vị gốc. Tại đỉnh suy biến, một biến cơ sở có thể bằng 0, nên đổi cơ sở chưa chắc đổi phương án. Quy tắc chọn chỉ số của Bland tránh lặp vòng trong số học chính xác.

**Bài tập.** Tăng lãi của B từ 4 lên 5. Đại lượng nào đổi trước? **Lời giải.** Tại điểm đầu có hai lựa chọn cùng lãi biên. Vẫn có thể cho A vào cơ sở và phép thử tỉ số vẫn như cũ. Lãi tăng ròng của B trên biên máy trở thành $5-5/2=5/2$; giờ kiểm tra vẫn cho sản xuất thêm hai tấn. Tại $(4,2)$, nghiệm của $2u+v=5$, $u+2v=5$ là $u=v=5/3$. Giá đối ngẫu khả thi và chứng minh giá trị tối ưu mới bằng 30.

## Bài 28. Phân tích độ nhạy, tính khả thi và phương pháp điểm trong

Gọi $b$ là số giờ máy, giữ nguyên tám giờ kiểm tra. Khi cả hai ràng buộc nguồn lực đều chặt, giải hệ cho $x=(2b-8)/3$ và $y=(16-b)/3$. Cơ sở này khả thi đúng trên khoảng $4\leq b\leq16$. Trong khoảng giữa hai đầu mút, giá trị mục tiêu bằng $2b+8$, nên giá biên của giờ máy là 2. Ngoài khoảng ấy, cùng công thức có thể cho sản lượng âm. Với mọi $b\geq0$, ghép ba chế độ ta được

$$
V(b)=\begin{cases}
4b & 0\leq b\leq4,\\
2b+8 & 4\leq b\leq16,\\
40 & b\geq16.
\end{cases}
$$

Khi $b<4$, dồn giờ máy cho B vì B thu 4 trên một giờ máy, còn A chỉ thu 2,5. Khi $b>16$, dồn giờ kiểm tra cho A vì A thu 5 trên một giờ kiểm tra, còn B thu 2. Ngay tại $b=16$, mất một giờ làm lãi giảm 2, trong khi thêm một giờ không tạo lãi. Vì thế báo giá đối ngẫu phải đi cùng hướng thay đổi và khoảng công suất còn hiệu lực.

**Phân biệt hai thông báo lỗi.** Giả sử hợp đồng mới đòi $x\geq6$ khi $b=10$. Nhân $-x\leq-6$ với hai rồi cộng $2x+y\leq10$ sẽ cho $y\leq-2$, mâu thuẫn với $y\geq0$. Tổ hợp các ràng buộc trên là chứng chỉ vô nghiệm. Tình huống mục tiêu không bị chặn lại khác. Bỏ giới hạn giờ máy và cho phép tăng ca kiểm tra $t\geq0$ không mất phí, với $x+2y\leq8+t$. Xuất phát từ 0, tăng $(x,y,t)$ theo hướng $(1,0,1)$ bao nhiêu cũng được. Các ràng buộc vẫn thỏa và lãi tăng 5 sau mỗi bước. Với bài toán cực đại dạng $Az\leq b,\ z\geq0$, một điểm khả thi và một hướng $d\geq0$ thỏa $Ad\leq0$, $c^\top d>0$ chứng minh mục tiêu không bị chặn trên. Mỗi chứng chỉ đều chỉ ra đúng giả thiết cần xem lại trong mô hình.

**Một thuật toán khác.** Phương pháp điểm trong đi qua những điểm khả thi nghiêm ngặt. Chọn $\mu>0$, cực tiểu hóa đối của lãi góp cộng hàm rào logarit trong miền $x,y,s_1,s_2>0$. Đặt $a_1=(2,1)^\top$, $a_2=(1,2)^\top$, $c=(5,4)^\top$ và $v=(x,y)^\top$. Hàm mục tiêu có rào là

$$
F_\mu(v)=-c^\top v-\mu(\log x+\log y+\log s_1+\log s_2).
$$

Có thể chia các đối số logarit cho các mốc đơn vị cố định, khi đó hàm chỉ đổi một hằng số cộng. Lấy đạo hàm, hàng nguồn lực $i$ đóng góp $\mu a_i/s_i$ và biên dưới của biến $j$ đóng góp $-\mu/v_j$ vào tọa độ tương ứng. Tại nghiệm cực tiểu chính xác, đặt $u_i=\mu/s_i$ và $r_j=\mu/v_j$. Điều kiện dừng cho $A^\top u-c=r\geq0$. Khe hở đối ngẫu bằng $u^\top s+r^\top v=4\mu$. Chẳng hạn, nghiệm chính xác khi $\mu=0{,}01$ có khe hở 0,04 đơn vị lãi góp. Khi dùng máy tính vẫn phải kiểm tra sai số dừng và sai số khả thi. Bước Newton giải một hệ dùng ma trận Hessian, sau đó tìm độ dài bước sao cho cả bốn đối số logarit còn dương. Phương pháp phù hợp với các hệ thưa lớn, trong khi bảng đơn hình giúp theo dõi trực tiếp sự thay đổi cơ sở và giá đối ngẫu.

**Bài tập.** Khi $b=15$, bên bán đề nghị thêm ba giờ với tổng giá 3 đơn vị. Có nên mua? **Lời giải.** $V(15)=38$ còn $V(18)=40$. Chỉ giờ đầu tiên làm tăng giá trị. Lãi tăng 2 chưa đủ bù chi phí 3.

## Bài 29. Bài toán vận tải và chứng chỉ trên mạng

Hai kho cung cấp cuộn vải cho ba dây chuyền hoàn tất. Lượng cung ở hai kho là 4 và 5 cuộn. Nhu cầu ở ba dây chuyền là 3, 2 và 4 cuộn. Bảng dưới cho chi phí vận chuyển mỗi cuộn. Tổng giao theo từng hàng phải bằng cung, tổng nhận theo từng cột bằng cầu, các lượng giao $q_{ij}$ không âm. Cực tiểu hóa $\sum_{ij}c_{ij}q_{ij}$ cho một bài toán quy hoạch tuyến tính vận tải. Tổng cung bằng tổng cầu nên một phương trình cân bằng phụ thuộc vào các phương trình còn lại.

| $c_{ij}$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 1 | 4 | 3 |
| B | 3 | 1 | 2 |

$$
Q^*=\begin{pmatrix}3&0&1\\0&2&3\end{pmatrix}.
$$

Phương án trên giao đủ chín cuộn với tổng chi phí 14. Để chứng minh cận dưới, chọn thế vị không bị hạn chế dấu cho hai kho $u=(1,0)$ và cho ba dây chuyền $v=(0,1,2)$. Trên mọi cung kiểm tra $u_i+v_j\leq c_{ij}$. Nhân từng bất đẳng thức với lượng giao không âm rồi cộng lại cho cận dưới $4(1)+5(0)+3(0)+2(1)+4(2)=14$ với *mọi* phương án. Trên các cung được sử dụng đều có đẳng thức, nên phương án đạt cận. Hai cung chưa dùng A–2 và B–1 có chi phí giảm lần lượt 2 và 3. Để kiểm chứng A–2, giao thêm một cuộn qua cung ấy, bớt một cuộn ở A–3 và B–2, tăng một cuộn ở B–3. Chi phí tăng $4-3-1+2=2$.

Với cung và cầu nguyên, bài toán vận tải cân bằng khả thi, không có ràng buộc phụ, có nghiệm cơ sở tối ưu nguyên. Có thể thấy nguyên nhân qua cấu trúc đồ thị. Nếu các cung có lượng giao dương tạo thành chu trình, ta có thể tăng giảm xen kẽ một lượng nhỏ theo cả hai chiều mà vẫn giữ cân bằng. Do đó tập cung dương của nghiệm cơ sở là một rừng. Tại một đỉnh lá, lượng giao duy nhất bằng cung hoặc cầu nguyên còn lại. Bỏ lá, trừ lượng nguyên ấy ở đỉnh kề rồi lặp lại. Ràng buộc phụ nối nhiều cung có thể làm lập luận này mất hiệu lực.

**Bài tập.** Chi phí trên A–2 giảm đến đâu thì chứng chỉ trên còn đúng? **Lời giải.** Tổng thế vị trên A–2 bằng 2. Giảm từ 4 xuống 2 vẫn giữ được chứng chỉ, đồng thời cho nghiệm tối ưu khác qua phép điều chỉnh theo chu trình. Nếu chi phí chỉ còn 1, điều chuyển một cuộn theo chu trình tiết kiệm được một đơn vị.

## Bài 30. Lô nguyên, bài toán thư giãn và phương pháp nhánh cận

Trở lại xưởng. Tăng công suất máy lên 11 giờ, giữ tám giờ kiểm tra và buộc $x,y$ là các số nguyên không âm. Bài toán thư giãn liên tục có nghiệm $(14/3,5/3)$ và giá trị 30. Làm tròn cả hai về số nguyên gần nhất cho $(5,2)$, vi phạm cả hai nguồn lực. Làm tròn xuống cho $(4,1)$ và chỉ thu 24. Với bài toán cực đại, nghiệm tối ưu của thư giãn cung cấp cận trên; một phương án nguyên khả thi cung cấp cận dưới.

Phân nhánh theo giá trị phân số của $x$. Mỗi nghiệm nguyên thuộc đúng một nhánh. Ở nhánh $x\leq4$, cộng $3x\leq12$ và $2(x+2y)\leq16$ để chặn mục tiêu bởi 28; phương án $(4,2)$ đạt đúng 28. Ở nhánh $x\geq5$, cộng $4(2x+y)\leq44$ và $-3x\leq-15$, suy ra mục tiêu không vượt 29, đạt tại $(5,1)$. Như vậy tối ưu nguyên toàn cục bằng 29 và khe hở tại nút gốc bằng một đơn vị lãi. Chứng chỉ gồm cách chia bao phủ toàn bộ phương án nguyên cùng một cận đúng ở từng nhánh.

Trong quy hoạch tuyến tính nguyên hỗn hợp (MILP), một số biến vẫn liên tục còn biến nhị phân mô tả một quyết định rời rạc. Nếu phải trả chi phí khởi động $F$ mỗi khi $y>0$, đưa vào $d\in\{0,1\}$, đổi hàm mục tiêu thành $5x+4y-Fd$ và thêm $y\leq4d$. Hằng số 4 có căn cứ vì tám giờ kiểm tra kéo theo $y\leq4$. Dùng hằng số quá lớn sẽ làm cận từ bài toán thư giãn kém chặt. Với $F>0$, trong mô hình này chọn $d=1$ khi $y=0$ luôn bất lợi. Nếu có quy mô lô tối thiểu thì cần thêm ràng buộc riêng $y\geq\ell d$ với $\ell>0$ được xác định từ công nghệ.

**Bài tập.** Với $F=3$ và sản xuất theo lô nguyên như trên, có nên mở công đoạn hoàn tất? **Lời giải.** Mọi phương án có $y>0$ giảm đúng 3 đơn vị lãi so với trước. Giá trị tốt nhất còn $29-3=26$. Nếu $y=0$, tối đa làm được năm lô A và thu 25. Mở công đoạn vẫn có lợi hơn một đơn vị. Khi $F=4$ thì hai lựa chọn bằng nhau. Trưởng xưởng có thể dùng giá hòa vốn này trước khi nhận hóa đơn khởi động thực tế.

**Tính lại bằng máy.** [Chương trình Python song ngữ](../../labs/en/14_planning_methods.py) liệt kê các đỉnh chính xác, kiểm tra chứng chỉ vận tải và nghiệm nguyên, đồng thời so sánh quyết định vững với quyết định theo kịch bản ở chương kế tiếp. Đọc thêm các bài về quy hoạch tuyến tính và nguyên trong [MIT OpenCourseWare 15.053](https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/) và phương pháp hàm rào trong [Boyd và Vandenberghe, chương 11](https://web.stanford.edu/~boyd/cvxbook/).
