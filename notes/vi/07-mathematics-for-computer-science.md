# Toán học cho khoa học máy tính

Một phép tìm kiếm có thể trả về một giá trị hợp lệ nhưng bỏ sót vị trí xuất hiện đầu tiên. Một truy hồi có thể đúng nhưng cần bộ nhớ vượt khả năng của thiết bị. Hai biểu thức bằng nhau trong toán học có thể cho hai kết quả khác nhau trên máy. Ba bài dưới đây nối đặc tả, chứng minh, mô hình chi phí và phép kiểm tra sai số số học. [Mã thực hành](../../labs/en/07_computer_science.py)

## Bài 16. Đặc tả, bất biến và tính dừng

### Tìm kiếm trong bảng hiệu chuẩn có ngưỡng trùng nhau

Bộ điều khiển lưu các ngưỡng $a[0],\ldots,a[n-1]$ theo thứ tự không giảm. Với số đo $t$, cần trả về chỉ số đầu tiên có ngưỡng lớn hơn hoặc bằng $t$. Nếu không có ngưỡng như vậy, trả về $n$. Đặc tả toán học là

$$
i^\star=\min\big(\{i:0\le i<n,\ a[i]\ge t\}\cup\{n\}\big).
$$

Tập lấy cực tiểu luôn chứa phần tử lính canh $n$, ngay cả khi bảng rỗng. Ta giả thiết các giá trị so sánh được và bảng đã sắp xếp. Hàm tự kiểm tra thứ tự đầu vào phải quét cả bảng với chi phí tuyến tính; hàm nhận bảng đã kiểm tra từ trước có điều kiện sử dụng khác. Nếu phần mềm dùng mã số khuyết thiếu như NaN, phải quy định cách xử lý trước khi dùng thứ tự toán học trên.

Duy trì hai biên nguyên $l,h$, khởi tạo $0,n$. Trước mỗi vòng lặp cần giữ ba tính chất:

1. $0\le l\le h\le n$.
2. Với mọi chỉ số của bảng thỏa $i<l$ thì $a[i]<t$.
3. Với mọi chỉ số của bảng thỏa $i\ge h$ thì $a[i]\ge t$.

Chỉ số đáp án thuộc đoạn **đóng** $[l,h]$. Các phần tử còn phải xem nằm trong khoảng **nửa mở** $[l,h)$. Vì thế có thể trả về $n$ mà không đọc phần tử $a[n]$.

Khi $l<h$, đặt $m=l+\lfloor(h-l)/2\rfloor$, suy ra $l\le m<h$. Nếu $a[m]<t$, do bảng đã sắp, mọi chỉ số đến $m$ đều nằm trong phần đầu có thể loại. Cập nhật $l=m+1$. Nếu không, $m$ cùng mọi vị trí sau nó đều thỏa ngưỡng, nên cập nhật $h=m$. Cả hai nhánh bảo toàn ba tính chất. Ban đầu phần đầu và phần cuối đã xét đều rỗng, nên các mệnh đề với mọi phần tử đương nhiên đúng. Khi $l=h$, toàn bộ phần trước $l$ nhỏ hơn $t$ và các phần tử từ $l$ trở đi lớn hơn hoặc bằng $t$. Vậy $l=i^\star$.

Để chứng minh thuật toán dừng, xét đại lượng nguyên không âm $h-l$. Nó giảm nghiêm ngặt ở mỗi nhánh. Chỉ chứng minh bất biến là chưa đủ: nếu viết $l=m$ thay cho $l=m+1$, ba tính chất có thể còn đúng nhưng vòng lặp đứng yên khi chỉ còn một vị trí. Với bảng $[4,7,7,13,16,22]$ và $t=7$, ta xem các vị trí 3, 1, 0 có giá trị lần lượt 13, 7, 4 và trả về 1. Trả ngay khi gặp giá trị bằng ngưỡng sẽ sai trên những bảng mà lần gặp đầu tiên ở giữa một dãy lặp.

### Kiểm thử đóng góp điều gì?

Chương trình liệt kê các bảng không giảm dài từ 0 đến 6 trên bảng chữ số $\{0,1,2,3\}$, gồm bảng rỗng và bảng toàn phần tử bằng nhau. Một kết quả tham chiếu độc lập là $\sum_i\mathbf{1}\{a[i]<t\}$. Với bảng đã sắp, số phần tử nhỏ hơn $t$ đúng bằng $i^\star$. Kiểm thử vét cạn trên bộ nhỏ có thể phát hiện lỗi khi cập nhật biên trong mã. Bất biến và tính dừng đưa ra chứng minh cho mọi đầu vào thỏa điều kiện. Còn để biết bộ điều khiển trên thiết bị thật có phản hồi kịp hạn hay không, phải đo thời gian.

### Bài tập có lời giải

1. **Đổi đặc tả.** Tìm phần tử đầu tiên *lớn hơn hẳn* $t$. **Lời giải.** Đổi phần đầu bị loại thành $a[i]\le t$ và điều kiện phần cuối thành $a[i]>t$. Nhánh tăng $l$ dùng phép thử $a[m]\le t$. Trên bảng trên, với $t=7$, đáp án mới là chỉ số 3. Hiệu hai chỉ số $3-1=2$ cho số lần xuất hiện của 7.
2. **Tìm phản ví dụ.** Thuật toán có đúng với mọi bảng bất kỳ? **Lời giải.** Với $[2,1]$ và $t=2$, thuật toán xem chỉ số 1, loại cả hai vị trí rồi trả về 2, dù vị trí 0 thỏa yêu cầu. Suy luận từ một phép so sánh sang cả phần đầu cần tính đã sắp.
3. **Bảng rỗng và ngưỡng vắng mặt.** Xét bảng rỗng và bảng $[1,2,3]$ với $t=4$. **Lời giải.** Khi rỗng, $l=h=0$ và trả về 0 ngay. Ở bảng thứ hai toàn bộ bảng nằm trong phần đầu bị loại, kết quả 3. Cả hai trường hợp đều không truy cập phần tử lính canh.

## Bài 17. Mô hình chi phí, chia để trị và tính toán trên luồng dữ liệu

### Đếm công việc trước khi đo thời gian

Gọi $T(n)$ là số phép so sánh trong trường hợp xấu nhất cho đầu vào kích thước $n$. Cận trên cho một thuật toán, cận dưới cho mọi thuật toán thuộc một mô hình và số mili giây đo trên thiết bị trả lời ba câu hỏi khác nhau. Phép so hai số đo có độ dài từ cố định thường được tính là một đơn vị. Với bản ghi dài tùy ý hoặc mạng chậm, đọc từ bộ nhớ và truyền dữ liệu có thể tốn nhiều thời gian hơn tính toán.

Để trộn hai danh sách đã sắp, đều không rỗng và có tổng cộng $n$ phần tử, so sánh hai đầu chưa dùng rồi lấy phần tử nhỏ hơn. Khi một dãy hết, chép phần còn lại. Mỗi so sánh cố định một vị trí. Cần nhiều nhất $n-1$ so sánh; hai dãy bằng chiều dài có phần tử xen kẽ đạt cận này. Với sắp xếp trộn cân bằng và $n$ là lũy thừa của hai, số so sánh xấu nhất thỏa $T(1)=0$, $T(n)=2T(n/2)+n-1$. Ở độ sâu $j$ có $2^j$ bài toán trộn, tổng chi phí tầng đó bằng $n-2^j$. Cộng các tầng từ 0 đến $\log_2 n-1$ cho

$$
T(n)=n\log_2 n-(n-1).
$$

Với tám phần tử, sắp xếp trộn cần nhiều nhất 17 so sánh. Một lập luận khác áp dụng cho **mọi thuật toán sắp xếp bằng so sánh trên các khóa phân biệt**. Cây quyết định cần ít nhất $n!$ lá để phân biệt mọi cách sắp thứ tự. Cây nhị phân có độ sâu xấu nhất $d$ chứa nhiều nhất $2^d$ lá. Vậy $d\ge\lceil\log_2(n!)\rceil$. Với tám phần tử phân biệt, cận dưới là 16. Cận này không khẳng định mọi thuật toán đạt được 16, cũng không tính số lần di chuyển hay bộ nhớ. Khi khóa thuộc một tập nhỏ cố định, thuật toán đếm tần số dùng mô hình tính khác.

Ở Bài 24, FFT cơ số hai cũng dùng chia để trị. Thay vì chia danh sách thành hai nửa để sắp, ta tách các chỉ số chẵn và lẻ của tín hiệu. Mỗi tầng FFT có $N/2$ phép kết hợp hình bướm. Con số này khác $n-2^j$ phép so sánh trong một tầng trộn, dù cấu trúc cây đều phân đôi. Khi mượn một dạng truy hồi phải nói rõ mỗi nút của cây đang đếm công việc nào.

### Tính tổng cửa sổ với bộ đệm hữu hạn

Cảm biến sinh dãy $x_0,x_1,\ldots$. Tính lại tổng của từng nhóm $W$ số đo gần nhất mất $W-1$ phép cộng cho mỗi đầu ra. Nếu giữ tổng cũ và phần tử sắp rời cửa sổ thì

$$
S_t=S_{t-1}-x_{t-W}+x_t,\qquad t\ge W.
$$

Trước khi đủ cửa sổ đầu, cộng dồn số đo đến thời điểm hiện tại. Sau khi xử lý chỉ số $t$, bộ đệm chứa đúng $\min(W,t+1)$ số đo mới nhất theo thứ tự thời gian. Trong số học chính xác, tổng của chúng bằng số tích lũy đang lưu. Bỏ số đo cũ nhất khi bộ đệm đầy rồi thêm số đo mới bảo toàn bất biến đó. Với $(2,5,-1,4,0,3)$ và $W=3$, ta được 6, 8, 3 và 7. Với số thực binary64, đầu vào $(10^{16},1,1,1)$ và $W=2$ có thể cho 1 ở cả hai cửa sổ cuối dù tổng chính xác là 2. Bài 18 lý giải sai khác do làm tròn.

Hàng đợi $W$ phần tử làm bộ nhớ không phụ thuộc tổng thời gian đo. Mỗi số đến chỉ tốn $O(1)$ phép toán và bộ nhớ là $O(W)$. Nếu toàn bộ đầu vào đã sẵn trong bộ nhớ truy cập ngẫu nhiên, có thể đọc trực tiếp phần tử sắp ra theo chỉ số. Với $W=256$ và tần số lấy mẫu 1.024 mẫu/giây, cửa sổ đầy đầu tiên tương ứng một phần tư giây theo quy ước độ dài khối $W/f_s$. Phải nhận mẫu chỉ số 255 mới có đầu ra đầu tiên. Cập nhật thời gian hằng không bỏ được yêu cầu thu đủ mẫu. Trung vị trượt lại cần cấu trúc khác, vì chỉ biết trung vị cũ và hai phần tử vào ra thường chưa xác định được trung vị mới.

### Bài tập có lời giải

1. **Ngân sách tính toán.** Tính số so sánh xấu nhất của sắp xếp trộn khi $n=1024$. **Lời giải.** Có $1024(10)-1024+1=9217$ so sánh. Hai thiết bị có cùng số so sánh vẫn cho thời gian khác nếu tốc độ di chuyển dữ liệu khác nhau.
2. **Chi phí khấu hao.** Mảng có sức chứa đầu là 1 và tăng gấp đôi mỗi khi đầy. Đến lúc chèn đủ 16 phần tử, bao nhiêu phần tử cũ đã được chép? **Lời giải.** Các lần tăng sức chứa phải chép 1, 2, 4, 8 phần tử, tổng là 15. Thêm 16 lần ghi phần tử mới thành 31 lần ghi. Riêng lần chèn thứ chín cần chín lần ghi. Cận khấu hao cho cả chuỗi không bảo đảm thời hạn của từng lần chèn.
3. **Tích lũy số nguyên không dấu.** Số đo 12 bit đi vào cửa sổ 256 điểm. Cần bao nhiêu bit cho tổng chính xác? **Lời giải.** Tổng lớn nhất $256(4095)=1\,048\,320<2^{20}$, nên cần 20 bit. Nếu cộng mẫu mới trước khi trừ mẫu cũ, giá trị trung gian có thể đạt $257(4095)$, vượt khả năng 20 bit. Thứ tự trừ trước rồi cộng trong truy hồi tránh mức đỉnh thừa.

## Bài 18. Sai số dấu phẩy động, điều kiện số và tính toán ổn định

### Biểu diễn quyết định độ phân giải cục bộ

Số thực trong chứng minh và số biểu diễn trên bộ xử lý không có cùng tập giá trị. Binary64 có 53 bit có nghĩa. Khi làm tròn về số gần nhất và trường hợp hòa chọn số có bit cuối chẵn, khoảng cách giữa hai số biểu diễn liên tiếp ngay phía trên $2^{53}$ là 2. Số thực $2^{53}+1$ nằm chính giữa $2^{53}$ và $2^{53}+2$, nên làm tròn về $2^{53}$. Vì vậy phép tính dấu phẩy động $(2^{53}+1)-2^{53}$ trả về 0, còn $(2^{53}-2^{53})+1$ trả về 1. Thứ tự kết hợp làm thay đổi kết quả dù đẳng thức đại số đúng trên số thực.

Với phép toán có kết quả trong miền số chuẩn và làm tròn về gần nhất, mô hình thường dùng là $\operatorname{fl}(a\circ b)=(a\circ b)(1+\delta)$, $|\delta|\le u$, với $u=2^{-53}$ cho binary64. Đây là cận của một lần làm tròn, phụ thuộc giả thiết về miền biểu diễn. Triệt tiêu giữa hai số gần nhau có thể làm lộ sai số tương đối lớn đã tích lũy từ những phép tính trước. *Điều kiện của bài toán* mô tả đầu ra chính xác nhạy thế nào với đầu vào. *Tính ổn định của thuật toán* mô tả sai số bổ sung mà cách tính có thể tránh hoặc khuếch đại.

Nếu hai số đo $a,b$ chịu những nhiễu tương đối riêng có độ lớn không quá $\epsilon$, tổng thay đổi về trị tuyệt đối nhiều nhất $\epsilon(|a|+|b|)$. Với $a+b\ne0$, hệ số điều kiện tương đối tương ứng là $(|a|+|b|)/|a+b|$. Hai số gần đối nhau có thể cho tổng rất bất định về mặt đo lường ngay cả khi phép cộng cuối cùng được biểu diễn chính xác. Tăng độ chính xác số học không khôi phục thông tin vật lý đã mất từ phép đo.

### Tính phương sai ổn định trong một lượt

Xét ba số đo có nền lớn $(10^9+1,10^9+2,10^9+3)$. Trung bình là $10^9+2$, phương sai mẫu hiệu chỉnh bằng 1. Đẳng thức đại số cho tử số của phương sai là $\sum x_i^2-(\sum x_i)^2/n$. Cả hai số hạng cỡ $10^{18}$, còn hiệu thật chỉ bằng 2. Nếu mỗi hạng lớn đã bị làm tròn trong binary64, phép trừ có thể làm mất toàn bộ độ biến thiên cần đo. Mã thực hành đối chiếu cách tính trực tiếp với cách cập nhật theo sai lệch đã định tâm.

Gọi $m_n$ là trung bình đang lưu và $M_n=\sum_{i=1}^{n}(x_i-m_n)^2$. Khi có $x$ mới, đặt $\delta=x-m_n$ và $m_{n+1}=m_n+\delta/(n+1)$. Dời tâm của $n$ số cũ sang $m_{n+1}$ làm tổng bình phương tăng $n(m_n-m_{n+1})^2$ vì tổng các sai lệch cũ bằng 0. Thêm sai lệch bình phương của điểm mới rồi rút gọn được

$$
M_{n+1}=M_n+\delta(x-m_{n+1}).
$$

Bắt đầu bằng $M_1=0$. Sau điểm thứ hai, $m_2=10^9+1{,}5$ và $M_2=0{,}5$. Điểm thứ ba thêm $1{,}5(1)=1{,}5$, nên $M_3=2$ và phương sai mẫu $M_3/(3-1)=1$. Cách tính này làm việc trên thang của biến thiên, thường chính xác hơn khi nền lớn. Chính các số đo đầu vào vẫn phải phân biệt được những biến thiên ấy.

Trong học máy, biểu thức $\log(\sum_i e^{z_i})$ cũng dễ tràn khi điểm số lớn. Đặt $m=\max_i z_i$, tách $e^m$ ra thừa số chung để được $m+\log(\sum_i e^{z_i-m})$. Mọi số mũ mới không dương và ít nhất một hàm mũ bằng 1. Với hai điểm $(1000,999)$, giá trị là $1000+\log(1+e^{-1})\approx1000{,}31326$. Tính trực tiếp $e^{1000}$ gây tràn trong binary64, còn biểu thức dịch tâm cho cùng đại lượng toán học ở thang số phù hợp.

### Bài tập có lời giải

1. **Hai quy ước phương sai.** Với ba số đo có nền lớn, phương sai thực nghiệm chia cho số quan sát là bao nhiêu? **Lời giải.** Tổng bình phương độ lệch bằng 2. Chia cho 3 được $2/3$, còn phương sai mẫu hiệu chỉnh chia cho $3-1$ cho 1. Đây là lựa chọn mẫu số, độc lập với cách hiện thực phép tính.
2. **Sai số gần 0.** Khi phần dư đúng bằng 0, chỉ dùng dung sai tương đối có phù hợp? **Lời giải.** Mẫu số bằng 0 làm sai số tương đối không xác định. Có thể kiểm tra $|r-\hat r|\le a+b\max(|r|,|\hat r|)$, trong đó $a$ là dung sai tuyệt đối có cùng đơn vị với phần dư, $b$ là dung sai tương đối không thứ nguyên. Chọn cả hai theo thang dữ liệu và độ chính xác cần đạt.
3. **Tránh tràn trong phân lớp.** Tính xác suất softmax cho điểm lớn hơn trong hai điểm 1000 và 999. **Lời giải.** Trừ 1000 cho cả hai, ta có $p=1/(1+e^{-1})\approx0{,}73106$. Thừa số mũ chung triệt tiêu ở tử và mẫu nên xác suất giữ nguyên.

Có thể đọc thêm các chứng minh bằng quy nạp và máy trạng thái của Lehman, Leighton và Meyer, cùng nội dung phân tích tiệm cận và cấu trúc dữ liệu của MIT. [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) · [Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
