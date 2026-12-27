# Từ tín hiệu rung đến quyết định kiểm tra có thể kiểm chứng

Ba lượt dệt A, B và C kết thúc cùng lúc. Trong khoảng nghỉ sản xuất mười hai phút, kỹ thuật viên có thể kiểm tra vải của một số lượt. Mỗi lượt có một đoạn ghi gia tốc rung. Khi nào xưởng có đủ căn cứ đưa quy tắc phân bổ thời gian kiểm tra vào sử dụng? Ta sẽ trả lời hai câu hỏi bằng cùng một mô hình. Hôm nay nên kiểm tra lượt nào? Nếu áp dụng lâu dài, trong số những lượt thực sự có vết hằn trên vải, bao nhiêu phần sẽ bị bỏ qua ở từng chế độ tốc độ?

Đây là tình huống của bản biên tập năm 2026. Tín hiệu, xác suất, chi phí và số liệu kiểm chứng đều là giả lập. Điểm liên hệ với Human-Centered Learning Mechanics (HCLM) của Kim Phuc Tran là sự phân biệt giữa đại lượng đầu ra có thể quan sát, can thiệp được phép và kết quả cần bảo vệ. Bản tiền công bố HCLM nghiên cứu việc thay đổi tham số học dưới các ràng buộc về nhiệm vụ và rủi ro. Trong bài toán dệt, can thiệp là việc phân bổ thời gian cho kỹ thuật viên. Phân tích Fourier, công thức Bayes, tối ưu rời rạc và suy luận nhị thức cung cấp công cụ để giải bài toán cụ thể này. [Tran, HCLM, bản 4 (2026)](https://arxiv.org/abs/2605.22940v4).

## Đo một đại lượng có thể tái lập

Gia tốc kế thu $N=16$ mẫu ở tần số $f_s=128$ Hz. Hai vạch tần số liền kề của phép biến đổi Fourier rời rạc (DFT) cách nhau $f_s/N=8$ Hz. Với chỉ số mẫu $n=0,\ldots,15$, mô hình gia tốc, tính bằng mét trên giây bình phương, là

$$
x[n]=2+1.2\cos(2\pi\,2n/16)+a\cos(2\pi\,4n/16+\phi).
$$

Số hạng thứ nhất là độ lệch hằng. Số hạng thứ hai dao động ở 16 Hz. Số hạng thứ ba dao động ở 32 Hz với biên độ $a$ và pha ban đầu $\phi$. Tại vạch tần số dương $k$ nằm giữa tần số không và tần số Nyquist, biên độ phổ một phía được xác định bởi

$$
a_k=\frac{2}{N}\left|\sum_{n=0}^{N-1}x[n]\exp(-2\pi\mathrm{i}kn/N)\right|.
$$

Ở đây $\mathrm{i}^2=-1$ và hai dấu gạch đứng chỉ môđun của số phức. Tại $k=4$, thành phần hằng và dao động 16 Hz đều có đóng góp bằng không. Thật vậy, tổng các số mũ phức ứng với một tần số nguyên khác không theo môđun $N$ là tổng cấp số nhân có công bội khác một, nhưng lũy thừa bậc $N$ của công bội bằng một. Khai triển cosin 32 Hz thành hai số mũ rồi giữ thành phần ở vạch 4 cho kết quả $Na\exp(\mathrm{i}\phi)/2$. Lấy môđun và nhân với $2/N$ cho ta đúng $a$. Dịch pha có thể làm đỉnh sóng dịch chuyển trên trục thời gian trong khi biên độ tính được vẫn giữ nguyên.

Với A, B và C, lần lượt chọn $(a,\phi)$ bằng $(0.80,0)$, $(0.90,\pi/4)$ và $(0.75,-\pi/3)$. Ấn định quy tắc giám sát $E=1$ khi $a_4\geq0.60$ và $E=0$ trong trường hợp còn lại. Cả ba lượt đều phát tín hiệu cảnh báo. Trong **giám sát quá trình bằng thống kê** (statistical process monitoring, SPM), đây là quy tắc dùng một ngưỡng cho từng cửa sổ đo. Trong **kiểm soát quá trình bằng thống kê** (statistical process control, SPC), còn phải quy định cách điều tra nguyên nhân hoặc can thiệp sau cảnh báo. Muốn diễn giải ngưỡng này như một giới hạn kiểm soát ở xưởng thật, cần khảo sát quá trình ở trạng thái kiểm soát tại từng chế độ tốc độ. Trong bài tập, đặc tính hoạt động của ngưỡng được cho trực tiếp.

Phép đo này có một giới hạn vật lý. Hãy lấy mẫu một dao động cosin 96 Hz ở 128 Hz. Với pha ban đầu bằng không, các mẫu trùng với các mẫu của cosin 32 Hz vì $96=128-32$. Do đó, nếu muốn gán vạch 4 cho một dải tần vật lý, hệ thống đo phải có khâu lọc tương tự thích hợp trước khi lấy mẫu. Tăng số chữ số sau dấu thập phân khi tính DFT vẫn cho hai dãy mẫu giống hệt nhau.

## Đại lượng nào thay đổi khi nén biểu diễn?

Xét riêng một tập dữ liệu dùng để khảo sát đầu ra. Hai đặc trưng 16 Hz và 32 Hz đã được trừ trung bình và chuẩn hóa, tạo thành vectơ $z=(u,v)$ có ma trận hiệp phương sai đơn vị. Trong tập khảo sát, biên độ ở cả hai tần số đều có biến thiên. Đầu ra dùng làm điểm giám sát chỉ đọc tọa độ thứ hai $v$, với ngưỡng đã đổi sang cùng đơn vị chuẩn hóa. Xét phép đổi biểu diễn $T_\lambda z=(\lambda u,v)$, $0\leq\lambda\leq1$. Với mọi đầu vào, điểm đầu ra vẫn là $v$. Tuy nhiên, khi mức nhiễu tham chiếu bằng một và $I_2$ là ma trận đơn vị cấp hai, phiếm hàm sau có thể thay đổi:

$$
J(\lambda)=\tfrac12\log\det\bigl(I_2+\operatorname{Cov}(T_\lambda z)\bigr)
           =\tfrac12\log\bigl(2(1+\lambda^2)\bigr).
$$

Ký hiệu $\log$ chỉ logarit tự nhiên. Theo ký hiệu của [chương trước](12-hclm-mathematical-foundations.md), $J=pH_1=2H_1$ vì biểu diễn có $p=2$ tọa độ. Giá trị $J$ tính bằng tổng số nat cho cả hai tọa độ, còn $H_1$ tính bằng nat trên mỗi tọa độ. Khi nén hoàn toàn tọa độ thứ nhất, $J$ giảm từ $0.69315$ xuống $0.34657$ nat. Công thức trên có được bằng cách nhân hai phần tử đường chéo của ma trận. Trên cùng dữ liệu đầu vào, điểm giám sát, tín hiệu cảnh báo, quy tắc phân bổ ở phần kế tiếp và tập lượt dệt được kiểm tra đều giữ nguyên. Ta vừa xây dựng một ví dụ hữu hạn chiều về nén biểu diễn mà vẫn bảo toàn dự báo. Ở đây $J$ tóm tắt thông tin từ ma trận hiệp phương sai. Để diễn giải nó như lượng thông tin tương hỗ, cần xác định kênh xác suất và giả thiết về phân phối. Nếu sau này ta dùng một đầu ra có đọc cả $u$, hướng đã loại bỏ có thể trở nên quan sát được. Mỗi phát biểu về tính quan sát được phải đi cùng đầu ra đang xét.

## Cập nhật xác suất có vết hằn theo chế độ vận hành

Gọi $Y=1$ khi kiểm tra đối chứng độc lập xác nhận vải có vết hằn, và $g$ là chế độ tốc độ. Các đầu vào của mô hình gồm xác suất tiên nghiệm $p_g=P(Y=1\mid g)$, độ nhạy $s_g=P(E=1\mid Y=1,g)$ và xác suất báo động giả $f_g=P(E=1\mid Y=0,g)$. Khi đã biết chế độ của từng lượt, ba cặp $(Y,E)$ được giả thiết độc lập với nhau. Kiểm tra một lượt tốn một đơn vị chi phí, phát hiện và cho phép xử lý mọi vết hằn của lượt đó. Tổn thất do vết hằn sót lại được cộng qua các lượt.

| Lượt | Chế độ | Tiên nghiệm $p_g$ | Độ nhạy $s_g$ | Báo động giả $f_g$ | Tổn thất nếu bỏ sót | Phút kiểm tra |
|---|---|---:|---:|---:|---:|---:|
| A | Chuẩn | 0.10 | 0.80 | 0.10 | 17 | 7 |
| B | Nhanh | 0.20 | 0.75 | 0.25 | 14 | 6 |
| C | Nhanh | 0.20 | 0.75 | 0.25 | 14 | 6 |

Theo công thức xác suất toàn phần, xác suất có cảnh báo là $h_g=p_gs_g+(1-p_g)f_g$. Giá trị này bằng $0.17$ ở tốc độ chuẩn và $0.35$ ở tốc độ nhanh. Từ công thức Bayes, xác suất hậu nghiệm có vết hằn là

$$
q_g(1)=\frac{p_gs_g}{h_g},\qquad q_g(0)=\frac{p_g(1-s_g)}{1-h_g}.
$$

Khi có và khi không có cảnh báo, ta lần lượt thu được $8/17$ và $2/83$ cho lượt A, $3/7$ và $1/13$ cho lượt B hoặc C. Ở tốc độ chuẩn, xác suất cảnh báo đối với một lượt có vải đạt yêu cầu là $0.10$. Trong số những lượt đã phát cảnh báo ở tốc độ này, xác suất vải đạt yêu cầu lại bằng $1-8/17=9/17$. Đại lượng thứ nhất lấy điều kiện theo tình trạng vải, đại lượng thứ hai lấy điều kiện theo tín hiệu đo. Đổi nhầm mẫu số sẽ làm sai giá trị kinh tế của việc kiểm tra.

## Hôm nay nên kiểm tra những lượt nào?

Với lượt $i$, ký hiệu $L_i$ là tổn thất nếu vết hằn không được xử lý, $t_i$ là thời gian cần để kiểm tra, $d_i$ là biến quyết định nhị phân, bằng một khi kiểm tra. Sau khi quan sát đủ các cảnh báo, gọi $q_i$ là xác suất hậu nghiệm cho lượt $i$. Chi phí kỳ vọng của lượt này bằng $d_i+(1-d_i)L_iq_i$. Lấy tổng qua ba lượt, bài toán của người phân công trong mười hai phút tương đương với cực đại hóa lợi ích ròng

$$
\sum_{i\in\{A,B,C\}}d_i(L_i q_i-1),
\qquad \sum_i t_i d_i\leq12,\qquad d_i\in\{0,1\}.
$$

Với ba cảnh báo của hôm nay, lợi ích ròng lần lượt bằng 7, 5 và 5. Các phương án khả thi gồm bỏ qua cả ba, kiểm tra riêng A, riêng B, riêng C, hoặc kiểm tra cả B và C. Phương án cuối cho lợi ích lớn nhất bằng 10. Trước khi kiểm tra, tổng tổn thất kỳ vọng là $8+6+6=20$ đơn vị. Kiểm tra B và C tốn hai đơn vị, còn tám đơn vị tổn thất kỳ vọng ở A, tổng cộng bằng mười. Nếu xếp theo lợi ích trên mỗi phút thì A đứng đầu vì $7/7>5/6$. Chọn A trước chỉ còn năm phút, không đủ kiểm tra lượt thứ hai.

Để đánh giá quy tắc, phải xác định phương án cho cả tám tổ hợp cảnh báo. Khi A không có cảnh báo, lợi ích ròng của A là $17(2/83)-1=-49/83$. Trong khi đó, một lượt nhanh không có cảnh báo vẫn có lợi ích dương $14/13-1=1/13$. Khi ấy nên chọn B và C. Khi A có cảnh báo, lợi ích của A bằng bảy. Kiểm tra cả hai lượt nhanh cho lợi ích mười nếu cả hai cùng có cảnh báo, và nhiều nhất là $5+1/13$ trong các trường hợp còn lại. Vậy chỉ chọn A khi A có cảnh báo và ít nhất một trong hai lượt nhanh không có cảnh báo. Mọi trường hợp khác đều chọn cả B và C. Ràng buộc thời gian khiến ba quyết định phụ thuộc lẫn nhau dù ba phép đo độc lập theo mô hình.

## Xác định rủi ro cần khống chế ở từng chế độ

Xét một lượt dệt có vết hằn, gọi là lượt đang xét, cùng với hai lượt còn lại được lấy theo phân phối thông thường trong cùng đợt phân công. Đặt $R_g$ là xác suất không kiểm tra lượt đang xét, với điều kiện lượt ấy có vết hằn và thuộc chế độ $g$. Dưới chính sách mười hai phút, B và C đóng vai trò đối xứng, nên có thể dùng B để đại diện cho lượt nhanh. Việc chủ động lấy mẫu những lượt có vết hằn phục vụ ước lượng xác suất bỏ sót có điều kiện. Muốn ước lượng tần suất xuất hiện vết hằn trong toàn xưởng còn cần một thiết kế lấy mẫu khác.

Một lượt A có vết hằn sẽ bị bỏ qua khi nó không phát cảnh báo, hoặc khi nó phát cảnh báo nhưng cả hai lượt nhanh cũng đồng thời phát cảnh báo. Dùng giả thiết độc lập và xác suất cảnh báo biên của hai lượt nhanh, ta được

$$
R_{\mathrm{chuẩn}}=(1-0.80)+0.80(0.35)^2=0.298.
$$

Một lượt B có vết hằn bị bỏ qua đúng khi kỹ thuật viên được phân công kiểm tra A. Xác suất cảnh báo biên của A bằng $0.17$. Với điều kiện B có vết hằn, xác suất cả B và C phát cảnh báo bằng $0.75\times0.35$. Do đó

$$
R_{\mathrm{nhanh}}=0.17(1-0.75\times0.35)=0.125375.
$$

Giá trị $0.298$ lớn hơn xác suất $0.20$ mà thiết bị không cảnh báo khi một lượt ở tốc độ chuẩn thực sự có vết hằn. A có thể đã phát đúng cảnh báo mà vẫn mất suất kiểm tra. Như vậy, việc phân bổ nguồn lực sinh thêm một nguyên nhân bỏ sót ở khâu ra quyết định. Gộp hai chế độ vào một trung bình có thể che khuất hiệu ứng này. Tại xưởng thật, các xác suất đầu vào cần được ước lượng. Nếu các lượt chịu chung tác động của một điều kiện sản xuất, phải xem xét phân phối đồng thời thay cho tích các xác suất biên.

## Dữ liệu kiểm chứng mới có đủ căn cứ triển khai?

Trước khi xem dữ liệu kiểm chứng, ấn định toàn bộ quy tắc, ngân sách thời gian, mức rủi ro tối đa $0.36$ ở tốc độ chuẩn và $0.15$ ở tốc độ nhanh. Bài thực hành tạo 240 đợt phân công độc lập có A mang vết hằn và 160 đợt có B mang vết hằn. Trong mỗi đợt, hai lượt đi cùng tuân theo phân phối thông thường. Chương trình sinh trực tiếp tín hiệu cảnh báo từ các xác suất đã nêu. Với quy tắc đang xét, kết quả tương đương với việc sinh các đoạn rung có biên độ nằm trên hoặc dưới ngưỡng phổ. Mỗi đợt cung cấp một kết quả nhị phân. Việc cố định hạt giống của bộ sinh số giả ngẫu nhiên cho phép người học lặp lại phép tính.

Giả sử có $k$ lần bỏ sót trong $n$ đợt độc lập có chung xác suất bỏ sót $r$. Gọi $U$ là cận trên tin cậy nhị thức chính xác một phía. Chia đều xác suất sai số tổng cộng 0.05 cho hai chế độ. Với $k<n$, $U$ là nghiệm của phương trình

$$
\sum_{j=0}^{k}{n\choose j}U^j(1-U)^{n-j}=0.025.
$$

Vế trái giảm theo $U$, do đó có thể tìm nghiệm bằng phương pháp chia đôi. Khi $k=n$, lấy $U=1$. Qua các lần lấy mẫu lặp lại cho một quy tắc cố định, mỗi cận có xác suất bao phủ rủi ro tương ứng ít nhất $0.975$. Bất đẳng thức hợp cho xác suất bao phủ đồng thời ít nhất $0.95$. Lập luận vẫn đúng nếu kết quả kiểm chứng của hai chế độ phụ thuộc nhau, miễn số lượt bỏ sót trong từng chế độ còn tuân theo phân phối nhị thức đã giả thiết. [Clopper và Pearson (1934)](https://doi.org/10.1093/biomet/26.4.404).

| Chế độ | Bỏ sót / số đợt | Tỷ lệ quan sát | Cận trên cho chế độ khi xét đồng thời | Mức cho phép |
|---|---:|---:|---:|---:|
| Chuẩn | 62 / 240 | 0.25833 | 0.318575 | 0.36 |
| Nhanh | 22 / 160 | 0.13750 | 0.200746 | 0.15 |

Theo tiêu chí đã ấn định, **chưa đưa quy tắc mới vào sử dụng**. Cận trên ở tốc độ chuẩn đạt yêu cầu. Ở tốc độ nhanh, tỷ lệ quan sát nhỏ hơn 0.15, song cận trên vượt quá 0.15. Kết quả này chưa xác định được rủi ro thực sự ở tốc độ nhanh có vượt 0.15 hay không. Trong mô hình giả lập có thể tính chính xác, rủi ro ấy bằng $0.125375$. Ở xưởng thật, người vận hành không thể lấy con số từ mô hình dạy học để thay cho một rủi ro chưa biết. Nếu nhóm thay đổi quy tắc sau khi phân tích các ca bỏ sót, quy tắc mới cần một đợt kiểm chứng mới hoặc một thiết kế kiểm chứng khác có cơ sở. Khi chế độ sản xuất thay đổi, cũng phải giải thích vì sao có thể chuyển kết luận từ dữ liệu cũ sang điều kiện mới.

## Bài tập có lời giải

**1. Các cửa sổ đo phụ thuộc.** Một lượt có vết hằn cung cấp mười cửa sổ đo chồng lấn, tất cả đều cho cùng một cảnh báo. Quyết định ở xưởng chỉ đưa ra một lần cho lượt dệt đó. Có thể coi mười cửa sổ là mười quan sát độc lập khi kiểm chứng không?

*Lời giải.* Gọi $M$ là biến chỉ báo bỏ sót của lượt, với xác suất bằng một là $r$. Tổng của mười bản sao bằng $10M$ và có phương sai $100r(1-r)$. Nếu độc lập, tổng chỉ có phương sai $10r(1-r)$. Mười bản sao chỉ cho một kết quả ở cấp lượt dệt. Với chính sách bị ràng buộc về thời gian, dữ liệu kiểm chứng còn phải giữ lại hai lượt đi cùng vì các phép đo của chúng quyết định cách phân bổ suất kiểm tra.

**2. Thêm một phút.** Tăng thời gian nghỉ lên mười ba phút. Khi hai phương án có lợi ích bằng nhau, chọn phương án có giá trị mã nhị phân nhỏ hơn, với trọng số 1, 2 và 4 lần lượt cho A, B và C. Hai vị trí ở tốc độ nhanh khác nhau thế nào?

*Lời giải.* Khi A có cảnh báo, phương án tối ưu là A và lượt nhanh có lợi ích lớn hơn. Khi bằng nhau, chọn B. Khi A không cảnh báo, chọn B và C. Một lượt B có vết hằn bị bỏ qua khi A có cảnh báo, B không cảnh báo, còn C có cảnh báo, nên xác suất bằng $0.17(0.25)(0.35)=0.014875$. Một lượt C có vết hằn bị bỏ qua khi A có cảnh báo và hoặc B có cảnh báo, hoặc cả hai lượt nhanh đều không cảnh báo. Do đó xác suất bằng $0.17[0.35+0.65(0.25)]=0.087125$. Cùng chất lượng cảm biến nhưng cách xử lý khi hòa khiến hai vị trí có rủi ro khác nhau. Thiết kế kiểm chứng mới phải chỉ ra vị trí nào được bảo vệ hoặc tỷ lệ phối trộn nếu xét chung.

**3. Dịch chuyển phân phối.** Một nghiên cứu kỹ thuật độc lập xác lập rằng khoảng cách biến phân toàn phần giữa phân phối kiểm chứng và phân phối triển khai, khi xét từng *đợt phân công đã lấy điều kiện theo một lượt có vết hằn*, không quá 0.02. Những cận nào vẫn đáp ứng mức rủi ro đã ấn định?

*Lời giải.* Độ thay đổi xác suất của một biến cố bất kỳ không vượt quá khoảng cách biến phân toàn phần. Cộng 0.02 vào từng cận trên, ta được $0.338575$ và $0.220746$. Chế độ chuẩn vẫn đạt yêu cầu, chế độ nhanh vẫn chưa đủ căn cứ để triển khai. Nếu chỉ biết cận cho phân phối của toàn bộ quần thể, cần thêm giả thiết để khống chế thay đổi sau khi lấy điều kiện theo một biến cố hiếm như lượt vải có vết hằn.

**Tái lập phép tính.** Từ thư mục gốc của kho, chạy `python3 labs/en/13_hclm_decision_lab.py`. Chương trình kiểm tra biên độ Fourier và ví dụ chồng phổ do lấy mẫu, liệt kê toàn bộ các phương án khả thi, tính lại hai xác suất bỏ sót chính xác từ tám tổ hợp cảnh báo, rồi thực hiện hai phép kiểm chứng và phân tích khi tăng thời gian lên mười ba phút. [Mã Python của bài thực hành](../../labs/en/13_hclm_decision_lab.py).
