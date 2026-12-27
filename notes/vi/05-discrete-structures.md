# Cấu trúc rời rạc cho bài toán phân công, vận chuyển và học máy

Một phòng kiểm nghiệm phải bố trí mỗi kỹ thuật viên vào một trạm riêng, xác định số khay mẫu có thể chuyển đi mỗi giờ, và suy ra điểm đánh giá của những mẫu chưa được kiểm tra. Cả ba bài toán đều biểu diễn bằng đồ thị. Ở bài toán thứ nhất, cạnh thể hiện một người được phép làm việc ở một trạm. Ở bài toán thứ hai, cung có hướng giới hạn năng lực vận chuyển. Ở bài toán thứ ba, trọng số cạnh đo mức tương đồng. Ý nghĩa vật lý của cạnh quyết định đại lượng nào có thể cộng, ràng buộc nào phải thỏa và căn cứ nào cho phép khẳng định nghiệm tối ưu.

## Ghép kỹ thuật viên với các trạm riêng biệt

Đồ thị hai phía gồm hai tập đỉnh rời nhau $U$ và $V$. Mỗi cạnh nối một đỉnh thuộc $U$ với một đỉnh thuộc $V$. Hai tập lần lượt biểu diễn kỹ thuật viên và trạm. Cạnh cho biết người tương ứng có đủ chuyên môn tại trạm. Một **ghép cặp** là tập các cạnh không chung đầu mút. Lực lượng của nó bằng số người có thể làm việc đồng thời mà mỗi người chỉ nhận một trạm. Một **phủ đỉnh** là tập đỉnh mà mỗi cạnh có ít nhất một đầu mút thuộc tập đó. Với mọi ghép cặp $M$ và mọi phủ đỉnh $K$, ta có

$$
|M|\le |K|.
$$

Thật vậy, gắn mỗi cạnh của $M$ với một đầu mút thuộc $K$. Hai cạnh khác nhau của $M$ không thể gắn với cùng một đỉnh. Phép gắn là đơn ánh, nên số cạnh của $M$ không vượt số đỉnh của $K$. Nếu trình được một ghép cặp và một phủ đỉnh có cùng lực lượng, ta chứng minh được ghép cặp có lực lượng lớn nhất và phủ đỉnh có lực lượng nhỏ nhất. Người kiểm tra chỉ cần đối chiếu hai tập với đồ thị gốc.

| Kỹ thuật viên | Trạm đủ chuyên môn |
|---|---|
| U | J, K |
| V | J, K |
| W | K |
| X | L, M |

![Các cạnh liền tạo thành ghép cặp. Ba đỉnh được khoanh tạo thành phủ của mọi cạnh.](figures/matching.png)

Phân U đến J, V đến K và X đến L. Ba cạnh độc lập với nhau. Hai trạm J, K cùng kỹ thuật viên X tạo thành phủ đỉnh vì hai cạnh đến L và M đều gặp X. Vậy ba người là tối đa. Có thể nhận ra nút thắt qua tập con: ba người U, V, W chỉ có thể làm tại hai trạm J, K. Gọi $N(S)$ là tập trạm mà ít nhất một người trong tập $S$ đủ chuyên môn. Muốn phân được hết những người trong $S$ thì nhất thiết $|N(S)|\ge|S|$. Đếm tổng số người và số trạm trong phòng chưa phát hiện được sự thiếu hụt này.

**Đường tăng** xuất phát từ người chưa được phân công, kết thúc tại trạm chưa có người và đi xen kẽ cạnh ngoài ghép cặp với cạnh thuộc ghép cặp hiện hành. Cạnh đầu và cuối đều nằm ngoài ghép. Đảo trạng thái các cạnh trên đường đó. Ở mỗi đỉnh trong, một cạnh được bỏ và một cạnh được thêm. Ở mỗi đầu mút, ta thêm một cạnh. Kết quả vẫn là ghép cặp và có thêm đúng một cạnh. Ví dụ W được đào tạo thêm ở L. Từ ghép cặp ban đầu, theo đường W–L–X–M, đi ngược cạnh đang ghép L–X. Giữ U và V ở trạm cũ, chuyển X sang M và phân W đến L. Bốn người cùng có việc. Nếu chỉ tìm trạm *đang trống ngay lúc xét W*, ta sẽ không thấy phương án này.

Cũng có thể tìm phủ đỉnh bằng chính phép duyệt đường tăng. Từ tất cả người chưa được ghép, đi theo cạnh chưa ghép từ phía người sang phía trạm, và theo cạnh đã ghép từ trạm về người. Gọi $Z_U,Z_V$ là các đỉnh tiếp cận được ở hai phía. Nếu chưa tới trạm trống nào thì đặt $K=(U\setminus Z_U)\cup Z_V$. Với một cạnh mà đầu phía người ở ngoài $Z_U$, đầu đó đã thuộc phủ. Với một người ở trong $Z_U$, mọi cạnh chưa ghép đi từ người đó đều tới trạm trong $Z_V$. Nếu người ấy đã được ghép, ta đã tới người ấy thông qua cạnh ghép từ trạm của họ, nên trạm này cũng ở trong $Z_V$. Mọi cạnh đều có đầu mút trong $K$.

Trong mỗi cặp đang ghép, hai đầu hoặc cùng tiếp cận được, hoặc cùng không tiếp cận được. Chiều từ người tới trạm vừa được chứng minh, chiều ngược lại đúng theo quy tắc duyệt. Do đó đúng một đầu mút của mỗi cặp thuộc $K$. Tất cả người chưa ghép đều ở $Z_U$ và không trạm trống nào ở $Z_V$, nên $K$ có đúng $|M|$ phần tử. Ở bảng ban đầu, xuất phát từ W ta đến trạm K, người V, trạm J và người U. Không tới X, L hoặc M. Phủ thu được là $\{\mathrm{X},\mathrm{J},\mathrm{K}\}$. Thuật toán hoặc tăng được số người được phân công, hoặc đưa ra một chứng nhận tối ưu. Trên đồ thị hai phía hữu hạn, lập luận này cũng chứng minh số cạnh của ghép cặp lớn nhất bằng số đỉnh của phủ nhỏ nhất.

## Vận chuyển khay mẫu trên mạng có sức chứa

Mỗi cung $(u,v)$ có sức chứa $c_{uv}$ và lưu lượng $0\le f_{uv}\le c_{uv}$. Tại mỗi nút trung chuyển, tổng lưu lượng vào bằng tổng lưu lượng ra. Tại nguồn $s$, tổng ra trừ tổng vào bằng giá trị của luồng. Cộng các đẳng thức bảo toàn ở những nút còn lại cho thấy giá trị đó bằng tổng vào trừ tổng ra tại đích $t$. Trong bảng, công suất và lưu lượng đều tính bằng khay mỗi giờ.

| Cung | Sức chứa | Luồng đề xuất |
|---|---:|---:|
| $s\to a$ | 4 | 4 |
| $s\to b$ | 4 | 1 |
| $a\to c$ | 3 | 3 |
| $a\to d$ | 1 | 1 |
| $b\to c$ | 1 | 0 |
| $b\to d$ | 1 | 1 |
| $c\to t$ | 3 | 3 |
| $d\to t$ | 4 | 2 |

Tại $a$, bốn khay vào chia thành ba và một. Tại $b$, một khay vào đi tiếp đến $d$. Nút $c$ nhận ba rồi gửi ba. Nút $d$ nhận một từ $a$ và một từ $b$, rồi gửi hai đến $t$. Mỗi cung thỏa giới hạn, nên phương án khả thi và chuyển được năm khay mỗi giờ.

Một **lát cắt** chia các đỉnh thành tập $S$ chứa nguồn và phần bù chứa đích. Sức chứa lát cắt bằng tổng sức chứa của các cung **đi ra** khỏi $S$. Để tìm cận trên, cộng lưu lượng ròng đi ra ở tất cả đỉnh thuộc $S$. Các cung nội bộ xuất hiện với hai dấu trái nhau và triệt tiêu. Tại các đỉnh trừ nguồn, bảo toàn luồng cho đóng góp bằng 0. Giá trị luồng do đó bằng tổng lưu lượng đi ra qua lát cắt trừ tổng lưu lượng đi ngược vào. Mỗi số hạng đi ra không vượt sức chứa; các số hạng đi ngược vào không âm. Với $S=\{s,a,b,c\}$, ba cung đi ra là $a\to d$, $b\to d$, $c\to t$, cho tổng $1+1+3=5$. Luồng khả thi đạt đúng cận trên 5. Điều này đồng thời chứng minh tính cực đại của luồng và tính cực tiểu của sức chứa lát cắt.

**Mạng dư** mô tả cách điều chỉnh một phương án. Trên một cung có luồng $f$ và sức chứa $c$, khả năng tăng theo chiều thuận là $c-f$, khả năng giảm theo chiều ngược là $f$. Tìm đường từ nguồn đến đích mà mọi sức chứa dư đều dương. Chọn mức điều chỉnh bằng sức chứa dư nhỏ nhất trên đường đó, cộng cho các cung đi thuận và trừ cho các cung đi ngược. Mỗi nút trung gian vẫn bảo toàn luồng. Cung ngược trong mô hình dư cho phép rút lại một phần phân bổ trước đó mà không đòi hỏi nhà máy lắp băng tải chạy ngược.

Khi không thể tới đích trong mạng dư, lấy $S$ là toàn bộ đỉnh có thể tới từ nguồn. Mọi cung gốc đi ra qua lát cắt đều bão hòa, nếu không có thể duyệt thêm đến đầu kia. Mọi cung gốc đi ngược vào $S$ có lưu lượng bằng 0, vì nếu dương thì cung ngược tương ứng trong mạng dư lại cho phép ra khỏi $S$. Do đó luồng ròng bằng sức chứa lát cắt. Với sức chứa nguyên, bắt đầu từ luồng 0 và tăng dọc đường dư bảo toàn tính nguyên. Mỗi lần tăng ít nhất một đơn vị, còn tổng sức chứa ra khỏi nguồn hữu hạn, nên thuật toán dừng. Lập luận này bảo đảm dừng trong trường hợp nguyên. Muốn cận thời gian chỉ phụ thuộc số đỉnh và số cạnh, cần thêm phân tích cách chọn đường tăng.

## Làm trơn nhãn số trên đồ thị tương đồng vô hướng

Giả sử $w_{ij}=w_{ji}>0$ trên cạnh và bằng 0 ngoài cạnh. Trọng số lớn biểu thị hai mẫu nên có điểm gần nhau. Đặt $W=(w_{ij})$, lập ma trận đường chéo $D$ với $D_{ii}=\sum_jw_{ij}$ và ma trận Laplace của đồ thị $L=D-W$. Khai triển dạng toàn phương của vectơ điểm $z$, ghép hai chiều của mỗi cạnh, ta có

$$
z^\mathsf{T}Lz=\sum_{\{i,j\}\in E}w_{ij}(z_i-z_j)^2.
$$

Mỗi cạnh vô hướng được tính một lần. Vế phải không âm, bằng 0 đúng khi hai đầu của từng cạnh có cùng giá trị, tức $z$ hằng trên mỗi thành phần liên thông. Cố định điểm ở các đỉnh đã có nhãn, gọi là đỉnh neo. Chọn điểm các đỉnh còn lại để cực tiểu hóa năng lượng $E(z)=z^\mathsf{T}Lz/2$. Đạo hàm theo điểm tự do cho $\partial E/\partial z_i=\sum_jw_{ij}(z_i-z_j)$. Điều kiện dừng yêu cầu mỗi điểm tự do bằng trung bình có trọng số của điểm ở các đỉnh kề. Nếu mỗi thành phần có một đỉnh neo, hiệu giữa hai nghiệm khả thi phải triệt tiêu ở tất cả các neo. Hiệu khác 0 khi đó có năng lượng dương, vì một vectơ hằng trên thành phần và bằng 0 ở neo chỉ có thể bằng 0 trên cả thành phần. Bài toán lồi nghiêm ngặt theo các tọa độ tự do và hệ phương trình dừng có nghiệm duy nhất. Một thành phần hoàn toàn không có neo có thể dịch cùng một hằng số mà không đổi năng lượng.

Bốn mẫu A–B–C–D nối thành chuỗi với các trọng số 2, 1, 2. Cố định $z_A=0$ và $z_D=1$. Gọi $b=z_B,c=z_C$. Hai phương trình là $2b+(b-c)=0$, $(c-b)+2(c-1)=0$, hay $3b-c=0$, $3c-b=2$. Thế $c=3b$ vào phương trình thứ hai cho $b=1/4,c=3/4$. Năng lượng bằng $[2(1/4)^2+(1/2)^2+2(1/4)^2]/2=1/4$. Bước nhảy lớn nhất ở cạnh giữa có trọng số nhỏ nhất. Nếu nâng trọng số giữa lên 3 thì $5b-3c=0$ và $5c-3b=2$, dẫn đến $b=3/8,c=5/8$. Cạnh mạnh hơn kéo hai điểm tự do lại gần nhau.

Điểm số là kết quả nội suy theo các trọng số đã chọn. Muốn diễn giải thành xác suất lỗi đã hiệu chuẩn cần lập luận thống kê riêng. Với ngưỡng $1/2$, B và C vẫn rơi vào hai lớp khác nhau ở cả hai ví dụ, nhưng khoảng cách từ điểm số đến ngưỡng đã giảm. Việc công bố cả giá trị liên tục cho thấy tác động mà nhãn nhị phân che khuất. Quan hệ trung bình có trọng số cũng giải thích vì sao một nhãn neo sai nối bằng cạnh rất mạnh có thể làm sai kết quả của hàng xóm. Cách chuẩn hóa đặc trưng, cách chọn lân cận và độ tin cậy của nhãn neo đều cần được thử nghiệm.

## Bài tập và lời giải

1. **Dành một suất đào tạo.** Chọn đào tạo W tại J, W tại L, hoặc X tại J. Phương án nào làm tăng số người làm việc đồng thời?

   *Lời giải.* Đào tạo W tại L cho ghép bốn cạnh U–J, V–K, W–L, X–M. Với hai lựa chọn còn lại, U, V, W vẫn chỉ đủ chuyên môn ở J hoặc K. Chỉ hai trong ba người này nhận được trạm, nên tổng số không quá ba. Ghép ba cạnh cũ vẫn khả thi.

2. **Đầu tư vào cung nào?** Xét tăng sức chứa $s\to b$ từ 4 lên 5 hoặc tăng $b\to d$ từ 1 lên 2. Tính luồng cực đại trong mỗi trường hợp.

   *Lời giải.* Đầu tư vào $s\to b$ giữ nguyên lát cắt có sức chứa 5 và luồng 5 cũ vẫn khả thi. Với $b\to d$, tăng mỗi giá trị $f_{sb},f_{bd},f_{dt}$ thêm một. Ta có luồng khả thi 6 và lát cắt cũ có sức chứa mới $1+2+3=6$. Muốn khẳng định một khoản đầu tư có hiệu quả, phải chỉ ra cách tăng luồng thực tế cùng với cận trên mới.

3. **Thay mức tương đồng ở giữa.** Giữ trọng số ngoài là 2 và thay trọng số giữa bằng $k>0$. Tìm $b,c$ rồi xét hai giới hạn.

   *Lời giải.* Phản xạ chuỗi qua tâm và đổi mỗi điểm $z$ thành $1-z$ cho đúng bài toán ban đầu. Tính duy nhất suy ra $c=1-b$. Điều kiện ở B là $2b+k(b-c)=0$. Thế vào được $b=k/[2(1+k)]$ và $c=(2+k)/[2(1+k)]$. Khi $k$ tiến về 0, hai điểm tiến về 0 và 1. Khi $k$ tăng vô hạn, cả hai tiến về $1/2$. Với $k$ hữu hạn, độ chênh chính xác bằng $1/(1+k)$.

4. **Thiếu một đỉnh neo.** Thêm thành phần gồm hai đỉnh E, F nối bằng cạnh trọng số 3, chưa có nhãn nào. Mô tả tất cả nghiệm, rồi xét khi cố định $z_F=0{,}7$.

   *Lời giải.* Hạng bổ sung là $3(z_E-z_F)^2/2$. Mọi cặp $z_E=z_F$ đều cực tiểu hóa hạng này, độc lập với chuỗi ban đầu. Khi cố định F tại $0{,}7$, nghiệm duy nhất trên thành phần mới có $z_E=0{,}7$. Nghiệm của thành phần cũ được giữ nguyên.

**Thực hành.** Từ thư mục gốc chạy chương trình trong liên kết dưới đây. Chương trình kiểm tra ghép cặp và phủ trên bảng chuyên môn, liệt kê các lát cắt, kiểm tra bảo toàn luồng và đối chiếu các phương trình làm trơn bằng số hữu tỉ chính xác. [Mã Python](../../labs/en/02_discrete_mathematics.py)
