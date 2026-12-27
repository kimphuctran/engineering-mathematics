# Xử lý tín hiệu công nghiệp: định vị dấu căn chỉnh trên băng vải và giảm tốc độ dữ liệu cảm biến

Một đầu đo trên băng vải đang chạy phải tìm được dấu in dù cường độ phản xạ của dấu và độ sáng nền đều thay đổi. Một hệ giám sát dây chuyền cần báo cáo thành phần rung tần số thấp sau khi giảm tốc độ dữ liệu, dù cảm biến tiếp nhận những thành phần tần số cao có biên độ lớn hơn nhiều. Hai bài toán khai thác hai tính chất của bộ lọc số. Bài toán thứ nhất dùng dạng sóng đã biết của một sự kiện ngắn để định vị nó theo thời gian. Bài toán thứ hai giữ lại một dải tần và loại bỏ các tín hiệu sẽ trở nên khó phân biệt sau khi đổi tốc độ lấy mẫu. Mọi tín hiệu, giá trị nhiễu, tốc độ vận hành và giới hạn nghiệm thu trong chương này đều là **dữ liệu mô phỏng được xây dựng để giảng dạy**. [Bài thực hành Python](../../labs/en/10_signal_applications.py) tạo dữ liệu từ các tham số đã nêu và kiểm tra kết quả số bằng thư viện chuẩn.

## Tình huống A. Định vị dấu căn chỉnh qua ánh sáng phản xạ

### Phép đo, mô hình và mốc thời gian

Một đầu quang cố định quan sát dấu căn chỉnh gồm các vùng sáng tối được in trên vải khi vải chạy qua. Đầu thu lấy mẫu ánh sáng phản xạ ở $f_s=2000$ Hz. Sau khi trừ độ sáng nền danh định, một dấu đúng chiều cho khuôn mẫu năm điểm $s=(1,2,0,-2,-1)$. Mốc thời gian được quy ước là mẫu *đầu tiên* của dấu. Giá trị âm biểu thị vùng tối hơn nền, trong khi cường độ ánh sáng thực mà đầu thu ghi nhận vẫn không âm. Bộ mã hóa vị trí giới hạn chỉ số bắt đầu của dấu cần tìm trong khoảng $d=2,\ldots,8$. Một họa tiết in lặp bên cạnh cũng có thể trông giống dấu.

Với bản ghi $N$ mẫu, định nghĩa $s_d[n]=s[n-d]$ khi $d\le n<d+M$ và bằng không ngoài khoảng ấy, trong đó $M=5$. Mô hình hóa một dấu riêng lẻ bằng $x[n]=b+a s_d[n]+e[n]$, với mức nền $b$, biên độ $a\ge0$, độ dịch $d$ và phần dư $e[n]$. Một cửa sổ đầy đủ và không cuộn vòng đòi hỏi $0\le d\le N-M$. Khi mức nền là hằng số, tổng các hệ số khuôn mẫu bằng không có ý nghĩa trực tiếp: cộng cùng một hằng số vào mọi mẫu sẽ giữ nguyên điểm tương quan. Độ sáng nền biến đổi có độ dốc hoặc tốc độ vải thay đổi vẫn có thể làm méo dạng sóng. Chỉ điều kiện tổng bằng không chưa loại bỏ được các ảnh hưởng này.

### Suy ra bộ phát hiện

Đặt $E_s=\sum_j s[j]^2$ là năng lượng khuôn mẫu và $r[d]=\sum_{j=0}^{M-1}s[j]x[d+j]$ là tương quan chéo ở các vị trí mà toàn bộ khuôn mẫu nằm trong bản ghi. So sánh các độ dịch ứng viên trên cùng toàn bộ bản ghi. Do mỗi $s_d$ hợp lệ có tổng bằng không, tối thiểu hóa bình phương sai số theo $b$ cho cùng một ước lượng $\bar x$ ở mọi độ dịch. Giữ cố định $d$, tổng bình phương sai số còn lại là

$$
Q(a,d)=\sum_n(x[n]-\bar x)^2-2a r[d]+a^2 E_s.
$$

Giải bài toán bậc hai một biến thu được $\hat a(d)=\max(0,r[d])/E_s$. Tổng bình phương sai số giảm đi $\max(0,r[d])^2/E_s$. Vì thế, khi khuôn mẫu có cực tính dương và cùng năng lượng ở mọi độ dịch, ta xếp hạng theo phần dương của tương quan. Nếu dấu có thể đảo cực và cả hai cực tính đều có ý nghĩa, bỏ ràng buộc dấu cho mức giảm $r[d]^2/E_s$. Nếu cắt từng cửa sổ rồi khớp riêng và so sánh trực tiếp các tổng bình phương phần dư, ta đưa thêm một số hạng năng lượng phụ thuộc cửa sổ vào tiêu chuẩn. Việc dùng toàn bộ bản ghi ở trên tránh sai khác đó. Hai dấu thực sự xuất hiện trong cùng bản ghi sẽ vi phạm mô hình một dấu. Nếu miền mang tín hiệu của chúng đủ xa nhau, một khoảng tìm kiếm ấn định trước có thể cô lập dấu cần tìm.

Cùng một bộ lọc còn tối đa hóa tiêu chuẩn tỉ số tín hiệu trên nhiễu. Trong cửa sổ đã căn đúng vị trí và đã trừ nền, bộ phát hiện tuyến tính với trọng số $w$ nhận đóng góp tín hiệu $a w^\top s$. Nếu các mẫu phần dư có kỳ vọng bằng không, phương sai chung $\sigma^2$ và hiệp phương sai chéo bằng không, phương sai nhiễu đầu ra bằng $\sigma^2w^\top w$. Bất đẳng thức Cauchy–Schwarz chặn tỉ số tín hiệu trên nhiễu tính theo công suất bởi $a^2E_s/\sigma^2$. Dấu bằng đạt được khi $w$ tỉ lệ với $s$. Lập luận cần cấu trúc hiệp phương sai của nhiễu trắng và áp dụng được cả khi nhiễu không có phân phối Gauss. Giả thiết Gauss sẽ được dùng khi tính xác suất báo động giả theo đuôi phân phối chuẩn bên dưới. Nếu hiệp phương sai là ma trận xác định dương $C$ đã biết và nền đã được loại bỏ, trọng số tương ứng tỉ lệ với $C^{-1}s$. Nếu nền có dấu hiệu tương quan phù hợp với cơ chế vật lý, nên đo nhiễu trên phần vải chưa in trước khi đặt ngưỡng.

### Hai đỉnh trên một bản ghi mô phỏng

Ví dụ có 24 mẫu. Khởi tạo mức nền bằng 8, cộng $1.6s$ bắt đầu từ chỉ số 4, cộng $1.4s$ bắt đầu từ chỉ số 14, rồi thêm vectơ phần dư cố định của bài thực hành. Mỗi phần tử của vectơ này nằm giữa $-0.2$ và $0.2$. Năm giá trị đo ở dấu cần tìm là $(9.5,11.3,8.0,4.7,6.6)$. Năng lượng khuôn mẫu bằng $1+4+0+4+1=10$. Điểm tương quan tại vị trí bắt đầu 4 bằng $9.5+2(11.3)-2(4.7)-6.6=16.1$, do đó $\hat a=1.61$.

| Vị trí bắt đầu thử $d$ | 3 | 4 | 5 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|
| Tương quan $r[d]$ | 6.5 | 16.1 | 6.1 | 5.2 | 14.4 | 5.9 |

Giá trị lớn nhất trong khoảng tìm kiếm do bộ mã hóa cung cấp đạt ở 4. Đỉnh tại 14 đến từ một lần xuất hiện khác, còn các giá trị cao lân cận vị trí 4 một phần do hình dạng của chính khuôn mẫu. Các hệ số tự tương quan một phía ở độ trễ từ 0 đến 4 là $(10,4,-4,-4,-1)$. Vì vậy, chỉ một xung cao 1,6 và không nhiễu cũng tạo ra điểm tương quan 6,4 ở vị trí cách tâm một mẫu. Đếm mỗi lần vượt ngưỡng như một dấu độc lập sẽ nhầm phần vai của đỉnh với một sự kiện mới. Khi triển khai phải quy định cách chấp nhận cực đại địa phương, khoảng thời gian khóa sau một lần phát hiện hoặc khoảng tìm kiếm theo vị trí vật lý. Nếu hai dấu giống nhau có cùng biên độ, phép tìm kiếm không giới hạn và không nhiễu có thể có hai nghiệm cực đại bằng nhau. Tăng tỉ số tín hiệu trên nhiễu cũng không xác định được danh tính vật lý của hai dấu.

Xét *một mô hình nhiễu riêng* với $\sigma=0.4$. Độ lệch chuẩn của điểm tương quan ở cửa sổ không có dấu bằng $0.4\sqrt{10}=1.26491$. Với biên độ thực 1,6, kỳ vọng của điểm là 16. Tỉ số tín hiệu trên nhiễu theo công suất ở đầu ra bằng $16^2/1.6=160$, tức $10\log_{10}(160)=22.04$ dB. Vectơ phần dư mô phỏng chỉ dùng để tái tạo các giá trị trong ví dụ. Phương sai của mô hình đã được cho riêng. Nếu toàn bộ bản ghi trống chỉ gồm nhiễu Gauss nêu trên và ta kiểm tra 20 vị trí bắt đầu hợp lệ, ngưỡng một phía $0.4\sqrt{10}\,\Phi^{-1}(1-0.01/20)=4.16222$ bảo đảm xác suất có ít nhất một lần vượt ngưỡng giả không quá 0,01. Dùng chặn xác suất của hợp các biến cố cho phép điểm giữa các cửa sổ chồng lấn có tương quan. Ngưỡng này kiểm soát báo động do nhiễu thuần túy. Một họa tiết lặp thực sự ở sai vị trí vẫn có thể kích hoạt bộ phát hiện.

### Đầu ra nhân quả và tương quan tuyến tính, tương quan vòng

Khi cài đặt bằng FIR nhân quả, đặt $h[k]=s[M-1-k]$. Đầu ra tại chỉ số $d+M-1$ đúng bằng $r[d]$. Như vậy, dấu bắt đầu ở 4 chỉ được quan sát đầy đủ tại chỉ số 8. Với tốc độ 2 kHz, mốc bắt đầu của dấu ở thời điểm 2,0 ms trong bản ghi và giá trị tương quan đầy đủ đầu tiên cho dấu này có ở 4,0 ms. Khi vải chạy 0,8 m/s, vị trí mốc cách vị trí tại chỉ số không 1,6 mm. Nếu dao cắt đặt ở phía sau đầu đo 60 mm theo chiều chạy vải, dấu cần 75 ms kể từ lúc mốc đi qua đầu quang để tới dao. Nếu kích hoạt ngay khi có điểm tương quan đầy đủ rồi xử lý trong 0,5 ms thì còn $75-2-0.5=72.5$ ms trước thời điểm tác động. Nếu quy tắc đợi so sánh *tất cả* các điểm đến hết khoảng tìm kiếm, độ trễ sẽ lớn hơn. Cửa sổ bắt đầu ở 8 chỉ cho điểm đầy đủ tại mẫu 12. Với dấu thực ở 4, quyết định sau khi so sánh cả khoảng cần 4 ms tính từ mốc, nên còn 70,5 ms với cùng thời gian xử lý. Một ngân sách thời gian thực tế còn phải tính đồng bộ đồng hồ và độ trễ cơ khí.

Tương quan vòng tương ứng với một giả thiết khác về phép đo. Xét bản ghi tám mẫu $(0,-2,-1,0,0,0,1,2)$. Tìm kiếm vòng bắt đầu ở 6 đọc các vị trí $6,7,0,1,2$, thu được đúng khuôn mẫu và điểm bằng 10. Trong khi đó bốn cửa sổ tuyến tính đầy đủ cho các điểm $(-4,-4,-2,-4)$. Trên một đoạn vải hữu hạn, hai đầu đoạn có thể không liên quan. Để tính tương quan của một bản ghi riêng lẻ bằng FFT, có thể đệm không tới ít nhất $N+M-1$ điểm, sau đó ánh xạ các độ trễ và chỉ lấy vị trí bắt đầu hợp lệ. Với luồng liên tục, hãy lưu mẫu qua ranh giới giữa hai khối thực sự nối tiếp nhau trong thời gian. Việc nối cuối một bản ghi trở lại chính đầu bản ghi ấy sẽ tạo một mối nối nhân tạo.

### Bài tập có lời giải cho đầu quang

1. **Độ trôi sáng và cực tính.** Cả năm mẫu tại vị trí bắt đầu 4 cùng tăng thêm 2. Điểm tương quan và biên độ thay đổi ra sao? Nếu độ tương phản của dấu đảo chiều quanh một nền cố định thì sao?

   **Lời giải.** Phần cộng thêm vào điểm là $2\sum s[j]=0$, nên điểm vẫn là 16,1 và biên độ vẫn là 1,61. Nếu phản chiếu cả cửa sổ quan sát quanh nền hằng, bao gồm cả phần dư, điểm đổi dấu thành $-16.1$. Phép khớp ràng buộc cực tính dương khi ấy chọn biên độ bằng không. Nếu chỉ đảo dấu của tín hiệu thực và giữ nguyên phần dư, đóng góp tín hiệu chuyển từ 16 sang $-16$, còn đóng góp phần dư vẫn là 0,1, cho tổng $-15.9$. Khi biết trước dấu có cực tính đảo, cần dùng khuôn mẫu đảo cực.

2. **Băng vải chạy nhanh hơn.** Tạm giữ giả thiết dấu vẫn trải dài năm mẫu, tính thời gian còn lại để tác động nếu vải tăng tốc lên 0,92 m/s và quyết định được đưa ra từ cửa sổ đầy đủ của riêng dấu cần tìm, cộng thêm 0,5 ms xử lý. Giả thiết nào dễ phải hiệu chuẩn lại nhất?

   **Lời giải.** Thời gian di chuyển là $0.060/0.92$ s, tức khoảng $65.217$ ms. Trừ 2,0 ms để có đủ mẫu và 0,5 ms xử lý ta còn 62,717 ms. Vì chiều dài vật lý của dấu không đổi, khi vải chạy nhanh hơn thì dấu đi qua đầu quang nhanh hơn. Dạng sóng theo *chỉ số mẫu* có thể bị nén. Lấy mẫu lại theo không gian dựa trên bộ mã hóa hoặc dùng khuôn mẫu riêng cho từng tốc độ có thể khôi phục sự căn chỉnh.

3. **Đổi vùng tìm kiếm.** Với mô hình nhiễu Gauss cho cửa sổ trống, tìm ngưỡng một phía kiểm soát xác suất có ít nhất một lần vượt ngưỡng giả ở mức 0,01 khi chỉ kiểm tra bảy vị trí bắt đầu đã định trước.

   **Lời giải.** Dành cho mỗi vị trí một xác suất đuôi không quá $0.01/7$. Nhân phân vị chuẩn tương ứng với độ lệch chuẩn của điểm cho $0.4\sqrt{10}\,\Phi^{-1}(1-0.01/7)=3.77286$. Không gian tìm kiếm nhỏ hơn cho phép hạ ngưỡng so với 4,16222. Nếu chỉ chọn vùng tìm kiếm thuận lợi nhất sau khi xem bản ghi thì phép tính cho bảy vị trí không còn hợp lệ.

## Tình huống B. Giảm tốc độ lấy mẫu mà không tạo ra dao động giả của quá trình

### Xác định các dải tần trước khi chọn bộ lọc

Hệ giám sát dây chuyền thu dữ liệu ở 1.200 Hz. Đặc trưng cần báo cáo nằm từ thành phần một chiều đến 40 Hz, còn bộ lưu trữ chỉ giữ một trong mỗi bốn mẫu liên tiếp, tạo tốc độ đầu ra 300 Hz. Theo chỉ tiêu, hệ số khuếch đại biên độ của bộ lọc phải nằm trong $[0.99,1.01]$ ở 0–40 Hz và không vượt 0,0015 đối với mọi tần số đầu vào từ 150 đến 600 Hz. Độ trễ nhóm không quá 30 ms. Khoảng giữa 40 và 150 Hz là dải chuyển tiếp. Ta giả thiết mạch thu tương tự đã giới hạn băng thông thích hợp cho bộ chuyển đổi tương tự–số (ADC) ban đầu. Chồng phổ đã xảy ra tại ADC đó thì không thể khắc phục chỉ bằng lọc số phía sau.

Sau khi giảm tần số lấy mẫu, những tần số cách nhau một bội nguyên của 300 Hz cho cùng pha phức ở mọi mẫu. Với cosin thực, đối xứng quanh một bội của 300 Hz cũng tạo cùng tần số dương sau khi gập phổ. Vì vậy, trong khoảng $[0,600]$ của ADC đầu tiên, các dải $[260,340]$ và $[560,600]$ có thể gập vào dải đích $[0,40]$. Đặc biệt, cả 30, 270 và 330 Hz đều có thể xuất hiện ở 30 Hz. Chỉ xem dữ liệu đã lưu ở 300 Hz sẽ không xác định được mỗi nguồn đóng góp bao nhiêu năng lượng. Lọc trước khi chọn một trong bốn mẫu sẽ loại các nguồn tần số cao khi còn có thể phân biệt chúng.

### Bộ lọc hữu hạn với các chỉ tiêu có thể kiểm chứng

So sánh ba bộ lọc FIR pha tuyến tính có độ dài lẻ 33, 49 và 65. Đặt $M=(L-1)/2$, chọn tần số cắt danh định $f_c=95$ Hz và định nghĩa đáp ứng xung đã nhân cửa sổ

$$
h[n]=\frac{w[n]h_0[n]}{\sum_{j=0}^{L-1}w[j]h_0[j]},\qquad
w[n]=0.54-0.46\cos\!\left(\frac{2\pi n}{L-1}\right).
$$

Ở đây $h_0[M]=2f_c/f_s$ và $h_0[M+k]=\sin(2\pi f_ck/f_s)/(\pi k)$ với $k$ khác không. Các hệ số sinc xuất phát từ tích phân Fourier ngược của một dải thông chữ nhật lý tưởng hai phía. Cửa sổ Hamming cắt ngắn các hệ số một cách trơn. Chuẩn hóa tổng hệ số bằng một cho hệ số khuếch đại DC đúng bằng một trong số học thực. Riêng tham số tần số cắt chưa xác định được độ gợn dải thông hay độ suy giảm dải chắn; độ dài bộ lọc và loại cửa sổ cũng ảnh hưởng.

Do các hệ số đối xứng, $H(f)=e^{-i2\pi fM/f_s}G(f)$ với hệ số khuếch đại thực có dấu

$$
G(f)=h[M]+2\sum_{k=1}^M h[M+k]\cos(2\pi k f/f_s).
$$

Độ trễ nhóm trong dải thông bằng $M/f_s$. Dấu của $G$ cũng có vai trò khi cộng các tín hiệu đồng bộ pha. Với lưới đều có bước $\Delta=0.1$ Hz, sai số giữa $G$ và nội suy tuyến tính của nó trên bất kỳ khoảng lưới nào đều không quá $B_2\Delta^2/8$, trong đó

$$
B_2=2(2\pi/f_s)^2\sum_{k=1}^M k^2|h[M+k]|.
$$

Chặn trên này có được bằng cách chặn độ lớn của đạo hàm bậc hai theo từng số hạng rồi dùng công thức sai số nội suy với $|(f-a)(f-b)|\le(b-a)^2/4$. Lưới phải chứa cả hai đầu mút của mỗi dải cần kiểm chứng. Cộng sai số nội suy vào môđun lớn nhất trên lưới cho một chặn trên với môđun dải chắn giữa các điểm lưới. Trừ và cộng sai số vào hai cực trị dải thông cho cận dưới và cận trên của hệ số khuếch đại có dấu. Các số bên dưới đã bao gồm phần dự phòng nội suy và được tính với hệ số dấu phẩy động chính xác kép.

| Số hệ số | Khoảng khuếch đại dải thông, xấp xỉ | Cận trên khuếch đại dải chắn | Độ trễ nhóm | Kết quả |
|---:|---|---:|---:|---|
| 33 | 0.983630 đến 1.000130 | 0.013038 | 13.333 ms | Suy giảm quá nhiều ở biên 40 Hz và vượt giới hạn dải chắn |
| 49 | 0.999999 đến 1.005097 | 0.002670 | 20.000 ms | Riêng đáp ứng tại 150 Hz đã vượt giới hạn dải chắn |
| 65 | 0.995686 đến 1.000003 | 0.001001 | 26.667 ms | Đạt cả ba chỉ tiêu |

Với 65 hệ số, phần dự phòng nội suy xấp xỉ $2.52\times10^{-6}$ về hệ số khuếch đại, trong khi môđun dải chắn lớn nhất đã lấy mẫu khoảng $9.98\times10^{-4}$. Trong ba thiết kế đem so sánh, chỉ bộ lọc 65 hệ số đạt yêu cầu. Chưa thể suy ra 65 là độ dài tối thiểu của mọi thiết kế FIR. Nếu chuyển các hệ số sang số dấu phẩy cố định, phải kiểm tra lại tổng hệ số, các chặn đáp ứng tần số và khoảng biểu diễn của bộ tích lũy.

### Kiểm chứng tác động lên đặc trưng báo cáo

Tạo bản ghi cảm biến bằng tổng ba cosin pha ban đầu bằng không, với biên độ 0,20 ở 30 Hz, 0,80 ở 270 Hz và 0,50 ở 330 Hz. Tất cả biên độ cùng dùng một đơn vị cảm biến quy ước. Tại các chỉ số $n=4m$, hai cosin 270 và 330 Hz lần lượt trở thành $\cos(2\pi m-2\pi 30m/300)$ và $\cos(2\pi m+2\pi 30m/300)$. Cả hai cùng bằng cosin 30 Hz trên lưới đầu ra. Bỏ bớt mẫu trực tiếp cho biên độ $0.20+0.80+0.50=1.50$ tại 30 Hz. Ngưỡng giám sát 0,30 sẽ kích hoạt báo động dù thành phần vật lý 30 Hz có biên độ chỉ 0,20.

Bộ lọc 65 hệ số có các hệ số khuếch đại có dấu $G(30)=0.998258032$, $G(270)=-0.000408728$ và $G(330)=-0.000000911$. Độ trễ 32 mẫu đầu vào đúng bằng tám mẫu đầu ra. Sau khi bù trễ, cả ba thành phần có cùng pha tham chiếu tại tần số gập. Tổ hợp có dấu của chúng cho biên độ

$$
0.20G(30)+0.80G(270)+0.50G(330)=0.199324169.
$$

Nếu chỉ có thành phần 30 Hz, sau lọc biên độ đạt khoảng 0,199652. So với biên độ ban đầu 0,20, sai số gồm cả suy giảm dải thông và chồng phổ còn dư. Phần chênh so với 0,199652, tức biên độ riêng của tín hiệu cần đo sau lọc, xuất phát từ hai thành phần gây nhiễu còn dư. Với pha tương đối chưa biết, phải cộng các vectơ pha trước khi lấy môđun. Một cận bảo thủ độc lập với pha cho phần chồng phổ của hai nguồn là $(0.80+0.50)(0.0015)=0.00195$.

[Bài thực hành](../../labs/en/10_signal_applications.py) kiểm chứng độc lập dự đoán trong miền thời gian. Chương trình chỉ tạo đầu ra nhân quả khi đã có đủ 65 số đo đầu vào và giữ các chỉ số đầu vào $64,68,\ldots,1260$. Ba trăm mẫu đầu ra chứa đúng 30 chu kỳ của tín hiệu 30 Hz. Chiếu lên cosin và sin 30 Hz, rồi lấy chuẩn Euclid của cặp hệ số, cho biên độ đo được là 1,500000000 trước lọc và 0,199324169 sau lọc. Cửa sổ quan sát ở đây chứa một số nguyên chu kỳ. Nếu chỉ chứa một số chu kỳ không nguyên, phải dùng một ước lượng biên độ khác hoặc hiệu chỉnh rò rỉ phổ. Đầu ra FIR đầy đủ đầu tiên ở chỉ số đầu vào 64 có dấu thời gian tương ứng với tâm ở chỉ số 32. Tính từ lần đọc đầu tiên, thu đủ 65 mẫu cần 64 khoảng lấy mẫu. Độ trễ nhóm ở trạng thái xác lập là 32 khoảng lấy mẫu.

### Bài tập có lời giải cho chuỗi thu nhận

4. **Ánh xạ một tần số gây nhiễu.** Một bộ truyền động tạo thành phần 568 Hz trước khâu giảm tốc độ lấy mẫu. Nếu bỏ qua bộ lọc, tần số nào xuất hiện sau giảm mẫu? Hãy nêu thêm hai tần số trong khoảng Nyquist ban đầu cùng gập về tần số dương đó.

   **Lời giải.** Trừ $2(300)$ rồi lấy giá trị tuyệt đối, ta được 32 Hz. Ngoài thành phần 32 Hz thực, các khả năng còn có 268 Hz ($300-32$) và 332 Hz ($300+32$). Máy phân tích phổ chỉ kết nối với luồng 300 Hz không thể phân biệt chúng.

5. **Siết ngân sách trễ.** Dây chuyền rút giới hạn độ trễ nhóm trong dải thông xuống 18 ms. Thiết kế nào trong ba bộ đã xét còn có thể đạt mọi yêu cầu? Giới hạn này ràng buộc thế nào lên độ dài FIR đối xứng lẻ?

   **Lời giải.** Chỉ bộ 33 hệ số đáp ứng ngân sách trễ mới, nhưng vi phạm yêu cầu dải thông và dải chắn. Vì vậy cả ba đều không đạt đồng thời các chỉ tiêu. Với lớp bộ lọc đang xét, $M\le0.018(1200)=21.6$ nên số nguyên $M\le21$ và $L=2M+1\le43$. Muốn biết liệu có thiết kế 43 hệ số đạt yêu cầu hay không, cần thiết kế hệ số mới rồi kiểm tra đáp ứng.

6. **Báo động bị bỏ sót.** Chỉ đảo dấu thành phần 270 Hz trong bản ghi mô phỏng. Tính biên độ dữ liệu lưu nếu không lọc. Có thể sửa số đo cao ban đầu bằng cách trừ cùng một lượng khỏi mọi biên độ lưu được không?

   **Lời giải.** Tại các thời điểm giữ mẫu, biên độ có dấu trở thành $0.20-0.80+0.50=-0.10$, nên biên độ đo được bằng 0,10 và pha bị đảo. Lần này chồng phổ che mất một phần thành phần cần đo. Trong cấu hình trước nó lại tạo ra số 1,50 lớn hơn thực tế. Một hằng số hiệu chỉnh môđun không thể khôi phục thành phần vật lý 30 Hz ở cả hai cấu hình pha. Phải giữ các mẫu tốc độ cao hoặc có một phép đo độc lập mang thông tin cần để phân tách.
