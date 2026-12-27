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

### Đọc ma trận hệ số và kiểm tra điều kiện của phép xét đỉnh

Dạng $\max c^\top z$ với $Az\le b,\ z\ge0$ có hai cách đọc bổ sung nhau. Cột $j$ cho mức tiêu hao của một đơn vị hoạt động $j$ đối với từng tài nguyên. Hàng $i$ cho định mức của tất cả hoạt động trên tài nguyên $i$. Trong xưởng, các con số $2,1$ xuất hiện cả ở cột A lẫn hàng giờ máy, nhưng chúng trả lời hai câu hỏi khác nhau. Ghi rõ tên và đơn vị trên cả hai chiều trước khi nhập dữ liệu. Muốn chuyển giờ máy thành phút máy, nhân cả hàng tương ứng và vế phải với 60. Khi ấy miền khả thi giữ nguyên vì cùng thay đơn vị trên cả hai vế.

Một bất đẳng thức *chặt* hay *hoạt động* tại một điểm nếu hai vế bằng nhau. Tại $(4,2)$, hai hàng tài nguyên độc lập tuyến tính. Vectơ hướng giữ nguyên đẳng thức cho cả hai hàng phải thỏa $2d_x+d_y=d_x+2d_y=0$, nên bằng 0. Tại điểm trong của đa giác, ngược lại, có thể di chuyển một đoạn đủ ngắn theo cả hai chiều của một đường. Nếu mục tiêu tăng theo một chiều, điểm ấy chưa tối ưu. Nếu mục tiêu không đổi dọc đường, có thể dời về biên mà bảo toàn giá trị. Để áp dụng lập luận đỉnh trong bài xưởng, cần biết đa giác khác rỗng và bị chặn. Thêm yêu cầu $x\ge6$ làm ngay miền rỗng vì riêng sáu tấn A đã dùng 12 giờ máy. Bỏ cả hai giới hạn công suất thì lãi tăng tùy ý. Cả hai trường hợp đều không thể xử lý bằng việc chọn số lớn nhất trong một bảng đỉnh hữu hạn đã lập sẵn.

### Pha hai nguyên liệu để đạt chuẩn nồng độ

Cần pha đúng 10 kg chất lỏng. Nguyên liệu L chứa 20% hoạt chất theo khối lượng và giá 2 đơn vị/kg. Nguyên liệu H chứa 80%, giá 5 đơn vị/kg và kho chỉ có 5 kg. Thành phẩm phải có ít nhất 44% hoạt chất. Giả thiết không thất thoát, trộn đều và nồng độ đầu vào đã biết chính xác. Gọi $l,h$ là khối lượng từng loại. Cân bằng tổng khối lượng là $l+h=10$. Cân bằng hoạt chất cho $0{,}20l+0{,}80h\ge0{,}44(10)=4{,}4$ kg. Mẫu số của tỷ lệ nồng độ đã cố định nên điều kiện phần trăm trở thành một bất đẳng thức tuyến tính.

Thế $l=10-h$ cho $2+0{,}60h\ge4{,}4$, tức $4\le h\le5$. Chi phí $2l+5h=20+3h$ tăng theo $h$, vì thế lấy $h=4,l=6$. Kiểm tra vật lý cho $1{,}2+3{,}2=4{,}4$ kg hoạt chất trong 10 kg thành phẩm, tổng tiền 32, kho còn 1 kg H. Đẳng thức ở ngưỡng chất lượng phát sinh từ chênh lệch giá. Nếu H rẻ hơn L, có thể đạt chi phí nhỏ nhất khi nồng độ vượt ngưỡng. Một sai sót khi nhập bảng là viết $0{,}20l+0{,}80h\ge0{,}44$. Vế trái đo bằng kg, vế phải là một tỷ số, khiến cả 10 kg L nguyên chất cũng vượt điều kiện giả. Dựng lại nồng độ từ lượng pha là phép kiểm tra độc lập sau khi giải.

### Thực hành và bài tập có lời giải

Trong [mã thực hành](../labs/03_toi_uu_hoa.py), hàm `production_vertices` tính các giao điểm bằng số hữu tỉ, còn `production_plan` tính lãi ở từng đỉnh. Trước khi chạy, hãy phác đa giác và vẽ hai đường cùng mức đi qua $(5,0)$ và $(4,2)$.

1. **Một hợp đồng yêu cầu ít nhất 3 tấn B.** Tìm kế hoạch mới. **Lời giải.** Với $3\le y\le4$, ràng buộc kiểm tra cho $x\le8-2y$ và cận này chặt hơn cận giờ máy. Với mỗi $y$, lấy $x=8-2y$ vì hệ số của $x$ dương. Khi đó lãi bằng $40-6y$, lớn nhất tại $y=3$. Kế hoạch $(2,3)$ đạt 22 triệu và dùng 7 giờ máy.
2. **Lãi góp của A tăng lên 8 triệu mỗi tấn.** Xác định tập nghiệm. **Lời giải.** Mục tiêu thành $4(2x+y)$, có cận trên 40. Mọi điểm khả thi trên $2x+y=10$ đều đạt cận này. Đó là đoạn nối $(4,2)$ với $(5,0)$. Xưởng có thể chọn điểm dùng ít giờ kiểm tra nhất là $(5,0)$ nếu muốn giữ dư địa cho đơn hàng khác.

### Bài tập mở rộng và lời giải

3. **Đổi chỉ tiêu nồng độ.** Với tỷ phần yêu cầu $q\in[0,1]$, xác định miền khả thi và chi phí tối thiểu.

   *Lời giải.* Nồng độ cao nhất đạt khi dùng hết 5 kg H và bổ sung 5 kg L, cho 5 kg hoạt chất. Do đó có phương án khi và chỉ khi $q\le0{,}5$. Khi khả thi, $h^*=\max\{0,(10q-2)/0{,}6\}$ và chi phí là $20+3h^*$. Với $q\le0{,}2$, chỉ dùng L đã đủ. Với $0{,}2<q\le0{,}5$ phải tăng H cho đến khi vừa đủ chuẩn.

4. **Nguyên liệu đóng hộp kín.** H chỉ dùng được theo hộp nguyên 1 kg, L vẫn chia nhỏ được và yêu cầu là 45%. Chọn khối lượng như thế nào?

   *Lời giải.* Mô hình liên tục đòi $h\ge(4{,}5-2)/0{,}6=25/6$. Làm tròn về số nguyên gần nhất cho 4 kg, chỉ đạt 44%. Phương án nguyên rẻ nhất là 5 kg H, 5 kg L với chi phí 35. Làm tròn lên có chứng minh trong trường hợp này nhờ biến duy nhất và tính đơn điệu sau khi thế cân bằng khối lượng.

**Thực hành.** Dùng hàm `blending_plan` trong [mã thực hành mở rộng](../labs/en/03_optimisation.py) để tính với tỷ phần hữu tỉ $44/100$. Thử hai đầu mút $q=1/5,1/2$ và một giá trị vượt $1/2$, sau đó đối chiếu lượng H dùng với lượng thực có trong kho.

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

### Tách khoảng cách đối ngẫu thành các tổn thất kiểm tra được

Với kế hoạch khả thi $z\ge0,\ Az\le b$ và mức giá tài nguyên khả thi $p\ge0,\ A^\top p\ge c$, hiệu giữa cận trên và lãi thực hiện có thể phân tích thành

$$
b^\top p-c^\top z=p^\top(b-Az)+z^\top(A^\top p-c).
$$

Đẳng thức xuất phát từ việc thêm bớt cùng một tích $p^\top Az$. Hạng đầu tính giá phần tài nguyên dư. Hạng sau nhân sản lượng với chênh lệch giữa giá quy đổi tài nguyên và lãi góp từng sản phẩm. Mọi số hạng đều không âm. Muốn hiệu bằng 0, từng tích phải bằng 0, cho điều kiện bù trừ. Ngược lại, nếu một cặp khả thi thỏa mọi tích bằng 0, kế hoạch đạt cận trên nên tối ưu, đồng thời không có mức giá khả thi nào chứng nhận được cận thấp hơn.

Với kế hoạch $(3,2)$ và giá $(2,1)$, xưởng dùng 8 giờ máy, 7 giờ kiểm tra, đạt 23 triệu đồng. Hai bất đẳng thức giá cho hai sản phẩm đều chặt. Khoảng cách hoàn toàn do tài nguyên chưa dùng, bằng $2(10-8)+(8-7)=5$ triệu. Chỉ từ cận đối ngẫu đã biết kế hoạch có thể mất nhiều nhất 5 triệu so với tối ưu. Kế hoạch $(4,2)$ thực sự đạt thêm 5 triệu. Nếu giá vi phạm một bất đẳng thức sản phẩm, hạng tương ứng có thể âm và suy luận cận trên mất cơ sở.

### Tính giá trị của giờ máy qua toàn bộ dải công suất

Giữ tám giờ kiểm tra và gọi $M\ge0$ là giờ máy. Một chứng nhận toàn cục cần cho kế hoạch lẫn cặp giá phù hợp ở từng chế độ. Kết quả sau dùng đơn vị triệu đồng cho lãi góp.

| Giờ máy | Sản lượng tối ưu $(x,y)$ | Giá chứng nhận $(p_1,p_2)$ | Lãi góp $V(M)$ |
|---|---|---|---:|
| $0\le M\le4$ | $(0,M)$ | $(4,0)$ | $4M$ |
| $4\le M\le16$ | $((2M-8)/3,(16-M)/3)$ | $(2,1)$ | $2M+8$ |
| $M\ge16$ | $(8,0)$ | $(0,5)$ | $40$ |

Ở đoạn đầu, chỉ sản xuất B và cần $2M\le8$ giờ kiểm tra. Ở đoạn giữa, cả hai nguồn lực đều dùng hết, giải hai phương trình cho tọa độ trong bảng. Ở đoạn cuối, thời gian kiểm tra đã chặn sản lượng A tại tám tấn. Trong mỗi dòng, thay kế hoạch vào mục tiêu và tính giá tổng tài nguyên đều thu được cùng kết quả. Từ đây $V(M)=\min\{4M,2M+8,40\}$. Giá trị là hàm lõm. Thật vậy, trộn hai phương án tối ưu liên tục với trọng số $\theta,1-\theta$ cho một kế hoạch khả thi ở công suất trộn và thu đúng lãi trung bình có trọng số. Lãi tối ưu tại đó ít nhất bằng mức trung bình này. Nếu sản phẩm không chia nhỏ được, kế hoạch trộn có thể không khả thi.

![Lãi góp tối ưu theo số giờ máy, khi nguồn lực kiểm tra giữ ở tám giờ.](vi/figures/capacity.png)

Tại $M=4$, thêm một giờ thu thêm 2 triệu còn mất một giờ làm giảm 4 triệu. Cả $(4,0)$ và $(2,1)$ cùng chứng nhận giá trị 16 tại điểm gãy, và mọi tổ hợp lồi của chúng cũng vậy. Để định giá một thay đổi hữu hạn $\Delta$, dùng $V(M+\Delta)-V(M)$ và đi qua tất cả các đoạn bị cắt. Một phát biểu giá cận biên thiếu chiều thay đổi có thể dẫn tới quyết định mua bán sai.

### Thực hành và bài tập có lời giải

Dùng `shadow_certificate` để kiểm tra cặp giá rồi so với `production_plan` trong [mã thực hành](../labs/03_toi_uu_hoa.py). Thử giảm giờ máy từ 10 xuống 4 rồi xuống 3. Ở mức 3 giờ, cặp giá cũ vẫn cho một chặn hợp lệ, nhưng khoảng cách giữa chặn và lãi tối ưu dương.

1. **Xưởng được thuê thêm một giờ kiểm tra với giá 0,7 triệu đồng.** Có nên thuê? **Lời giải.** Công suất thành $(10,9)$, nghiệm mới là $(11/3,8/3)$ với lãi góp 29 trước tiền thuê. Cặp giá $(2,1)$ cho chặn 29. Sau tiền thuê, xưởng còn 28,3 triệu, tăng 0,3 triệu.
2. **Lãi góp mới bằng $(7,3)$.** Tìm một nghiệm và một chứng nhận. **Lời giải.** Sản xuất 5 tấn A cho 35 triệu. Đặt $(u,v)=(7/2,0)$. Khi đó $2u+v=7$ và $u+2v=3{,}5\ge3$. Chặn trên bằng 35, nên $(5,0)$ tối ưu. Ba giờ kiểm tra dư không tạo thêm lãi ở kế hoạch này.

### Bài tập mở rộng và lời giải

3. **Hai nguồn lực thay đổi cùng lúc.** Giảm giờ máy từ 10 còn 9 và tăng giờ kiểm tra từ 8 lên 10. Có giữ được lãi 28 triệu không?

   *Lời giải.* Giải $2x+y=9,\ x+2y=10$ cho $(8/3,11/3)$, đều không âm. Lãi là $(40+44)/3=28$ triệu. Giá cũ vẫn cho cận $2(9)+10=28$. Các thay đổi bù nhau theo giá cũ vì cùng hai ràng buộc còn hoạt động và cặp giá vẫn khả thi.

4. **Mua hay bán một giờ ở điểm gãy thứ hai?** Khi $M=16$, đối tác định giá một giờ máy bằng 1,5 triệu đồng ở cả chiều mua lẫn bán.

   *Lời giải.* Bán một giờ làm lãi sản xuất giảm từ $V(16)=40$ xuống $V(15)=38$. Kể cả tiền bán vẫn giảm ròng 0,5 triệu. Mua một giờ không tăng lãi sản xuất vì $V(17)=40$ và mất thêm 1,5 triệu. Ở điểm này hệ số góc trái là 2, hệ số góc phải bằng 0.

**Thực hành.** Hàm `production_plan` trong [mã thực hành mở rộng](../labs/en/03_optimisation.py) xét đỉnh độc lập với biểu thức từng đoạn. Kiểm tra tại $M=3,4,5,15,16,17$ để quan sát cả hai đạo hàm một phía.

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

### Đạo hàm theo hướng, phổ độ cong và điều kiện giảm đủ

Đạo hàm của $f$ dọc một vectơ đơn vị $d$ là $\nabla f(z)^\top d$. Bất đẳng thức Cauchy–Schwarz cho cận dưới $-\|\nabla f(z)\|$. Khi gradient khác 0, cận đạt tại $d=-\nabla f(z)/\|\nabla f(z)\|$. Khái niệm hướng giảm nhanh nhất vì vậy phụ thuộc chuẩn Euclid và đơn vị đang dùng để so sánh bước dịch chuyển. Chỉ đổi cách đo một tọa độ từ mét sang milimét đã có thể đổi hướng vật lý của một bước gradient nếu chương trình coi hai tọa độ có cùng thang đo.

Với hàm bậc hai $f(z)=\tfrac12(z-z^*)^\top H(z-z^*)$ và $H$ đối xứng xác định dương, đặt $e_k=z_k-z^*$. Thay gradient $He_k$ vào phép lặp cho $e_{k+1}=(I-\alpha H)e_k$. Theo cơ sở trực chuẩn các vectơ riêng, thành phần ứng với trị riêng $\lambda$ nhân với $1-\alpha\lambda$. Nếu $0<\mu\le\lambda\le L$, hệ số co tệ nhất không vượt $\max\{|1-\alpha\mu|,|1-\alpha L|\}$. Khi số điều kiện $L/\mu$ lớn, bước đủ nhỏ để ổn định hướng cong mạnh có thể tiến rất chậm theo hướng thoải. Một trị riêng bằng 0 trong bài toán hiệu chuẩn bậc hai còn có nghĩa tổn thất không phân biệt được một hướng thay đổi tham số.

Không phải lúc nào cũng biết chính xác $L$. Với $g=\nabla f(z)$, điều kiện Armijo nhận bước nếu $f(z-\alpha g)\le f(z)-c\alpha\|g\|^2$, với $0<c<1$. Thử một bước khởi đầu, nếu chưa đạt thì nhân với hệ số cố định trong $(0,1)$ rồi đánh giá lại. Khai triển bậc nhất cho thấy bước đủ nhỏ đáp ứng khi $g\ne0$. Mỗi lần thử tốn thêm một phép tính hàm. Trong huấn luyện trên dữ liệu, cần kiểm soát mẫu dùng khi so sánh các giá trị thử, vì đổi mẫu giữa chừng có thể làm nhiễu lớn hơn độ giảm cần phát hiện.

### Hiệu chuẩn hai kênh có ảnh hưởng chéo

Lấy $z^*=(2,0)$ và $H=\left(\begin{smallmatrix}5&3\\3&5\end{smallmatrix}\right)$. Nhân ma trận với $(1,1)$ và $(1,-1)$ cho hai trị riêng 8 và 2. Hai nút chỉnh cùng chiều làm ảnh hưởng tăng cường, ngược chiều làm ảnh hưởng triệt bớt. Tại gốc $f=10,g=(-10,-6)$. Bước $1/8$ dẫn đến $(1{,}25,0{,}75)$. Sai số $(-0{,}75,0{,}75)$ nằm hoàn toàn trên hướng cong nhỏ, cho $f=\tfrac12(2)(0{,}75^2+0{,}75^2)=1{,}125$. Nếu chỉ đọc hai hệ số đường chéo 5 sẽ ước lượng sai độ cong lớn nhất của hệ.

Dọc hướng âm gradient ban đầu, $\|g\|^2=136$, $g^\top Hg=1040$, nên tổn thất đúng bằng $10-136\alpha+520\alpha^2$. Dùng $c=1/2$, thử $\alpha=1/2$ rồi chia đôi. Ba giá trị tổn thất là $72$, $8{,}5$ và $1{,}125$. Bước $1/4$ giúp giảm từ 10 xuống 8,5 nhưng vế phải Armijo lúc ấy là $10-(1/2)(1/4)136=-7$ nên bước bị loại. Tại $1/8$, vế phải bằng $1{,}5$ nên bước được nhận. Ví dụ làm rõ tại sao chỉ đòi mục tiêu giảm một lượng tùy ý khác với đòi giảm đủ so với dự báo tuyến tính của gradient.

### Thực hành và bài tập có lời giải

Trong [mã thực hành](../labs/03_toi_uu_hoa.py), `gradient_trace` trả cả tọa độ, tổn thất và chuẩn gradient ở từng bước. So sánh vết chạy cho $\alpha=0{,}25$, $0{,}4$ và $0{,}5$ từ cùng điểm ban đầu.

1. **Chọn $\alpha=0{,}4$.** Hai kênh tiến về đích ra sao? **Lời giải.** Hai thừa số sai số là $0{,}6$ và $-0{,}6$. Sau mỗi bước khoảng cách Euclid giảm theo hệ số $0{,}6$, còn sai số kênh thứ hai đổi dấu. Tổn thất giảm theo hệ số $0{,}36$ mỗi bước.
2. **Chọn $\alpha=0{,}5$ và bắt đầu tại $(0,0)$.** Thuật toán có tới nghiệm không? **Lời giải.** Sai số kênh thứ nhất giảm một nửa ở mỗi bước. Sai số kênh thứ hai nhân với $-1$ nên $b$ luân phiên giữa $0$ và $-2$. Tổn thất tiến tới 2 và khoảng cách đến nghiệm tiến tới 1. Đây là hành vi tại biên $2/L$.

### Bài tập mở rộng và lời giải

3. **Cực tiểu đúng theo đường đã chọn.** Tìm bước tốt nhất trên đường tìm kiếm đầu tiên. Điểm mới có phải $z^*$ không?

   *Lời giải.* Đặt $-136+1040\alpha=0$ cho $\alpha=17/130$. Điểm mới là $(17/13,51/65)$ và tọa độ thứ hai vẫn dương. Ta chỉ tối ưu trên đường xuất phát theo hướng $-g$. Các thành phần sai số bị Hessian nhân với các trị riêng khác nhau.

4. **Bước cố định dung hòa hai hướng riêng.** Tìm $\alpha$ làm nhỏ nhất hệ số co tệ nhất ứng với trị riêng 2 và 8.

   *Lời giải.* Hai hệ số biên đạt cùng độ lớn và trái dấu khi $1-2\alpha=-(1-8\alpha)$, tức $\alpha=1/5$. Hệ số là $0{,}6$ và $-0{,}6$. Giảm $\alpha$ làm hệ số đầu lớn hơn 0,6, tăng $\alpha$ làm độ lớn hệ số thứ hai vượt 0,6. Vì hai hướng riêng vuông góc nên khoảng cách Euclid giảm theo hệ số 0,6 sau mỗi bước.

**Thực hành.** Đối chiếu đa thức trên với hàm `coupled_line_loss` trong [mã thực hành mở rộng](../labs/en/03_optimisation.py), kể cả ở hai bước bị loại. Giải thích vì sao bước cực tiểu theo hướng hiện tại và bước cố định tốt nhất cho mọi hướng có hai giá trị khác nhau.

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

### Hướng khả thi và pháp tuyến tại nghiệm

Cho $J$ khả vi, lồi trên miền lồi $C$. Điểm $z^*\in C$ là nghiệm cực tiểu khi và chỉ khi $\nabla J(z^*)^\top(z-z^*)\ge0$ với mọi $z\in C$. Thật vậy, xuất phát tại nghiệm rồi di chuyển trên đoạn khả thi từ $z^*$ tới $z$, đạo hàm bên phải ở đầu đoạn không thể âm. Theo chiều ngược, bất đẳng thức tiếp tuyến $J(z)\ge J(z^*)+\nabla J(z^*)^\top(z-z^*)$ cho ngay tính tối ưu. Tại phân bổ $(3,1)$ của ví dụ hai nhánh, gradient bằng $(-1,-1)$ và thành phần của mọi hướng dịch chuyển khả thi có tổng không dương. Tích vô hướng vì vậy không âm dù gradient chưa triệt tiêu. Yêu cầu chuẩn gradient bằng 0 ở biên sẽ bác bỏ nhầm một nghiệm tối ưu.

Điều kiện dừng KKT viết âm gradient như tổng các pháp tuyến hướng ra ngoài của các bất đẳng thức đang chặt với hệ số không âm, cộng tổ hợp các pháp tuyến đẳng thức với hệ số tùy dấu. Trong bài toán lồi khả vi với đẳng thức affine, điều kiện Slater, tức tồn tại điểm thỏa đẳng thức và mọi bất đẳng thức nghiêm, là một điều kiện đủ thường dùng để bảo đảm tồn tại nhân tử tại nghiệm khi đạt tối ưu. Nếu đã tìm được chứng nhận KKT khả thi, có thể kiểm tra trực tiếp tính đủ trong bài toán lồi. Khi thiếu điều kiện chính quy, vấn đề trước hết là liệu nghiệm có nhân tử biểu diễn được hay không. Khi mất tính lồi, một điểm thỏa điều kiện dừng còn có thể là cực đại hoặc điểm yên ngựa.

### Phân bổ cho nhánh làm mát thứ ba có cận dưới

Ba nhánh có lưu lượng mong muốn $t=(5,3,1)$, tổng khả dụng $D=4$ và lưu lượng không âm. Mục tiêu là cực tiểu $\tfrac12\sum_i(x_i-t_i)^2$. Đặt $\lambda\ge0$ cho giới hạn tổng và $\mu_i\ge0$ cho $-x_i\le0$. Phương trình dừng $x_i-t_i+\lambda-\mu_i=0$. Nếu $x_i>0$ thì $\mu_i=0$ và $x_i=t_i-\lambda$. Nếu $x_i=0$ thì $\mu_i=\lambda-t_i\ge0$. Hai trường hợp ghép lại thành $x_i=\max(0,t_i-\lambda)$.

Thử cả ba nhánh dương cho $\lambda=(9-4)/3=5/3$, dẫn tới lưu lượng âm tại nhánh ba. Cho nhánh này bằng 0 rồi giải $(5-\lambda)+(3-\lambda)=4$ được $\lambda=2$ và $x=(3,1,0)$. Các nhân tử cận dưới là $(0,0,1)$, lỗ do lệch mục tiêu bằng $(4+4+1)/2=9/2$. Chuyển một lượng nhỏ từ nhánh một hay hai sang nhánh ba giúp nhánh ba giảm mất mát với tốc độ 1 nhưng nhánh cho chịu tăng mất mát với tốc độ 2. Chênh lệch một đơn vị đúng bằng nhân tử cận dưới của nhánh ba.

Với nhiều nhánh, nếu $D<\sum_i t_i$, giải phương trình vô hướng $\sum_i\max(0,t_i-\lambda)=D$. Vế trái liên tục, không tăng và tuyến tính từng đoạn, hệ số góc ở trong một đoạn bằng âm số nhánh dương. Nếu $D\ge\sum_i t_i$, lấy $\lambda=0$ và giữ các lưu lượng ở mục tiêu. Khi $D=7$ trong ví dụ, cả ba nhánh dương, $\lambda=2/3$, lưu lượng $(13/3,7/3,1/3)$ và tổng đúng 7. Mỗi khi thay tập nhánh dương phải kiểm tra lại cả dấu của lưu lượng lẫn các nhân tử.

### Thực hành và bài tập có lời giải

Hàm `flow_allocation` trong [mã thực hành](../labs/03_toi_uu_hoa.py) trả cả lưu lượng, ba nhân tử và tổn thất. Dùng kết quả ấy để kiểm tra lần lượt tính dừng, dấu của nhân tử và các tích bù cho ba chế độ công suất.

1. **Giảm $D$ xuống 1.** Tính toàn bộ nghiệm KKT. **Lời giải.** $x=1,y=0,\lambda=3,\mu_x=0,\mu_y=1$, cho $J=13/2$. Tại nhánh thứ hai, $0-2+3-1=0$. Nhân tử dương ở cận dưới phản ánh nhánh này đã đạt giới hạn.
2. **Tăng $D$ từ 4 lên 5.** So sánh mức giảm thực với xấp xỉ bậc nhất. **Lời giải.** Tại $D=5$, $(x,y)=(7/2,3/2)$ và $J=1/4$. Mức giảm thực là $3/4$. Giá cận biên tại 4 dự báo giảm $1$. Trên đoạn mở rộng thêm một đơn vị, nhân tử giảm dần từ $1$ xuống $1/2$, trung bình bằng $3/4$.

### Bài tập mở rộng và lời giải

3. **Trường hợp suy biến.** Đặt $D=0$ trong bài hai nhánh có mục tiêu $(4,2)$. Nghiệm và các nhân tử có duy nhất không?

   *Lời giải.* Tính khả thi buộc $x=y=0$. Với mọi $\lambda\ge4$, chọn $\mu_x=\lambda-4$, $\mu_y=\lambda-2$ để thỏa dừng, dấu và bù trừ. Phân bổ là duy nhất còn nhân tử thì có vô số. Khi $D$ tăng từ 0 một lượng nhỏ, toàn bộ lượng thêm vào nhánh thứ nhất, nên đạo hàm phải của mất mát tối ưu bằng $-4$, chỉ ứng với $\lambda$ nhỏ nhất.

4. **Chứng nhận kế hoạch gần tối ưu.** Tại $D=4$, vận hành đề xuất $(2{,}5,1{,}5)$. Dùng $\lambda=1$ và hai nhân tử cận dưới bằng 0 để lượng hóa phần có thể cải thiện.

   *Lời giải.* Kế hoạch khả thi có $J=(1{,}5^2+0{,}5^2)/2=1{,}25$. Lagrangian $J+x+y-4$ đạt cực tiểu không ràng buộc tại $(3,1)$ với giá trị 1. Đây là cận dưới cho mọi mục tiêu khả thi, nên mức cải thiện không vượt $0{,}25$. Vì $(3,1)$ cũng khả thi, mức này đạt được.

**Thực hành.** Hàm `allocate_branches` trong [mã thực hành mở rộng](../labs/en/03_optimisation.py) trả giá công suất và các nhân tử cận dưới. Thử cả $D=4$ và $D=7$ rồi kiểm tra bốn nhóm điều kiện KKT trực tiếp trên đầu ra.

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

### Những thông tin cần giữ trong trạng thái quy hoạch động

Quy hoạch động gộp nhiều lịch sử quyết định vào một trạng thái. Muốn gộp đúng, các lựa chọn còn lại cùng phần lợi ích tương lai phải chỉ phụ thuộc vào thông tin đã giữ. Trong bài toán ngân sách đơn, xét các dự án theo một thứ tự cố định. Hai phương án đã đến cùng chỉ số dự án, cùng ngân sách còn lại có các khả năng hoàn tất giống nhau khi mọi chi phí cố định và không có điều kiện tiên quyết. Khi ấy chỉ cần giữ phương án tiền tố có lợi ích cao hơn. Nếu dự án sau chỉ thực hiện được khi đã sửa một thiết bị nhất định, hai phương án dùng cùng ngân sách có thể cho phép những bước sau khác nhau. Trạng thái khi ấy cần thêm cờ cho điều kiện tiên quyết hoặc mô hình phải biểu diễn ràng buộc ấy theo cách khác.

Khởi tạo hàng $i=0$ bằng 0 ở mọi ngân sách là đúng đối với yêu cầu *chi tối đa* $b$, vì phương án rỗng luôn khả thi. Nếu phải chi *đúng* $b$, ban đầu chỉ có trạng thái $b=0$ đạt được. Khi truy ngược từ ô cuối bảng và thấy ô ở hàng trước cùng giá trị, ta biết có ít nhất một nghiệm tối ưu bỏ dự án đang xét. Muốn liệt kê mọi nghiệm, phải rẽ sang cả hai nhánh khi chọn và bỏ cùng đạt điểm tốt nhất. Có thể nén bảng thành một mảng điểm bằng cách duyệt ngân sách giảm dần cho từng dự án. Cách nén giữ giá trị tối ưu nhưng thường phải bổ sung thông tin tiền nhiệm hoặc tính lại một phần mới tái tạo được các hạng mục đã chọn.

### Kế hoạch bảo trì có cả ngân sách và số ca kỹ thuật viên

Bốn dự án A, B, C, D có chi phí $(2,3,4,5)$, điểm lợi ích $(3,4,7,8)$ và dùng $(2,1,3,2)$ ca kỹ thuật viên. Có 7 đơn vị ngân sách và 3 ca. Hai tổ hợp tối ưu cũ B với C và A với D đều cần 4 ca. Đặt $F_i(b,t)$ là điểm lớn nhất khi chỉ xét $i$ dự án đầu, chi không quá $b$ và dùng không quá $t$ ca. Với dự án $i$ có chi phí $c_i$, số ca $a_i$, điểm $v_i$, phương án bỏ cho $F_{i-1}(b,t)$. Chỉ khi $b\ge c_i$ và $t\ge a_i$ mới so sánh thêm phương án chọn, khi đó

$$
F_i(b,t)=\max\{F_{i-1}(b,t),\,v_i+F_{i-1}(b-c_i,t-a_i)\}.
$$

Nếu bỏ D và lấy C thì riêng C chiếm cả ba ca và đạt 7 điểm. Bỏ cả C lẫn D cho phép lấy A với B, dùng 5 đơn vị tiền và 3 ca, cũng đạt 7. Nếu lấy D thì chỉ còn 2 đơn vị tiền và một ca, không thêm được dự án nào. D một mình đạt 8, nên là nghiệm tối ưu. Tăng lên bốn ca sẽ khôi phục cả hai tổ hợp 11 điểm. Mức tăng ba điểm cho một ca phụ thuộc ngưỡng rời rạc này, không suy ra được một giá đạo hàm áp đều cho mọi số ca.

Bảng có $(n+1)(B+1)(T+1)$ ô khi tài nguyên là các số nguyên không âm. Định nghĩa đơn vị nguyên ảnh hưởng trực tiếp đến kết luận. Một công việc cần 1,1 giờ liên tục nhưng chỉ được đặt theo ca trọn giờ thì làm tròn xuống một giờ sẽ tạo lịch không thực hiện được. Làm tròn lên hai giờ dự phòng đủ thời gian nhưng có thể bỏ phí một khoảng dùng được. Đối với bảng nhỏ, liệt kê toàn bộ tập con và kiểm tra điều kiện theo đơn vị đo gốc là một phép kiểm tra độc lập với truy hồi.

### Thực hành và bài tập có lời giải

Hàm `maintenance_plan` trong [mã thực hành](../labs/03_toi_uu_hoa.py) trả giá trị tối ưu và một danh sách thoả ngân sách. Nếu xưởng đổi quy ước xử lý hai phương án bằng điểm, chỉ báo cáo giá trị có thể che mất khác biệt quan trọng về lịch can thiệp máy.

1. **Ngân sách tăng lên 8.** Chọn kế hoạch và chứng minh kết quả. **Lời giải.** Bỏ D cho $F_3(8)=11$ vì cả A, B, C cần 9 đơn vị. Nhận D cho $8+F_3(3)=8+4=12$. Vậy chọn B và D. Phần ngân sách tăng từ 7 lên 8 cải thiện một điểm, còn từ 8 lên 9 cho phép lấy C và D, đạt 15 điểm. Lợi ích của từng đơn vị ngân sách biến thiên theo tổ hợp.
2. **Cho phép nhận một phần hạng mục như phép nới lỏng để tính chặn.** Hãy chứng nhận giá trị tối ưu cho $B=7$. **Lời giải.** Trong mô hình phân số, đổi một phần ngân sách từ hạng mục có tỉ số thấp sang hạng mục có tỉ số cao chưa dùng hết sẽ tăng lợi ích. Vì vậy, lấy hết C rồi dùng 3 đơn vị còn lại mua $3/5$ hạng mục D cho giá trị $7+24/5=11{,}8$. Mọi lựa chọn nguyên đều khả thi trong phép nới lỏng và cho điểm nguyên, nên lợi ích không vượt 11. Tổ hợp B và C đạt 11 và khép kín chứng nhận.

### Bài tập mở rộng và lời giải

3. **Phát hiện lỗi thứ tự vòng lặp.** Có đúng một dự án tốn 2, lợi ích 3. Khởi tạo mảng ngân sách 0 đến 4 bằng 0 rồi cập nhật theo chiều tăng. Lỗi xuất hiện ở đâu?

   *Lời giải.* Tại $b=2$ mảng đã ghi 3. Khi đến $b=4$, chương trình đọc đúng ô $b=2$ vừa sửa và ghi $3+3=6$, tương đương lấy một dự án hai lần. Duyệt giảm dần bảo đảm khi tính ô 4 còn đọc được giá trị cũ 0 ở ô 2. Giá trị đúng tại ngân sách 4 là 3.

4. **Tối đa hóa điểm bảo đảm.** Với ngân sách 7 và chỉ ràng buộc tiền, điểm thực của mỗi dự án có thể lệch tối đa một đơn vị. Mọi tổ hợp sai lệch trong các khoảng này đều có thể xảy ra. Điểm bảo đảm cao nhất là bao nhiêu?

   *Lời giải.* Với một kế hoạch cố định, tình huống xấu nhất trừ đúng một điểm cho mỗi dự án được lấy. Giải lại với điểm $(2,3,6,7)$. B với C đảm bảo $3+6=9$, A với D cũng đạt $2+7=9$. A với C đạt 8, A với B đạt 5, một dự án riêng đạt nhiều nhất 7 và không có tổ hợp ba dự án nào vừa ngân sách. Kết luận 9 dựa trên giả thiết các đầu mút dưới có thể đồng thời xảy ra.

**Thực hành.** Dùng hàm `two_resource_score` trong [mã thực hành mở rộng](../labs/en/03_optimisation.py) để dựng bảng ngân sách và ca, xác nhận bước nhảy từ 8 lên 11. Trước khi đọc kết quả, giải thích từ tài nguyên còn lại vì sao dự án D không thể ghép với dự án khác khi chỉ có ba ca.

### Ý nghĩa kỹ thuật của miền khả thi rỗng

Hướng giảm hàm tổn thất huấn luyện có thể vi phạm một kết quả cần bảo vệ. Viết đạo hàm theo hướng của từng hàm tổn thất cần bảo vệ thành một bất đẳng thức tuyến tính theo bước cập nhật. Lấy giao các bất đẳng thức ấy với giới hạn độ dài bước. Nếu giao rỗng, kỹ sư có cơ sở sửa yêu cầu hoặc giữ mô hình hiện hành. [Tính khoảng khả thi của bước cập nhật HCLM](vi/12-hclm-mathematical-foundations.md)
