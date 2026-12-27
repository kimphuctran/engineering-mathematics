# Phần II. Toán rời rạc

Một quyết định có thể đúng hoặc sai, hai công việc có thể phụ thuộc nhau, một tuyến vận chuyển có thể đi qua nhiều trạm. Từ các đối tượng hữu hạn như vậy, người kỹ sư có thể lập đặc tả, kiểm tra tính nhất quán và tính ra một phương án thực hiện. Năm bài dưới đây bắt đầu ở mức một quyết định và kết thúc ở mức toàn mạng.

## Bài 6. Mệnh đề, tập hợp và đặc tả một quyết định

### Từ yêu cầu vận hành đến công thức

Một bàn kiểm tra chỉ ghi nhận phiếu khi có yêu cầu, mã phiếu hợp lệ và có thể đối chiếu mã hàng. Việc đối chiếu có thể dùng danh mục trực tuyến hoặc bản lưu còn hiệu lực. Đặt $R$ là “có yêu cầu”, $I$ là “mã phiếu hợp lệ”, $D$ là “đọc được danh mục trực tuyến” và $V$ là “có bản lưu còn hiệu lực”. Mỗi biến nhận giá trị 0 hoặc 1. Gọi $A$ là mệnh đề “ghi nhận phiếu”. Đặc tả đầy đủ gồm cả điều kiện cần lẫn điều kiện đủ:

$$
A \;\Longleftrightarrow\; R\land I\land(D\lor V).
$$

Phép “hoặc” ở đây bao gồm trường hợp cả hai nguồn cùng dùng được. Đòi hỏi đúng một nguồn sẽ khiến phiếu hợp lệ bị từ chối khi kết nối mạng tốt và bản lưu vẫn còn hiệu lực. Mệnh đề $A\Rightarrow I$ phát biểu một yêu cầu yếu hơn: nó cấm nhận phiếu có mã sai, nhưng một chương trình từ chối mọi phiếu vẫn thỏa yêu cầu đó. Để đánh giá chương trình, cần kiểm tra cả những trường hợp phải nhận.

### Đếm trạng thái và tìm phản ví dụ

Không gian mô hình là $\Omega=\{0,1\}^4$. Đồng nhất mỗi mệnh đề với tập những trạng thái làm nó đúng. Khi đó $\land$ ứng với giao, $\lor$ ứng với hợp, còn phủ định ứng với phần bù trong $\Omega$. Nếu $R=I=1$, bốn cặp $(D,V)$ là $(0,0),(0,1),(1,0),(1,1)$, trong đó ba cặp cuối cho kết quả nhận. Mọi bộ có $R=0$ hoặc $I=0$ đều bị từ chối. Như vậy có ba bộ nhận trong 16 bộ có thể. Muốn suy ra xác suất nhận từ tỉ lệ này còn phải biết phân phối của các trạng thái trong vận hành.

Giả sử lập trình viên viết $B=(R\land I\land D)\lor V$. Với bộ $(0,1,0,1)$, ta có $A=0$, $B=1$. Có thể đếm hết các sai khác bằng cách xét $V$. Nếu $V=0$, hai biểu thức trùng nhau. Nếu $V=1$, $B$ luôn đúng còn $A$ đòi hỏi $R=I=1$. Ba cặp $(R,I)$ vi phạm điều kiện ấy, và $D$ vẫn nhận hai giá trị. Biểu thức $B$ vì thế nhận thừa sáu trạng thái và không bỏ sót trạng thái nào phải nhận. Một phản ví dụ đủ bác bỏ tính tương đương, còn phép phân hoạch vừa rồi cho biết toàn bộ phạm vi sai.

### Bài tập và lời giải

1. **Thiết kế thông báo từ chối.** Viết điều kiện từ chối và liệt kê các nguyên nhân có thể hiển thị. Nếu hai nguyên nhân cùng xuất hiện, công thức có quy định thông báo nào hiện trước không?

   *Lời giải.* Theo luật De Morgan, $\neg A=\neg R\lor\neg I\lor(\neg D\land\neg V)$. Ba lý do tương ứng là thiếu yêu cầu, mã sai và cả hai nguồn đối chiếu đều không dùng được. Phép hợp cho phép nhiều nguyên nhân đồng thời. Thứ tự hiển thị cần một quy tắc ưu tiên riêng.

2. **Kiểm thử khi có quan hệ giữa các đầu vào.** Trong một phiên thử, cứ khi nào $V=1$ thì cũng có $I=1$. Trong số sáu trạng thái bị nhận thừa ở trên, bao nhiêu trạng thái còn có thể xuất hiện?

   *Lời giải.* Chỉ còn cặp $(R,I)=(0,1)$ với $V=1$. Hai lựa chọn của $D$ cho hai trạng thái. Ràng buộc của phiên thử che khuất bốn trạng thái sai khác còn lại.

**Thực hành.** Hàm `chap_nhan` trong [mã thực hành](../labs/02_toan_roi_rac.py) hiện thực đặc tả. Vòng lặp ở `main` duyệt đủ 16 bộ. Thêm điều kiện $V\Rightarrow I$ khi đếm và đối chiếu kết quả với bài tập 2.

## Bài 7. Quan hệ thứ tự và lịch công việc

### Từ tiền nhiệm trực tiếp đến thứ tự bộ phận

Cho $X$ là tập các công việc của một đợt nghiệm thu. Vẽ một cung $u\to v$ khi phải kết thúc $u$ trước lúc bắt đầu $v$. Danh sách tiền nhiệm thường chỉ chứa các ràng buộc trực tiếp: nếu đã có $u\to v$ và $v\to w$ thì quan hệ giữa $u$ và $w$ đã được suy ra. Định nghĩa $u\preceq v$ khi $u=v$ hoặc tồn tại một đường có hướng từ $u$ đến $v$. Quan hệ này phản xạ nhờ trường hợp bằng nhau, bắc cầu nhờ phép ghép hai đường. Trên đồ thị không có chu trình, nó còn phản đối xứng: hai việc phân biệt không thể cùng đi tới nhau, vì ghép hai đường khi ấy tạo thành một vòng có hướng. Vậy $\preceq$ là một quan hệ thứ tự bộ phận.

Hai công việc không so sánh được theo $\preceq$ có thể đổi chỗ trong một số thứ tự thực hiện hợp lệ. Muốn cho chúng chạy song song còn cần nhân lực và thiết bị phù hợp. Trong bài toán sau, giả sử mỗi việc có đủ nguồn lực để bắt đầu ngay khi các tiền nhiệm đã xong. Chọn mốc thời gian bằng 0, thời lượng không âm, biết trước và cố định.

### Ví dụ tính lịch nghiệm thu sớm nhất

| Việc | Nội dung | Tiền nhiệm | Thời lượng (giờ) | Bắt đầu – kết thúc sớm |
|---|---|---|---:|---|
| A | Nạp sơ đồ | — | 2 | 0–2 |
| B | Chỉnh camera | A | 5 | 2–7 |
| C | Gá mẫu | A | 3 | 2–5 |
| D | Chụp mẫu | B, C | 4 | 7–11 |
| E | Đối chiếu phiếu mẫu | C | 2 | 5–7 |
| F | Nghiệm thu | D, E | 1 | 11–12 |

Gọi $s_v,f_v,t_v$ lần lượt là lúc bắt đầu sớm, lúc kết thúc sớm và thời lượng của việc $v$. Đặt $s_v=0$ khi $v$ không có tiền nhiệm. Với các việc còn lại,

$$
s_v=\max_{u\to v} f_u,\qquad f_v=s_v+t_v.
$$

Bất cứ lịch hợp lệ nào cũng phải chờ tiền nhiệm kết thúc muộn nhất. Ngược lại, do giả thiết đủ nguồn lực, bắt đầu ngay ở thời điểm cực đại đó tạo ra một lịch thực hiện được. Xử lý các việc theo một thứ tự tôpô, tức mọi tiền nhiệm đều được xử lý trước việc kế tiếp, cho ta bảng trên. Chẳng hạn $s_D=\max(7,5)=7$. Chuỗi $A,B,D,F$ có tổng thời lượng 12 giờ. Mọi lịch đều phải chứa đủ các việc trong chuỗi theo đúng thứ tự, nên 12 giờ là một cận dưới. Lịch đã dựng đạt đúng cận ấy. Đây là cách nhận diện một đường găng và đồng thời chứng minh thời gian hoàn thành tối thiểu của mô hình.

### Bài tập và lời giải

1. **Chậm gá mẫu.** Tăng thời lượng việc C lên 6 giờ. Thời gian nghiệm thu tăng bao nhiêu? Vì sao không tăng đủ 3 giờ?

   *Lời giải.* C xong ở giờ 8. D thực hiện từ 8 đến 12, E từ 8 đến 10, F từ 12 đến 13. Tổng thời gian tăng 1 giờ. Ban đầu C xong ở giờ 5 và D phải chờ B đến giờ 7, nên 2 giờ chậm đầu tiên được hấp thụ.

2. **Thêm một điều kiện.** Trở lại thời lượng ban đầu. Nếu E phải chờ thêm B thì thời gian hoàn thành thay đổi thế nào? Nếu ghi nhầm rằng A phải chờ F thì sao?

   *Lời giải.* Với $B\to E$, E chạy từ 7 đến 9, F vẫn chờ D đến giờ 11, nên thời điểm cuối vẫn là 12. Cung $F\to A$ tạo chu trình qua A, B, D và F. Các thời lượng dương trên chu trình khiến điều kiện thời gian mâu thuẫn.

**Thực hành.** Hàm `lich_som` trong [mã thực hành](../labs/02_toan_roi_rac.py) đếm số tiền nhiệm còn lại của từng việc. Khi số này về 0, thời điểm bắt đầu đã xác định. Nếu vẫn còn việc sau khi hết việc sẵn sàng, hàm báo chu trình.

## Bài 8. Phép đếm và nguyên lý bao hàm – loại trừ

### Phải xác định thế nào là một kết quả

Một phòng thí nghiệm có sáu cảm biến phân biệt, cần lấy hai chiếc. Nếu chiếc đầu làm chuẩn và chiếc sau làm đối chứng, có $6\cdot5=30$ cách gán. Nếu hai chiếc chỉ được đóng vào cùng một hộp, đổi thứ tự lấy không làm đổi kết quả, nên có $30/2=15$ hộp khả dĩ. Tổng quát, số dãy gồm $k$ đối tượng phân biệt lấy từ $n$ đối tượng không hoàn lại là $n!/(n-k)!$. Mỗi nhóm $k$ phần tử tạo đúng $k!$ dãy, do đó số nhóm là $\binom{n}{k}=n!/[k!(n-k)!]$. Dùng quy tắc cộng cho các nhóm trường hợp chỉ hợp lệ trực tiếp khi các nhóm rời nhau.

Trong kiểm soát chất lượng, một phiếu có thể mang nhiều cờ. Gọi $A,B,C$ lần lượt là tập mã phiếu có cờ sai kích thước, xước bề mặt và thiếu ký hiệu. Các số đếm theo từng cột lúc này là số lượt gắn cờ. Để tìm số phiếu cần xem lại, phải đếm các mã khác nhau trong hợp. Nguyên lý bao hàm – loại trừ cho ba tập có dạng

$$
|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|.
$$

Một phiếu có một cờ được cộng một lần ở tổng đầu. Phiếu có hai cờ được cộng hai lần rồi trừ một lần. Phiếu có ba cờ được cộng ba lần, trừ ba lần, sau đó cộng lại một lần. Mỗi phiếu trong hợp do đó có hệ số đúng bằng 1 và phiếu ngoài hợp có hệ số 0. Lập luận này cũng chỉ ra vì sao các số liệu “có cả A và B” phải bao gồm phiếu có thêm C.

### Ví dụ đối soát một bảng kiểm

Trong 120 phiếu phân biệt, số phiếu mang từng cờ A, B, C là 26, 18, 14. Các giao đôi AB, AC, BC lần lượt có 8, 5, 4 phiếu. Có 2 phiếu mang đủ ba cờ. Vậy $26+18+14-8-5-4+2=43$ phiếu có ít nhất một cờ và $120-43=77$ phiếu không có cờ. Nếu muốn phân công kiểm tra theo số loại lỗi, nhóm có đúng hai cờ gồm $(8-2)+(5-2)+(4-2)=11$ phiếu. Nhóm đúng một cờ có $43-11-2=30$ phiếu. Phép kiểm tra chéo $30+2\cdot11+3\cdot2=58$ khớp tổng số lượt gắn cờ $26+18+14$.

### Bài tập và lời giải

1. **Chọn dụng cụ.** Trong sáu cảm biến có hai chiếc đo nhiệt độ. Có bao nhiêu hộp hai chiếc chứa đúng một cảm biến nhiệt độ? Nếu chọn đều trong tất cả các hộp, xác suất là bao nhiêu?

   *Lời giải.* Chọn một trong hai chiếc nhiệt độ và một trong bốn chiếc còn lại tạo $2\cdot4=8$ hộp. Không cần chia 2 vì mỗi hộp đã xác định duy nhất chiếc nào thuộc mỗi nhóm. Trong 15 hộp đồng xác suất, xác suất cần tìm bằng $8/15$.

2. **Đọc đúng tên cột.** Nếu các cột 8, 5, 4 được định nghĩa là số phiếu có *đúng* cặp tương ứng và vẫn có 2 phiếu đủ ba cờ, hãy tính lại số phiếu có ít nhất một cờ. Giữ nguyên các tổng đơn.

   *Lời giải.* Các giao đôi bao hàm nay là 10, 7 và 6. Thế vào công thức cho $58-(10+7+6)+2=37$. Cũng có thể trừ một lượt thừa cho từng phiếu đúng hai cờ và hai lượt thừa cho từng phiếu đủ ba cờ: $58-17-4=37$.

**Thực hành.** Hàm `thong_ke_co` trong [mã thực hành](../labs/02_toan_roi_rac.py) nhận ba tập mã phiếu, tính bao hàm – loại trừ rồi kiểm tra bằng cách duyệt từng mã trong hợp. Các mã trong ví dụ được tạo giả lập để có đúng các số đếm đã cho.

## Bài 9. Quy nạp và hệ thức truy hồi

### Mô hình hóa bằng từ nhị phân

Trong một chuỗi $n$ khe thời gian, bộ thu có thể đo ở từng khe (ký hiệu 1) hoặc nghỉ (ký hiệu 0). Sau mỗi lần đo phải có ít nhất một khe nghỉ trước lần đo tiếp theo. Giả sử thiết bị sẵn sàng lúc bắt đầu và được phép kết thúc chuỗi ngay sau phép đo cuối. Cần đếm số lịch hợp lệ để quyết định có thể liệt kê tất cả lịch trong một thí nghiệm ngắn hay phải chuyển sang tính gián tiếp. Đặt $a_n$ là số chuỗi độ dài $n$ không chứa hai số 1 kề nhau. Quy ước $a_0=1$, vì có duy nhất lịch rỗng. Hai lịch 0 và 1 cho $a_1=2$.

Với $n\ge2$, chia các lịch thành hai lớp theo khe cuối. Nếu khe cuối là 0, xóa nó cho bất kỳ lịch hợp lệ độ dài $n-1$, và luôn có thể nối lại 0. Nếu khe cuối là 1, hai khe cuối bắt buộc là 01. Xóa cả hai cho bất kỳ lịch hợp lệ độ dài $n-2$, và nối lại 01 luôn giữ tính hợp lệ. Hai phép xóa có phép nghịch đảo và hai lớp rời nhau, nên

$$
a_n=a_{n-1}+a_{n-2},\qquad (a_0,a_1)=(1,2).
$$

Lý do cần chỉ rõ phép nối lại là thao tác xóa đơn thuần chỉ tạo ra một ánh xạ, chưa cho phép kết luận hai tập có cùng số phần tử. Ở đây số 0 đứng trước số 1 cuối đã tách nó khỏi mọi phép đo trong tiền tố.

### Từ chứng minh đến thuật toán

Từ trái sang phải, các giá trị $a_0,\dots,a_6$ là $1,2,3,5,8,13,21$. Với năm khe có 13 lịch trong tổng số $2^5=32$ chuỗi bit. Có thể duyệt 32 chuỗi rồi lọc, nhưng với $n$ lớn lên, số ứng viên của phép duyệt tăng gấp đôi mỗi khi thêm một khe. Tính truy hồi chỉ cần $n$ bước cộng và hai số nguyên đang lưu. Kích thước của các số nguyên tăng cùng $n$, nên “$n$ bước cộng” là phát biểu về số phép toán, chưa tính chi phí từng bit.

Để kiểm tra vòng lặp, giữ một cặp $(p,q)$, khởi tạo $(1,2)$ và cập nhật đồng thời thành $(q,p+q)$. Bất biến là sau $j$ lần cập nhật, cặp bằng $(a_j,a_{j+1})$. Mệnh đề đúng khi $j=0$. Nếu đúng ở $j$, hệ thức truy hồi cho $p+q=a_{j+2}$, nên mệnh đề cũng đúng ở $j+1$. Theo quy nạp, thành phần đầu sau $n$ lần chính là kết quả. Gán lần lượt mà dùng luôn $p$ mới để tính $q$ sẽ phá vỡ bước suy ra này.

### Bài tập và lời giải

1. **Lịch vòng.** Bộ thu lặp nguyên một lịch năm khe nhiều lần. Trong 13 lịch tuyến tính, bao nhiêu lịch có thể lặp mà vẫn thỏa thời gian nghỉ?

   *Lời giải.* Phải bỏ các lịch có cả khe đầu lẫn khe cuối bằng 1. Khi đó khe thứ hai và thứ tư bằng 0, khe giữa có hai khả năng. Có $13-2=11$ lịch tuần hoàn hợp lệ khi phân biệt vị trí gốc của chu kỳ.

2. **Lịch có đúng hai phép đo.** Với $n=6$, có bao nhiêu lịch đo đúng hai lần? Hãy tìm một công thức cho đúng $k$ lần đo.

   *Lời giải.* Gọi $1\le i_1<\cdots<i_k\le n$ là vị trí đo. Điều kiện $i_{r+1}\ge i_r+2$ tương đương dãy $j_r=i_r-(r-1)$ tăng nghiêm ngặt từ 1 đến nhiều nhất $n-k+1$. Đổi lại $i_r=j_r+(r-1)$ phục hồi lịch ban đầu. Có $\binom{n-k+1}{k}$ lịch khi $1\le k\le\lceil n/2\rceil$, một lịch nếu $k=0$, và không có lịch nếu $k>\lceil n/2\rceil$. Với sáu khe và hai lần đo, kết quả là $\binom52=10$.

**Thực hành.** Hàm `dem_lich` trong [mã thực hành](../labs/02_toan_roi_rac.py) sử dụng bất biến trên. Phần chạy thử so sánh với liệt kê trực tiếp ở mọi độ dài từ 0 đến 8, kể cả lịch rỗng.

## Bài 10. Đồ thị có trọng số và đường đi ngắn nhất

### Mô hình mạng vận chuyển

Một xe chuyển mẫu từ kho S đến bàn thử T. Các ngã rẽ là đỉnh, đoạn đường cho phép đi là cung có hướng, trọng số là thời gian đi tính bằng phút. Giả sử các thời gian cố định, cộng được dọc tuyến và không âm. Với các cung sau, chiều ngược lại chỉ hợp lệ nếu có một cung riêng. T không có cung đi ra.

| Đỉnh xuất phát | Các đỉnh đến và thời gian (phút) |
|---|---|
| S | A (4), B (2) |
| B | A (1), C (5), D (8) |
| A | C (2), D (7) |
| C | D (1), T (6) |
| D | T (3) |

Một tuyến ít cung có thể đi lâu hơn một tuyến nhiều cung. Chẳng hạn $S,A,C,T$ có ba cung và tốn $4+2+6=12$ phút. Để tối thiểu tổng thời gian, thuật toán Dijkstra giữ nhãn tạm thời $d(v)$ bằng độ dài tuyến ngắn nhất *đã tìm thấy* đến $v$. Khởi tạo $d(S)=0$, các nhãn khác bằng $+\infty$. Ở mỗi lượt, chốt đỉnh chưa chốt có nhãn hữu hạn nhỏ nhất, gọi là $u$. Với từng cung $(u,v)$ có trọng số $w(u,v)$, thay $d(v)$ bằng $d(u)+w(u,v)$ nếu giá trị mới nhỏ hơn nhãn cũ, đồng thời nhớ đỉnh trước của $v$.

### Tại sao có thể chốt nhãn?

Giả sử nhãn các đỉnh đã chốt là tối ưu. Xét một đường bất kỳ từ S tới $u$ và lấy $x$ là đỉnh chưa chốt đầu tiên trên đường ấy. Sau lượt đầu ở S, đỉnh đứng ngay trước $x$ đã chốt, nên cung vào $x$ đã được xét. Khi đó nhãn $d(x)$ không lớn hơn độ dài đoạn từ S đến $x$ trên đường đang xét. Theo cách chọn $u$, ta có $d(u)\le d(x)$. Các trọng số còn lại không âm nên độ dài cả đường ít nhất bằng độ dài đoạn tới $x$, do đó ít nhất bằng $d(u)$. Mặt khác, nhãn hữu hạn đại diện cho một đường thực có độ dài $d(u)$. Hai bất đẳng thức chứng minh nhãn của $u$ là tối ưu. Với S, kết luận đúng ngay từ đầu vì đường rỗng có độ dài 0.

### Lần vết trên dữ liệu

| Đỉnh vừa chốt | Nhãn tại lúc chốt | Nhãn được cải thiện sau khi xét các cung ra |
|---|---:|---|
| S | 0 | A = 4, B = 2 |
| B | 2 | A = 3, C = 7, D = 10 |
| A | 3 | C = 5 |
| C | 5 | D = 6, T = 11 |
| D | 6 | T = 9 |
| T | 9 | Dừng |

Dừng khi lần đầu *gán* nhãn cho T sẽ trả lời 11 phút. Chỉ khi *chốt* T mới có chứng minh tối ưu. Truy ngược các đỉnh trước từ T về S rồi đảo thứ tự cho tuyến $S,B,A,C,D,T$ với tổng $2+1+2+1+3=9$ phút. Nếu hàng đợi hết trước khi chốt T, dữ liệu hiện có không cho phép đến T từ S.

### Bài tập và lời giải

1. **Cấm một chiều đường.** Nếu cung $C\to D$ đóng, cần bao nhiêu phút để tới T?

   *Lời giải.* Đến C sớm nhất vẫn là 5 phút qua $S,B,A,C$. Đến D sớm nhất là 10 phút theo $S,B,D$ hoặc $S,B,A,D$. Hai đường vào T có chi phí tốt nhất $5+6=11$ và $10+3=13$. Chọn $S,B,A,C,T$.

2. **Hai tuyến cùng tối ưu.** Mở lại $C\to D$ và giảm thời gian $S\to A$ từ 4 xuống 3. Tìm hai đường tối ưu. Cần thay đổi dữ liệu nào nếu phải báo cáo mọi tuyến tối ưu?

   *Lời giải.* Có thể đi thẳng $S,A$ hoặc qua $S,B,A$ trong 3 phút, sau đó theo $A,C,D,T$ trong 6 phút. Hai tuyến đều có tổng 9. Khi có phép cập nhật bằng nhãn đang giữ, cần lưu thêm đỉnh trước thay vì chỉ lưu một đỉnh. Trong ví dụ trọng số dương, khoảng cách giảm nghiêm ngặt khi truy ngược nên việc lần vết không gặp chu trình.

**Thực hành.** Hàm `duong_ngan_nhat` trong [mã thực hành](../labs/02_toan_roi_rac.py) trả về thời gian và dãy đỉnh của một tuyến. Thử đổi hướng truy vấn thành T đến S rồi giải thích kết quả bằng danh sách cung.

### Quyết định rời rạc làm thay đổi rủi ro

Phương án kiểm tra là một tập con các công việc. Mỗi lượt có một chỉ báo riêng, nhưng quyết định kiểm tra lượt đó còn phụ thuộc vào chỉ báo của hai lượt khác. Hãy tìm hai bộ ba chỉ báo có cùng giá trị đầu mà quyết định dành cho lượt đầu lại khác nhau. [Giải trên dữ liệu của xưởng dệt](vi/13-hclm-decision-lab.md)
