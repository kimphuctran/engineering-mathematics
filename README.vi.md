# Toán kỹ thuật · Engineering Mathematics

[English](README.md) · Tiếng Việt · [Français](README.fr.md) · [Nederlands](README.nl.md)

**Kim Phuc Tran** · Bài giảng tiếng Việt, bản biên tập và hoàn thiện năm 2026.

[Đọc PDF tiếng Việt (39 trang)](https://cdn.jsdelivr.net/gh/kimphuctran/engineering-mathematics@master/pdf/Engineering_Mathematics_VI.pdf) · [Tải PDF tiếng Việt](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_VI.pdf) · [Đọc từng chương tiếng Việt trực tuyến](https://kimphuctran.github.io/engineering-mathematics/notes/vi/)

[Đọc PDF tiếng Anh (98 trang)](https://cdn.jsdelivr.net/gh/kimphuctran/engineering-mathematics@master/pdf/Engineering_Mathematics_EN.pdf) · [Tải PDF tiếng Anh](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_EN.pdf) · [Đọc từng chương tiếng Anh trực tuyến](https://kimphuctran.github.io/engineering-mathematics/notes/en/)

[Tải bài giảng PowerPoint (38 trang chiếu)](slides/Engineering_Mathematics_VI.pptx) · [Mở mã Python](labs/)

## Từ giám sát quá trình đến cơ sở toán học của HCLM

Ba chương chuyên đề năm 2026 phát triển từ các nghiên cứu của Kim Phuc Tran về giám sát quá trình và Human-Centered Learning Mechanics. Bài toán đo sợi dẫn đến nhận dạng sai số và thời điểm phát tín hiệu. Từ đó, người học xét những hướng một mô hình thực sự quan sát được, rồi giải bài toán phân bổ mười hai phút kiểm tra vải và đánh giá rủi ro bỏ sót ở từng tốc độ vận hành.

[Khi biểu đồ kiểm soát phát tín hiệu, điều gì đã thay đổi?](notes/vi/11-monitoring-and-feedback.md) · [Cơ sở toán học của Human-Centered Learning Mechanics](notes/vi/12-hclm-mathematical-foundations.md) · [Từ tín hiệu rung đến quyết định kiểm tra có thể kiểm chứng](notes/vi/13-hclm-decision-lab.md) · [Mã Python của tình huống dệt](labs/en/13_hclm_decision_lab.py)

## Lịch sử biên soạn, giảng dạy và biên tập

Toán kỹ thuật là một trong những học phần Kim Phuc Tran xây dựng từ năm 2009 đến hết tháng 8 năm 2018, trước khi bắt đầu công tác tại ENSAIT vào tháng 9 năm 2018. Ông dạy toán ứng dụng cho sinh viên kỹ thuật tại Việt Nam, sau đó dạy Python và học máy tại Université Bretagne Sud. [Quá trình giảng dạy, mục 1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

| Thời gian | Công việc |
|---|---|
| 2009 | Kim Phuc Tran biên soạn bài giảng *Engineering Mathematics* lần đầu. |
| 2009–2012 | Kim Phuc Tran giảng dạy học phần. |
| 2026 | Kim Phuc Tran biên tập và hoàn thiện bài giảng. |

## Chọn nội dung học

| Phần | Bài giảng | Thực hành |
|---|---|---|
| Bài 1–5 | [Xác suất và thống kê kỹ thuật](notes/01-xac-suat-thong-ke.md) | [Kiểm tra lỗi, ước lượng, kiểm định và hồi quy](labs/01_xac_suat_thong_ke.py) |
| Bài 6–10 | [Toán rời rạc](notes/02-toan-roi-rac.md) | [Logic, lịch công việc, đếm và đường đi ngắn nhất](labs/02_toan_roi_rac.py) |
| Bài 11–15 | [Tối ưu hóa trong kỹ thuật](notes/03-toi-uu-hoa.md) | [Kế hoạch sản xuất, đối ngẫu, gradient, KKT và ba lô](labs/03_toi_uu_hoa.py) |
| Cuối học phần | [Dành sáu phút kiểm tra cho lô nào?](notes/04-bai-tap-tong-hop.md) | [Đối chiếu phép liệt kê với quy hoạch động](labs/04_bai_tap_tong_hop.py) |

Mỗi bài có hai bài tập kèm lời giải. Sinh viên có thể tự tính rồi chạy chương trình để đối chiếu. Ví dụ, mở thư mục gốc của kho và chạy `python3 labs/04_bai_tap_tong_hop.py` để xem phương án đổi thế nào khi ước tính xác suất lỗi của một lô thay đổi. Bốn chương trình đi kèm phần cơ sở dùng Python 3.8 trở lên và thư viện chuẩn. Để tính lại toàn bộ tình huống dệt, chạy `python3 labs/en/13_hclm_decision_lab.py` với Python 3.9 trở lên.

[Mục lục tiếng Việt trên GitHub](notes/vi/README.md) · [Lời nói đầu và tài liệu đọc thêm](notes/00-loi-noi-dau.md)
