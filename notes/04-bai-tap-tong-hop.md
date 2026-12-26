# Bài tập tổng hợp. Dành sáu phút kiểm tra cho lô nào?

### Tình huống và dữ liệu

Cuối ca, bốn lô hàng đã qua bước sàng lọc tự động. Kỹ thuật viên còn sáu phút trước khi giao hàng và chỉ còn một ống thuốc thử. Mỗi lô được chọn phải được kiểm tra trọn vẹn. Lô B và lô D đều cần một ống, còn A và C dùng phép đo quang học. Hãy quyết định kiểm tra những lô nào để giảm nhiều nhất tổn thất kỳ vọng của cả chuyến hàng.

Toàn bộ số liệu dưới đây được đặt ra cho bài tập. Xem các lô độc lập, nên tín hiệu của một lô chỉ cập nhật xác suất lỗi của lô đó. Trong mô hình, kiểm tra xác nhận phát hiện và cho phép xử lý mọi lỗi trước giao hàng. Tổn thất khi bỏ lọt các lô cộng được, tính theo cùng một đơn vị chi phí. Thời gian và thuốc thử là hai nguồn lực giới hạn.

| Lô | Xác suất lỗi trước sàng lọc | Độ nhạy | Độ đặc hiệu | Tín hiệu | Tổn thất nếu bỏ lọt | Phút |
|---|---:|---:|---:|---|---:|---:|
| A | 1/10 | 9/10 | 9/10 | Dương | 22 | 4 |
| B | 1/5 | 4/5 | 4/5 | Dương | 18 | 3 |
| C | 1/10 | 4/5 | 4/5 | Dương | 26 | 3 |
| D | 2/5 | 3/4 | 3/4 | Âm | 22 | 2 |

### Từ tín hiệu đến giá trị của một lần kiểm tra

Gọi $p$ là xác suất lỗi ban đầu, $s$ là độ nhạy và $c$ là độ đặc hiệu. Công thức Bayes cho xác suất lỗi sau tín hiệu dương là $q_+=ps/[ps+(1-p)(1-c)]$. Với tín hiệu âm, tử số trở thành $p(1-s)$ và mẫu số là $p(1-s)+(1-p)c$. Chẳng hạn ở lô D, xác suất vừa lỗi vừa âm bằng $(2/5)(1/4)=1/10$. Xác suất âm bằng $1/10+(3/5)(3/4)=11/20$, nên lô D dù có tín hiệu âm vẫn có xác suất lỗi $2/11$.

Theo thứ tự A, B, C, D, các xác suất sau sàng lọc là $1/2,1/2,4/13,2/11$. Nếu kiểm tra lô $i$, ta tránh được tổn thất $L_i$ khi lô lỗi và tránh được 0 khi lô tốt. Giá trị kỳ vọng $v_i=q_iL_i$ tương ứng là 11, 9, 8 và 4. Tổng tổn thất kỳ vọng khi giao ngay cả bốn lô là 32.

### Quyết định trên tập hữu hạn

Đặt $x_i=1$ nếu kiểm tra lô $i$ và $x_i=0$ nếu giao ngay. Mục tiêu là cực đại hóa $11x_A+9x_B+8x_C+4x_D$. Hai ràng buộc vật tư và thời gian là

$$
x_B+x_D\le 1,\qquad 4x_A+3x_B+3x_C+2x_D\le 6.
$$

Bốn biến nhị phân cho $2^4=16$ tập con. Mọi bộ ba đều vượt sáu phút. Trong các cặp, A cùng B hoặc C cần bảy phút, còn B cùng D cần hai ống. Vậy tất cả lựa chọn khả thi và giá trị tương ứng là

| Lựa chọn | Rỗng | A | B | C | D | A, D | B, C | C, D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổn thất kỳ vọng tránh được | 0 | 11 | 9 | 8 | 4 | 15 | 17 | 12 |

Kiểm tra B và C dùng đủ sáu phút và một ống, còn lại tổn thất kỳ vọng $32-17=15$. Chọn riêng lô có giá trị cao nhất trước sẽ bắt đầu bằng A, sau đó chỉ thêm được D, với giá trị 15. Chi phí cơ hội của bốn phút dành cho A chỉ hiện rõ khi xét cả cặp lô còn có thể phục vụ.

### Bài tập về độ nhạy của quyết định

Cuối tháng, ước tính xác suất lỗi ban đầu của C được điều chỉnh từ $1/10$ xuống $1/20$. Giữ nguyên tín hiệu dương và mọi dữ liệu khác. Hãy tìm phương án mới và ngưỡng xác suất ban đầu tại đó người điều độ nên đổi lựa chọn.

*Lời giải.* Viết $p$ cho xác suất lỗi ban đầu của C. Sau tín hiệu dương, $q_C=4p/(1+3p)$. Trong các phương án có C, chọn thêm B cho giá trị cao nhất là $9+26q_C$. Trong các phương án không có C, A cùng D đạt 15. Chọn B cùng C khi $9+26q_C>15$, tương đương $p>3/43$. Hai phương án hòa tại $3/43$. Với $p=1/20$, ta có $q_C=4/23$, giá trị cặp B, C bằng $9+104/23\approx13{,}52$. Vì thế nên chuyển sang A và D.

**Kiểm tra trên máy.** [Mã thực hành](../labs/04_bai_tap_tong_hop.py) duyệt mọi tập con và tính độc lập giá trị tối ưu bằng quy hoạch động theo số phút và số ống. Chạy `python3 labs/04_bai_tap_tong_hop.py` từ thư mục gốc để xem cả ba trường hợp trước, tại và dưới ngưỡng.
