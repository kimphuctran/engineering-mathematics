# Giám sát quá trình bằng thống kê và Six Sigma trên dây chuyền tráng phủ

Năm mẫu vừa lấy từ một băng vật liệu tráng phủ đều có thể đạt yêu cầu về chiều dày của khách hàng, trong khi kết quả đo lại cho thấy dây chuyền có dấu hiệu thay đổi rõ rệt. Kỹ thuật viên nên làm gì với năm mẫu, với phần cuộn đã sản xuất từ lần kiểm tra trước và với thông số cài đặt của máy? Đó là ba quyết định khác nhau. Giám sát quá trình bằng thống kê (SPM) cung cấp bằng chứng theo thời gian về sự thay đổi. Kiểm soát quá trình bằng thống kê (SPC) gắn bằng chứng ấy với quy trình xử lý. Six Sigma cung cấp phương pháp tổ chức một dự án nhằm tìm nguyên nhân, thử biện pháp cải tiến và duy trì kết quả.

### Vì sao tôi chọn đi sâu vào SPC tại Nantes

Chính những câu hỏi gặp trong công nghiệp đã khiến tôi quyết định dành gần ba năm làm luận án tiến sĩ tại Université de Nantes để đi sâu vào kiểm soát quá trình bằng thống kê (SPC). Trong luận án *Surveillance de procédés de type mélange*, bảo vệ ngày 29 tháng 9 năm 2016, tôi nghiên cứu cách giám sát tỷ số giữa hai đại lượng chất lượng và thành phần của hỗn hợp. Tổng khối lượng có thể giữ nguyên dù tỷ lệ các thành phần đã dịch chuyển. Nếu chỉ theo dõi tổng khối lượng, biểu đồ sẽ bỏ sót thay đổi ấy.

Trong hai năm nghiên cứu tiếp theo, tôi phát triển sâu hơn ba hướng mình quan tâm: kiểm soát chất lượng, bảo trì dự báo và AI công nghiệp. Tại GIPSA-lab ở Grenoble, tôi nghiên cứu phát hiện và nhận dạng hư hỏng của tua-bin gió từ tín hiệu phổ. Tại Université Bretagne Sud ở Vannes, tôi cùng các đối tác công nghiệp nghiên cứu học máy và thị giác máy tính cho sản xuất thông minh. Qua các công trình ấy, câu hỏi «quá trình đã thay đổi chưa?» dẫn tới một câu hỏi mới: bằng chứng hiện có đã đủ để yêu cầu kiểm tra, can thiệp bảo trì hoặc thay đổi mô hình chưa? [Luận án tiến sĩ, Nantes](https://archive.bu.univ-nantes.fr/pollux/fichiers/download/f99d4bb6-59a8-4858-bf0b-19cd1a2001a4) · [Hồ sơ nghiên cứu, mục 1.1.2–1.1.3](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=21)

Khi làm việc cùng các đối tác công nghiệp, tôi quay lại những quyết định rất cụ thể: khi nào cần tạm giữ một cuộn vật liệu, cho xuất một lô hàng hoặc sửa quy tắc kiểm tra? Những ứng dụng SPM và Six Sigma này là nền tảng cho phần đóng góp của tôi khi tham gia thành lập một công ty và xây dựng danh mục công nghệ riêng cùng các đối tác. Số liệu của dây chuyền phủ và hệ thống camera dưới đây được xây dựng để giảng dạy.

### Xác định phép đo và quyết định cần đưa ra

Xét một dây chuyền tráng phủ giả lập có chiều dày danh nghĩa sau sấy là $100$ micromét. Bộ phận kỹ thuật sản phẩm quy định chiều dày từng mẫu nằm trong khoảng từ $96$ đến $105$ micromét. Sau mỗi khoảng thời gian cố định, kỹ thuật viên lấy năm mẫu liên tiếp tại cùng một vị trí theo chiều ngang băng, sau công đoạn sấy và với cùng một công thức sản xuất. Các mẫu cần đủ gần nhau về thời gian để có chung điều kiện vận hành, đồng thời đủ xa để sai lệch chiều dày giữa các mẫu có thể xem là gần độc lập. Nhóm ghi mã cuộn, vị trí lấy mẫu, thời điểm, tốc độ, công thức, mã thiết bị đo và tình trạng hiệu chuẩn. Đo lặp năm lần tại cùng một điểm giúp ước lượng độ lặp lại của thiết bị. Lấy năm mẫu tại năm vị trí ngang băng sẽ thu cả biến thiên theo chiều ngang. Cách chọn mẫu quyết định đại lượng mà biểu đồ phản ánh.

Viết kết quả đo chiều dày dưới dạng $Y=X+b+e$, với $X$ là chiều dày thực, $b$ là độ chệch của thiết bị và $e$ là sai số ngẫu nhiên. Độ chệch không đổi trong một đợt chạy ngắn làm dịch chuyển trung tâm của các số đo. Nếu sai số đo có kỳ vọng bằng không và độc lập với chiều dày thực thì $\operatorname{Var}(Y)=\operatorname{Var}(X)+\operatorname{Var}(e)$. Thiết bị đo bị trôi có thể gây tín hiệu trên biểu đồ trung bình. Độ lặp lại kém làm biến thiên trong nhóm có vẻ lớn hơn thực tế. Trước khi chỉnh máy, hãy đo một mẫu chuẩn kiểm tra, rồi cho các kỹ thuật viên đo lặp những mẫu đại diện mà không biết kết quả trước đó. Cũng cần lưu ý mỗi phép đo điểm chỉ bao phủ một phần nhỏ của cuộn. [NIST hướng dẫn đánh giá độ lặp lại và độ tái lập của hệ thống đo](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm)

### Giai đoạn I. Lập đường cơ sở từ các nhóm mẫu ngắn

Với nhóm thứ $i$, ta tính trung bình $\bar x_i$ và khoảng biến thiên $R_i=\max_j x_{ij}-\min_j x_{ij}$. Nhóm đầu tiên có các số đo lần lượt là $100$, $97$, $100$, $98$, $99$ micromét. Trung bình bằng $98.8$ và khoảng biến thiên bằng $3$. Bộ dữ liệu thực hành gồm $m=20$ nhóm lịch sử, mỗi nhóm có $n=5$ mẫu. Hai đại lượng tổng hợp là

$$
\bar{\bar x}=\frac{1}{20}\sum_{i=1}^{20}\bar x_i=99.95,\qquad
\bar R=\frac{1}{20}\sum_{i=1}^{20}R_i=2.8.
$$

Giả sử các sai lệch trong nhóm độc lập, có phân phối chuẩn và cùng độ lệch chuẩn $\sigma$. Khi đó $\mathbb E[R_i]=d_2\sigma$ và trung bình của một nhóm có độ lệch chuẩn $\sigma/\sqrt{5}$. Vì vậy $\hat\sigma_w=\bar R/d_2$ ước lượng độ lệch chuẩn trong nhóm. Nửa độ rộng giữa hai giới hạn trên biểu đồ trung bình xấp xỉ $3\hat\sigma_w/\sqrt{5}$. Với nhóm năm mẫu, dùng các hằng số làm tròn $d_2=2.326$, $A_2=0.577$, $D_3=0$ và $D_4=2.115$.

Hai giới hạn cho khoảng biến thiên là $D_3\bar R$ và $D_4\bar R$. Hai giới hạn cho trung bình là $\bar{\bar x}\pm A_2\bar R$. Cả bốn giới hạn và hai đường tâm đều có đơn vị micromét.

| Biểu đồ | Giới hạn dưới | Đường tâm | Giới hạn trên |
| --- | ---: | ---: | ---: |
| Khoảng biến thiên | 0 | 2.8 | 5.922 |
| Trung bình | 98.3344 | 99.95 | 101.5656 |

Hãy đọc biểu đồ khoảng biến thiên trước khi diễn giải hai giới hạn cho trung bình, vì các giới hạn này dựa trên giả thiết độ phân tán ổn định. Theo dõi các nhóm theo thứ tự thời gian và đối chiếu với các thay đổi về vật liệu, bảo dưỡng và vận hành. Theo quy tắc từng điểm được dùng ở đây, toàn bộ 20 nhóm cơ sở nằm trong các giới hạn tương ứng. Hai mươi nhóm giả lập phục vụ việc học cách tính. Tại nhà máy, trước khi chấp nhận đường cơ sở, cần xem xét số liệu qua nhiều ca, nhiều cuộn và kiểm tra sự phụ thuộc theo thời gian. Nếu một nhóm bất thường, hãy điều tra và ghi nhận nguyên nhân có thể xác định được trước khi quyết định có giữ nhóm đó trong tập cơ sở hay không. [NIST trình bày cách lập biểu đồ trung bình và khoảng biến thiên](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc321.htm)

### Giai đoạn II. Giữ cố định giới hạn và đọc đồng thời hai biểu đồ

Xét riêng ba tình huống quan sát tương lai sau đây. Mỗi tình huống đều được đối chiếu với cùng một bộ giới hạn của giai đoạn I. Giữ đủ chữ số trong các bước tính trung gian. Trong bài này, biểu đồ phát tín hiệu khi một điểm nằm hẳn ngoài khoảng kiểm soát tương ứng.

| Nhóm | Năm số đo chiều dày (micromét) | Trung bình | Khoảng biến thiên | Biểu đồ phát tín hiệu |
| --- | --- | ---: | ---: | --- |
| A | 99, 100, 101, 100, 100 | 100.0 | 2 | Không có |
| B | 102, 103, 103, 102, 104 | 102.8 | 2 | Trung bình |
| C | 96, 104, 100, 101, 99 | 100.0 | 8 | Khoảng biến thiên |

Ở tình huống B, trung bình vượt 101.5656 mặc dù cả năm mẫu đều đạt yêu cầu kỹ thuật áp dụng cho từng sản phẩm. Hãy lưu thời điểm, kiểm tra thiết bị đo và rà soát cài đặt tráng phủ, tốc độ cùng nhật ký thay vật liệu. Ở tình huống C, các số đo thấp và cao gần như bù trừ nhau khi lấy trung bình. Cần xem riêng từng mẫu, kiểm tra thiết bị đo và khả năng cấp vật liệu phủ không đều. Trong khi người có thẩm quyền xem xét việc xuất cuộn, thực hiện biện pháp tạm giữ theo kế hoạch kiểm soát đã thống nhất. Điểm vượt giới hạn cho biết lúc cần điều tra. Muốn xác định nguyên nhân vật lý hoặc đánh giá toàn bộ cuộn, nhóm vận hành còn cần thêm bằng chứng.

Việc kiểm tra lặp nhiều lần có cái giá của nó. Với một biểu đồ trung bình có tham số cơ sở đã biết, các trung bình nhóm độc lập và phân phối chuẩn, giới hạn đúng bằng ba độ lệch chuẩn, xác suất một điểm vượt giới hạn dù quá trình chưa đổi xấp xỉ $0.0027$. Sau 100 lần kiểm tra độc lập, xác suất có ít nhất một lần vượt giới hạn tăng lên $1-(1-0.0027)^{100}\approx0.237$. Đây là phép tính theo mô hình tham chiếu. Theo dõi hai biểu đồ cùng lúc, ước lượng giới hạn từ dữ liệu hữu hạn hoặc bổ sung quy tắc về chuỗi điểm sẽ thay đổi tần suất báo động. Khi thiết kế hệ thống, hãy ghi rõ quy tắc đã phát cảnh báo và chi phí để điều tra một tín hiệu.

![Hai mươi nhóm tham chiếu và ba nhóm mới. B vượt giới hạn trên của biểu đồ trung bình. C vượt giới hạn trên của biểu đồ khoảng biến thiên. Đường nét đứt là các giới hạn kiểm soát đã cố định, đường chấm là đường tâm.](figures/spm-six-sigma.png)

### Năng lực quá trình. Đối chiếu biến thiên với dung sai của khách hàng

Với giới hạn kỹ thuật $L=96$, $U=105$ và $\hat\sigma_w=2.8/2.326=1.2038$ micromét, ước lượng dựa trên biến thiên trong nhóm ở giai đoạn I là

$$
\widehat C_p=\frac{U-L}{6\hat\sigma_w}=1.2461,\qquad
\widehat C_{pk}=\min\!\left\{\frac{U-\bar{\bar x}}{3\hat\sigma_w},\frac{\bar{\bar x}-L}{3\hat\sigma_w}\right\}=1.0938.
$$

$C_p$ chỉ dùng bề rộng dung sai. $C_{pk}$ còn tính đến khoảng cách từ trung bình đến giới hạn kỹ thuật gần hơn, ở đây là giới hạn dưới. Trung điểm của khoảng dung sai bằng $100.5$ micromét, trong khi mục tiêu danh nghĩa bằng $100$. Đưa quá trình về đúng mục tiêu vật lý và đưa trung bình về giữa một khoảng dung sai bất đối xứng có thể là hai mục tiêu kỹ thuật khác nhau. Một chỉ số hiệu năng tổng thể như $P_{pk}$ dùng độ lệch chuẩn tính trên toàn bộ mẫu, do đó có thể thay đổi khi có chênh lệch giữa các cuộn hoặc có dịch chuyển theo thời gian. Để dự báo tỷ lệ ngoài dung sai, cần một quá trình ổn định và đại diện, phép đo phù hợp cùng mô hình phân phối đáng tin cậy. Phải kiểm tra phần đuôi phân phối và độ bất định trước khi công bố tỷ lệ lỗi dự kiến. [NIST bàn về năng lực quá trình](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)

### Six Sigma. Đếm đúng sự kiện và chọn đúng mẫu số

Trong **một đợt kiểm tra giả lập riêng**, 1.000 sản phẩm đều trải qua hai phép kiểm tra quy định trước, một về chiều dày và một về khuyết tật bề mặt. Mỗi phép kiểm tra có thể ghi nhận nhiều nhất một lỗi. Có 16 sản phẩm trượt kiểm tra lần đầu và ghi nhận tổng cộng 18 lỗi trước khi sửa lại. Tỷ lệ đạt ngay lần đầu (FPY) là tỷ lệ sản phẩm vượt qua cả hai phép kiểm tra ngay trong lần đầu tiên. Số lỗi trên một triệu cơ hội (DPMO) dùng tổng số cơ hội phát hiện lỗi đã thực sự được kiểm tra làm mẫu số.

$$
\mathrm{FPY}=\frac{1000-16}{1000}=98.4\%,\qquad
\mathrm{DPMO}=10^6\frac{18}{1000\times 2}=9000.
$$

Vì $18-16=2$, có đúng hai sản phẩm trượt cả hai phép kiểm tra. Con số $16\,000$ sản phẩm không đạt trên một triệu sản phẩm và con số $9\,000$ lỗi trên một triệu cơ hội trả lời hai câu hỏi khác nhau. Khi so sánh giữa các tuần, cần giữ nguyên định nghĩa của mỗi cơ hội. Việc đưa camera mới vào kiểm tra có thể làm thay đổi số lỗi phát hiện được dù bản thân quá trình sản xuất chưa đổi.

Một đặc tính phân phối chuẩn có trung bình đúng tâm và hai giới hạn tại $\mu\pm6\sigma$ cho kỳ vọng $2\Phi(-6)\times10^6\approx0.00197$ quan sát ngoài giới hạn trên một triệu quan sát. Nếu dùng quy ước cho phép trung bình dịch $1.5\sigma$ trong khi giữ nguyên hai giới hạn đó, khoảng cách đến hai giới hạn trở thành $4.5\sigma$ và $7.5\sigma$. Tỷ lệ tương ứng là $10^6[\Phi(-4.5)+\Phi(-7.5)]\approx3.4$. Ở đây $\Phi$ là hàm phân phối tích lũy chuẩn tắc. Mức dịch chuyển là một quy ước mô hình. Các ước lượng từ biểu đồ và đợt kiểm tra trên chưa cho phép kết luận dây chuyền đã dịch đúng bằng mức ấy.

### Từ tín hiệu thống kê đến một cải tiến có kiểm soát

**Xác định (Define).** Thống nhất cuộn vật liệu bị ảnh hưởng, yêu cầu chiều dày và chi phí làm lại. **Đo lường (Measure).** Cố định kế hoạch lấy mẫu, kiểm tra thiết bị đo với vật liệu và người thao tác đại diện cho dây chuyền. **Phân tích (Analyse).** Đối chiếu thời điểm cảnh báo với thay đổi công thức, tốc độ bơm và kiểm tra thiết bị đo. Dùng các mối liên hệ này để chọn nguyên nhân cần kiểm nghiệm. **Cải tiến (Improve).** So sánh hai cài đặt theo thứ tự ngẫu nhiên trong những cuộn có thể so sánh được. Chờ máy ổn định sau mỗi lần đổi cài đặt. Tổng hợp chênh lệch theo cuộn và dùng các cuộn độc lập để lặp lại thử nghiệm. **Kiểm soát (Control).** Giao người phụ trách, quy định cách phản ứng và tiêu chí dỡ bỏ hoặc áp dụng lại việc tạm giữ. Sau khi xác minh quá trình thực sự đã thay đổi, hãy ghi rõ bằng chứng dẫn tới đường cơ sở mới. [ASQ mô tả chu trình DMAIC](https://asq.org/quality-resources/dmaic)

Một công cụ giám sát có thể lưu năm số đo gốc, phiên bản đường cơ sở, giới hạn tính được, lý do cảnh báo, đánh giá của người vận hành và quyết định xử lý cuối cùng theo cùng một mã cuộn. Nhờ đó, nhóm kỹ thuật có thể rà lại những thay đổi mà quy tắc đã phát hiện, đồng thời đếm số lần việc tạm giữ hóa ra không cần thiết. Khi mở rộng sang AI công nghiệp, có thể khớp một mô hình hồi quy bằng dữ liệu lịch sử để dự báo chiều dày theo công thức và tốc độ, rồi dùng biểu đồ theo dõi phần dư. Ghi lại mã thiết bị đo và phiên bản mô hình, kiểm tra phần dư riêng theo từng công thức và đánh giá hệ thống sau sửa đổi bằng các cuộn khác thu thập về sau. Mối liên hệ với HCLM nằm ngay ở đây. Ước lượng được một thay đổi là một bước, còn việc cho phép hành động từ bằng chứng ấy là một quyết định có người chịu trách nhiệm.

### Khi camera làm thay đổi tỷ lệ lỗi được báo cáo

Một dây chuyền sản xuất 10.000 chi tiết. Giả sử phép kiểm tra tham chiếu độc lập sẽ xếp 1% số chi tiết vào nhóm lỗi. Camera nhận ra 90% số chi tiết lỗi và báo nhầm 1% số chi tiết đạt. Số chi tiết bị gắn cờ kỳ vọng là $100(0{,}90)+9900(0{,}01)=189$. Sau khi thay đổi ánh sáng, giả sử xác suất báo nhầm tăng lên 3%, còn chất lượng sản xuất và độ nhạy của camera giữ nguyên. Số cờ kỳ vọng tăng lên $100(0{,}90)+9900(0{,}03)=387$. Biểu đồ tỷ lệ gắn cờ có thể phát hiện đúng một thay đổi của *hệ thống kiểm tra*. Nếu ghi cả 387 cảnh báo thành lỗi sản phẩm đã xác nhận, nhóm cải tiến sẽ đi tìm nguyên nhân ở sai công đoạn.

Ví dụ này cho thấy ba phần việc kỹ thuật khi xây dựng hệ thống giám sát. Hồ sơ đo lưu kết luận tham chiếu và kết luận của camera trên cùng một chi tiết, kèm điều kiện chiếu sáng và phiên bản mô hình. Quy tắc giám sát phân biệt cảnh báo độ dày sản phẩm với cảnh báo tỷ lệ sai của thiết bị kiểm tra. Quy trình xuất xưởng ghi ai đã xem xét bằng chứng và lô hàng được xử lý thế nào. Để ước lượng cả tỷ lệ bỏ sót lẫn tỷ lệ báo nhầm, cần lấy mẫu kiểm chứng độc lập trong cả nhóm bị gắn cờ lẫn nhóm không bị gắn cờ. Nếu tỷ lệ lấy mẫu khác nhau, phải tính trọng số theo tỷ trọng thực tế của hai nhóm trong sản xuất. Các phân biệt này cũng cần thiết khi thay một mô hình kiểm tra bằng phiên bản mới. [Giám sát và sai số đo](11-monitoring-and-feedback.md) · [Bài thực hành về quyết định trong HCLM](13-hclm-decision-lab.md)

### Bài tập có lời giải

1. **Thiết kế lấy mẫu.** Một bản cập nhật phần mềm thay năm mẫu liên tiếp bằng năm lần đọc rất nhanh trên cùng một mẫu. Những thành phần nào trong mô hình đo còn có thể thay đổi? **Lời giải.** Chiều dày thực của mẫu ấy cố định. Độ lặp lại vẫn góp phần vào biến thiên, và sự thay đổi của thiết bị hoặc cách bố trí có thể góp thêm sai số. Khoảng biến thiên tính được không còn mô tả khác biệt chiều dày giữa các sản phẩm. Do đó không thể dùng thiết kế mới để suy ra giới hạn trung bình theo cách cũ.
2. **Quá trình lệch tâm.** Giả sử có thể dịch trung bình ổn định tới $100.5$ mà không đổi độ phân tán. Tính $C_{pk}$. **Lời giải.** Hai giới hạn kỹ thuật đều cách trung bình $4.5$ micromét, nên $C_{pk}=4.5/(3\hat\sigma_w)=C_p=1.2461$. Trước hết bộ phận kỹ thuật sản phẩm cần xác nhận việc dịch khỏi mục tiêu danh nghĩa là chấp nhận được.
3. **Mẫu số thay đổi.** Giả sử 200 trong số 1.000 sản phẩm bị bỏ sót phép kiểm tra bề mặt, còn tất cả đều được đo chiều dày. **Lời giải.** Tổng số cơ hội thực sự được kiểm tra là 1.800. Nếu vẫn quan sát được 18 lỗi thì tỷ lệ trên các cơ hội đã kiểm tra bằng $10^6(18/1800)=10\,000$. Từ các tổng số này, chưa thể suy ra tỷ lệ đạt ngay lần đầu trong số sản phẩm được kiểm đủ. Hãy so sánh các phạm vi kiểm tra giống nhau hoặc ghi rõ phần kiểm tra bị thiếu.

### Tái lập kết quả và thay đổi một giả thiết

Từ thư mục gốc của kho mã, chạy trường hợp chuẩn trước. Sau đó chỉ thay hai giới hạn kỹ thuật do khách hàng quy định.

```sh
python labs/en/20_spm_six_sigma.py --language vi
python labs/en/20_spm_six_sigma.py --language vi --lsl 97 --usl 104
```

Trước khi chạy lệnh thứ hai, hãy đánh dấu các đại lượng chắc chắn giữ nguyên. Cùng 20 nhóm tham chiếu vẫn cho đúng các giới hạn kiểm soát cũ. Nhóm B vẫn báo dịch chuyển tâm và nhóm C vẫn báo thay đổi độ phân tán. Tuy nhiên, khi siết dung sai của từng sản phẩm, năng lực quá trình ước lượng giảm và số mẫu ngoài dung sai thay đổi. Chẳng hạn, số đo 96 micromét ở nhóm C nay thấp hơn giới hạn kỹ thuật dưới. Với dung sai mới, $C_p=7/(6\hat\sigma_w)$ và $C_{pk}=2.95/(3\hat\sigma_w)$. Sổ kiểm tra độc lập có thay đổi không? Định nghĩa và số liệu đã ghi đều giữ nguyên nên FPY và DPMO báo cáo vẫn như trước. Muốn phân loại lại các sản phẩm trước đây theo dung sai mới, phải có số đo gốc của từng sản phẩm.

[Năm số đo trong mỗi nhóm (CSV)](../../data/spm-thickness.csv) · [Mã Python thực hành](../../labs/en/20_spm_six_sigma.py)
