# Lời nói đầu

Một máy kiểm tra vừa báo lỗi. Xác suất sản phẩm thực sự hỏng là bao nhiêu? Nếu tổ kiểm định chỉ còn sáu phút trong ca, nên kiểm tra lại những lô nào? Câu hỏi đầu đòi hỏi thông tin về tần suất lỗi và đặc tính của phép đo. Câu hỏi sau còn phụ thuộc vào thời gian, vật tư và tổn thất của từng lô. Học phần *Engineering Mathematics – Toán kỹ thuật* dùng các tình huống như vậy để nối ba nội dung thường được học riêng: xác suất và thống kê, toán rời rạc, và tối ưu hóa.

### Lịch sử biên soạn và giảng dạy

| Thời gian | Công việc |
|---|---|
| 2009 | Kim Phuc Tran biên soạn bài giảng *Engineering Mathematics* lần đầu. |
| 2009–2012 | Kim Phuc Tran giảng dạy học phần. |
| 2026 | Kim Phuc Tran biên tập và hoàn thiện bài giảng. Ấn bản này gồm bản đọc, slide, bài tập có lời giải và mã Python thực hành. |

### Cách học với bộ tài liệu

Học phần dành cho sinh viên kỹ thuật đã biết đại số, đạo hàm và cách đọc một hàm số. Trước khi chạy một ví dụ, hãy viết xuống đại lượng cần tính, đơn vị và một khoảng giá trị hợp lý. Khi làm bài xác suất, chỉ rõ biến cố nào đã được quan sát. Với một lịch sản xuất, hãy vẽ các quan hệ trước–sau trước khi tính thời điểm hoàn thành. Với một phương án tối ưu, hãy tìm một lập luận giải thích vì sao không còn phương án khả thi nào tốt hơn.

Mười lăm bài được sắp theo ba phần. Mỗi bài có ví dụ tính tay và bài tập kèm lời giải để sinh viên tự đối chiếu. Mã thực hành dùng dữ liệu minh họa và có thể chạy bằng thư viện chuẩn của Python. Bài tập tổng hợp cuối học phần yêu cầu đi từ tín hiệu kiểm tra tới một quyết định phân bổ nguồn lực, rồi xác định mức thay đổi của dữ liệu có thể đảo ngược lựa chọn đó.

### Từ thiết kế biểu đồ kiểm soát đến điều khiển quá trình học

Hai bài toán nghiên cứu của tôi đều bắt đầu từ một phép đo dễ bị diễn giải quá mức. Trong giám sát quá trình, hệ số biến thiên tăng có thể do sản xuất biến động hơn, cũng có thể do phép đo kém lặp lại. Trong Human-Centered Learning Mechanics (HCLM), định thức ma trận hiệp phương sai có thể giảm dù mọi điểm dự đoán đều giữ nguyên. Với bài toán thứ nhất, đo hai lần trên cùng một mẫu giúp tách hai nguồn phương sai. Với bài toán thứ hai, có thể cố định ánh xạ đầu ra và tính những hướng biến thiên mà ánh xạ ấy không nhìn thấy. Hai mô hình khác nhau cùng dẫn đến câu hỏi nên thực hiện phép quan sát nào để phân biệt các cách giải thích. [Nghiên cứu về sai số đo](https://doi.org/10.1007/s00170-019-03987-6) · [Bản thảo HCLM, phiên bản 4](https://arxiv.org/abs/2605.22940v4)

Ba chương cuối được viết cho ấn bản năm 2026. Mỗi truyền thống toán học dưới đây giải quyết một khâu cụ thể của bài toán kỹ thuật.

| Truyền thống toán học | Câu hỏi có thể giải bằng công cụ ấy |
|---|---|
| Xác suất, suy luận thống kê và giám sát quá trình bằng thống kê | Nhiễu đo đi vào độ biến thiên quan sát như thế nào? Thời điểm phát tín hiệu đầu tiên có phân phối gì? |
| Điều khiển phản hồi, phân tích Lyapunov và động lực học ngẫu nhiên | Đại lượng nào suy giảm, mức dao động nào còn lại khi có nhiễu và bước tính hữu hạn có giữ được cận đã chứng minh? |
| Giải tích biến phân và vận tải tối ưu | Khi có trôi và khuếch tán, mật độ xác suất tiến triển ra sao? Có thể tính lại phương sai cân bằng theo cách nào? |
| Lý thuyết thông tin và hình học ma trận | Có thể bỏ bao nhiêu độ biến thiên của đặc trưng mà giữ nguyên mọi dự đoán đã quy định? |
| Tối ưu hóa có ràng buộc và lý thuyết học thống kê | Có bước cập nhật nào vừa cải thiện nhiệm vụ vừa thỏa yêu cầu nén và giới hạn rủi ro? Mẫu mới cung cấp bằng chứng đến đâu? |
| Lý thuyết quyết định thống kê và tối ưu rời rạc | Khi nhiều lượt sản xuất tranh nhau mười hai phút kiểm tra, xác suất hậu nghiệm được quy thành giá trị của một lượt kiểm tra như thế nào? |

Hãy bắt đầu ở [ví dụ đo sợi](vi/11-monitoring-and-feedback.md), chuyển sang [biểu diễn hai tọa độ](vi/12-hclm-mathematical-foundations.md), rồi giải [bài toán kiểm tra vải](vi/13-hclm-decision-lab.md). Với mỗi ví dụ, thay một giả thiết ngay trong chứng minh: cho sai số hai phép đo có tương quan, đổi hướng ánh xạ đầu ra, hoặc giảm cỡ mẫu ở một chế độ vận hành. Hãy xác định chính xác kết luận đầu tiên không còn suy ra được.

### Tài liệu đọc thêm

- **Xác suất và thống kê.** *Introductory Statistics 2e* (OpenStax). Các mục về biến ngẫu nhiên, khoảng tin cậy, kiểm định và hồi quy cung cấp thêm bài tập cho phần I. [Trang sách](https://openstax.org/details/books/introductory-statistics-2e)
- **Toán rời rạc.** *Mathematics for Computer Science*, MIT OpenCourseWare, 6.042J, Spring 2015. Có thể đọc tiếp các mục về chứng minh, quan hệ thứ tự, phép đếm và đồ thị sau phần II. [Trang học phần](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)
- **Tối ưu hóa.** Stephen Boyd và Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press. Các chương 4 và 5 trình bày mô hình lồi và đối ngẫu ở mức sâu hơn. [Trang sách của tác giả](https://web.stanford.edu/~boyd/cvxbook/)
