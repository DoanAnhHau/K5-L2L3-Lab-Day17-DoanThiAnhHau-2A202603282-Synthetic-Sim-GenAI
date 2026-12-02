# Báo cáo ảnh sinh bằng AI

## Model và chọn ảnh

- Lô có sẵn gồm 25 ảnh sinh bằng `stabilityai/stable-diffusion-xl-base-1.0` trên Tesla T4. Giữ 4 ảnh và loại 21 ảnh sau khi xem lại nội dung. Lý do loại gồm sai góc nhìn, thiếu đối tượng chính, nhòe mạnh, bố cục có khung ảnh hoặc kịch bản bị lệch.
- Đợt bổ sung dùng OpenAI ImageGen tích hợp để tạo ảnh dashcam theo từng tình huống. Nhận được 21 ảnh từ 22 lượt yêu cầu, giữ 21 ảnh và loại 0 ảnh đã sinh. Công cụ tích hợp cung cấp tên công cụ và prompt cho đợt này.
- Tập cuối có **25 ảnh**, gồm G1: 5, G2: 5, G3: 5, G4: 5, G5: 5. Kích thước gốc của ảnh gồm 768×512 px, 1672×941 px.
- Model, prompt đầy đủ và SHA-256 của từng ảnh được lưu trong [provenance.json](../ai_images/provenance.json). Các ảnh SDXL có thêm seed và tham số được ghi khi sinh.

| Nhóm | Thiết kế prompt |
|---|---|
| G1 | Cảnh nhìn từ xe trên phố Việt Nam. Trẻ xuất hiện gần đầu hoặc đuôi xe buýt đang đỗ. |
| G2 | Đêm mưa, mặt đường ướt, người đang băng qua đường và nguồn sáng từ xe hoặc cửa hàng. |
| G3 | Ngõ hẹp ban ngày, người đi bộ và xe đỗ sát lề. |
| G4 | Đường trong sương hoặc ngược sáng, có xe và vật thể bên đường. |
| G5 | Giao thông giờ cao điểm, có xe buýt, ô tô và người đi bộ hoặc người lái xe hai bánh. |

## Gán nhãn và kiểm tra

[boxes.xml](../ai_images/boxes.xml) theo định dạng CVAT 1.1 gồm 148 hộp, trong đó có 92 `person`, 41 `car`, 15 `bus`. Các hộp được rà theo phần vật thể nhìn thấy. Người lái xe hai bánh được gán `person`. Ô tô, van và xe tải được gán `car`. Đánh dấu `occluded` khi vật thể bị che và `truncated` khi bị cắt ở mép ảnh. Loại các vật quá nhỏ hoặc khó xác định, các phần nội thất xe chụp và hình phản chiếu trên đường.

Đã kiểm tra XML bằng parser của repo, đối chiếu tên và kích thước ảnh, lớp, tọa độ và checksum. Dùng `python -X utf8 scripts/label_ai.py --resume ai_images/boxes.xml` để mở lại bộ nhãn trên Windows.

[Ảnh tổng quan](ai_images_contact_sheet.png) · [Overlay toàn lô](ai_images_boxes_preview.png) · [G1](ai_review_g1.png) · [G2](ai_review_g2.png) · [G3](ai_review_g3.png) · [G4](ai_review_g4.png) · [G5](ai_review_g5.png)

## Nhận xét từng ảnh

| Ảnh | Nội dung quan sát |
|---|---|
| `g1_02.png` | Trẻ bước về phía xe buýt cạnh ô tô đang che một phần đầu xe. |
| `g1_06.png` | Trẻ áo vàng ló cạnh đuôi xe xanh gần cổng trường. |
| `g1_08.png` | Học sinh đeo ba lô bước ngang sát góc sau xe đưa đón. |
| `g1_09.png` | Trẻ tiến gần đầu xe đỗ, đã lộ toàn thân trên vỉa hè. |
| `g1_10.png` | Học sinh bị đuôi xe đưa đón màu vàng che một phần khi bước ra trên vỉa hè. |
| `g2_06.png` | Người mặc áo mưa qua vạch zebra, ánh đèn phản trên đường. |
| `g2_07.png` | Ô đỏ nổi rõ trong mưa lớn. Người đang bước trên vạch zebra. |
| `g2_08.png` | Người áo trắng qua đường trước khu chợ, taxi xanh chờ ở bên phải. |
| `g2_09.png` | Người áo mưa xanh qua vạch zebra cạnh đuôi xe buýt đang dừng. |
| `g2_10.png` | Người mặc áo mưa cam đi qua vạch zebra trong mưa lớn, ô tô dừng ở xa. |
| `g3_03.png` | Ngõ hẹp có hàng xe đỗ trái, người và người lái xe hai bánh ở phải. |
| `g3_06.png` | Hai người đi bộ sát ô tô trắng bên phải, đầu xe chạm mép ảnh. |
| `g3_07.png` | Ngõ ban ngày, người đi bộ đi sát xe van đỗ. |
| `g3_08.png` | Đường hẹp, xe hatchback đỏ và người đi bộ giữa dãy nhà. |
| `g3_09.png` | Người đi bộ gần bên trái, một người xa hơn và xe xanh đỗ bên phải. |
| `g4_05.png` | Bus đỏ trực diện trong sương, cản gần sát mép dưới. |
| `g4_06.png` | Bus và người ven đường trong sương dày. |
| `g4_07.png` | Mặt trời thấp gây ngược sáng, có ô tô và người ở lề. |
| `g4_08.png` | Xe khách nhỏ và ô tô trên đường đồi trong sương, độ tương phản giảm theo khoảng cách. |
| `g4_09.png` | Ô tô bạc dừng sát lề, người áo đỏ nhìn rõ hơn nền sương. |
| `g5_02.png` | Hàng ô tô và nhóm người đi bộ gần vạch qua đường, một bus ở nền. |
| `g5_06.png` | Giao lộ đông xe buýt, ô tô và người qua đường. |
| `g5_07.png` | Luồng xe và người giờ tan tầm, một số vật thể che nhau. |
| `g5_08.png` | Hàng xe dừng hoặc đi chậm gần cầu Rồng, một người bước qua vạch phía trước. |
| `g5_09.png` | Bus xanh, hàng ô tô, nhiều người lái xe hai bánh và người đi bộ cạnh hồ. |

## Lỗi thường gặp và so sánh với CARLA

Lô SDXL có nhiều khung tập trung vào nội thất, đèn và mặt đường, khiến đối tượng chính dễ mất. Prompt ImageGen bổ sung vị trí cụ thể của trẻ, vị trí vạch sang đường, màu áo và hướng của xe. Trong G1, một số ảnh cho thấy trẻ đã ở cạnh xe nên mức che khuất thấp. Trong G2 và G4, phản chiếu, sương và đèn pha có thể che ranh giới xe. Trong G5, người đứng sát nhau và các xe bị che cần tách thành hộp riêng theo phần nhìn thấy.

CARLA giữ ổn định hình học cảnh và xuất đồng bộ box, mask và visibility, thuận tiện để kiểm tra trường hợp bị che nặng. Ảnh AI bổ sung cảnh phố Việt Nam, ngõ hẹp, cường độ mưa và mật độ giao thông đa dạng. Tập AI chỉ có box 2D gán từ ảnh, do vậy các thử nghiệm về visibility hoặc diễn tiến theo thời gian phù hợp với các chuỗi frame CARLA có dữ liệu mô phỏng.
