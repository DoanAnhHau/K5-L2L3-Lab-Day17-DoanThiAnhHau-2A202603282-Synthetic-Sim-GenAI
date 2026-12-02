# Báo cáo ảnh sinh bằng AI

## Thiết lập và số lượng

- Model: `stable-diffusion-v1-5/stable-diffusion-v1-5` (Diffusers), chạy local trên CPU vì máy không có CUDA.
- Số ảnh sinh: 25; giữ trong `ai_images/`: 25; loại sau khi sinh: 0. Mỗi nhóm G1–G5 có 5 ảnh.
- Kích thước: 512×320 px; 15 bước suy luận; guidance scale 7.5; seed cố định theo từng ảnh.
- Prompt theo nhóm: G1 trẻ xuất hiện cạnh xe buýt đỗ trên phố dân cư; G2 phố Hà Nội ban đêm, mưa lớn và người qua đường; G3 ngõ hẹp ban ngày có xe đỗ và người; G4 đường Việt Nam có sương mù/ngược sáng, xe và người bên đường; G5 phố đông giờ cao điểm có xe buýt, ô tô và người đi bộ.
- Prompt đầy đủ, seed, tham số và SHA-256 từng ảnh nằm trong [`ai_images/provenance.json`](../ai_images/provenance.json).
- Tổng quan ảnh: [contact sheet](ai_images_contact_sheet.png). Overlay nhãn tự động: [preview box](ai_images_boxes_preview.png).

## Nhãn hộp

Tạo [`ai_images/boxes.xml`](../ai_images/boxes.xml) theo định dạng CVAT 1.1, gồm 25 ảnh và 110 box sau rà soát: 30 `person`, 72 `car`, 8 `bus`. Box khởi tạo bằng YOLO11n COCO; xe tải được ánh xạ sang `car`. Khi xem overlay theo từng nhóm, đã sửa một số lớp sai, box trùng/nhầm, box nhỏ khó xác nhận, đánh dấu vật thể cắt ở mép ảnh và thêm xe van/xe buýt bị bỏ sót nhìn thấy rõ. Các chỉnh sửa được đánh dấu `source=fixed`; box chưa sửa giữ `source=auto`. XML đã được kiểm tra theo parser CVAT của repo, gồm đủ 25 ảnh, lớp hợp lệ và tọa độ trong biên.

Đây là nhãn máy có hiệu chỉnh thủ công một phần, chưa phải bộ nhãn được kiểm duyệt độc lập hoàn toàn. Một số ảnh không có đối tượng mục tiêu nên không có box; không suy diễn thêm người/xe chỉ để đủ lớp. Cần tiếp tục kiểm tra mọi box `source=auto` và vùng khuất trước khi dùng huấn luyện cuối cùng. Overlay rà soát theo nhóm nằm ở `report/ai_review_g1.png` đến `report/ai_review_g5.png`; có thể tiếp tục bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`.

## Quan sát và lỗi thường gặp

Model tạo đủ 25 ảnh đường phố, nhưng tuân thủ chi tiết prompt không đồng đều. G1 thường tạo xe buýt/xe van mà thiếu trẻ bước ra từ sau xe. G2 thường có đường ướt và ánh đèn đêm nhưng người qua đường ít hoặc không xuất hiện. G3 đôi khi tạo ngõ vắng hoặc thiếu nhiều người và xe đỗ. G4 có sương và đường rừng/đồi, nhưng một số ảnh bị biến thành góc nhìn trong xe hoặc đường trống. G5 thể hiện giao thông đông và xe buýt tốt nhất; vẫn có xe biến dạng, biển hiệu sai và vật thể lặp.

Các lỗi chính là bỏ sót đối tượng trong prompt, hình dáng xe không nhất quán, người quá nhỏ/khó thấy, phối cảnh méo, chi tiết chữ giả và bối cảnh Việt Nam không ổn định. Không nên coi đủ 5 ảnh mỗi nhóm là đồng nghĩa với đủ 5 ảnh đạt cảnh mục tiêu. Giữ nguyên số lượng trong thư mục để đáp ứng quota, nhưng cần duyệt nội dung và thay ảnh không phù hợp trước khi dùng cho huấn luyện.

## So sánh với CARLA

CARLA cung cấp nhãn semantic/instance đồng bộ và hình học vật thể ổn định hơn. Ảnh AI tạo bối cảnh/ánh sáng nhanh và đa dạng hơn, nhưng không bảo đảm quan hệ không gian quan trọng như người bị xe buýt che rồi bước ra; lỗi sinh ảnh cũng làm detector tạo box sai hoặc bỏ sót. Vì vậy, ảnh AI phù hợp để rà soát/đối chiếu và bổ sung sau khi kiểm duyệt, không thay thế nhãn mô phỏng chính xác.

## Ghi chú tái chạy

Notebook [`notebooks/Day17_generate_AI_images.ipynb`](../notebooks/Day17_generate_AI_images.ipynb) có cấu hình Colab GPU và nhánh CPU. Lệnh local đã chạy là `python scripts/generate_ai_images_cpu.py`; nhãn bước đầu được tạo bằng `python scripts/label_ai_auto.py`. Chạy local cần cài `diffusers`, `transformers`, `accelerate`, `safetensors` và `ultralytics`; notebook tự cài các gói sinh ảnh khi chạy trên Colab.
