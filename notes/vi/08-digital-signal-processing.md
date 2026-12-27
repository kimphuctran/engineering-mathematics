# Xử lý tín hiệu số cho máy quay

Một gia tốc kế gắn trên vỏ máy đo gia tốc theo mét trên giây bình phương. Một cảm biến tốc độ đo số vòng quay của trục trong một giây. Khi biên độ rung tăng, làm thế nào biết nguyên nhân có phải chỉ là thay đổi tốc độ trục? Ta theo dòng đo từ tín hiệu thời gian liên tục đến quyết định phân loại. Các ví dụ dùng dữ liệu mô phỏng được xây dựng cho môn học. [Bài thực hành xử lý tín hiệu](../../labs/en/08_digital_signal_processing.py) tái tạo các kết quả số.

## Bài 22. Lấy mẫu, chồng phổ và lượng tử hóa

### Thông tin nào còn lại sau khi lấy mẫu?

Gọi $x_a(t)$ là gia tốc trong thời gian liên tục và $T_s=1/f_s$ là khoảng cách thời gian giữa hai mẫu. Dãy ghi nhận là $x[n]=x_a(nT_s)$. Một dao động hình sin có tần số $f$ Hz trở thành dao động rời rạc có tần số góc $\omega=2\pi f/f_s$ radian trên mỗi mẫu. Với mọi số nguyên $m$,

$$
e^{j2\pi(f+mf_s)n/f_s}=e^{j2\pi fn/f_s}e^{j2\pi mn}=e^{j2\pi fn/f_s}.
$$

Vì vậy, vô số tần số liên tục khác nhau cho cùng một tần số rời rạc. Với tín hiệu cosin thực, tính chẵn còn đồng nhất $f$ với $-f$. Lấy mẫu cosin 56 Hz ở 64 Hz cho đúng cùng một dãy như lấy mẫu cosin 8 Hz nếu hai tín hiệu có cùng biên độ và pha ban đầu bằng không. Kể cả một bộ phân loại đã huấn luyện chính xác cũng không thể chỉ từ dãy đó suy ra dạng sóng nào trong hai dạng đã tạo ra nó. Một cảm biến tốc độ, một phép đo ở tần số lấy mẫu khác hoặc một mạch lọc tương tự phù hợp có thể bổ sung thông tin.

![Cả hai dạng sóng liên tục đi qua cùng các điểm mẫu rời rạc.](figures/sampling.png)

Định lý lấy mẫu lý tưởng cho phép khôi phục duy nhất một tín hiệu giới hạn băng khi phổ không có thành phần tại hoặc cao hơn $f_s/2$ và ta có đủ toàn bộ dãy mẫu cần thiết. Công thức khôi phục lý tưởng cộng các hàm sinc dịch theo thời gian. Để hiểu điều kiện về tốc độ, hãy xem phép lấy mẫu như phép nhân với một chuỗi xung Dirac. Trong miền tần số, phổ được lặp lại tại các vị trí cách nhau $f_s$. Nếu thành phần tần số cao nhất là $B$, các bản sao lân cận có miền phổ rời nhau khi $f_s>2B$. Trường hợp dấu bằng cần thận trọng. Chẳng hạn, $\sin(2\pi(f_s/2)n/f_s)=0$ tại mọi $n$. Trong thực tế, bộ lọc thông thấp cần một dải chuyển tiếp. Vì thế cần chọn đồng thời băng thông cảm biến, độ suy giảm của bộ lọc và tần số lấy mẫu.

### Chuỗi đo và đơn vị vật lý

Giả sử dải gia tốc của cảm biến là $[-8,8)$ m/s². Bộ lượng tử đều lý tưởng 12 bit có $2^{12}=4096$ mức. Bề rộng mỗi khoảng là $\Delta=16/4096=0.00390625$ m/s². Nếu lấy trung điểm để đại diện cho mỗi khoảng và tín hiệu không vượt dải, độ lớn sai số làm tròn không quá $\Delta/2$. Khi có cơ sở mô hình hóa sai số bằng phân phối đều trên $[-\Delta/2,\Delta/2]$, kỳ vọng sai số bằng không và phương sai bằng $\Delta^2/12$, tính bằng tích phân của $u^2/\Delta$ trên khoảng đó. Với tín hiệu tuần hoàn có biên độ rất nhỏ, sai số có thể phụ thuộc mạnh vào chính tín hiệu. Khi gia tốc đạt 10 m/s² và bị cắt ở giới hạn trên, chặn sai số nửa bước cũng mất hiệu lực.

Bộ lọc chống chồng phổ phải tính đến cả các thành phần ngoài dải mong muốn. Giả sử một dao động ngoài dải có biên độ đỉnh 0,4 m/s². Muốn giảm nó xuống dưới một bước lượng tử trước khi chuyển đổi, độ lớn đáp ứng tại tần số gây nhiễu phải nhỏ hơn $0.00390625/0.4=0.009766$, tương ứng khoảng $-40.2$ dB đối với biên độ. Đây là yêu cầu tại một tần số nhiễu cụ thể. Chỉ tiêu thiết kế đầy đủ còn phải nêu mức méo trong dải thông, độ suy giảm ở các tần số khác và biên dự phòng khi phổ nhiễu thay đổi.

### Bài tập có lời giải

1. **Hai tần số cho cùng mẫu.** Tín hiệu 190 Hz được lấy mẫu ở 256 Hz. Tần số dương biểu kiến bằng bao nhiêu? Kéo dài bản ghi có phân biệt được hai tần số không? **Lời giải.** Đại diện có dấu là $190-256=-66$ Hz, nên cosin thực xuất hiện tại 66 Hz. Bản ghi dài hơn làm các ô tần số Fourier sít hơn, nhưng hai tín hiệu ứng viên vẫn cho các giá trị mẫu giống nhau.
2. **Lấy mẫu khi trục tăng tốc.** Trục quay đạt 30 Hz và ta cần quan sát đến họa âm thứ năm. Tốc độ lấy mẫu 256 Hz có đủ không? **Lời giải.** Thành phần cần đo cao nhất là 150 Hz. Khi lấy mẫu ở 256 Hz, thành phần này gập về 106 Hz. Ngay cả một bộ lọc chống chồng phổ lý tưởng với ngưỡng 128 Hz cũng sẽ loại bỏ thành phần cần giữ. Hãy chọn tốc độ lớn hơn 300 Hz, quy định dải chuyển tiếp và mức suy giảm cho phép, rồi mới chọn bộ lọc tương tự.
3. **Đơn vị của sai số lượng tử.** Giữ nguyên bộ chuyển đổi và đổi dải đo sang $[-16,16)$. **Lời giải.** Bước lượng tử tăng gấp đôi thành 0,0078125 m/s². Theo mô hình sai số đều, độ lệch chuẩn tăng gấp đôi, phương sai tăng gấp bốn. Mở rộng dải đo làm tăng khả năng chịu quá tải đồng thời giảm độ phân giải.

## Bài 23. Tích chập, bộ lọc và độ trễ

### Từ đáp ứng xung đến công thức lọc

Mọi dãy hữu hạn đều viết được dưới dạng $x[n]=\sum_k x[k]\delta[n-k]$. Một hệ tuyến tính bất biến theo thời gian biến $\delta[n-k]$ thành $h[n-k]$. Từ nguyên lý chồng chất suy ra

$$
y[n]=\sum_k x[k]h[n-k]=\sum_k h[k]x[n-k].
$$

Với bộ lọc nhân quả có đáp ứng xung hữu hạn (FIR) dài $L$, tổng thứ hai chạy từ $k=0$ đến $L-1$. Nếu đầu vào dài $N$ được mở rộng bằng không, toàn bộ đầu ra dài $N+L-1$ mẫu. Khi chạy trực tuyến, mỗi mẫu mới tạo một đầu ra hiện tại và bộ lọc lưu $L-1$ mẫu đầu vào trước đó. Nếu chỉ báo cáo phần giữa hoặc $N$ mẫu đầu của kết quả, hình dạng quan sát được ở đầu và cuối một sự kiện sẽ thay đổi.

Xét $h=(1/4,1/2,1/4)$ và $x=(1,2,2)$. Tích chập đầy đủ là $(0.25,1,1.75,1.5,0.5)$. Tại $n=2$ ta có $(1/4)2+(1/2)2+(1/4)1=1.75$. Các hệ số có tổng bằng một nên một tín hiệu hằng đã qua giai đoạn quá độ sẽ giữ nguyên. Với nhiễu trắng trung bình bằng không và phương sai $\sigma^2$, phương sai đầu ra bằng $\sigma^2\sum h[k]^2=3\sigma^2/8$. Đẳng thức dựa vào việc các mẫu ở độ trễ khác nhau không tương quan. Với nhiễu trôi chậm, chính bộ lọc này có thể làm suy giảm rất ít.

### Đáp ứng tần số và ràng buộc thời gian thực

Hàm mũ phức là hàm riêng của phép tích chập. Thay $x[n]=e^{j\omega n}$ ta được $y[n]=H(e^{j\omega})e^{j\omega n}$, trong đó $H(e^{j\omega})=\sum_k h[k]e^{-j\omega k}$. Với bộ lọc ba hệ số trên,

$$
H(e^{j\omega})=e^{-j\omega}\left(\tfrac12+\tfrac12\cos\omega\right)
              =e^{-j\omega}\cos^2(\omega/2).
$$

Ở các tần số mà đáp ứng khác không, thừa số pha biểu diễn độ trễ một mẫu. Với $f_s=256$ Hz và $f=64$ Hz, hệ số khuếch đại biên độ là $1/2$ và độ trễ là $1/256$ s. Khi đối chiếu thời điểm phát hiện với xung của cảm biến tốc độ, hệ giám sát phải tính đến độ trễ này. Nếu tăng gấp đôi biên độ thành phần mong muốn để bù suy giảm, ta cũng tăng gấp đôi biên độ nhiễu trong cùng dải.

Xét tiếp bộ lọc đệ quy $y[n]=(1-a)x[n]+ay[n-1]$. Từ trạng thái ban đầu bằng không, đáp ứng xung là $(1-a)a^n$ với $n\ge0$. Nếu $0<a<1$, tổng các giá trị tuyệt đối của đáp ứng xung hội tụ, vì vậy mọi đầu vào bị chặn đều tạo đầu ra bị chặn. Với tín hiệu bậc thang đơn vị, $y[n]=1-a^{n+1}$. Khi $a=0.8$, mẫu đầu tiên đạt ngưỡng 90% thỏa $0.8^{n+1}\le0.1$, tức $n=10$. Cộng cấp số nhân cho phương sai nhiễu ở trạng thái xác lập bằng $\sigma^2(1-a)/(1+a)$ đối với đầu vào trắng. Giảm nhiễu mạnh hơn vì thế có thể làm tăng thời gian nhận biết một thay đổi có thực.

### Bài tập có lời giải

1. **Một xung hẹp.** Một xung đơn có độ cao 4 m/s² đi qua bộ lọc FIR nói trên. Những mẫu nào vượt ngưỡng 1,5 m/s²? **Lời giải.** Đầu ra tại các chỉ số $0,1,2$ lần lượt là $(1,2,1)$. Chỉ mẫu giữa, trễ một mẫu so với xung vào, vượt ngưỡng.
2. **Triệt tiêu một vạch phổ.** Với $f_s=256$ Hz, tần số đầu vào nào bị triệt tiêu? **Lời giải.** Thừa số cosin bình phương bằng không khi $\omega=\pi$ theo môđun $2\pi$, tương ứng 128 Hz. Gần 128 Hz, hệ số khuếch đại nhỏ nhưng nói chung vẫn khác không.
3. **Nhiễu hay độ trôi?** Với bộ lọc đệ quy bậc nhất và $a=0.8$, hãy so sánh tác động lên sai lệch hằng và nhiễu ngẫu nhiên độc lập. **Lời giải.** Hệ số khuếch đại xác lập đối với tín hiệu hằng bằng một. Phương sai nhiễu trắng được nhân với $0.2/1.8=1/9$. Hai kết quả này chưa mô tả được hiện tượng cắt ngọn hoặc độ lệch cảm biến đang thay đổi trong giai đoạn khởi động.

## Bài 24. Hệ số Fourier và thuật toán FFT

### Quy ước DFT, phép nghịch đảo và năng lượng

Với $N$ mẫu, ta dùng biến đổi Fourier rời rạc (DFT) thuận không chuẩn hóa và đặt hệ số $1/N$ ở biến đổi ngược:

$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N},\qquad
x[n]=\frac1N\sum_{k=0}^{N-1}X[k]e^{j2\pi kn/N}.
$$

Với số nguyên $r$, tổng $\sum_{n=0}^{N-1}e^{j2\pi rn/N}$ bằng $N$ khi $r$ chia hết cho $N$ và bằng không trong các trường hợp còn lại theo công thức tổng cấp số nhân. Thay biến đổi thuận vào biến đổi ngược sẽ triệt tiêu mọi số hạng chéo giữa các chỉ số tần số khác nhau. Tính trực giao đó cũng cho đẳng thức Parseval $\sum_n|x[n]|^2=N^{-1}\sum_k|X[k]|^2$. Dạng cụ thể của cả hai công thức phụ thuộc quy ước chuẩn hóa.

Với $x=(1,2,0,-1)$, $N=4$, kết quả là $X=(2,1-3j,0,1+3j)$. Cụ thể, $X[1]=1+2(-j)+0(-1)+(-1)j=1-3j$. Năng lượng miền thời gian bằng $1+4+0+1=6$, còn năng lượng tính từ phổ là $(4+10+0+10)/4=6$. Cặp hệ số liên hợp xuất hiện do tín hiệu đầu vào có giá trị thực. Đồ thị biên độ chỉ thể hiện môđun và làm mất thông tin về thời điểm chứa trong pha. Dịch vòng theo thời gian làm thay đổi từng pha một lượng tuyến tính đã biết theo tần số nhưng vẫn giữ nguyên mọi môđun.

### Vì sao biến đổi nhanh tiết kiệm phép tính?

Với $N$ chẵn, tách các mẫu có chỉ số chẵn và lẻ. Gọi hai DFT độ dài $N/2$ tương ứng là $E$ và $O$; đặt $W_N=e^{-2\pi j/N}$. Hai phương trình ghép, thường gọi là phép tính cánh bướm, là

$$
X[k]=E[k]+W_N^k O[k],\qquad X[k+N/2]=E[k]-W_N^kO[k].
$$

Sự đổi dấu xuất phát từ $W_N^{N/2}=-1$. Hai đầu ra dùng chung một tích. Nếu $N$ là lũy thừa của hai, có $\log_2N$ tầng, mỗi tầng có $N/2$ phép cánh bướm. Với $N=256$, ta cần 1.024 phép cánh bướm, trong khi công thức trực tiếp có 65.536 số hạng. Hai con số đếm các thao tác khác nhau, nên tỉ số giữa chúng chưa cho biết máy sẽ chạy nhanh hơn bao nhiêu. Cách bố trí bộ nhớ, phép toán số phức và chi phí tính hay dùng lại các thừa số xoay đều ảnh hưởng thời gian chạy. Chương trình thực hành cài đặt cả hai cách và so sánh với phép tính tổng trực tiếp trên một bản ghi ngắn.

DFT biểu diễn một chu kỳ của dãy mở rộng tuần hoàn. Nhân $X[k]H[k]$ rồi biến đổi ngược thực hiện tích chập vòng. Để thu được tích chập tuyến tính của hai dãy hữu hạn dài $N$ và $L$, cần đệm không cho cả hai đến ít nhất $N+L-1$ mẫu trước khi biến đổi. Với $x=(1,2,2)$ và bộ lọc FIR ở trên, biến đổi bốn điểm cộng vòng mẫu cuối 0,5 vào mẫu đầu, biến 0,25 thành 0,75. Đệm đến tám điểm trong FFT cơ số hai cho đủ chỗ. Ba mẫu cuối bằng không trong giới hạn sai số làm tròn.

### Bài tập có lời giải

1. **Cosin nằm đúng tâm ô tần số.** Cho $x[n]=2\cos(2\pi 3n/16)$ với $0\le n<16$. **Lời giải.** Chỉ $X[3]=16$ và $X[13]=16$ khác không. Biên độ đỉnh của phổ một phía là $2|X[3]|/16=2$. Ô thành phần một chiều (DC) và ô Nyquist khi $N$ chẵn không có ô liên hợp riêng, nên không nhân đôi.
2. **Đơn vị vật lý.** Khi lấy 256 mẫu/s với 128 mẫu mỗi bản ghi, ô 3 và ô 125 tương ứng tần số nào? **Lời giải.** Khoảng cách giữa hai ô là 2 Hz. Theo quy ước tần số có dấu, ô 3 tương ứng $+6$ Hz còn ô 125 tương ứng $-6$ Hz. Thời lượng dùng để lập lưới DFT là $128/256=0.5$ s.
3. **Dịch theo thời gian.** Làm trễ một mẫu đối với tín hiệu tuần hoàn chu kỳ bốn mẫu. Hệ số $X[1]=1-3j$ thay đổi thế nào? **Lời giải.** Nhân với $e^{-j2\pi/4}=-j$. Giá trị mới là $-3-j$ và vẫn có môđun $\sqrt{10}$.

## Bài 25. Rò rỉ phổ, hàm cửa sổ và thiết kế đặc trưng

### Khi tần số tín hiệu nằm giữa hai ô phổ

Với $f_s=64$ Hz, bản ghi 64 mẫu có lưới tần số cách nhau 1 Hz. Dao động hình sin 10 Hz hoàn thành đúng mười chu kỳ, vì vậy chỉ có hình chiếu khác không lên hai hàm mũ phức tương ứng. Với dao động 10,5 Hz, bản ghi bị cắt bởi cửa sổ chữ nhật có bước nhảy khi mở rộng tuần hoàn. Tổng cấp số nhân tại một tần số ngoài lưới lúc này thường khác không tại nhiều ô phổ. Với một hàm mũ phức lệch $\delta$ radian trên mỗi mẫu so với tần số đang xét, độ lớn của tổng bằng $|\sin(N\delta/2)/\sin(\delta/2)|$, có giới hạn bằng $N$ khi độ lệch tiến về không. Đáp ứng này có một búp chính và các búp phụ.

Một cửa sổ giảm dần biên độ ở hai đầu sẽ làm yếu ảnh hưởng của biên bản ghi. Trong phân tích phổ, cửa sổ Hann tuần hoàn là $w[n]=(1-\cos(2\pi n/N))/2$. Với một dao động hình sin thực tách biệt rõ khỏi các thành phần khác, biên độ đỉnh ở các ô tần số bên trong được ước lượng bằng $2|\sum_n w[n]x[n]e^{-j2\pi kn/N}|/\sum_n w[n]$. Mẫu số bù cho hệ số khuếch đại kết hợp của cửa sổ. Phép hiệu chỉnh này vẫn để lại sai số khi tần số lệch ô và không bảo đảm phân giải hai đỉnh gần nhau. Để ước lượng mật độ phổ công suất (PSD), phải dùng cách chuẩn hóa khác.

![Ước lượng biên độ một phía của cùng một dao động có tần số nằm giữa hai ô phổ.](figures/leakage.png)

Với cosin 10,5 Hz có biên độ đơn vị và pha ban đầu bằng không, chương trình thực hành cho các giá trị sau.

| Tần số ô phổ (Hz) | Cửa sổ chữ nhật | Cửa sổ Hann tuần hoàn |
|---:|---:|---:|
| 9 | 0.20324 | 0.16973 |
| 10 | 0.62738 | 0.84886 |
| 11 | 0.64610 | 0.84880 |
| 13 | 0.13722 | 0.02427 |
| 16 | 0.06835 | 0.00199 |

Ở 16 Hz, cửa sổ chữ nhật cho biên độ biểu kiến gần 0,07 dù đầu vào không có dao động 16 Hz. Bộ phát hiện một đặc trưng nhỏ lân cận vì thế có thể phản ứng với búp phụ của thành phần khác. Cửa sổ Hann làm giảm các búp phụ ở xa, đổi lại búp chính rộng hơn. Đệm không lấy các mẫu sít hơn của cùng phổ đã nhân cửa sổ. Đồ thị nhờ đó mượt hơn và phép nội suy vị trí đỉnh có thể tốt hơn, nhưng hai thành phần vốn chưa được phân giải vẫn có thể nhập thành một đỉnh.

### Hai cách đo rung động khác nhau

Gia tốc hiệu dụng đo mức năng lượng chung trên bản ghi theo công thức $\mathrm{RMS}(x)=\sqrt{\sum_n x[n]^2/N}$. Chọn một ô hoặc một dải tần nhằm tách riêng một phần năng lượng đó. Với giản đồ chu kỳ hai phía theo tần số vật lý sau khi nhân cửa sổ, dùng $P[k]=|\sum_n w[n]x[n]e^{-j2\pi kn/N}|^2/(f_s\sum_n w[n]^2)$. Đơn vị ở đây là $(\mathrm{m/s}^2)^2/\mathrm{Hz}$. Theo Parseval, tổng $P[k]\Delta f$ trên tất cả các ô bằng trung bình bình phương có trọng số $\sum w[n]^2x[n]^2/\sum w[n]^2$. Với PSD một phía, nhân đôi các ô tần số dương ở bên trong và chỉ đếm ô DC cùng ô Nyquist một lần. Ước lượng phổ của quá trình ngẫu nhiên dao động giữa các bản ghi. Lấy trung bình các giản đồ chu kỳ của nhiều đoạn có thể làm giảm độ biến thiên, đổi lại lưới tần số thưa hơn vì mỗi đoạn ngắn hơn. Các đoạn chồng lấn nhiều sẽ dùng chung nhiều quan sát.

Xét $x[n]=3+2\cos(2\pi 5n/64)$ trên 64 mẫu. Giá trị trung bình là 3, còn cosin đóng góp công suất $2^2/2=2$. Giá trị hiệu dụng của cả tín hiệu là $\sqrt{11}$, trong khi giá trị hiệu dụng sau khi trừ trung bình mẫu chỉ bằng $\sqrt{2}$. Nếu muốn đo dao động cơ học trên nền lệch một chiều, kỹ sư cần nói rõ đại lượng nào được đưa vào bảng đặc trưng. Dùng cả các lượt chạy tương lai để tính trung bình rồi trừ đi sẽ làm quy trình đánh giá khác quy trình triển khai trực tuyến.

### Bài tập có lời giải

1. **Thời lượng và bước lưới.** Một bản ghi dài 512 mẫu lấy ở 256 Hz và một bản ghi dài 256 mẫu cũng lấy ở 256 Hz rồi đệm không đều dùng DFT 512 điểm. So sánh hai trường hợp. **Lời giải.** Cả hai có lưới đầu ra cách nhau 0,5 Hz. Bản ghi thứ nhất quan sát hai giây tín hiệu. Bản thứ hai quan sát một giây rồi nội suy phổ của bản ghi đó. Với cùng loại cửa sổ, bản thứ nhất cho búp chính hẹp hơn khi đo theo Hz.
2. **Lỗi chuẩn hóa biên độ.** Cosin 10 Hz biên độ đơn vị nằm đúng ô trong bản ghi 64 mẫu ở 64 Hz. Tổng các hệ số cửa sổ Hann tuần hoàn là 32 và môđun thô của hệ số tần số dương là 16. **Lời giải.** Biên độ đã hiệu chỉnh bằng $2(16)/32=1$. Nếu dùng mẫu số 64, kết quả chỉ bằng 0,5, sai lệch khoảng $-6.02$ dB.
3. **So sánh hai đồ thị nào?** Hai nhóm báo cáo đặc trưng trong dải, một nhóm dùng m/s², nhóm kia dùng $(\mathrm{m/s}^2)^2/\mathrm{Hz}$. Có dùng chung một trị số ngưỡng được không? **Lời giải.** Hai đặc trưng khác đơn vị. Lấy tích phân PSD trên dải cho giá trị trung bình bình phương, rồi lấy căn bậc hai sẽ cho giá trị hiệu dụng trong dải. Biên độ đỉnh bằng $\sqrt{2}$ lần giá trị hiệu dụng chỉ với dao động hình sin thuần túy được đo theo quy ước phù hợp.

## Bài 26. Phân loại rung động theo lượt chạy khi tốc độ trục thay đổi

### Từ đại lượng vật lý đến đặc trưng học máy

Trong máy quay, dao động bậc $q$ thực hiện $q$ chu kỳ trong mỗi vòng quay của trục. Nếu tốc độ trục $f_r$ gần như hằng trong một bản ghi thì tần số của dao động ấy là $qf_r$. Một hiện tượng lặp hai lần mỗi vòng xuất hiện ở 32 Hz khi trục quay 16 vòng/s và ở 48 Hz khi trục quay 24 vòng/s. Bộ phân loại luôn quan sát 32 Hz ngầm giả thiết tốc độ cố định. Khi tốc độ thay đổi ngay trong một bản ghi, dùng tốc độ trung bình có thể làm nhòe thành phần theo bậc quay. Lấy mẫu lại theo góc dựa vào tín hiệu tốc độ phân giải theo thời gian là một phương án, song phải tính thêm sai số nội suy và sai số thời điểm đo.

Thí nghiệm mô phỏng tạo một bản ghi 256 mẫu cho mỗi lượt chạy ở $f_s=256$ Hz. Biên độ có đơn vị m/s². Mỗi bản ghi gồm thành phần cơ bản có biên độ đỉnh phân phối đều trên $[0.65,1.25]$, thành phần bậc hai, các pha ban đầu ngẫu nhiên độc lập và nhiễu Gauss độc lập theo mẫu với độ lệch chuẩn 0,09. Biên độ bậc hai phân phối đều trên $[0.12,0.38]$ cho lớp 0 và trên $[0.32,0.68]$ cho lớp 1. Hai khoảng được cố ý cho chồng lấn nên mô hình có thể phân loại sai. Nhãn chỉ nhận diện chế độ mô phỏng. Nếu gán nhãn hỏng hóc cho máy thật, cần bằng chứng xác nhận độc lập.

Với mỗi lượt chạy, ta trích một trong hai đặc trưng: (a) biên độ có hiệu chỉnh cửa sổ Hann tại 32 Hz hoặc (b) biên độ tính cùng cách tại $2f_r$. Dùng quy tắc $\hat y=1$ nếu đặc trưng lớn hơn hoặc bằng $\tau$. Chọn ngưỡng để tối thiểu hóa số lượt phân loại sai khi huấn luyện. Vì sao chỉ cần thử trung điểm giữa hai điểm số phân biệt kề nhau sau khi sắp xếp, cùng các ngưỡng xếp toàn bộ lượt vào một lớp? Giữa hai giá trị liên tiếp, vectơ dự báo nhị phân giữ nguyên. Do đó chỉ cần so sánh hữu hạn trường hợp để giải chính xác bài toán tối ưu một chiều. Trong số học hữu hạn, trung điểm đôi khi bị làm tròn xuống đầu mút dưới. Vì quy tắc dùng dấu lớn hơn hoặc bằng, khi đó chương trình chọn đầu mút trên để giữ đúng phép phân tách mong muốn. Nếu nhiều ngưỡng cho cùng tổn thất huấn luyện, chương trình lấy ứng viên nhỏ nhất. Quy tắc dự đoán và cách xử lý đồng hạng được cố định trước khi đánh giá các lượt dành riêng cho kiểm thử.

### Kết quả và diễn giải

Bốn mươi lượt mô phỏng độc lập đầu tiên có tốc độ trục 16 Hz, mỗi lớp 20 lượt. Ba mươi hai lượt tiếp theo có tốc độ 20 hoặc 24 Hz, cân bằng hai lớp ở từng tốc độ. Mỗi lượt có một hạt giống sinh số ngẫu nhiên riêng để có thể tái lập kết quả. Khi huấn luyện, hai đặc trưng trùng nhau nên đều thu được ngưỡng xấp xỉ 0,350697 m/s². Sự khác biệt xuất hiện trên tập kiểm thử.

| Đặc trưng | Tập dữ liệu | Âm tính đúng | Dương tính giả | Âm tính giả | Dương tính đúng |
|---|---|---:|---:|---:|---:|
| Cố định 32 Hz | Huấn luyện | 18 | 2 | 0 | 20 |
| Bậc quay 2 | Huấn luyện | 18 | 2 | 0 | 20 |
| Cố định 32 Hz | Kiểm thử | 16 | 0 | 16 | 0 |
| Bậc quay 2 | Kiểm thử | 14 | 2 | 1 | 15 |

Đặc trưng ô tần số cố định bỏ sót toàn bộ lượt kiểm thử dương tính. Độ chính xác chung $16/32=50\%$ che khuất độ nhạy bằng không. Đặc trưng theo bậc quay cho độ nhạy $15/16$, độ đặc hiệu $14/16$ và độ chính xác chung $29/32$. Đây là số liệu quan sát của một thí nghiệm có chủ đích. Ta biết cả cơ chế tạo thành phần bậc hai lẫn cách thay đổi tốc độ trên tập kiểm thử. Nhờ phép đo tốc độ, kỹ sư có thể kiểm tra giả thiết vật lý đứng sau việc chọn đặc trưng.

![Điểm số của các lượt huấn luyện và kiểm thử khi tốc độ trục thay đổi.](figures/order-scores.png)

Nếu bỏ sót một lượt dương tính tốn năm đơn vị và kiểm tra không cần thiết tốn một đơn vị, tổn thất kiểm thử của hai đặc trưng lần lượt là $5(16)=80$ và $5(1)+2=7$. Ngưỡng ở trên đã tối thiểu hóa số lỗi huấn luyện không trọng số. Để điều chỉnh theo chi phí bất đối xứng, hãy thay đổi hàm mục tiêu huấn luyện hoặc dùng một tập phát triển độc lập, sau đó thu thập một tập kiểm thử khác cho lựa chọn đã điều chỉnh. Nếu tìm ngưỡng có lợi nhất ngay trên tập kiểm thử nhỏ này, tỉ lệ sai sẽ đánh giá quá lạc quan quy trình điều chỉnh.

### Bài thực hành và bài tập mở rộng có lời giải

1. **Tái lập phép so sánh.** Chạy chương trình thực hành, ghi lại ngưỡng rồi tính giá trị dự báo dương của đặc trưng theo bậc quay. **Lời giải.** Trong 17 lượt được dự báo dương có 15 lượt đúng, nên giá trị dự báo dương bằng $15/17=88.2\%$. Trong 32 lượt kiểm thử, có đúng 16 lượt dương tính theo thiết kế. Nếu tỉ lệ dương tính trong quần thể triển khai thay đổi, giá trị dự báo dương có thể thay đổi dù độ nhạy và độ đặc hiệu giữ nguyên.
2. **Thế nào là một trường hợp kiểm thử độc lập?** Một nhà phân tích chia mỗi bản ghi trong 72 lượt thành 20 cửa sổ chồng lấn rồi phân bổ ngẫu nhiên các cửa sổ vào tập huấn luyện và kiểm thử. **Lời giải.** Các cửa sổ của cùng lượt dùng chung tốc độ, pha, biên độ của từng thành phần và đôi khi cả mẫu thô. Hãy chia tập theo lượt chạy trước khi cắt cửa sổ. Nếu đích triển khai là một máy mới và dữ liệu cho phép, hãy dành nguyên máy cho kiểm thử, đồng thời báo cáo số máy và số lượt đóng góp.
3. **Thử bỏ một nguồn thông tin.** Khi tính đặc trưng theo bậc cho mỗi lượt kiểm thử, thay số đo của cảm biến tốc độ bằng hằng số 16 Hz. Dự đoán kết quả mới. **Lời giải.** Đặc trưng lúc này luôn được tính tại $2(16)=32$ Hz. Vì đặc trưng và ngưỡng ở tập huấn luyện vốn đã giống hệ thống dùng ô cố định, tất cả các nhãn dự đoán cũng sẽ trùng với hệ thống đó. Thí nghiệm chỉ ra phép đo nào đã giúp khái quát hóa trong ví dụ này.
4. **Từ điểm phân loại đến quyết định kiểm tra.** Giả sử mọi lượt có điểm cao đều cần xem xét và một ca chỉ đủ thời gian kiểm tra tám lượt. **Lời giải.** Ngưỡng trên gắn cờ 17 trong số 32 lượt kiểm thử. Nếu chúng thuộc cùng một ca, số lượt cần xem xét vượt năng lực chín lượt. Muốn lựa chọn lượt nào để kiểm tra, ta cần quy tắc phân bổ nguồn lực, mô hình tổn thất và quy trình đánh giá. Bài tập tổng hợp phát triển một bài toán tối ưu nhỏ có thể giải chính xác cho quyết định này.

### Tài liệu đọc thêm

Học phần *Signals and Systems* (6.003) của MIT OpenCourseWare trình bày hệ thống thời gian liên tục và rời rạc, lấy mẫu và các biểu diễn Fourier. Chương 8 và 9 của *The Scientist and Engineer's Guide to Digital Signal Processing* do Steven W. Smith biên soạn minh họa thêm biến đổi Fourier rời rạc và các ứng dụng. [Học phần MIT](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/) · [Ứng dụng DFT](https://www.dspguide.com/ch9.htm)

### Từ ô tần số đến quyết định kiểm tra

Đặc trưng 32 Hz ở đây trở thành một đại lượng quan sát trong ví dụ thứ hai về máy dệt. Một phép đọc đầu ra có thể bảo toàn chính xác biên độ đó ngay cả khi một đặc trưng khác đã biến mất. Hãy lần theo cách ba cờ nhị phân giống nhau vẫn có thể dẫn đến những quyết định kiểm tra khác nhau khi dùng chung một ngân sách thời gian. [Giải bài toán kiểm tra trên dây chuyền dệt](13-hclm-decision-lab.md)
