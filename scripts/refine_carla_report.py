"""Make the CARLA review notes specific to each selected frame and S-01."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / "report" / "carla_review.md"
report = path.read_text(encoding="utf-8")
objects = json.loads((root / "labels_carla" / "objects.json").read_text(encoding="utf-8"))
comparisons = [
 "Khác S-01, người và bus đều hiện rõ nhưng mặt đường khô nên thiếu yếu tố mưa.",
 "So với S-01, vị trí người lệch về mép phải; chưa thấy mưa hay vệt nước đủ rõ.",
 "So với S-01, người đứng gần trung tâm hơn và vạch đường rõ; cảnh vẫn khô.",
 "So với S-01, cây/cột che bus và có thêm ô tô; cần làm rõ che khuất trong mưa đêm.",
 "So với S-01, bus và người vẫn gần nhau nhưng xe tối phụ có visibility rất thấp.",
 "So với S-01, bố cục ngang tương tự, song ánh sáng phẳng và không có dấu hiệu mưa.",
 "So với S-01, giao lộ và nhiều xe nền làm cảnh phức tạp hơn; người vẫn sát bus.",
 "So với S-01, nền nhà sáng tạo tương phản mạnh, còn mưa và phản chiếu nước vắng mặt.",
 "So với S-01, đường cong thay cho khung ngang; người nhỏ nên khó quan sát hơn.",
 "So với S-01, bus che hậu cảnh nhiều hơn; xe phụ tối và thời tiết vẫn khô.",
 "So với S-01, cây và đèn nền thay đổi bối cảnh nhưng quan hệ người–bus còn giống.",
 "So với S-01, người băng ngang thân xe rõ hơn; chỉ có phản quang nhẹ, chưa thành mưa.",
 "So với S-01, nguồn sáng chói và xe sát mép làm nhận diện khó hơn; mưa yếu.",
 "So với S-01, ô tô bên phải hiện rõ hơn, nhưng người chưa thể hiện rõ động tác băng đường.",
 "So với S-01, vạch qua đường dễ đọc hơn; thiếu nước đọng và phản chiếu mưa đêm.",
 "So với S-01, có nhiều người hơn và xe che khuất một phần; đây là biến thể đông người hữu ích.",
 "So với S-01, bus chiếm khung và nền tối hơn, nhưng người không bị che nhiều.",
 "So với S-01, ánh sáng cân bằng hơn và đường khô; cần biến thiên hướng chuyển động.",
 "So với S-01, nền phố khác nhưng bố cục bus ngang và người phía trước vẫn lặp.",
 "So với S-01, đường vắng và người nhỏ hơn; không tạo được tình huống mưa hoặc nguy cơ rõ.",
 "So với S-01, xe phụ bị che một phần tạo thêm che khuất, nhưng cảnh vẫn khô.",
 "So với S-01, vật tiền cảnh che trái mạnh hơn; cần giữ người băng ngang và mưa nhìn thấy được.",
 "So với S-01, kiến trúc nền đa dạng hơn, còn quan hệ bus–người và thời tiết gần như cũ.",
 "So với S-01, bus bị tường/cột che nặng nên khó định vị; người vẫn ở phía trước.",
 "So với S-01, xe cắt mép tạo thêm vật thể phụ; người và bus vẫn nổi bật trên đường khô.",
 "So với S-01, nền công trình sáng hơn nhưng không có mưa; xe bên phải cần phân biệt với vật thể nền.",
 "So với S-01, tương phản thấp khiến bus khó tách khỏi nền; nên thử đèn và mưa có kiểm soát.",
 "So với S-01, có hai người ở hai phía bus, bổ sung biến thể vị trí người nhưng vẫn khô.",
 "So với S-01, cây và nhà thay đổi nền, song giao thông thưa và người vẫn ở trước bus.",
 "So với S-01, xe phụ ở mép và đèn nền mạnh hơn; mưa vẫn không hiện rõ.",
]
improvements = [
 "Tạo mưa vừa/nặng có hạt trên kính và vũng phản chiếu; dịch người ra khỏi thân bus để thấy rõ bước băng.",
 "Đưa người vào vạch sang đường thay vì sát mép; thêm mưa và phản chiếu liên tục trên nhựa đường.",
 "Cho người chuyển động ngang qua vạch trước đầu bus, thêm giọt mưa và ánh đèn xe phản chiếu.",
 "Giữ cây/cột che một phần bus nhưng cho người ló ra từ vùng khuất; tăng mưa để kiểm tra nhận diện.",
 "Làm xe tối phụ nhìn rõ hơn và đặt người trên vạch; dùng mưa đêm thay mặt đường gần khô.",
 "Thêm mưa nhìn thấy trên kính, đổi hướng bus và đặt người ở nhiều khoảng cách để giảm khung lặp.",
 "Giữ giao lộ nhiều xe nhưng tách người khỏi bánh bus; bổ sung phản chiếu và xe nền ở khoảng cách khác.",
 "Giảm cháy sáng nền nhà, thêm vệt nước dưới đèn và đặt người giữa vạch sang đường.",
 "Tăng kích thước người trong ảnh hoặc đưa gần camera; thêm mặt đường ướt để dễ đánh giá.",
 "Tách xe tối khỏi bus bằng khoảng hở, đồng thời thêm mưa và người bước ra từ sau đầu xe.",
 "Thêm mưa rõ trên kính và mặt đường; thay đổi góc camera thấp để thể hiện khoảng cách người–bus.",
 "Bổ sung vạch qua đường và chuyển động chân/tư thế bước; tăng mưa thay cho phản quang nhẹ.",
 "Giảm vùng đèn cháy, giữ xe sát mép nhưng thấy đủ thân; làm mưa rõ mà không che người.",
 "Đặt người đang đi qua vạch trước bus, không đứng yên; bổ sung mặt đường ướt và đèn pha.",
 "Tận dụng vạch đường hiện có, thêm nước đọng và thay đổi vị trí bus để người không luôn sát đầu xe.",
 "Giữ ba người nhưng phân bố một người sau bus và hai người trên vạch; thêm mưa để thử che khuất.",
 "Thu nhỏ bus trong khung để thấy bối cảnh, thêm người ló ra từ sau xe và phản chiếu mưa.",
 "Tạo biến thể đường ướt, người ở mép khuất và bus đang tiến đến; tránh lặp bố cục đứng yên.",
 "Đổi hướng bus sang chéo, thêm xe nền có khoảng cách rõ và đặt người đang qua vạch trong mưa.",
 "Đưa thêm xe và người vào đường vắng, tăng kích thước người; thêm mưa đêm và phản chiếu.",
 "Làm rõ phần xe bị che bằng góc chụp khác; đặt người băng trước bus trong mưa liên tục.",
 "Giảm vật tiền cảnh che quá nhiều, vẫn giữ che khuất một phần; thêm người trên vạch và mặt đường ướt.",
 "Đưa người ra khỏi thân bus, thêm xe nền và mưa; giữ kiến trúc đa dạng nhưng thay góc nhìn.",
 "Giảm phần bus bị tường che để còn đủ hình dạng nhận diện; thêm mưa và người bước qua vùng sáng.",
 "Không để xe phụ bị cắt quá nhiều; thêm dấu hiệu mưa và đổi vị trí người khỏi chính giữa khung.",
 "Làm rõ xe bên phải bằng khoảng cách khỏi nền; thêm vũng nước, mưa và người qua đường.",
 "Tăng chiếu sáng cục bộ lên bus/người, thêm phản chiếu mặt đường và một xe phụ dễ phân biệt.",
 "Giữ hai người nhưng cho một người bị bus che một phần; thêm mưa và vạch sang đường.",
 "Bổ sung xe đang chạy và người ở nhiều khoảng cách; thêm mưa để bối cảnh không chỉ là phố khô.",
 "Giảm chói đèn, tách xe mép khỏi nền và cho người bước trên vạch giữa mưa đêm.",
]
sections = re.split(r"(?=^## \d+\. )", report, flags=re.MULTILINE)
out = []
for section in sections:
    match = re.search(r"^## (\d+)\. ([^\n]+)", section, re.MULTILINE)
    if not match:
        out.append(section)
        continue
    i = int(match.group(1)) - 1
    name = match.group(2)
    items = objects.get(name, [])
    visible = [x for x in items if x.get("bbox_xywh")]
    summary = {}
    for x in visible:
        summary[x["class"]] = summary.get(x["class"], 0) + 1
    counts = ", ".join(f"{k} {v}" for k, v in sorted(summary.items())) or "không có box hữu hình"
    hidden = sum(1 for x in items if not x.get("bbox_xywh"))
    label_note = f"Nhãn hiện có: {counts}; có {hidden} instance visibility 0/không có box cần phân biệt vật bị che với bỏ sót khi xem ảnh gốc. Visibility là tỷ lệ nhìn thấy, không phải confidence."
    state = re.search(r"^- Hiện trạng: ([^\n]+)", section, re.MULTILINE)
    if state and "So với S-01" not in state.group(1):
        new_state = state.group(1) + " " + comparisons[i]
        section = section[:state.start(1)] + new_state + section[state.end(1):]
    section = re.sub(r"^- Nhận xét nhãn: .*", "- Nhận xét nhãn: " + label_note, section, count=1, flags=re.MULTILINE)
    section = re.sub(r"^- Cần cải thiện kịch bản: .*", "- Cần cải thiện kịch bản: " + improvements[i], section, count=1, flags=re.MULTILINE)
    out.append(section)
path.write_text("".join(out), encoding="utf-8")
print("Refined 30 image-specific CARLA review sections.")
