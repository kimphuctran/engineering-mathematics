# Xác suất và thống kê ứng dụng trên dây chuyền cuộn

Thay đổi bộ điều khiển lực căng có rút ngắn thời gian hồi phục sau một bước thay đổi tốc độ không? Khi có cảnh báo trong khâu kiểm tra, có nên giữ lại cả lô hàng? Hai câu hỏi xuất hiện trên cùng một dây chuyền, nhưng phép tính xác suất khác nhau vì đối tượng ngẫu nhiên khác nhau. Trong thí nghiệm điều khiển, ta phân ngẫu nhiên cấu hình trong mỗi lô nguyên liệu. Trong khâu kiểm tra, ta lấy mẫu kiện hàng từ một lô thành phẩm hữu hạn. Các số liệu dưới đây là **dữ liệu mô phỏng được xây dựng riêng cho bài học**. [Bài thực hành Python dùng thư viện chuẩn](../../labs/en/17_applied_statistics.py) tính lại xác suất kiểm tra, ước lượng ghép cặp, kiểm định ngẫu nhiên hóa chính xác và cỡ mẫu cho nghiên cứu tiếp theo.

## Bài 37. Xác định phép đo và đơn vị lấy mẫu

### Tám lô nguyên liệu, mười sáu lượt chạy, tám chênh lệch độc lập

Một dây chuyền cuộn thử nghiệm có thể chạy với cấu hình chuẩn B hoặc cấu hình đề xuất C. Mỗi lô nguyên liệu cung cấp hai cuộn có thể so sánh được. Một cuộn chạy ở lượt thứ nhất, cuộn còn lại ở lượt thứ hai. Trước khi chạy, tung một đồng xu cân đối, độc lập cho mỗi lô, để quyết định dùng B hay C trước. Cấu hình còn lại được dùng ở lượt thứ hai. Hai lượt đều nhận cùng một bước thay đổi tốc độ đã quy định. Giữa hai lượt, kỹ thuật viên đưa tốc độ và lực căng về điều kiện ban đầu rồi đợi hệ thống ổn định. Thiết kế ghép cặp loại được ảnh hưởng cộng chung của lô trong hiệu giữa hai cuộn. Nếu cấu hình thứ nhất làm tăng nhiệt độ kéo dài và ảnh hưởng đến đáp ứng của cuộn thứ hai, lợi ích đó sẽ suy giảm.

Định nghĩa thời gian hồi phục là thời gian từ thời điểm tốc độ thay đổi đến đầu khoảng một giây trọn vẹn đầu tiên mà lực căng duy trì trong biên ±2% quanh giá trị đích. Thiết bị chỉ xác định ngược được mốc bắt đầu sau khi đã ghi hết một giây đó. Hai cấu hình dùng chung định nghĩa sự kiện, đồng hồ và tốc độ lấy mẫu. Cả mười sáu lượt đều đạt dải yêu cầu trong thời gian quan sát. Bảng dưới ghi thời gian đã làm tròn đến giây. Chênh lệch $d_i=B_i-C_i$ dương biểu thị cấu hình C hồi phục nhanh hơn.

| Lô nguyên liệu | Cấu hình chạy trước | B (s) | C (s) | $d_i$ (s) |
|---|---|---:|---:|---:|
| 01 | B | 29 | 24 | 5 |
| 02 | C | 41 | 38 | 3 |
| 03 | C | 34 | 30 | 4 |
| 04 | B | 26 | 27 | −1 |
| 05 | C | 38 | 36 | 2 |
| 06 | B | 32 | 26 | 6 |
| 07 | B | 35 | 35 | 0 |
| 08 | C | 43 | 38 | 5 |

Mười sáu thời gian đo cho tám chênh lệch ghép cặp. Các số đọc lực căng dùng để xác định từng thời gian. Tăng tần số lấy mẫu cảm biến có thể làm mịn độ phân giải thời gian song không tạo ra thêm cuộn được phân cấu hình độc lập. Nếu tính mỗi số đọc như một đơn vị lặp của thí nghiệm, ta sẽ tạo ra các bậc tự do không có thật. Cắt một đường tín hiệu thành nhiều cửa sổ chồng lấn cũng gây vấn đề tương tự khi đánh giá mô hình học máy để dự báo cho các lô tương lai. Hãy dành nguyên lô cho kiểm thử trước khi khớp mô hình, chọn ngưỡng hoặc chuẩn hóa đầu vào.

### Thiết kế cho phép thực hiện phép so sánh nào?

Với hai lượt cố định $j=1,2$ của lô $i$, ký hiệu $Y_{ij}(B)$ và $Y_{ij}(C)$ là các thời gian sẽ quan sát được nếu dùng từng cấu hình. Với mỗi lượt, ta chỉ quan sát một trong hai giá trị. Nếu một lần chạy không gây ảnh hưởng tồn dư hoặc can thiệp vào lần khác, hai cách phân cấu hình có xác suất như nhau cho

$$
\mathbb{E}_{\mathrm{assign}}(d_i)
=\tfrac12\sum_{j=1}^2\{Y_{ij}(B)-Y_{ij}(C)\}.
$$

Thật vậy, hãy lấy trung bình hai chênh lệch có thể quan sát, $Y_{i1}(B)-Y_{i2}(C)$ và $Y_{i2}(B)-Y_{i1}(C)$. Các ảnh hưởng riêng của thứ tự lượt được khử khi lấy kỳ vọng, ngay cả khi lượt thứ hai thường nóng hơn. Phát biểu “trên từng lượt riêng lẻ, hai cấu hình cho thời gian bằng nhau” mạnh hơn phát biểu “hiệu ứng trung bình trên các lượt bằng không”. Sự khác biệt này quyết định giả thuyết không ở Bài 39.

Tám lô được chọn vì sẵn có trong một tuần chạy thử. Việc phân cấu hình ngẫu nhiên *trong* các lô đó hỗ trợ đánh giá nhân quả cho những vật liệu ấy dưới các điều kiện đã nêu. Muốn suy rộng hiệu ứng ra mọi nhà cung cấp, ca sản xuất hoặc mùa trong năm, còn cần lập luận về cách chọn lô. Nếu người vận hành loại bỏ lô sau khi thấy lực căng không hồi phục, mẫu còn lại sẽ thiên về thời gian ngắn. Một quy trình mới có thể quy định trước thời lượng quan sát tối đa, ghi mọi lần hết giờ và phân tích biến nhị phân “đúng hạn” hoặc phân tích thời gian bị kiểm duyệt phải. Bỏ trường hợp hết giờ hay ghi thời gian hồi phục đúng bằng giới hạn đều có thể làm thay đổi kết luận.

### Bài tập có lời giải

1. **Độ chính xác của đồng hồ.** Một sinh viên lập luận rằng 100 số đọc mỗi giây cung cấp 100 quan sát độc lập về hiệu ứng cấu hình trong mỗi giây. **Lời giải.** Mỗi cuộn chỉ được phân cấu hình một lần. Các số đọc giúp xác định một thời gian hồi phục. Khi lượng hóa bất định về chênh lệch ghép cặp, vẫn phải dùng lô làm đơn vị. Có thể mô hình hóa riêng sai số lượng tử hoặc sai số thời điểm đo nếu chúng đáng kể.
2. **Phân ngẫu nhiên và lấy mẫu.** Người vận hành đề nghị luôn chạy C ở lượt thứ hai để tiết kiệm thời gian chuẩn bị. Điều gì thay đổi? **Lời giải.** Cấu hình và thứ tự sẽ trùng nhau. Ảnh hưởng của máy ấm lên ở lượt thứ hai có thể bị hiểu lầm là cải thiện do C. Đồng xu cân đối khử xu hướng phân cấu hình có hệ thống khi xét theo kỳ vọng. Chọn ngẫu nhiên thêm các lô qua nhiều ca giải quyết câu hỏi khác về mức độ đại diện cho quần thể sản xuất đích.

## Bài 38. Kiểm tra lô hàng, đường đặc tính hoạt động và định lý Bayes

### Phép tính chính xác cho một lô hữu hạn

Cùng dây chuyền đó xuất các lô gồm $N=40$ kiện hàng. Một kiện được xếp loại không đạt nếu vi phạm tiêu chí chất lượng cuộn đã quy định trước, xét theo phép kiểm tra tham chiếu. Nhân viên chọn đều ngẫu nhiên $n=8$ kiện phân biệt, không hoàn lại, và giữ lô nếu trong mẫu có ít nhất hai kiện không đạt. Phép tính này giả thiết kiểm tra tham chiếu phân loại chính xác. Gọi $K$ là số kiện không đạt trong cả lô và $X$ là số kiện không đạt trong mẫu. Khi đã cho $K$, không gian mẫu gồm $\binom{40}{8}$ tập con đồng khả năng. Đếm các tập chứa đúng $x$ kiện không đạt cho

$$
P(X=x\mid K)=\frac{\binom Kx\binom{40-K}{8-x}}{\binom{40}{8}},
\qquad A(K)=P(X\le1\mid K).
$$

Hệ số nhị thức ứng với số phần tử bất khả thi được xem bằng không. Hàm $A(K)$ biểu diễn xác suất chấp nhận lô theo $K$ được gọi là đường đặc tính hoạt động của kế hoạch lấy mẫu. Nếu trả lại kiện hàng trước mỗi lần rút, ta thu được quy luật lấy mẫu khác. Ở đây mỗi lần quan sát đều làm giảm số kiện còn lại trong lô.

| Số kiện không đạt $K$ trong 40 kiện | Xác suất giữ lô | Xác suất chấp nhận |
|---:|---:|---:|
| 0 | 0.000000 | 1.000000 |
| 2 | 0.035897 | 0.964103 |
| 6 | 0.344203 | 0.655797 |
| 10 | 0.659176 | 0.340824 |
| 40 | 1.000000 | 0.000000 |

Với $K=2$, chỉ giữ lô nếu chọn trúng cả hai kiện không đạt đã xác định. Xác suất cả hai có mặt là $(8/40)(7/39)=0.035897$. Với $K=10$, hơn một phần ba số lô vẫn được chấp nhận dù một phần tư số kiện không đạt. Đường đặc tính cho thấy cả nguy cơ nhà sản xuất phải chịu chi phí giữ lô và nguy cơ khách hàng nhận về một lô có nhiều kiện không đạt.

### Đảo chiều điều kiện trước khi ra quyết định

Giả sử trong một quần thể sản xuất cụ thể, đúng 20% lô thuộc nhóm nhiều kiện không đạt với $K=10$, 80% còn lại có $K=2$. Đây là giả thiết tình huống về các lô hàng hoàn chỉnh, độc lập về mặt nội dung với tám lô nguyên liệu của thí nghiệm điều khiển. Ký hiệu $H$ là biến cố lô thuộc nhóm nhiều kiện không đạt, $R$ là biến cố lô bị giữ. Công thức xác suất toàn phần và định lý Bayes cho

$$
P(R)=0.2P(R\mid H)+0.8P(R\mid H^c)=0.160553,\qquad
P(H\mid R)=\frac{0.2P(R\mid H)}{P(R)}=0.821131.
$$

Trong các lô được chấp nhận, xác suất tương ứng thuộc nhóm nhiều kiện không đạt là 0,081202. Chấp nhận lô làm giảm rủi ro ước tính, nhưng vẫn có một số lô thực sự nhiều lỗi lọt qua. Nếu tỉ lệ nhóm nhiều lỗi giảm từ 20% xuống 5% và giữ nguyên hai xác suất giữ lô có điều kiện, $P(H\mid R)$ giảm còn 0,491472. Khi chuyển một bộ phân loại hoặc hệ cảnh báo sang địa điểm có tỉ lệ nền thấp hơn, ý nghĩa của một cảnh báo có thể thay đổi theo cách này.

### Bài tập có lời giải

1. **Hành động khi tổn thất bất đối xứng.** Kiểm tra lại toàn bộ một lô tốn 2 đơn vị và tránh được tổn thất 10 đơn vị khi và chỉ khi lô đó có nhiều kiện không đạt. Mọi hệ quả khác như nhau. **Lời giải.** Với kết quả kiểm tra đã biết, nên kiểm tra lại nếu $10P(H\mid\text{kết quả})>2$. Khi tỉ lệ nền bằng 20%, hãy kiểm tra lại các lô bị giữ (tổn thất tránh được theo kỳ vọng là 8,21) và xuất các lô đã chấp nhận (0,81). Nếu khả năng kiểm tra có hạn hoặc phép kiểm tra lại cũng sai, quy tắc sẽ thay đổi.
2. **Lấy mẫu thuận tiện.** Cả tám kiện đều lấy từ lớp trên cùng của pa-lét, nơi nhà cung cấp thường đặt các cuộn mới nhất. Bảng xác suất còn áp dụng được không? **Lời giải.** Phép đếm giả định các tập con có cùng xác suất được chọn. Nếu kiện không đạt tập trung theo thời gian sản xuất, lớp trên có thể đại diện quá nhiều hoặc quá ít cho chúng. Hãy rút theo danh sách vị trí ngẫu nhiên trong toàn bộ 40 vị trí, hoặc quy định trước một thiết kế phân tầng và tính đường đặc tính riêng cho thiết kế ấy.

## Bài 39. Ước lượng hiệu ứng, kiểm định giả thuyết không trên từng đơn vị và lập kế hoạch lặp lại

### Hiệu ứng trung bình và một lô tương lai trả lời hai câu hỏi khác nhau

Tổng tám chênh lệch thời gian hồi phục là 24 s, với trung bình $\bar d=3$ s. Tổng bình phương độ lệch so với 3 bằng 44 s². Độ lệch chuẩn mẫu là $s_d=\sqrt{44/7}=2.5071$ s, còn sai số chuẩn là $s_d/\sqrt8=0.8864$ s. Dưới mô hình các chênh lệch giữa lô độc lập, cùng phân phối chuẩn, thống kê Student $(\bar d-\mu_d)/(s_d/\sqrt8)$ có bảy bậc tự do. Dùng phân vị 0,975 bằng 2,3646, ta được khoảng tin cậy 95% hai phía cho hiệu ứng trung bình quần thể

$$
\bar d\ \pm\ 2.3646s_d/\sqrt8=[0.904,5.096]\,\mathrm{s}.
$$

Mức bao phủ mô tả việc lấy mẫu lặp lại theo mô hình ấy. Với số lô ít và thời gian quan sát đã làm tròn thành các giá trị rời rạc, giả thiết chuẩn chỉ là xấp xỉ. Khoảng tin cậy còn chứa các mức cải thiện trung bình thấp hơn yêu cầu kỹ thuật giả định là 2 s. Để dự đoán chênh lệch của một lô độc lập mới từ cùng mô hình, phải cộng phương sai riêng của lô mới vào bất định do ước lượng trung bình. Khoảng dự đoán là $\bar d\pm2.3646s_d\sqrt{1+1/8}=[-3.288,9.288]$ s. Do đó thời gian hồi phục có thể cải thiện về trung bình nhưng xấu đi trên một lô cụ thể.

### Kiểm định chính xác theo cơ chế phân ngẫu nhiên

Xét giả thuyết không trên từng đơn vị (sharp null) của Fisher: cấu hình không thay đổi thời gian ở bất kỳ lượt riêng lẻ nào. Khi ấy hoán đổi hai cấu hình trong một lô sẽ đảo dấu chênh lệch của lô đó, độc lập với những lô khác. Cả $2^8=256$ cấu hình dấu đều đồng khả năng theo đúng quy tắc phân ngẫu nhiên đã dùng. Chọn trước thống kê hai phía $|\sum_i d_i|$. Chia cho tám sẽ cho cùng thứ tự cực đoan. Khi đếm xác suất đuôi, tính cả trường hợp bằng giá trị quan sát để cấu hình thực tế cũng được đếm. Tổng các độ lớn bằng 26. Để tổng có dấu ít nhất bằng 24 như quan sát, tổng các độ lớn mang dấu âm phải không quá 1. Trong các chênh lệch khác không, chỉ có hai lựa chọn: không đảo dấu nào hoặc chỉ đảo dấu của độ lớn 1. Với mỗi lựa chọn, cặp có chênh lệch bằng không tương ứng hai cách phân cấu hình. Tính cả đuôi đối xứng ta được $2(2)(2)=8$ cách cực đoan, suy ra $p=8/256=0.03125$.

Phép tính dựa vào chính cách phân ngẫu nhiên và không đòi hỏi thời gian có phân phối chuẩn. Các điều kiện gồm tuân thủ cấu hình đã phân và không có ảnh hưởng tồn dư. Tình cờ có đúng bốn cặp chạy cấu hình chuẩn trước. Nếu thiết kế *bắt buộc* đúng bốn cặp chạy B trước, chỉ có $\binom84=70$ cách phân và phải liệt kê đúng theo ràng buộc đó. Giá trị $p$ vừa tính là xác suất đuôi khi giả sử giả thuyết không trên từng đơn vị là đúng. Từ đó không suy ra được xác suất giả thuyết không là đúng hoặc một mức bảo đảm kỹ thuật về số giây tiết kiệm.

### Thiết kế một nghiên cứu xác nhận độc lập

Với mục tiêu vận hành, gọi một lô độc lập mới là thành công nếu quan sát $d_i\ge2$ s, trong đó chênh lệch đúng bằng 2 cũng được tính là thành công. Đại lượng đích bây giờ là xác suất $p$ đạt mức cải thiện này trong quần thể sản xuất dự kiến. Có sáu lô thử đạt yêu cầu. Để thiết kế trước một nghiên cứu *mới* một giai đoạn, giả thiết các lô độc lập và đại diện, xác suất thành công chung, quy trình cố định. Bác bỏ $p\le0.5$ khi có ít nhất $k$ thành công trong $m$ lô. Xác suất bác bỏ tại $p$ bằng xác suất đuôi trên của phân phối nhị thức. Xác suất ấy tăng theo $p$, nên kiểm tra ở $p=0.5$ đủ để kiểm soát mức kiểm định trên toàn bộ giả thuyết không.

Với $m=8$, yêu cầu bảy thành công cho mức kiểm định 0,035156 nhưng lực kiểm định chỉ bằng 0,367081 khi $p=0.75$. Duyệt $m$ theo thứ tự tăng và tại mỗi $m$ chọn số nguyên $k$ nhỏ nhất sao cho mức kiểm định không quá 0,05, ta tìm được kế hoạch đầu tiên có lực ít nhất 80% tại $p=0.75$: **23 lô mới, bác bỏ khi có ít nhất 16 thành công**, mức kiểm định 0,046570 và lực kiểm định 0,803697. Kế hoạch ấn định cỡ mẫu trước quan sát. Kiểm tra lại ý nghĩa thống kê sau mỗi lô thuận tiện sẽ tạo ra một thủ tục khác. Nếu nhiều lô cùng ca phụ thuộc nhau, tính toán nhị thức mất hiệu lực trừ khi thiết kế hoặc mô hình có xét đến sự phụ thuộc đó.

### Bài tập có lời giải

1. **Kết luận mạnh hơn dữ liệu.** Thí nghiệm thử có biện minh được cho phát biểu “lô nào cũng tiết kiệm hai giây” không? **Lời giải.** Lô 04 chậm hơn một giây, lô 07 không thay đổi. Khoảng cho hiệu ứng trung bình còn kéo xuống dưới hai giây, khoảng dự đoán kéo xuống dưới không và phép kiểm định chính xác xét giả thuyết mọi lượt có hiệu ứng bằng không. Không kết quả nào xác lập mức lợi ích tối thiểu chung cho mọi lô.
2. **Kiểm tra quy tắc xác nhận.** Mười sáu thành công trong 23 lô mới dẫn đến bác bỏ. Mười lăm có đủ vì $15/23>0.5$ hay không? **Lời giải.** Ngưỡng kiểm soát một xác suất đuôi dưới giả thuyết không. Chỉ tỉ lệ quan sát chưa xác định xác suất đó. Miền bác bỏ đã định trước bắt đầu từ 16. Tính lại quy tắc sau khi thấy 15 sẽ làm thay đổi xác suất sai lầm loại I.
3. **Chọn phân tích để triển khai.** Quản đốc cần chính sách xuất lô cho ngày mai, còn nhà nghiên cứu cần bằng chứng về khả năng hồi phục của bộ điều khiển. Mỗi báo cáo cần các kết quả nào? **Lời giải.** Quyết định xuất lô cần thiết kế lấy mẫu, xác suất giữ lô có điều kiện, tỉ lệ nền tại chỗ và tổn thất ứng với mỗi hành động. Nghiên cứu hồi phục cần quy trình phân ngẫu nhiên, ước lượng ghép cặp, độ bất định, các trường hợp hết giờ và quần thể lô đích. Muốn dùng cả hai cho cùng một quyết định sản xuất, trước hết phải xác lập việc đổi bộ điều khiển làm thay đổi chất lượng kiện hàng ra sao. Dữ liệu ở đây chưa đo mối liên hệ này.
