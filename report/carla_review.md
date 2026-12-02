# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.


## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Bus ngang gần kín khung, một người băng trước xe; ánh sáng đêm vừa, đường khá khô. Khác S-01, người và bus đều hiện rõ nhưng mặt đường khô nên thiếu yếu tố mưa.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 14 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tạo mưa vừa/nặng có hạt trên kính và vũng phản chiếu; dịch người ra khỏi thân bus để thấy rõ bước băng.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Bus nằm ngang, người ở mép trước bên phải; mưa và phản chiếu không rõ. So với S-01, vị trí người lệch về mép phải; chưa thấy mưa hay vệt nước đủ rõ.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 39 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Đưa người vào vạch sang đường thay vì sát mép; thêm mưa và phản chiếu liên tục trên nhựa đường.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Bus giữa đường có vạch, một người gần trung tâm; bố cục sáng, thời tiết khô. So với S-01, người đứng gần trung tâm hơn và vạch đường rõ; cảnh vẫn khô.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 5 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Cho người chuyển động ngang qua vạch trước đầu bus, thêm giọt mưa và ánh đèn xe phản chiếu.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Bus bị cây/cột che một phần; người sát đầu xe, có car bên phải. So với S-01, cây/cột che bus và có thêm ô tô; cần làm rõ che khuất trong mưa đêm.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 34 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giữ cây/cột che một phần bus nhưng cho người ló ra từ vùng khuất; tăng mưa để kiểm tra nhận diện.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus lớn, người cạnh trước xe; xe tối gần vạch qua đường, đường ít ướt. So với S-01, bus và người vẫn gần nhau nhưng xe tối phụ có visibility rất thấp.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 9 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Làm xe tối phụ nhìn rõ hơn và đặt người trên vạch; dùng mưa đêm thay mặt đường gần khô.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Bus ngang phố, người ở giữa; đèn đều, không thấy mưa rõ. So với S-01, bố cục ngang tương tự, song ánh sáng phẳng và không có dấu hiệu mưa.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 10 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Thêm mưa nhìn thấy trên kính, đổi hướng bus và đặt người ở nhiều khoảng cách để giảm khung lặp.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Bus gần giao lộ, người thấp gần bánh trước, có xe nền và xe gần mép. So với S-01, giao lộ và nhiều xe nền làm cảnh phức tạp hơn; người vẫn sát bus.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 2, person 1; có 10 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giữ giao lộ nhiều xe nhưng tách người khỏi bánh bus; bổ sung phản chiếu và xe nền ở khoảng cách khác.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Bus trên nền nhà sáng, người gần đầu xe; tương phản đêm rõ, mưa không rõ. So với S-01, nền nhà sáng tạo tương phản mạnh, còn mưa và phản chiếu nước vắng mặt.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 18 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giảm cháy sáng nền nhà, thêm vệt nước dưới đèn và đặt người giữa vạch sang đường.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bus trên đường cong, người nhỏ trước xe; nền nhà sáng, đường khô. So với S-01, đường cong thay cho khung ngang; người nhỏ nên khó quan sát hơn.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 6 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tăng kích thước người trong ảnh hoặc đưa gần camera; thêm mặt đường ướt để dễ đánh giá.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Bus che hậu cảnh, người gần bánh trước; xe tối phía sau, mưa không rõ. So với S-01, bus che hậu cảnh nhiều hơn; xe phụ tối và thời tiết vẫn khô.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 3 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tách xe tối khỏi bus bằng khoảng hở, đồng thời thêm mưa và người bước ra từ sau đầu xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Bus lớn, người trước xe; cảnh đêm có cây và đèn, mặt đường khô. So với S-01, cây và đèn nền thay đổi bối cảnh nhưng quan hệ người–bus còn giống.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 1 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Thêm mưa rõ trên kính và mặt đường; thay đổi góc camera thấp để thể hiện khoảng cách người–bus.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus gần, người qua đường trước thân xe; ánh phản quang nhẹ. So với S-01, người băng ngang thân xe rõ hơn; chỉ có phản quang nhẹ, chưa thành mưa.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 34 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Bổ sung vạch qua đường và chuyển động chân/tư thế bước; tăng mưa thay cho phản quang nhẹ.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Bus tối, người gần giữa, car sát mép; nguồn sáng chói, mưa yếu. So với S-01, nguồn sáng chói và xe sát mép làm nhận diện khó hơn; mưa yếu.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 2, person 1; có 24 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giảm vùng đèn cháy, giữ xe sát mép nhưng thấy đủ thân; làm mưa rõ mà không che người.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Bus và người giữa đường, car rõ bên phải; cảnh đêm sáng, đường khô. So với S-01, ô tô bên phải hiện rõ hơn, nhưng người chưa thể hiện rõ động tác băng đường.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 30 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Đặt người đang đi qua vạch trước bus, không đứng yên; bổ sung mặt đường ướt và đèn pha.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Bus ngang, người sát đầu xe; vạch đường rõ, thiếu dấu hiệu mưa. So với S-01, vạch qua đường dễ đọc hơn; thiếu nước đọng và phản chiếu mưa đêm.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 41 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tận dụng vạch đường hiện có, thêm nước đọng và thay đổi vị trí bus để người không luôn sát đầu xe.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Bus trong phố có cây; hai người gần xe, thêm một người mép phải. So với S-01, có nhiều người hơn và xe che khuất một phần; đây là biến thể đông người hữu ích.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 2; có 4 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giữ ba người nhưng phân bố một người sau bus và hai người trên vạch; thêm mưa để thử che khuất.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Bus chiếm ảnh, người thấp trước xe; nền tối, mưa không rõ. So với S-01, bus chiếm khung và nền tối hơn, nhưng người không bị che nhiều.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 1 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Thu nhỏ bus trong khung để thấy bối cảnh, thêm người ló ra từ sau xe và phản chiếu mưa.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus ở giữa, người phía trước; phố đêm cân sáng, đường khá khô. So với S-01, ánh sáng cân bằng hơn và đường khô; cần biến thiên hướng chuyển động.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 26 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tạo biến thể đường ướt, người ở mép khuất và bus đang tiến đến; tránh lặp bố cục đứng yên.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Bus ngang, người gần giữa; nền cửa hàng/nhà phố, bố cục vẫn lặp. So với S-01, nền phố khác nhưng bố cục bus ngang và người phía trước vẫn lặp.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 4 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Đổi hướng bus sang chéo, thêm xe nền có khoảng cách rõ và đặt người đang qua vạch trong mưa.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Bus gần giữa, người nhỏ phía trước; đường vắng và khô. So với S-01, đường vắng và người nhỏ hơn; không tạo được tình huống mưa hoặc nguy cơ rõ.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 14 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Đưa thêm xe và người vào đường vắng, tăng kích thước người; thêm mưa đêm và phản chiếu.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Bus gần, người trước đầu xe; có car bị che một phần, nền phố đêm. So với S-01, xe phụ bị che một phần tạo thêm che khuất, nhưng cảnh vẫn khô.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 2, person 1; có 1 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Làm rõ phần xe bị che bằng góc chụp khác; đặt người băng trước bus trong mưa liên tục.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Vật tiền cảnh che trái, bus phía sau và người trước xe; tình huống che khuất mạnh. So với S-01, vật tiền cảnh che trái mạnh hơn; cần giữ người băng ngang và mưa nhìn thấy được.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 19 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giảm vật tiền cảnh che quá nhiều, vẫn giữ che khuất một phần; thêm người trên vạch và mặt đường ướt.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Bus ngang phố, người trước xe; nền kiến trúc đa dạng hơn, mưa không rõ. So với S-01, kiến trúc nền đa dạng hơn, còn quan hệ bus–người và thời tiết gần như cũ.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 1 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Đưa người ra khỏi thân bus, thêm xe nền và mưa; giữ kiến trúc đa dạng nhưng thay góc nhìn.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cột/tường che nhiều phần bus; người phía trước, nền tối. So với S-01, bus bị tường/cột che nặng nên khó định vị; người vẫn ở phía trước.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 1 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giảm phần bus bị tường che để còn đủ hình dạng nhận diện; thêm mưa và người bước qua vùng sáng.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Bus qua vạch, người gần giữa; có xe bị cắt/che ở mép, đêm khô. So với S-01, xe cắt mép tạo thêm vật thể phụ; người và bus vẫn nổi bật trên đường khô.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 2, person 1; có 13 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Không để xe phụ bị cắt quá nhiều; thêm dấu hiệu mưa và đổi vị trí người khỏi chính giữa khung.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Bus trên đường kẻ, người gần đầu xe; nền công trình sáng, thiếu mưa. So với S-01, nền công trình sáng hơn nhưng không có mưa; xe bên phải cần phân biệt với vật thể nền.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 4 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Làm rõ xe bên phải bằng khoảng cách khỏi nền; thêm vũng nước, mưa và người qua đường.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Cảnh tối, bus sát vùng tối và người phía trước; tương phản thấp. So với S-01, tương phản thấp khiến bus khó tách khỏi nền; nên thử đèn và mưa có kiểm soát.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 12 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Tăng chiếu sáng cục bộ lên bus/người, thêm phản chiếu mặt đường và một xe phụ dễ phân biệt.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Bus trước tòa nhà sáng; hai người ở hai phía, đường khô. So với S-01, có hai người ở hai phía bus, bổ sung biến thể vị trí người nhưng vẫn khô.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 2; có 35 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giữ hai người nhưng cho một người bị bus che một phần; thêm mưa và vạch sang đường.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Bus ngang khung, người trước xe; nền cây/nhà, giao thông thưa. So với S-01, cây và nhà thay đổi nền, song giao thông thưa và người vẫn ở trước bus.
- Nhận xét nhãn: Nhãn hiện có: bus 1, person 1; có 10 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Bổ sung xe đang chạy và người ở nhiều khoảng cách; thêm mưa để bối cảnh không chỉ là phố khô.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Bus giữa đường, người phía trước, xe tối ở mép; đèn nền mạnh, mưa không rõ. So với S-01, xe phụ ở mép và đèn nền mạnh hơn; mưa vẫn không hiện rõ.
- Nhận xét nhãn: Nhãn hiện có: bus 1, car 1, person 1; có 34 instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence.
- Cần cải thiện kịch bản: Giảm chói đèn, tách xe mép khỏi nền và cho người bước trên vạch giữa mưa đêm.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: mưa/đường ướt khó nhận ra; bus thường nằm ngang và chiếm gần hết khung; người thường lộ hoàn toàn, còn cảnh và mật độ xe lặp lại.
- Tình huống còn thiếu: người vừa ló ra sau bus ở nhiều mức che khuất; nhiều người cùng băng qua; xe con đang tiến đến; mưa lớn, nước bắn, phản chiếu và lóa đèn; góc nhìn gần/xa đa dạng.
- Đề xuất kịch bản cho lần chạy sau: giữ thông số nền để đối chứng, nhưng kiểm tra hiệu ứng mưa/độ ướt bằng QC ảnh; xuất chuỗi frame trước-trong-sau khi người bị bus che; đa dạng người, xe con, vị trí và góc camera; cân bằng tối/sáng để nhãn còn kiểm chứng được.
