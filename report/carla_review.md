# Report review lô ảnh CARLA

Đối chiếu 30 ảnh với kịch bản S-01. Mỗi mục có ảnh RGB và overlay box, mask, lớp và visibility để so sánh trực tiếp. Xem [kịch bản](../SCENARIO.md) và [định dạng nhãn CARLA](../labels_carla/README.md).


## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt chắn ngang hai vạch vàng, người lộ toàn thân cạnh hông phải xe. Trời tối và mặt đường có vùng sáng yếu dưới đèn, khó thấy dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.6%, person 100.0%. Mask người phủ thân và chân, tách khỏi hông bus. Giữ cả hai khi đánh giá ca người xuất hiện rõ giữa khung.
- Cần cải thiện kịch bản: Giữ bus ngang 90°, chụp thêm khi người còn sau xe và khi lộ nửa thân. Tăng mưa lên 60.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Bus chắn làn dọc tường gạch, tán cây lấn góc trái bus. Người sát đầu xe, ánh đèn có phản sáng nhẹ, mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 93.8%, person 100.0%. Mask bus chừa vùng tán cây ở góc trên trái. Giữ người cạnh đầu xe, có thể nhận ra chân và thân dù nền sau tối.
- Cần cải thiện kịch bản: Giữ đường cạnh tường, đặt bus xa lề thêm 0,5 m và lấy 3 thời điểm người bước ra cạnh đầu xe.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Bus nằm ngang qua hai vạch vàng, một người lộ rõ giữa đường. Nền đèn đường sáng đều, ít dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.7%, person 99.9%. Box người hẹp theo dáng đứng ở vạch vàng. Giữ bus và người vì hai silhouette tách được.
- Cần cải thiện kịch bản: Thử góc bus 75° và 90°, chụp cùng vị trí người với mưa 42 và 70 để so sánh.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Thân cây che mép trái bus, người nằm bên trái và ô tô đỏ ở xa bên phải. Ánh sáng đèn tường giống cảnh tối, mưa S-01 chưa rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 92.6%, person 100.0%, car 100.0%. Giữ bus bị thân cây che và ô tô đỏ bên phải. Vùng mặt đường sáng quanh ô tô thuộc nền.
- Cần cải thiện kịch bản: Dịch camera sang phải 0,5 m ở biến thể thứ hai để đổi mức che bus. Cho ô tô chạy chậm ở làn đối diện.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus lớn gần đầu camera, người lộ rõ ở gần giữa, một dải xe phụ chỉ nhìn thấy dưới gầm. Đèn đường tạo vệt sáng cục bộ, mưa S-01 khó nhận ra.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.7%, person 99.9%, car 1.2%. Mask xe phụ chỉ còn dải rất mỏng dưới gầm bus. Lọc ô tô đó khỏi tập đánh giá chính, giữ bus và người.
- Cần cải thiện kịch bản: Tăng khoảng cách bus từ khoảng 10–12 lên 16 m để xe phụ có khoảng tách. Tăng độ ướt mặt đường lên 80.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Bus chắn đường trước dãy nhà với đèn đều. Một người đi ngang gần bên phải thân bus, mặt đường ít phản sáng so với S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.5%, person 100.0%. Hộp người theo dáng bước và mask tách rõ khỏi thân xe. Giữ cả hai trong cảnh gần tường sáng.
- Cần cải thiện kịch bản: Đưa điểm bắt đầu của người ra sau đầu bus, lấy frame trước và sau lúc bước ra. Thử mưa 60.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Phía trái giao lộ có xe xanh gần lề, bus chắn ngang và người đứng gần trung tâm. Xe phụ gần gầm khó thấy, mưa S-01 chưa rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.6%, person 100.0%, car 18.3%, car 93.5%. Giữ xe xanh ở mép trái và đánh dấu cắt mép nếu xuất sang CVAT. Xe thứ hai chỉ ló dưới gầm, nên lọc khỏi tập chính.
- Cần cải thiện kịch bản: Giữ xe bên trái làm nguồn che khuất, đặt thêm một xe chờ ở góc đối diện cách bus 5 m. Dùng mức mưa 60.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Bus và người ở khu có mái, tường phải rất sáng và mặt đường có phản quang. Tán cảnh có mái làm khó quan sát mưa trực tiếp của S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.6%, car 3.1%, person 100.0%. Vệt xe nhỏ sát gầm tối khó nhận dạng. Giữ bus và người, lọc xe phụ visibility thấp khỏi tập đánh giá chính.
- Cần cải thiện kịch bản: Chụp thêm lúc xe ra ngoài mái che, giữ cùng góc để so vệt nước và tương phản vùng dưới đèn.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bus chắn phố cạnh tòa nhà trắng, người gần nửa phải thân xe. Vùng tường sáng rõ, chưa quan sát được mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.8%, person 100.0%. Người ngay trước phần đầu bus, mask tách khỏi mặt đường và nền nhà. Giữ hai nhãn.
- Cần cải thiện kịch bản: Thử hai vị trí camera cách bus 12 và 18 m, tăng mặt đường ướt để theo dõi tương phản trước tòa nhà sáng.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Bus nằm qua đoạn cong, người cạnh bánh sau và nền cây tối. Đường ít phản sáng, dấu hiệu mưa S-01 yếu.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.0%, person 100.0%. Mask người bám phần thân trước bánh sau bus. Chỉ có bus và người với box nhìn thấy, cần xem lại ở kích thước gốc nếu muốn xác nhận vật thể phụ trong vùng tối.
- Cần cải thiện kịch bản: Giữ đoạn cong, quay bus chếch 65° so với trục đường và thu người vừa ló ở đoạn cong.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Bus ngang giữa đường cạnh vỉa hè cây, một người đứng ngoài vùng bus che. Mặt đường sáng loang nhẹ và mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.9%, person 100.0%. Người gần vạch trắng có đường viền tách được khỏi hông bus. Giữ hai nhãn để đối chiếu với cảnh tối hơn.
- Cần cải thiện kịch bản: Đổi góc mặt trời từ −8° xuống −12°, thử mưa 60 và lấy cùng bố cục để so khả năng nhìn người.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus gần, người cạnh bánh sau trên vạch vàng, phía phải là khối nhà nhiều tầng. Mặt đường có phản sáng yếu, ít dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 97.8%, person 100.0%. Giữ bus và người cạnh bánh sau. Ánh đèn loang trên mặt đường không thuộc mask người.
- Cần cải thiện kịch bản: Lấy thêm frame ở −0,5 s, 0 s và +0,5 s quanh lúc người bắt đầu bước qua vạch.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Điểm sáng mạnh trên tường phải, người trước thân bus và xe phụ ló phía trái. Mặt đường khá đều màu, mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.9%, car 2.8%, person 100.0%, car 26.5%. Xe phụ chỉ lộ thành hai vùng cyan nhỏ phía sau bus. Lọc ca gần như mất hoàn toàn, giữ xe còn nhận ra được trong nhóm thử thách che khuất.
- Cần cải thiện kịch bản: Thay hướng chiếu đèn sang mặt đường, thử hai mức cường độ để tránh vùng tường cháy sáng lấn át người.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Ô tô đỏ phía phải tách khỏi bus, một người ở giữa làn trước thân xe. Ánh đèn trên tường rõ, mưa S-01 ít dấu hiệu.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.7%, person 100.0%, car 96.8%. Ô tô đỏ tách khỏi mép đầu bus và vệt đèn trên tường. Giữ ba box.
- Cần cải thiện kịch bản: Cho xe đỏ chạy tới ở 15 km/h, xuất frame khi xe còn tách và khi bắt đầu khuất sau bus.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Bus ngang giữa tường bên phải và vỉa hè trái, người sát đầu bus. Đèn phản sáng ở giữa đường song khó thấy hạt mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.1%, person 99.9%. Giữ người ở đầu phải xe. Silhouette vẫn tách khỏi bánh trước dù hai vùng box chồng nhau.
- Cần cải thiện kịch bản: Đặt lộ trình người bắt đầu sau đầu xe và đi cắt qua vạch vàng. Đặt độ ướt 80 để tăng phản xạ dưới đèn.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Một người sát bánh trước bus, một người ở vỉa hè phải cạnh cây. Đèn rọi mặt đường nhưng khó thấy mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 97.8%, person 99.9%, person 100.0%. Có hai người có mask riêng, một người cạnh bánh trước và một người trên vỉa hè phải. Giữ cả hai và sửa mô tả đếm người.
- Cần cải thiện kịch bản: Giữ người chờ trên vỉa hè, thêm người thứ hai băng qua từ phía đối diện với chênh 1 giây.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Bus lớn và người cạnh bánh sau, tường gạch và cây ở nền tối. Vệt đèn trên nền đường nhẹ, chưa thấy mưa S-01 rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.4%, person 100.0%. Mask người tách khỏi bánh sau dù các box chồng lên nhau. Giữ ca người thấy rõ với nền tối.
- Cần cải thiện kịch bản: Thêm áo mưa tối cho người, thử chiếu đèn pha thấp để kiểm tra độ tương phản khi người vừa ló ra.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus nằm qua làn có mũi tên, người ngay trước thân bus giữa đường. Mặt đường phản quang cục bộ, mưa S-01 chưa rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.6%, person 100.0%. Mask người bám tư thế bước giữa làn. Giữ bus và người, bỏ vùng phản sáng dưới chân khỏi diện tích đối tượng.
- Cần cải thiện kịch bản: Đảo hướng người đi từ phải sang trái và gắn camera pitch −5° như mốc, sau đó so với pitch −3°.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Bus chắn giao lộ có đèn đỏ phía phải, người ở gần giữa thân bus. Đèn công trình chập tối rõ, thiếu dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.8%, person 100.0%. Mask bus và người tách nhau ngay cả khi người đi qua trước phần thân xe. Giữ hai nhãn.
- Cần cải thiện kịch bản: Chụp một pha đèn đỏ với hai ô tô dừng và một pha đèn xanh có ô tô tiến chậm ở nền.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Bus gần dưới dầm công trình, người sát bánh trước. Hai bên làn hầu như vắng và ánh đèn nhân tạo lấn dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.6%, person 100.0%. Người ngay gần bánh trước, đầu và chân nhìn được dưới đèn công trình. Giữ cả hai mask.
- Cần cải thiện kịch bản: Đặt một ô tô chờ bên trái và chọn điểm bus vừa ra khỏi phần có mái để quan sát mặt đường ướt.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Xe tối ló khỏi đuôi bus ở bên trái, người đi qua trước bánh sau. Mặt đường sáng thành mảng nhưng mưa S-01 khó nhận ra.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.5%, car 0.1%, person 100.0%, car 58.0%. Giữ ô tô ló ra bên trái bus trong nhóm che khuất. Lọc ô tô gần như không có pixel nhìn thấy.
- Cần cải thiện kịch bản: Cho ô tô lệch ngang thêm 1 m ở cấu hình đối chứng, tạo hai mức lộ phần đầu xe.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cột lớn che phần trái bus trong hầm, người sáng rõ gần phía phải. Bố cục có che khuất mạnh, mưa trực tiếp của S-01 khó quan sát dưới mái.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 86.2%, person 100.0%. Mask bus dừng tại biên cột trái, box bao phần thân còn lộ. Giữ bus che một phần và người sáng rõ bên phải cột.
- Cần cải thiện kịch bản: Cho người bước từ sau cột vào dải sáng. Xuất frame khoảng 2–4 ảnh/giây trong đoạn chuyển.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Bus chắn đường dưới dầm, người gần vạch vàng, nền phải có cửa công trình. Đèn khá đều và thiếu dấu hiệu mưa S-01 rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.4%, person 100.0%. Người bước qua vạch vàng, mask người tách khỏi hông bus. Giữ hai nhãn.
- Cần cải thiện kịch bản: Chuyển vị trí lấy mẫu sang đường ngoài công trình, còn giữ bus và người ở cùng khoảng cách để so thời tiết.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cột giữa chia đôi phần bus nhìn thấy, người đi ngang vùng rất tối trước cột. Đèn hầm tạo chênh sáng mạnh, mưa S-01 khó đánh giá.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 66.0%, person 100.0%. Box bus trải qua cột vì hai phần thân cùng nhìn thấy. Mask chừa phần cột. Giữ ca khó riêng và giữ người nếu đánh giá vùng thiếu sáng.
- Cần cải thiện kịch bản: Dịch người 0,75 m sang phải ở biến thể đối chứng, thu ca lộ dần khi đi từ bóng cột ra vùng sáng.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Người đi trên vạch zebra trước bus, một ô tô ló bên phải. Khung ngoài trời tối, có ít phản xạ nhưng mưa S-01 chưa rõ.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.7%, car 0.2%, person 100.0%, car 45.7%. Giữ xe còn nhìn thấy bên phải trong nhóm che khuất. Lọc xe chỉ còn vài pixel, giữ người trên vạch dù tương phản thấp.
- Cần cải thiện kịch bản: Giữ vạch zebra, thử mưa 70 và nước đọng 60, cho ô tô tiến chậm sau vạch để tạo tình huống khó.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Bus lớn ở dưới dầm, người đứng gần vạch vàng, ô tô nhỏ ở xa về bên trái. Ánh sáng công trình chiếm nền, mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.7%, person 100.0%, car 100.0%. Ô tô gắn nhãn ở xa bên trái dưới công trình. Giữ khi đánh giá phát hiện xa, riêng tập chính có thể lọc theo kích thước box.
- Cần cải thiện kịch bản: Đặt ô tô phụ gần thêm 5 m, thử một ca đèn pha bật và một ca tắt để kiểm tra khả năng đọc vùng xa.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Mép tường trái che một phần bus, người nằm sát vùng đen ngay trước bus. Đèn chiếu tường làm lệch tương phản; mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 79.7%, person 100.0%. Mask bus dừng tại tường che bên trái, người rất tối ngay sát mép tường. Giữ làm ca tương phản thấp.
- Cần cải thiện kịch bản: Giữ ca tối làm mốc, chụp thêm khi người tiến 1 m vào vùng sáng và khi mưa tăng từ 42 lên 60.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Một người trước đầu bus, người còn lại ở gần tòa nhà bên phải. Hậu cảnh sáng, mặt đường ít dấu hiệu mưa S-01.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.0%, person 100.0%, person 99.9%. Hai box người nằm ở hai vị trí khác nhau, một trước đầu bus và một sát nhà bên phải. Giữ cả hai.
- Cần cải thiện kịch bản: Để người ở nền bắt đầu bước ra chậm hơn 1 giây, giữ người chính đi ngang trước bus.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Bus ngang khu giao lộ với nền cây và vạch trắng, một người trước bánh phía trái ảnh. Giao thông thưa và mưa S-01 khó thấy.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.2%, person 100.0%. Mask người nhỏ hơn nhiều so với bus nhưng vẫn đọc được silhouette trên mặt đường sáng. Giữ cả hai.
- Cần cải thiện kịch bản: Thêm 2 xe nền, lấy hai góc bus 70° và 90° để giảm lặp bố cục ngang.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Điểm sáng rọi tường bên phải, người sát đầu bus, xe phụ chỉ ló một dải dưới gầm ở phía trái. Dấu hiệu mưa S-01 yếu.
- Nhận xét nhãn: Box và mask instance khớp biên pixel đã xuất. Visibility: bus 98.5%, car 9.4%, person 100.0%. Lọc xe chỉ còn dải dưới gầm có visibility thấp. Giữ bus và người ở vùng sáng phía trước xe.
- Cần cải thiện kịch bản: Xoay đèn khỏi tường 10°, đưa xe phụ ra ngoài biên hông bus khoảng 1 m và tăng độ ướt mặt đường lên 85.

## Tổng kết cả lô

- Kiểm tra 30 cặp ảnh và nhãn. Có 30 bus, 32 người và 14 ô tô có box nhìn thấy. Đối chiếu tự động xác nhận box khớp biên mask instance, số pixel hiển thị và mã lớp khớp mask semantic. Kiểm tra này xác nhận tính nhất quán của nhãn xuất từ mô phỏng.

- 3 vấn đề lặp lại nhiều nhất: mưa/đường ướt khó nhận ra; bus thường nằm ngang và chiếm gần hết khung; người thường lộ hoàn toàn, còn cảnh và mật độ xe lặp lại.
- Tình huống còn thiếu: người vừa ló ra sau bus ở nhiều mức che khuất; nhiều người cùng băng qua; xe con đang tiến đến; mưa lớn, nước bắn, phản chiếu và lóa đèn; góc nhìn gần/xa đa dạng.
- Đề xuất kịch bản cho lần chạy sau: giữ thông số nền để đối chứng, nhưng kiểm tra hiệu ứng mưa/độ ướt bằng QC ảnh; xuất chuỗi frame trước-trong-sau khi người bị bus che; đa dạng người, xe con, vị trí và góc camera; cân bằng tối/sáng để nhãn còn kiểm chứng được.

- Lần chạy thử tiếp theo: giữ cấu hình S-01 làm mốc, tăng mức mưa từ 42 lên 70 và đặt độ ướt mặt đường 85 cho biến thể mưa nặng. Thử khoảng cách xe buýt 10, 16 và 22 m, lệch 0 hoặc 1,5 m so với tâm làn. Chọn frame người mới ló ra, lộ nửa thân và nhìn thấy toàn thân. Đưa 1–3 ô tô vào vùng camera để kiểm tra mật độ thực sự quan sát được.
