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

### Hai quy tắc nhận dạng ảnh khác nhau ở đâu?

Với mệnh đề $P$, gọi $T(P)$ là tập các bộ giá trị làm $P$ đúng. Muốn chứng minh $P$ tương đương $Q$, ta chứng minh hai bao hàm giữa $T(P)$ và $T(Q)$. Muốn bác bỏ $P\Rightarrow Q$, chỉ cần tìm một điểm của $T(P)$ nằm ngoài $T(Q)$. Có lúc cảm biến chỉ sinh dữ liệu thuộc một miền $H$. Khi đó điều cần chứng minh cho cảm biến ấy là $T(P)\cap H=T(Q)\cap H$. Việc ghi rõ $H$ quyết định liệu người vận hành có được dùng lại kết luận khi đổi thiết bị hay không.

Một bộ phân loại đưa ảnh linh kiện vào hàng chờ kiểm tra thủ công. Các cờ nhị phân $s,d,h$ lần lượt chỉ vết trên bề mặt, sai lệch kích thước và độ tin cậy của phép đo. Xét $P=(s\land h)\lor(d\land h)$. Mọi ảnh đi vào hàng chờ đều có $h=1$ và ít nhất một trong hai dấu hiệu $s,d$. Chiều ngược lại, nếu phép đo đáng tin và ít nhất một dấu hiệu xuất hiện thì ít nhất một hội trong biểu thức ban đầu đúng. Vì thế có thể viết $P=h\land(s\lor d)$ và chỉ kiểm tra độ tin cậy một lần.

Một phiên bản phần mềm đổi điều kiện thành $Q=(s\land h)\lor d$. Mỗi ảnh mà $P$ chọn đều được $Q$ chọn. Muốn tìm trường hợp bổ sung, đặt $Q=1$ đồng thời $P=0$. Nếu $h=1$, hai công thức trùng nhau. Nếu $h=0$, công thức cũ luôn bằng 0 còn công thức mới bằng $d$. Toàn bộ tập bất đồng do đó là $\{d=1,h=0\}$, với $s$ tùy ý. Mệnh đề phản đảo $\neg Q\Rightarrow\neg P$ cho biết chỉ cần xem trong hàng chờ của phiên bản mới khi tìm quyết định bị thay đổi. Mệnh đề đảo $Q\Rightarrow P$ sai chính trên hai bộ vừa tìm.

Giả sử kiểm tra 100 ảnh khác nhau. Trong 40 ảnh có phép đo thiếu tin cậy, sáu ảnh báo sai lệch kích thước. Trong 60 ảnh có phép đo đáng tin, 20 ảnh mang ít nhất một dấu hiệu. Hàng chờ tăng từ 20 lên 26. Tỷ lệ quyết định thay đổi trên tập đã kiểm tra là $6/100$, còn tỷ lệ ảnh bổ sung trong hàng chờ mới là $6/26$. Nếu muốn nói đến tỷ lệ phân loại sai, cần nhãn lỗi được xác nhận độc lập trên từng ảnh. Tám ô của bảng chân trị cho biết phần mềm có thể đổi quyết định ở đâu. Tần số ảnh tại từng ô mới cho biết ảnh hưởng tới khối lượng công việc thực tế.

### Bài tập và lời giải

1. **Thiết kế thông báo từ chối.** Viết điều kiện từ chối và liệt kê các nguyên nhân có thể hiển thị. Nếu hai nguyên nhân cùng xuất hiện, công thức có quy định thông báo nào hiện trước không?

   *Lời giải.* Theo luật De Morgan, $\neg A=\neg R\lor\neg I\lor(\neg D\land\neg V)$. Ba lý do tương ứng là thiếu yêu cầu, mã sai và cả hai nguồn đối chiếu đều không dùng được. Phép hợp cho phép nhiều nguyên nhân đồng thời. Thứ tự hiển thị cần một quy tắc ưu tiên riêng.

2. **Kiểm thử khi có quan hệ giữa các đầu vào.** Trong một phiên thử, cứ khi nào $V=1$ thì cũng có $I=1$. Trong số sáu trạng thái bị nhận thừa ở trên, bao nhiêu trạng thái còn có thể xuất hiện?

   *Lời giải.* Chỉ còn cặp $(R,I)=(0,1)$ với $V=1$. Hai lựa chọn của $D$ cho hai trạng thái. Ràng buộc của phiên thử che khuất bốn trạng thái sai khác còn lại.

**Thực hành.** Hàm `chap_nhan` trong [mã thực hành](../labs/02_toan_roi_rac.py) hiện thực đặc tả. Vòng lặp ở `main` duyệt đủ 16 bộ. Thêm điều kiện $V\Rightarrow I$ khi đếm và đối chiếu kết quả với bài tập 2.

### Bài tập mở rộng và lời giải

3. **Rút gọn phụ thuộc vào quy ước mã hóa.** Thiết bị đảm bảo $d\Rightarrow h$. Chứng minh hai phiên bản tương đương trên dữ liệu thiết bị. Điều gì xảy ra nếu bản cập nhật dùng $d=1,h=0$ để mã hóa lỗi đo?

   *Lời giải.* Trên miền cho phép, $d=d\land h$. Thế vế phải vào $Q$ thu được $P$. Quy ước mới mở rộng miền dữ liệu. Kiểm thử với $(s,d,h)=(0,1,0)$ cho $P=0,Q=1$, bác bỏ kết luận cũ trên miền mới.

4. **Dựng bộ bỏ phiếu hai trên ba.** Khi ít nhất hai cờ đúng thì chuyển ảnh đến người kiểm tra. Viết quy tắc bằng phép hội và tuyển. So sánh với $P$.

   *Lời giải.* Quy tắc là $(s\land d)\lor(s\land h)\lor(d\land h)$. Bất kỳ hai cờ đúng nào cũng tạo thành một trong ba cặp. Hai hội cuối hợp lại thành $P$. Cặp đầu bổ sung đúng một trường hợp $s=d=1,h=0$ vì bộ cả ba cờ đúng đã được $P$ chọn.

**Thực hành.** Dùng hàm `accept_record` trong [mã thực hành mở rộng](../labs/en/02_discrete_mathematics.py) để duyệt 16 trạng thái của đặc tả hồ sơ đầu bài. Sau đó lập tám hàng cho ví dụ ảnh. Nhân tần số từng hàng với chỉ báo $P\ne Q$ rồi cộng, kiểm tra lại số sáu ở ví dụ trên.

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

### Từ chứng minh tồn tại đến thuật toán sắp xếp tôpô

Một đồ thị có hướng hữu hạn không có chu trình phải có ít nhất một đỉnh với bậc vào bằng 0. Thật vậy, nếu mọi đỉnh đều có tiền nhiệm, xuất phát tại một đỉnh và lần ngược theo các cung đi vào. Số đỉnh hữu hạn nên cuối cùng sẽ gặp lại một đỉnh. Đoạn đi giữa hai lần gặp tạo thành chu trình có hướng, trái giả thiết. Xóa một đỉnh bậc vào 0 cùng các cung đi ra của nó. Đồ thị còn lại vẫn không có chu trình và ít hơn một đỉnh. Lặp lại đến hết, thứ tự xóa là một thứ tự tôpô. Ngược lại, nếu tồn tại thứ tự trong đó mỗi cung luôn đi từ vị trí nhỏ đến vị trí lớn, ta không thể đi theo các cung rồi quay lại vị trí xuất phát.

Để biến chứng minh thành chương trình, lưu tại mỗi đỉnh số tiền nhiệm chưa xử lý và khởi tạo hàng đợi bằng các đỉnh có số đếm bằng 0. Khi lấy một đỉnh ra, giảm số đếm của từng đỉnh kế tiếp. Chỉ đưa đỉnh kế tiếp vào hàng đợi khi giá trị chuyển về 0. Nếu biểu diễn đồ thị bằng danh sách kề, khởi tạo và duyệt có tổng chi phí $O(|V|+|E|)$ vì mỗi đỉnh được lấy ra một lần, mỗi cung gây một phép giảm. Nếu hết đỉnh sẵn sàng mà vẫn còn việc, phần chưa xử lý chứa ít nhất một chu trình. Một việc bị mắc kẹt có thể chỉ nằm sau chu trình, do đó thông báo lỗi không đủ để kết luận mọi việc còn lại đều nằm trên chu trình.

### Một giá trị dùng chung trong đồ thị tính toán của mô hình học

Cho $x=3,w=2,b=-1,y=4$. Tính $u=wx$, $z=u+b$, $r=z-y$, mất mát $\ell=r^2/2$ và số đo giám sát $m=z^2$. Vẽ một cung từ toán hạng đến đại lượng sử dụng nó. Hai thứ tự $u,z,r,\ell,m$ và $u,z,m,r,\ell$ đều cho $u=6,z=5,r=1,\ell=1/2,m=25$. Điều kiện là mỗi phép tính đọc toán hạng mà không sửa giá trị dùng chung. Nhờ vậy chỉ cần tính $z$ một lần rồi chuyển kết quả cho cả hai nhánh.

Xét đầu ra vô hướng $F=\ell+m$. Ký hiệu $\bar v=\partial F/\partial v$. Đi ngược thứ tự tôpô, nếu $a=g(v)$ thì đỉnh $a$ đóng góp $\bar a\,g'(v)$ vào $\bar v$. Cộng tất cả đóng góp tại một đỉnh trước khi truyền tiếp. Tại $z$, nhánh mất mát cho $r=1$ còn nhánh giám sát cho $2z=10$. Vậy $\bar z=11$, $\bar u=11$ và $\bar w=11x=33$. Đạo hàm trực tiếp của $(wx+b-y)^2/2+(wx+b)^2$ theo $w$ là $x[(wx+b-y)+2(wx+b)]$, khớp phép tính trên. Nếu đại lượng huấn luyện chỉ là $\ell$ còn $m$ chỉ được ghi nhật ký, đạo hàm cập nhật $w$ bằng $xr=3$. Lựa chọn đầu ra cần vi phân là một phần trong đặc tả huấn luyện.

### Bài tập và lời giải

1. **Chậm gá mẫu.** Tăng thời lượng việc C lên 6 giờ. Thời gian nghiệm thu tăng bao nhiêu? Vì sao không tăng đủ 3 giờ?

   *Lời giải.* C xong ở giờ 8. D thực hiện từ 8 đến 12, E từ 8 đến 10, F từ 12 đến 13. Tổng thời gian tăng 1 giờ. Ban đầu C xong ở giờ 5 và D phải chờ B đến giờ 7, nên 2 giờ chậm đầu tiên được hấp thụ.

2. **Thêm một điều kiện.** Trở lại thời lượng ban đầu. Nếu E phải chờ thêm B thì thời gian hoàn thành thay đổi thế nào? Nếu ghi nhầm rằng A phải chờ F thì sao?

   *Lời giải.* Với $B\to E$, E chạy từ 7 đến 9, F vẫn chờ D đến giờ 11, nên thời điểm cuối vẫn là 12. Cung $F\to A$ tạo chu trình qua A, B, D và F. Các thời lượng dương trên chu trình khiến điều kiện thời gian mâu thuẫn.

**Thực hành.** Hàm `lich_som` trong [mã thực hành](../labs/02_toan_roi_rac.py) đếm số tiền nhiệm còn lại của từng việc. Khi số này về 0, thời điểm bắt đầu đã xác định. Nếu vẫn còn việc sau khi hết việc sẵn sàng, hàm báo chu trình.

### Bài tập mở rộng và lời giải

3. **Đếm số thứ tự tính.** Với bốn đầu vào đã biết, năm đại lượng dẫn xuất có bao nhiêu thứ tự hợp lệ? Tìm các cặp không so sánh được theo quan hệ phụ thuộc.

   *Lời giải.* Hai vị trí đầu buộc là $u,z$. Sau đó chỉ còn ràng buộc $r$ đứng trước $\ell$. Có thể đặt $m$ trước $r$, giữa $r,\ell$, hoặc sau $\ell$. Có ba thứ tự, với hai cặp không so sánh được $(m,r)$ và $(m,\ell)$.

4. **Đánh chỉ số thời gian.** Cho $a_{t+1}=2b_t$, $b_{t+1}=a_t+1$. Giải thích chu trình biểu kiến và tính hai bước từ $(0,1)$.

   *Lời giải.* Nếu gộp mọi thời điểm vào hai đỉnh $a,b$ thì xuất hiện hai cung trái chiều. Tách thành từng lớp thời gian, mọi cung đều đi từ $t$ tới $t+1$. Hai trạng thái liên tiếp là $(2,1)$ và $(2,3)$. Nếu ghi đè $a$ trước khi tính $b$, toán hạng cũ bị mất và chương trình tính một hệ khác.

**Thực hành.** Theo dấu bộ đếm trong hàm `earliest_schedule` của [mã thực hành mở rộng](../labs/en/02_discrete_mathematics.py). Thêm một nhánh dùng lại phần dư $r$ vào mô hình dự báo và chỉ ra tại đỉnh nào phải cộng các đạo hàm khi duyệt ngược.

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

### Đếm tổ hợp đặc trưng và số cách chia một nút cây quyết định

Một bảng dữ liệu có bốn loại máy, ba ca sản xuất và hai trạng thái dụng cụ. Nếu mọi tổ hợp đều khả thi thì bảng chéo có $4\cdot3\cdot2=24$ ô. Nếu một loại máy không chạy ca đêm thì phải bỏ hai ô, còn 22. Cần phân biệt một tổ hợp khả thi với một tổ hợp đã xuất hiện trong tập huấn luyện. Khi mã hóa mỗi nhóm bằng các cột chỉ báo với đúng một cột nhận giá trị 1, ta thu được $4+3+2=9$ cột. Duyệt $2^9$ chuỗi bit sẽ tạo ra cả nhiều bản ghi vô nghĩa, chẳng hạn một máy chạy đồng thời ba ca trên cùng một dòng quan sát.

Tại một nút của cây, xét một biến định danh có $k\ge2$ giá trị xuất hiện. Chọn một tập con thực sự khác rỗng gửi sang con trái có $2^k-2$ cách. Một tập và phần bù của nó biểu diễn cùng một phép phân hoạch nếu đổi tên hai con. Mỗi phân hoạch sinh đúng hai mô tả nên có $2^{k-1}-1$ phép chia khác nhau. Có thể duyệt mà không lặp bằng cách bắt buộc loại thứ nhất nằm bên trái và loại bỏ trường hợp chọn hết. Nếu dữ liệu có thứ tự tự nhiên và chỉ cho phép ngưỡng giữa hai mức kề nhau, chỉ có $k-1$ phép cắt. Quy ước về họ mô hình quyết định trực tiếp không gian cần tìm kiếm.

### Chọn một phép chia từ tần số lỗi của bốn loại máy

Mỗi loại A, B, C, D có mười quan sát. Số dương tính tương ứng là 1, 2, 8, 9. Độ không thuần Gini ở tỷ lệ dương $p$ là $G(p)=1-p^2-(1-p)^2=2p(1-p)$. Trước khi tách, $p=20/40=1/2$, nên $G=1/2$. Khi tách AB và CD, tỷ lệ hai bên là $3/20,17/20$. Hai nhóm có cùng cỡ và cùng độ không thuần $2(3/20)(17/20)=51/200$. Mức giảm bằng $49/200=0{,}245$. Nguyên tắc lấy trung bình có trọng số theo số quan sát cũng áp dụng khi hai bên khác kích thước.

| Phân hoạch, gộp các trường hợp đồng điểm | Độ không thuần sau chia |
|---|---:|
| A với BCD, hoặc D với ABC | $59/150$ |
| B với ACD, hoặc C với ABD | $0{,}44$ |
| AB với CD | $51/200$ |
| AC với BD | $0{,}495$ |
| AD với BC | $0{,}5$ |

Chẳng hạn khi cô lập A, nhóm A đóng góp $(1/4)2(1/10)(9/10)=0{,}045$ và ba nhóm còn lại góp $(3/4)2(19/30)(11/30)=209/600$. Bảng đã xét cả bảy ứng viên. Phép chia AB với CD có giá trị nhỏ nhất. Bốn mươi nhãn đã được dùng để chọn phép chia nên điểm số trên cùng bốn mươi dòng là tiêu chí huấn luyện. Muốn đánh giá khả năng dự báo khi vận hành cần dữ liệu mới hoặc thiết kế kiểm định ngoài mẫu thích hợp.

### Bài tập và lời giải

1. **Chọn dụng cụ.** Trong sáu cảm biến có hai chiếc đo nhiệt độ. Có bao nhiêu hộp hai chiếc chứa đúng một cảm biến nhiệt độ? Nếu chọn đều trong tất cả các hộp, xác suất là bao nhiêu?

   *Lời giải.* Chọn một trong hai chiếc nhiệt độ và một trong bốn chiếc còn lại tạo $2\cdot4=8$ hộp. Không cần chia 2 vì mỗi hộp đã xác định duy nhất chiếc nào thuộc mỗi nhóm. Trong 15 hộp đồng xác suất, xác suất cần tìm bằng $8/15$.

2. **Đọc đúng tên cột.** Nếu các cột 8, 5, 4 được định nghĩa là số phiếu có *đúng* cặp tương ứng và vẫn có 2 phiếu đủ ba cờ, hãy tính lại số phiếu có ít nhất một cờ. Giữ nguyên các tổng đơn.

   *Lời giải.* Các giao đôi bao hàm nay là 10, 7 và 6. Thế vào công thức cho $58-(10+7+6)+2=37$. Cũng có thể trừ một lượt thừa cho từng phiếu đúng hai cờ và hai lượt thừa cho từng phiếu đủ ba cờ: $58-17-4=37$.

**Thực hành.** Hàm `thong_ke_co` trong [mã thực hành](../labs/02_toan_roi_rac.py) nhận ba tập mã phiếu, tính bao hàm – loại trừ rồi kiểm tra bằng cách duyệt từng mã trong hợp. Các mã trong ví dụ được tạo giả lập để có đúng các số đếm đã cho.

### Bài tập mở rộng và lời giải

3. **Loại tổ hợp không khả thi.** Trên bảng 24 ô, cấm máy A chạy ca đêm và cấm dụng cụ đã mòn trên mọi máy vào ban đêm. Còn bao nhiêu ô?

   *Lời giải.* Ràng buộc đầu loại hai ô, ràng buộc sau loại bốn ô. Ô máy A, ca đêm, dụng cụ mòn bị trừ hai lần nên phải cộng lại một. Kết quả $24-(2+4-1)=19$.

4. **Thay thứ tự mã hóa.** Liệt kê các ngưỡng khi thứ tự là A, B, C, D. Đổi thành A, C, B, D thì một ngưỡng còn tách được AB và CD không?

   *Lời giải.* Thứ tự cũ cho A với BCD, AB với CD và ABC với D. Với thứ tự mới cả AB lẫn CD đều không phải tiền tố hay hậu tố. Một ngưỡng không biểu diễn được phép chia tốt nhất ở ví dụ trên. Việc gán số thứ tự tùy ý cho loại máy đã thay đổi họ mô hình.

**Thực hành.** Trong [mã thực hành mở rộng](../labs/en/02_discrete_mathematics.py), đối chiếu phép hợp tường minh với hàm `count_flags`. Hàm `categorical_split_scores` tính cả bảy điểm bằng phân số, nhờ đó có thể xác nhận chính xác các trường hợp bằng điểm trong bảng.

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

### Quy nạp mạnh và chi phí của thuật toán chia để trị

Quy nạp mạnh cho phép dùng kết quả tại mọi chỉ số nhỏ hơn $n$ khi chứng minh mệnh đề tại $n$. Nếu tồn tại chỉ số sai thì có một chỉ số sai nhỏ nhất. Tất cả trường hợp nhỏ hơn nó đều đúng, mâu thuẫn với bước quy nạp. Cách nhìn này giải thích hai yêu cầu khi phân tích một thuật toán đệ quy. Mọi lời gọi con phải giảm một độ đo nguyên không âm và các trường hợp dừng phải phủ kín mọi đầu vào mà thuật toán có thể đi tới.

Khi trộn hai dãy đã sắp có tổng độ dài $n$, mỗi phép so sánh hai đầu dãy đặt được một phần tử vào đúng vị trí của nó. Sau nhiều nhất $n-1$ lần so sánh, một dãy đã hết và phần còn lại được chép nguyên. Với $n=2^k$ khóa phân biệt, số lần so sánh tệ nhất của sắp xếp trộn thỏa $C(1)=0$, $C(n)=2C(n/2)+n-1$. Cận trên đạt được bằng cách phân phối các hạng chẵn và lẻ vào hai nửa để phép trộn cuối phải đi đến phần tử áp chót. Trong mỗi nửa, tiếp tục sắp đầu vào theo cùng cách. Điều này khả thi vì số phép so sánh trong một nửa chỉ phụ thuộc vào thứ tự tương đối của các khóa thuộc nửa ấy.

Tại tầng $j$ của cây đệ quy có $2^j$ bài toán, mỗi bài cỡ $n/2^j$. Tổng chi phí trộn trên tầng là $2^j(n/2^j-1)=n-2^j$. Cộng $k$ tầng không kể lá,

$$
C(n)=\sum_{j=0}^{k-1}(n-2^j)=kn-(2^k-1)=n\log_2 n-n+1.
$$

Với tám bản ghi, số phép so sánh từ gốc xuống dưới là $7+6+4=17$. Có thể kiểm tra công thức bằng cách thế vào truy hồi, kể cả tại $n=1$. Nếu $n$ lẻ cần dùng các kích thước con $\lfloor n/2\rfloor,\lceil n/2\rceil$ thay vì thế một nửa không nguyên vào công thức trên.

### Số lịch lấy mẫu và số lần tính một lịch

Đối với lịch không lấy hai mẫu liên tiếp, các nhánh tính $a_{n-1}$ và $a_{n-2}$ dùng lại nhiều trạng thái. Nếu chương trình tính lại đệ quy từ đầu và mỗi lời gọi kể cả ở cơ sở được tính một lần, đặt $K_0=K_1=1$ và $K_n=1+K_{n-1}+K_{n-2}$. Với $n=2,3,4,5,6$ ta lần lượt có $3,5,9,15,25$ lời gọi. Tại sáu khe có 21 lịch hợp lệ. Con số 25 đo lượng công việc của cách tính cụ thể, còn 21 đếm những đối tượng thỏa quy tắc.

Nhớ kết quả theo chỉ số giúp mỗi trạng thái trong $0,\ldots,n$ chỉ phải tính một lần. Lặp từ nhỏ đến lớn còn cho phép giữ đúng hai giá trị trước đó khi chỉ cần số đếm cuối. Nếu yêu cầu in mọi lịch, riêng việc xuất $a_n$ kết quả đã tốn ít nhất $a_n$ lần ghi dù số đếm đã có sẵn. Nếu quy trình đòi lấy đúng ba mẫu, hai lịch có cùng số khe còn lại nhưng khác số mẫu đã lấy có thể có số cách hoàn tất khác nhau. Trạng thái khi ấy cần thêm hạn ngạch còn lại cùng thông tin cần thiết về lần lấy trước. Xác định đúng hai lịch sử nào có thể dùng chung kết quả phải đi trước bước tối ưu bộ nhớ.

### Bài tập và lời giải

1. **Lịch vòng.** Bộ thu lặp nguyên một lịch năm khe nhiều lần. Trong 13 lịch tuyến tính, bao nhiêu lịch có thể lặp mà vẫn thỏa thời gian nghỉ?

   *Lời giải.* Phải bỏ các lịch có cả khe đầu lẫn khe cuối bằng 1. Khi đó khe thứ hai và thứ tư bằng 0, khe giữa có hai khả năng. Có $13-2=11$ lịch tuần hoàn hợp lệ khi phân biệt vị trí gốc của chu kỳ.

2. **Lịch có đúng hai phép đo.** Với $n=6$, có bao nhiêu lịch đo đúng hai lần? Hãy tìm một công thức cho đúng $k$ lần đo.

   *Lời giải.* Gọi $1\le i_1<\cdots<i_k\le n$ là vị trí đo. Điều kiện $i_{r+1}\ge i_r+2$ tương đương dãy $j_r=i_r-(r-1)$ tăng nghiêm ngặt từ 1 đến nhiều nhất $n-k+1$. Đổi lại $i_r=j_r+(r-1)$ phục hồi lịch ban đầu. Có $\binom{n-k+1}{k}$ lịch khi $1\le k\le\lceil n/2\rceil$, một lịch nếu $k=0$, và không có lịch nếu $k>\lceil n/2\rceil$. Với sáu khe và hai lần đo, kết quả là $\binom52=10$.

**Thực hành.** Hàm `dem_lich` trong [mã thực hành](../labs/02_toan_roi_rac.py) sử dụng bất biến trên. Phần chạy thử so sánh với liệt kê trực tiếp ở mọi độ dài từ 0 đến 8, kể cả lịch rỗng.

### Bài tập mở rộng và lời giải

3. **Chia thành các nửa khác kích thước.** Với năm khóa, tính chính xác chi phí so sánh tệ nhất.

   *Lời giải.* $C(1)=0$, $C(2)=1$. Ba khóa tách thành một và hai nên $C(3)=0+1+2=3$. Năm khóa tách thành hai và ba, khi trộn cần tối đa bốn phép. Do đó $C(5)=1+3+4=8$. Chọn các hạng đan xen cho phép đạt từng cận.

4. **Cận dưới cho đệ quy tính lịch.** Chứng minh $K_n\ge2^{\lfloor n/2\rfloor}$.

   *Lời giải.* Bất đẳng thức đúng ở $0,1$. Truy hồi cho thấy dãy số lời gọi không giảm. Do đó $K_n\ge 2K_{n-2}\ge 2^{1+\lfloor(n-2)/2\rfloor}=2^{\lfloor n/2\rfloor}$ với $n\ge2$. Cận này đủ để chứng minh số lời gọi tăng ít nhất theo hàm mũ.

**Thực hành.** Dùng [mã thực hành mở rộng](../labs/en/02_discrete_mathematics.py) đối chiếu hàm `count_schedules` với phép liệt kê cả lịch rỗng. Kiểm tra hàm `merge_comparison_bound` tại 7, 8, 9. Truy hồi cho $14,17,21$, và khi tăng từ tám lên chín chỉ một trong hai nửa cần thêm một tầng trước khi trộn về gốc.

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

### Chứng nhận một đường đi ngắn nhất bằng thế đỉnh

Gán một thế $\pi(v)$ cho mỗi đỉnh, với $\pi(S)=0$. Nếu mọi cung $(u,v)$ có $\pi(v)-\pi(u)\le w(u,v)$, cộng dọc một đường bất kỳ từ S tới T sẽ triệt tiêu mọi thế trung gian. Chi phí đường đó ít nhất bằng $\pi(T)$. Một đường cụ thể có chi phí đúng bằng $\pi(T)$ vì vậy tối ưu. Đây là hai chứng cứ kiểm tra độc lập được, một hệ bất đẳng thức đúng trên mọi cung và một hành trình khả thi đạt đúng cận.

Trong mạng vận chuyển mẫu, lấy các thế $(0,3,2,5,6,9)$ theo thứ tự $(S,A,B,C,D,T)$. Trên cung $S\to A$, thế tăng 3 với trọng số 4. Trên $B\to D$ nó tăng 4 với trọng số 8, trên $C\to T$ tăng 4 với trọng số 6. Các cung của đường $S,B,A,C,D,T$ đều đạt dấu bằng, cho chi phí 9. Ngay cả khi có trọng số âm, tổng các bất đẳng thức thế vẫn tạo thành một cận hợp lệ nếu ta tìm được thế thỏa mãn. Riêng bước chốt đỉnh của Dijkstra cần giả thiết các trọng số không âm. Với các cung $S\to T$ giá 2, $S\to A$ giá 3 và $A\to T$ giá $-3$, chốt T ngay khi lấy ra lần đầu sẽ cho 2 dù đường qua A có giá 0. Phản ví dụ này không chứa chu trình. Trong toán vận chuyển, trọng số âm có thể biểu diễn khoản khấu trừ chi phí nhưng sẽ vô nghĩa nếu trọng số biểu diễn thời gian di chuyển.

### Đấu nối trạm kiểm tra với tổng chi phí nhỏ nhất

Bốn trạm A, B, C, D cần kết nối bằng cáp vô hướng. Chi phí mỗi liên kết AB, AC, BC, BD, CD, AD lần lượt là 1, 2, 2, 3, 4, 6 và mỗi dây chỉ phải trả tiền một lần. Từ một mạng liên thông chứa chu trình có thể bỏ một cạnh trên chu trình mà mạng vẫn liên thông. Vì mọi chi phí dương, một mạng tối ưu là cây khung. Cây trên bốn đỉnh có ba cạnh, thấy được bằng cách bỏ dần từng lá cùng một cạnh kề cho đến khi còn một đỉnh.

Thuật toán Kruskal xét cạnh theo chi phí tăng dần, chỉ nhận cạnh nối hai thành phần khác nhau. Nhận AB, rồi AC hoặc BC tùy thứ tự hòa. Cạnh còn lại của tam giác ABC bị bỏ vì hai đầu đã liên thông. Nhận BD để nối D, tổng chi phí $1+2+3=6$. Để chứng minh, giả sử có cây khung tối ưu chứa mọi cạnh đã nhận. Nếu cạnh mới $e$ chưa nằm trong cây này, thêm nó vào sẽ tạo một chu trình duy nhất. Trên đường vòng từ đầu này đến đầu kia của $e$ phải có một cạnh $f$ ra khỏi thành phần hiện chứa đầu thứ nhất. Cạnh ấy chưa thuộc rừng đã chọn và có trọng số ít nhất bằng $e$, vì cạnh nhẹ hơn nối hai thành phần hiện tại cũng nối hai thành phần tách biệt ở lúc được xét và đã phải được nhận. Thay $f$ bằng $e$ bảo toàn liên thông, số cạnh và tính tối ưu. Bắt đầu từ rừng rỗng, phép đổi này chứng minh từng bước tham lam luôn tương thích với một lời giải tối ưu.

Nếu trọng số là khoảng cách giữa các quan sát, bỏ các cạnh dài nhất trên cây khung nhỏ nhất là một cách tìm cụm theo liên kết đơn. Trong ví dụ, bỏ BD cho $\{A,B,C\}$ và $\{D\}$. Chỉ một liên kết ngắn giả tạo cũng có thể nối sớm hai nhóm, vì tiêu chí liên kết đơn phụ thuộc cặp gần nhất. Chi phí xây dựng toàn mạng và chi phí đi giữa một cặp trạm là hai đại lượng cần tối ưu khác nhau.

### Bài tập và lời giải

1. **Cấm một chiều đường.** Nếu cung $C\to D$ đóng, cần bao nhiêu phút để tới T?

   *Lời giải.* Đến C sớm nhất vẫn là 5 phút qua $S,B,A,C$. Đến D sớm nhất là 10 phút theo $S,B,D$ hoặc $S,B,A,D$. Hai đường vào T có chi phí tốt nhất $5+6=11$ và $10+3=13$. Chọn $S,B,A,C,T$.

2. **Hai tuyến cùng tối ưu.** Mở lại $C\to D$ và giảm thời gian $S\to A$ từ 4 xuống 3. Tìm hai đường tối ưu. Cần thay đổi dữ liệu nào nếu phải báo cáo mọi tuyến tối ưu?

   *Lời giải.* Có thể đi thẳng $S,A$ hoặc qua $S,B,A$ trong 3 phút, sau đó theo $A,C,D,T$ trong 6 phút. Hai tuyến đều có tổng 9. Khi có phép cập nhật bằng nhãn đang giữ, cần lưu thêm đỉnh trước thay vì chỉ lưu một đỉnh. Trong ví dụ trọng số dương, khoảng cách giảm nghiêm ngặt khi truy ngược nên việc lần vết không gặp chu trình.

**Thực hành.** Hàm `duong_ngan_nhat` trong [mã thực hành](../labs/02_toan_roi_rac.py) trả về thời gian và dãy đỉnh của một tuyến. Thử đổi hướng truy vấn thành T đến S rồi giải thích kết quả bằng danh sách cung.

### Bài tập mở rộng và lời giải

3. **Chứng nhận sau khi đóng cung.** Đóng $C\to D$. Kiểm tra thế $(0,3,2,5,10,11)$ theo thứ tự đỉnh cũ.

   *Lời giải.* Từ S các độ tăng là $3,2$, không vượt $4,2$. Từ B đến A, C, D chúng là $1,3,8$, không vượt $1,5,8$. Từ A đến C, D chúng là $2,7$, bằng hai trọng số. Từ C tới T thế tăng 6, từ D tới T thế tăng 1, lần lượt không vượt 6 và 3. Mọi đường có chi phí ít nhất 11. Đường $S,B,A,C,T$ có chi phí $2+1+2+6=11$, nên đạt tối ưu.

4. **Cây khung và chi phí hành trình.** Trên cây AB, AC, BD, đường từ B tới C có ngắn nhất trong mạng đầy đủ không? Tăng giá BC từ 2 lên 5 có khiến cây đang chọn mất tối ưu không?

   *Lời giải.* Đi qua A trên cây tốn 3 còn cạnh trực tiếp BC tốn 2. Khi tăng giá BC, tổng giá cây đang chọn giữ nguyên, mọi cây khác có giá giữ nguyên hoặc tăng. Cây đã chọn vẫn tối ưu, còn phương án đồng hạng trước đây dùng BC trở nên đắt hơn.

**Thực hành.** Trong [mã thực hành mở rộng](../labs/en/02_discrete_mathematics.py), hàm `shortest_route` trả cả hành trình lẫn thời gian. Đổi chiều yêu cầu để hỏi đường từ T về S rồi kiểm tra danh sách cung đi ra. Với hàm `minimum_spanning_tree`, ghi số thành phần sau mỗi lần nhận cạnh. Dãy $4,3,2,1$ và tổng chi phí 6 được giữ nguyên khi đổi cách xử lý hai cạnh đồng giá.

### Quyết định rời rạc làm thay đổi rủi ro

Phương án kiểm tra là một tập con các công việc. Mỗi lượt có một chỉ báo riêng, nhưng quyết định kiểm tra lượt đó còn phụ thuộc vào chỉ báo của hai lượt khác. Hãy tìm hai bộ ba chỉ báo có cùng giá trị đầu mà quyết định dành cho lượt đầu lại khác nhau. [Giải trên dữ liệu của xưởng dệt](vi/13-hclm-decision-lab.md)
