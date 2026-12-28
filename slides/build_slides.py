"""Rebuild the editable slides: install python-pptx then run this file."""
from pathlib import Path

from research_cases import VIETNAMESE, INDUSTRIAL_HISTORY, render_industrial_history
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


# Each entry pairs a classroom problem with its derivation and a teaching cue.
LESSONS = [
    dict(title="Bayes và cảnh báo lỗi", intro="Một cảm biến kiểm tra 10 000 chi tiết. Xác suất báo động phụ thuộc vào tình trạng thật của chi tiết.",
         rows=[["Tỷ lệ lỗi đầu vào", "Độ nhạy", "Báo nhầm trên chi tiết đạt"], ["1%", "95%", "3%"]],
         question="Trong số các chi tiết bị báo động, bao nhiêu phần trăm thật sự có lỗi?",
         answer="Trong khay loại có khoảng 24% chi tiết lỗi",
         lines=["100 chi tiết lỗi × 0,95 = 95 cảnh báo thật", "9 900 chi tiết đạt × 0,03 = 297 cảnh báo nhầm", "P(lỗi ∣ báo động) = 95 / (95 + 297) ≈ 24,23%"],
         meaning="Các số đếm là số kỳ vọng. Mẫu số của xác suất cần tìm gồm toàn bộ chi tiết bị báo động.",
         cue="Đặt hai câu hỏi: trong số lỗi, có bao nhiêu cảnh báo và trong số cảnh báo, có bao nhiêu lỗi? Yêu cầu sinh viên xác định mẫu số trước khi tính."),
    dict(title="Quy tắc nhận lô dựa trên số lỗi", intro="Lấy 10 chi tiết độc lập, mỗi chi tiết cùng xác suất lỗi p. Xưởng nhận lô nếu mẫu có nhiều nhất một lỗi.",
         rows=[["Chế độ", "Tỷ lệ lỗi p", "Điều kiện nhận"], ["Thông thường", "0,02", "X ≤ 1"], ["Suy giảm", "0,20", "X ≤ 1"]],
         question="Cùng một quy tắc nhận lô sẽ ứng xử thế nào ở hai chế độ?",
         answer="Xác suất nhận lô thay đổi theo tỷ lệ lỗi",
         lines=["X có phân phối nhị thức với n = 10 và xác suất p.", "P(X ≤ 1) = (1 − p)¹⁰ + 10p(1 − p)⁹", "p = 0,02: 98,38%     /     p = 0,20: 37,58%"],
         meaning="Cộng xác suất của hai trường hợp rời nhau, gồm không lỗi và đúng một lỗi. Với lô hữu hạn lấy không hoàn lại, có thể cần phân phối siêu bội.",
         cue="Nhờ một nhóm đếm số vị trí có thể đặt đúng một lỗi và giải thích hệ số 10."),
    dict(title="Sai số chuẩn của trung bình mẫu", intro="Khối lượng từng gói có trung bình 500 g và độ lệch chuẩn 4 g. Chọn ngẫu nhiên 64 gói độc lập, cùng phân phối.",
         rows=[["Số gói", "Trung bình quá trình", "Ngưỡng của trung bình mẫu"], ["64", "500 g", "501 g"]],
         question="Nếu xấp xỉ chuẩn phù hợp, xác suất trung bình mẫu vượt 501 g là bao nhiêu?",
         answer="Ngưỡng 501 g cách trung bình hai sai số chuẩn",
         lines=["SE = σ / √n = 4 / 8 = 0,5 g", "z = (501 − 500) / 0,5 = 2", "P(trung bình mẫu > 501 g) ≈ 1 − Φ(2) ≈ 2,28%"],
         meaning="Định lý giới hạn trung tâm cho phép xấp xỉ trong điều kiện phù hợp. Tương quan giữa các gói có thể làm thay đổi sai số chuẩn.",
         cue="Cho cả lớp dự đoán ảnh hưởng của tương quan dương giữa các gói trước khi viết phương sai của tổng."),
    dict(title="Khoảng tin cậy của đường kính trung bình", intro="Đo năm đường kính độc lập từ một quá trình chuẩn có độ lệch chuẩn chưa biết. Các giá trị dưới đây tính bằng milimét.",
         rows=[["Mẫu 1", "Mẫu 2", "Mẫu 3", "Mẫu 4", "Mẫu 5"], ["50,1", "49,9", "50,0", "50,2", "49,8"]],
         question="Với phân vị Student 2,7764 cho 4 bậc tự do, hãy lập khoảng tin cậy 95%.",
         answer="Khoảng Student cho trung bình đường kính",
         lines=["Trung bình mẫu = 50,000 mm", "s = √(0,10 / 4) = 0,1581 mm", "50 ± 2,7764 × 0,1581 / √5 ≈ [49,804; 50,196] mm"],
         meaning="Nếu lặp lại quy trình lấy mẫu đúng giả thiết, khoảng 95% số khoảng xây dựng theo quy tắc này sẽ chứa trung bình quá trình.",
         cue="Yêu cầu sinh viên phân biệt khoảng cho trung bình với dung sai áp cho từng chi tiết."),
    dict(title="Kiểm định tỷ lệ lỗi và hiệu chuẩn tuyến tính", intro="Hai phép phân tích dùng hai loại dữ liệu. Trạm kiểm 20 chi tiết độc lập cùng tỷ lệ lỗi. Bàn hiệu chuẩn đo dịch chuyển theo điện áp.",
         rows=[["Dữ liệu", "Quan sát"], ["Đếm lỗi", "4 lỗi trên 20 chi tiết"], ["Điện áp x (V)", "1, 2, 3, 4, 5"], ["Dịch chuyển y (µm)", "4, 5, 7, 8, 11"]],
         question="Tỷ lệ lỗi có vượt 5% ở mức ý nghĩa 5%? Đường hiệu chuẩn dự đoán giá trị nào tại 4 V?",
         answer="Hai kết luận từ số đếm và số đo liên tục",
         lines=["Tại p = 0,05, xác suất thấy ít nhất 4 lỗi là 0,015902.", "Vì 0,015902 < 0,05, bác bỏ H₀: p ≤ 0,05.", "Bình phương tối thiểu cho ŷ = 1,9 + 1,7x."],
         meaning="Tại 4 V, dự đoán là 8,7 µm. Giá trị đo là 8 µm, nên phần dư bằng −0,7 µm.",
         cue="Cho sinh viên tính hệ số góc từ Sxy = 17 và Sxx = 10. Với phép kiểm định, xác suất đuôi được lấy tại biên của giả thuyết."),
    dict(title="Mệnh đề và quy tắc ghi nhận phiếu", intro="Bàn kiểm chỉ nhận phiếu khi có yêu cầu, mã hợp lệ và ít nhất một nguồn đối chiếu dùng được.",
         rows=[["Ký hiệu", "Ý nghĩa"], ["R và I", "Có yêu cầu và mã phiếu hợp lệ"], ["D hoặc V", "Có danh mục trực tuyến hoặc bản lưu còn hiệu lực"]],
         question="Viết điều kiện nhận phiếu. Trong 16 trạng thái của bốn biến, bao nhiêu trạng thái thoả điều kiện?",
         answer="Điều kiện hợp lệ nhận ba trạng thái",
         lines=["A ⇔ R ∧ I ∧ (D ∨ V)", "Bắt buộc R = I = 1.", "(D,V) nhận một trong ba cặp (0,1), (1,0), (1,1)."],
         meaning="Nếu bỏ ngoặc và dùng (R ∧ I ∧ D) ∨ V, trạng thái (0,1,0,1) được nhận nhầm. Một phản ví dụ đủ bác bỏ tính tương đương.",
         cue="Đề nghị sinh viên đưa ra một trường hợp mà đặc tả sai chấp nhận nhưng đặc tả đúng từ chối."),
    dict(title="Thứ tự công việc và đường găng", intro="Trong lịch nghiệm thu, một việc bắt đầu khi tất cả tiền nhiệm kết thúc. Mỗi việc có đủ nhân lực và thiết bị.",
         rows=[["Việc", "A", "B", "C", "D", "E", "F"], ["Thời lượng (giờ)", "2", "5", "3", "4", "2", "1"], ["Tiền nhiệm", "—", "A", "A", "B, C", "C", "D, E"]],
         question="Bắt đầu ở giờ 0. Khi nào F kết thúc sớm nhất, và chuỗi nào quyết định mốc đó?",
         answer="Chuỗi A, B, D, F quyết định mốc 12 giờ",
         lines=["A xong ở giờ 2. B và C xong lần lượt ở giờ 7 và 5.", "D xong ở max(7, 5) + 4 = 11. E xong ở giờ 7.", "F xong ở max(11, 7) + 1 = 12."],
         meaning="Mọi lịch phải thực hiện nối tiếp A, B, D, F trong 2 + 5 + 4 + 1 = 12 giờ. Lịch khởi công sớm đạt cận này.",
         cue="Hỏi vì sao kéo dài C thêm hai giờ vẫn không thay đổi thời điểm D bắt đầu."),
    dict(title="Đếm phiếu có nhiều cờ chất lượng", intro="Có 120 phiếu phân biệt. A, B, C là ba loại cờ chất lượng. Mỗi giao đôi dưới đây gồm cả phiếu mang đủ ba cờ.",
         rows=[["Số phiếu", "A", "B", "C", "AB", "AC", "BC", "ABC"], ["Quan sát", "26", "18", "14", "8", "5", "4", "2"]],
         question="Có bao nhiêu phiếu phải xem lại ít nhất một lần? Có bao nhiêu phiếu có đúng hai cờ?",
         answer="Có 43 phiếu cần xem lại và 11 phiếu có hai cờ",
         lines=["Tổng số lượt gắn cờ là 26 + 18 + 14 = 58.", "Số phiếu riêng biệt = 58 − 8 − 5 − 4 + 2 = 43.", "Đúng hai cờ: (8 − 2) + (5 − 2) + (4 − 2) = 11."],
         meaning="Một phiếu có đủ ba cờ được cộng ba lần ở tổng đầu và trừ ba lần ở các giao đôi. Vì vậy phải cộng lại một lần.",
         cue="Mời một sinh viên theo dõi hệ số của một phiếu có đủ ba cờ ở từng bước."),
    dict(title="Truy hồi cho lịch đo có thời gian nghỉ", intro="Mỗi khe thời gian ghi 1 khi đo, 0 khi nghỉ. Hai lần đo liên tiếp phải được ngăn bởi ít nhất một khe nghỉ. Có thể đo ngay ở khe đầu.",
         rows=[["Số khe", "Lịch hợp lệ", "Số lịch"], ["0", "Lịch rỗng", "1"], ["1", "0 hoặc 1", "2"]],
         question="Không liệt kê toàn bộ 32 chuỗi, hãy đếm số lịch hợp lệ cho năm khe.",
         answer="Có 13 lịch đo hợp lệ cho năm khe",
         lines=["Kết thúc bằng 0: bỏ 0 để còn một lịch dài n − 1.", "Kết thúc bằng 1: bỏ đuôi 01 để còn lịch dài n − 2 (n ≥ 2).", "aₙ = aₙ₋₁ + aₙ₋₂. Dãy từ a₀ đến a₅ là 1, 2, 3, 5, 8, 13."],
         meaning="Hai lớp lịch rời nhau. Việc nối lại đuôi 0 hoặc 01 chứng tỏ mỗi phép bỏ đuôi thiết lập một song ánh.",
         cue="Hỏi điều gì thay đổi nếu thiết bị phải lặp nguyên lịch và khe cuối kề khe đầu."),
    dict(title="Đường đi ngắn nhất trên mạng vận chuyển", intro="Các cung có hướng có trọng số theo phút. Mọi trọng số không âm. Tìm tuyến ngắn nhất từ kho S đến bàn thử T.",
         rows=[["Từ", "Các đỉnh đến và số phút"], ["S, B", "S: A(4), B(2)       B: A(1), C(5), D(8)"], ["A, C", "A: C(2), D(7)       C: D(1), T(6)"], ["D", "T(3)"]],
         question="Dijkstra gán nhãn 11 cho T khi xét các cung ra từ C. Đã có thể dừng ở đây chưa?",
         answer="Chốt T ở phút 9 sau khi xét cung từ D",
         lines=["Thứ tự chốt là S(0), B(2), A(3), C(5), D(6), T(9).", "Tuyến tối ưu đi qua S, B, A, C, D, T.", "Tổng thời gian = 2 + 1 + 2 + 1 + 3 = 9 phút."],
         meaning="Nhãn tạm đầu tiên của T bằng 11. Khi chốt D, cung D đến T hạ nhãn xuống 9. Dừng khi chốt T cho giá trị tối ưu.",
         cue="Nhờ sinh viên phân biệt cập nhật nhãn tạm với chốt đỉnh có nhãn nhỏ nhất."),
    dict(title="Phân bổ giờ máy bằng quy hoạch tuyến tính", intro="Xưởng có 10 giờ máy và 8 giờ kiểm tra. Lượng gia công A và B đo theo tấn, có thể chia nhỏ và tiêu thụ hết.",
         rows=[["Định mức mỗi tấn", "Vật liệu A", "Vật liệu B"], ["Giờ máy", "2", "1"], ["Giờ kiểm tra", "1", "2"], ["Lãi góp (triệu đồng)", "5", "4"]],
         question="Hãy lập hai ràng buộc tài nguyên và tìm sản lượng cho lãi góp lớn nhất.",
         answer="Xưởng nên gia công 4 tấn A và 2 tấn B",
         lines=["Cực đại 5x + 4y với 2x + y ≤ 10, x + 2y ≤ 8, x,y ≥ 0.", "Bốn đỉnh là (0,0), (5,0), (4,2) và (0,4).", "Lãi tại các đỉnh lần lượt bằng 0, 25, 28 và 16 triệu đồng."],
         meaning="Tại (4,2), hai ràng buộc đều đạt dấu bằng. Hàm mục tiêu tuyến tính đạt cực đại trên ít nhất một đỉnh của đa giác khả thi này.",
         cue="Yêu cầu sinh viên vẽ đường cùng mức qua (5,0) và so với đường qua (4,2)."),
    dict(title="Đối ngẫu và giá cận biên của công suất", intro="Giữ nguyên định mức của xưởng. Đặt u và v là giá mỗi giờ máy và mỗi giờ kiểm tra, tính bằng triệu đồng.",
         rows=[["Tài nguyên", "Giờ máy", "Giờ kiểm tra"], ["Công suất", "10", "8"], ["Giá đề xuất", "u = 2", "v = 1"]],
         question="Làm thế nào chứng minh lãi 28 triệu đồng là tối ưu mà không cần duyệt lại tất cả các đỉnh?",
         answer="Giá tài nguyên tạo một chứng nhận tối ưu",
         lines=["Với A: 2u + v = 5. Với B: u + 2v = 4.", "5x + 4y = 2(2x + y) + (x + 2y) ≤ 2 × 10 + 8 = 28.", "Kế hoạch (4,2) đạt đúng chặn 28 triệu đồng."],
         meaning="Ở mức ban đầu, thêm một giờ máy tăng lãi tối ưu 2 triệu đồng. Với 8 giờ kiểm tra, cặp giá này còn đúng khi giờ máy nằm trong khoảng từ 4 đến 16.",
         cue="Đề nghị sinh viên đưa ra một kế hoạch đạt 30 triệu khi giờ máy tăng từ 10 lên 11."),
    dict(title="Hạ gradient cho hai kênh hiệu chỉnh", intro="Hai sai lệch chuẩn hoá là a − 3 và b + 1. Kênh thứ hai có trọng số tổn thất gấp bốn lần kênh thứ nhất.",
         rows=[["Hàm tổn thất", "Điểm đầu", "Bước α"], ["f = [(a − 3)² + 4(b + 1)²] / 2", "(0,0)", "1/4"]],
         question="Sau một bước theo hướng ngược gradient, hai hệ số và giá trị tổn thất bằng bao nhiêu?",
         answer="Kênh thứ hai đạt mục tiêu ngay bước đầu",
         lines=["∇f = (a − 3, 4(b + 1)). Tại (0,0), ∇f = (−3, 4).", "(0,0) − (1/4)(−3,4) = (0,75; −1).", "Tổn thất giảm từ 6,5 xuống 2,53125."],
         meaning="Sau mỗi bước, sai số của kênh thứ nhất nhân với 3/4. Ở kênh thứ hai, thừa số bằng 1 − 4α = 0.",
         cue="Viết phương trình cập nhật cho hai toạ độ. Nếu đổi bước thành 1/2, hãy xét riêng toạ độ b."),
    dict(title="Phân bổ lưu lượng có giới hạn tổng", intro="Lưu lượng mục tiêu của hai nhánh là 4 và 2. Bơm có tổng công suất D = 4, hai lưu lượng x và y phải không âm.",
         rows=[["Tổn thất cần cực tiểu", "Ràng buộc"], ["J = [(x − 4)² + (y − 2)²] / 2", "x + y ≤ 4"]],
         question="Dùng điều kiện Karush–Kuhn–Tucker để tìm lưu lượng tối ưu và giá cận biên của công suất.",
         answer="Hai nhánh chia đều phần lưu lượng thiếu",
         lines=["Với x,y > 0, tính dừng cho x = 4 − λ, y = 2 − λ.", "Dùng hết bơm: 6 − 2λ = 4, nên λ = 1.", "Nghiệm là (3,1), có J = 1 và thoả các điều kiện KKT."],
         meaning="Trong miền 2 ≤ D ≤ 6, tổn thất tối thiểu là (6 − D)² / 4. Độ dốc tại D = 4 bằng −1, tức tổn thất giảm khi nới công suất.",
         cue="Cho sinh viên kiểm tra tính khả thi, dấu các nhân tử và tích bù tại điểm vừa tìm."),
    dict(title="Chọn hạng mục bảo trì theo ngân sách", intro="Ngân sách bằng 7. Mỗi hạng mục chỉ nhận hoặc bỏ toàn bộ. Chi phí và lợi ích cộng được giữa các hạng mục.",
         rows=[["Hạng mục", "A", "B", "C", "D"], ["Chi phí", "2", "3", "4", "5"], ["Điểm lợi ích", "3", "4", "7", "8"]],
         question="Hãy tìm hai kế hoạch cùng tối ưu. Vì sao lấy trước hạng mục có lợi ích trên chi phí cao nhất có thể cho kết quả kém?",
         answer="B và C hoặc A và D đều đạt 11 điểm",
         lines=["Chọn theo tỉ số: C rồi A, tốn 6 đơn vị, đạt 10 điểm.", "Bỏ D: B và C dùng 3 + 4 = 7 đơn vị, đạt 4 + 7 = 11.", "Nhận D: còn 2 đơn vị cho A, đạt 8 + 3 = 11."],
         meaning="Quy hoạch động so sánh hai trường hợp bỏ và nhận mỗi hạng mục. Trường hợp nhận lấy giá trị tốt nhất ở hàng trước với ngân sách còn lại.",
         cue="Hỏi vì sao dùng lại cùng hàng trong phép truy hồi có thể vô tình mua cùng một hạng mục nhiều lần."),
]

PARTS = [
    ("Xác suất và thống kê kỹ thuật", "255E54", "01-xac-suat-thong-ke.md"),
    ("Toán rời rạc", "354E85", "02-toan-roi-rac.md"),
    ("Tối ưu hóa trong kỹ thuật", "91452E", "03-toi-uu-hoa.md"),
]

FONT = "Liberation Sans"
TITLE_FONT = "Liberation Serif"
ACCENT = "374C59"
INK = "1C1C1C"
PAPER = "FFFFFF"
WHITE = "FFFFFF"
MUTED = "40464B"
W = 13.333333
H = 7.5


def colour(code):
    return RGBColor.from_string(code)


def text(slide, name, value, x, y, w, h, size, ink=INK, bold=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    box.name = name
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = frame.margin_top = frame.margin_right = frame.margin_bottom = 0
    p = frame.paragraphs[0]
    p.text = value
    p.font.name = TITLE_FONT if name in {"Title", "Phần", "Subject"} else FONT
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = colour(ink)
    return box


def bar(slide, x, y, w, h, ink):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = colour(ink)
    shape.line.fill.background()


def base(prs, bg):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = colour(bg)
    return slide


def notes(slide, cue, source):
    frame = slide.notes_slide.notes_text_frame
    frame.text = "Gợi ý giảng dạy"
    frame.paragraphs[0].font.bold = True
    frame.add_paragraph().text = cue
    frame.add_paragraph()
    p = frame.add_paragraph()
    p.text = "Tài liệu"
    p.font.bold = True
    frame.add_paragraph().text = source


def data_table(slide, rows, accent, y=2.76):
    # Allocate editable table columns using the largest cell in each column.
    column_count = len(rows[0])
    sizes = [5 + max(len(str(row[j])) for row in rows) ** 0.94 for j in range(column_count)]
    h = len(rows) * 0.52
    obj = slide.shapes.add_table(len(rows), column_count, Inches(0.78), Inches(y),
                                 Inches(W - 1.56), Inches(h))
    obj.name = "Dữ liệu bài toán"
    table = obj.table
    table.first_row = True
    for j, width in enumerate(sizes):
        table.columns[j].width = Inches((W - 1.56) * width / sum(sizes))
    for i, row in enumerate(rows):
        table.rows[i].height = Inches(0.52)
        for j, value in enumerate(row):
            cell = table.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = colour(accent if i == 0 else ("FFFFFF" if i % 2 else "EDEFF0"))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.12)
            cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.012)
            cell.text = value
            p = cell.text_frame.paragraphs[0]
            p.font.name = FONT
            p.font.size = Pt(17)
            p.font.bold = i == 0
            p.font.color.rgb = colour(WHITE if i == 0 else INK)
            p.alignment = PP_ALIGN.LEFT


def lecture_pair(prs, n, data):
    extended = "part" in data
    if extended:
        part, accent, source = data["part"]
        section = part.upper()
        source_note = f"notes/vi/{source}"
    else:
        part, accent, source = PARTS[(n - 1) // 5]
        section = f"{part.upper()}     /     BÀI {n:02d}"
        source_note = f"notes/{source}, Bài {n}."
    accent = ACCENT
    setup = base(prs, PAPER)
    text(setup, "Section", section, .78, .38, 12, .36, 14, accent, True)
    text(setup, "Title", data["title"], .76, .93, 12.0, .74, 32, INK, True)
    text(setup, "Subtitle", data["intro"], .78, 1.78, 11.8, .91, 20, MUTED)
    data_table(setup, data["rows"], accent)
    bar(setup, .78, 5.29, .065, 1.2, accent)
    text(setup, "Panel heading", "Câu hỏi", 1.02, 5.23, 11.3, .39, 16, accent, True)
    text(setup, "Question", data["question"], 1.02, 5.71, 11.35, 1.11, 23, INK)
    notes(setup, data["cue"], source_note)
    solve = base(prs, WHITE)
    text(solve, "Section", section + "     /     LỜI GIẢI", .78, .38, 12, .36, 14, accent, True)
    text(solve, "Title", data["answer"], .76, .93, 12.0, .74, 30, INK, True)
    for k, line in enumerate(data["lines"], 1):
        y = 2.04 + (k - 1) * (1.03 if extended else .88)
        text(solve, f"Étape {k}", f"{k:02d}", .8, y + .04, .63, .49, 18, accent, True)
        text(solve, f"Calcul {k}", line, 1.55, y, 10.97, .86 if extended else .68, 21 if extended else 23, INK)
        bar(solve, .8, y + (.87 if extended else .64), 11.75, .012, "CBD4D1")
    text(solve, "Interpretation", data["meaning"], .8, 5.58 if extended else 5.22, 11.7, 1.36, 21, accent)
    notes(solve, data["cue"], source_note)


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    prs.core_properties.title = "Engineering Mathematics — Toán học kỹ thuật"
    prs.core_properties.author = "Kim Phuc Tran"
    prs.core_properties.subject = "Xác suất và thống kê, toán rời rạc và tối ưu hóa"
    cover = base(prs, WHITE)
    text(cover, "Section", "ENGINEERING MATHEMATICS", .84, .71, 11.6, .48, 17, MUTED, True)
    text(cover, "Title", "Toán học kỹ thuật", .77, 1.94, 12, 1.25, 55, INK, True)
    text(cover, "Subtitle", "Xác suất và thống kê, toán rời rạc và tối ưu hóa", .84, 3.40, 11.6, .86, 27, INK)
    bar(cover, .84, 4.77, 1.04, .06, ACCENT)
    text(cover, "Tác giả", "Kim Phuc Tran", .84, 5.09, 11.7, .66, 26, INK, True)
    text(cover, "Ngày", "Ấn bản công bố năm 2026", .84, 5.96, 11.7, .55, 17, MUTED)
    notes(cover, "Mở đầu bằng câu hỏi: trong công việc kỹ thuật, khi nào cần suy luận từ số liệu, khi nào cần chứng minh và khi nào cần tìm phương án tốt nhất?", "Lịch sử học phần do Kim Phuc Tran cung cấp.")
    contents = base(prs, PAPER)
    text(contents, "Title", "Nội dung và lịch sử học phần", .76, .73, 12, .76, 35, INK, True)
    for i, (name, shade, _) in enumerate(PARTS):
        y = 2.02 + i*1.11
        text(contents, "Phạm vi bài", f"BÀI {5*i + 1:02d}–{5*i + 5:02d}", .8, y+.1, 1.92, .48, 16, ACCENT, True)
        text(contents, "Phần", name, 2.76, y, 9.6, .75, 28, INK)
        bar(contents, .81, y+.77, 11.64, .014, "BEC9C6")
    text(contents, "Lịch sử", "2009  Biên soạn  ·  2009–2012  Giảng dạy  ·  2014–2018  Biên tập và hoàn thiện\n2026  Trau chuốt, cập nhật một số nội dung và công bố",
         .81, 6.05, 11.77, .8, 17, MUTED)
    notes(contents, "Mỗi bài có một bài toán để thảo luận và một slide lời giải. Có thể chiếu riêng slide đầu trong khi sinh viên tính.", "Ba phần của bài giảng và lịch sử học phần do tác giả cung cấp.")
    for n, data in enumerate(LESSONS, 1):
        lecture_pair(prs, n, data)
    for data in VIETNAMESE:
        if data.get("industrial_history"):
            render_industrial_history(base(prs, WHITE), INDUSTRIAL_HISTORY["vi"], text, data_table, notes)
        lecture_pair(prs, None, data)
    output = Path(__file__).with_name("Engineering_Mathematics_VI.pptx")
    prs.save(output)
    print(output)


if __name__ == "__main__":
    build()
