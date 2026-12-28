# Lời nói đầu

Một máy kiểm tra vừa báo lỗi. Xác suất sản phẩm thực sự hỏng là bao nhiêu? Nếu tổ kiểm định chỉ còn sáu phút trong ca, nên kiểm tra lại những lô nào? Câu hỏi đầu đòi hỏi thông tin về tần suất lỗi và đặc tính của phép đo. Câu hỏi sau còn phụ thuộc vào thời gian, vật tư và tổn thất của từng lô. Học phần *Engineering Mathematics – Toán kỹ thuật* dùng các tình huống như vậy để nối ba nội dung thường được học riêng: xác suất và thống kê, toán rời rạc, và tối ưu hóa.

Chuyên đề công nghiệp trong ấn bản 2026 theo dõi một cuộn vật liệu từ phép đo đầu tiên tới quyết định cho xuất xưởng. Những câu hỏi từ thực tiễn công nghiệp khiến tôi chọn đi sâu vào SPC trong gần ba năm làm tiến sĩ ở Nantes. Trong hai năm nghiên cứu tiếp theo, tại Grenoble rồi Vannes, tôi phát triển sâu hơn ba hướng: kiểm soát chất lượng, bảo trì dự báo và AI công nghiệp. Kinh nghiệm ấy cũng góp phần định hình danh mục công nghệ riêng mà tôi phát triển cùng các đối tác. [Giám sát quá trình bằng thống kê và Six Sigma](vi/20-spm-six-sigma.md)

### Lịch sử biên soạn và giảng dạy

| Thời gian | Công việc |
|---|---|
| 2009 | Kim Phuc Tran biên soạn bài giảng *Engineering Mathematics* lần đầu. |
| 2009–2012 | Kim Phuc Tran giảng dạy học phần. |
| 2014–2018 | Kim Phuc Tran biên tập và hoàn thiện giáo trình. |
| 2026 | Kim Phuc Tran trau chuốt bản thảo, cập nhật một số nội dung theo thực tiễn đương thời và công bố giáo trình bằng tiếng Anh và tiếng Việt. |

### Cách học với bộ tài liệu

Học phần dành cho sinh viên kỹ thuật đã biết đại số, đạo hàm và cách đọc một hàm số. Trước khi chạy một ví dụ, hãy viết xuống đại lượng cần tính, đơn vị và một khoảng giá trị hợp lý. Khi làm bài xác suất, chỉ rõ biến cố nào đã được quan sát. Với một lịch sản xuất, hãy vẽ các quan hệ trước–sau trước khi tính thời điểm hoàn thành. Với một phương án tối ưu, hãy tìm một lập luận giải thích vì sao không còn phương án khả thi nào tốt hơn.

Hai bản tiếng Việt và tiếng Anh có 39 bài đánh số cùng các chuyên đề và bài tập tổng hợp tương ứng. Mười lăm bài đầu đặt nền tảng. Những ví dụ về kiểm chứng một bước cập nhật mạng học, thiết kế thí nghiệm theo lô và các liên hệ với HCLM minh họa phần kiến thức được cập nhật cho ấn bản công bố năm 2026. Các thí nghiệm dùng dữ liệu minh họa và có thể chạy bằng thư viện chuẩn của Python.

| Lộ trình | Bài nên đọc | Việc người học có thể làm |
|---|---|---|
| Suy luận và quyết định | Bài 1–5, 11–12 và 15 | Kết hợp kết quả sàng lọc, giới hạn thời gian và lượng thuốc thử để chọn lô cần kiểm tra. |
| Cấu trúc rời rạc và khoa học máy tính | Bài 6–10, 16–18 và chuyên đề đồ thị | Kiểm chứng một cách phân công, chứng minh thuật toán tìm kiếm và tính chi phí thời gian, bộ nhớ, làm tròn. |
| Học máy | Bài 3–5, 13–14, 19–21 và chuyên đề tối ưu cho học máy | Chẩn đoán hồi quy kém điều kiện, tính gradient và đánh giá mô hình trên lượt chạy mới. |
| Xử lý tín hiệu số | Bài 17–20, 22–26 và hai ứng dụng tín hiệu công nghiệp | Chọn tần số lấy mẫu, giải thích trễ, nhận ra rò rỉ phổ và theo dõi rung khi tốc độ máy thay đổi. |
| Lập kế hoạch sản xuất | Bài 11–15 và 27–33 | Đổi cơ sở đơn hình, định giá một giờ máy, so sánh phương án nguyên, phương án vững và kế hoạch hai giai đoạn. |
| Toán cơ sở cho học máy | Bài 19–21 và 34–36 | Chọn bộ lọc phổ, lan truyền ngược qua mạng hai lớp, kiểm tra gradient và cập nhật tham số. |
| Xác suất và thống kê ứng dụng | Bài 1–5 và 37–39 | Phân biệt phép đo lặp với lô độc lập, ước lượng mức cải thiện theo cặp và kiểm định bằng đúng cơ chế ngẫu nhiên hóa. |

Ở mỗi lộ trình, hãy che lời giải, tính tay rồi thay đổi một đại lượng có nghĩa vật lý. Chẳng hạn, tăng xác suất lỗi ban đầu, giảm số giờ máy hoặc tăng tốc độ trục. Dự đoán chiều thay đổi trước khi chạy chương trình. Trong [thực hành tương tác về gradient descent](https://kimphuctran.github.io/engineering-mathematics/labs/gradient-descent.html?lang=vi), hãy dự đoán xem sai số có đổi dấu sau một bước không. Sang Bài 35, chính phép cập nhật này tác động lên toàn bộ trọng số và độ chệch sau lượt lan truyền ngược.

### Từ thiết kế biểu đồ kiểm soát đến điều khiển quá trình học

Hai bài toán nghiên cứu của tôi đều bắt đầu từ một phép đo dễ bị diễn giải quá mức. Trong giám sát quá trình, hệ số biến thiên tăng có thể do sản xuất biến động hơn, cũng có thể do phép đo kém lặp lại. Trong Human-Centered Learning Mechanics (HCLM), định thức ma trận hiệp phương sai có thể giảm dù mọi điểm dự đoán đều giữ nguyên. Với bài toán thứ nhất, đo hai lần trên cùng một mẫu giúp tách hai nguồn phương sai. Với bài toán thứ hai, có thể cố định ánh xạ đầu ra và tính những hướng biến thiên mà ánh xạ ấy không nhìn thấy. Hai mô hình khác nhau cùng dẫn đến câu hỏi nên thực hiện phép quan sát nào để phân biệt các cách giải thích. [Nghiên cứu về sai số đo](https://doi.org/10.1007/s00170-019-03987-6) · [Bản thảo HCLM, phiên bản 4](https://arxiv.org/abs/2605.22940v4)

Ba chương về giám sát và HCLM được viết cho ấn bản năm 2026. Mỗi truyền thống toán học dưới đây giải quyết một khâu cụ thể của bài toán kỹ thuật.

| Truyền thống toán học | Câu hỏi có thể giải bằng công cụ ấy |
|---|---|
| Xác suất, suy luận thống kê và giám sát quá trình bằng thống kê | Nhiễu đo đi vào độ biến thiên quan sát như thế nào? Thời điểm phát tín hiệu đầu tiên có phân phối gì? |
| Điều khiển phản hồi, phân tích Lyapunov và động lực học ngẫu nhiên | Đại lượng nào suy giảm, mức dao động nào còn lại khi có nhiễu và bước tính hữu hạn có giữ được cận đã chứng minh? |
| Giải tích biến phân và vận tải tối ưu | Khi có trôi và khuếch tán, mật độ xác suất tiến triển ra sao? Có thể tính lại phương sai cân bằng theo cách nào? |
| Lý thuyết thông tin và hình học ma trận | Có thể bỏ bao nhiêu độ biến thiên của đặc trưng mà giữ nguyên mọi dự đoán đã quy định? |
| Tối ưu hóa có ràng buộc và lý thuyết học thống kê | Có bước cập nhật nào vừa cải thiện nhiệm vụ vừa thỏa yêu cầu nén và giới hạn rủi ro? Mẫu mới cung cấp bằng chứng đến đâu? |
| Lý thuyết quyết định thống kê và tối ưu rời rạc | Khi nhiều lượt sản xuất tranh nhau mười hai phút kiểm tra, xác suất hậu nghiệm được quy thành giá trị của một lượt kiểm tra như thế nào? |

Hãy bắt đầu ở [ví dụ đo sợi](vi/11-monitoring-and-feedback.md), chuyển sang [biểu diễn hai tọa độ](vi/12-hclm-mathematical-foundations.md), rồi giải [bài toán kiểm tra vải](vi/13-hclm-decision-lab.md). Với mỗi ví dụ, thay một giả thiết ngay trong chứng minh: cho sai số hai phép đo có tương quan, đổi hướng ánh xạ đầu ra, hoặc giảm cỡ mẫu ở một chế độ vận hành. Hãy xác định chính xác kết luận đầu tiên không còn suy ra được.

Trong [chuyên đề mạng bậc bốn ghép cặp](vi/18-quartic-networks.md), tôi trở lại hướng tối ưu không lồi mà tôi phát triển trong giai đoạn 2009–2018. Tôi hoàn thiện bản thảo và công bố trên arXiv vào tháng 12 năm 2026. Qua ví dụ hai nút, người học có thể tự chứng minh cực tiểu toàn cục và thấy vì sao một bước Newton đầy đủ có thể làm năng lượng tăng.

### Tài liệu đọc thêm

- **Xác suất và thống kê.** *Introductory Statistics 2e* (OpenStax). Các mục về biến ngẫu nhiên, khoảng tin cậy, kiểm định và hồi quy cung cấp thêm bài tập cho phần I. [Trang sách](https://openstax.org/details/books/introductory-statistics-2e)
- **Toán rời rạc.** *Mathematics for Computer Science*, MIT OpenCourseWare, 6.042J, Spring 2015. Có thể đọc tiếp các mục về chứng minh, quan hệ thứ tự, phép đếm và đồ thị sau phần II. [Trang học phần](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)
- **Tối ưu hóa.** Stephen Boyd và Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press. Các chương 4 và 5 trình bày mô hình lồi và đối ngẫu ở mức sâu hơn. [Trang sách của tác giả](https://web.stanford.edu/~boyd/cvxbook/)
