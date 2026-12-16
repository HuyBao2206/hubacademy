+++
title = "Tương quan và quan hệ nhân quả"
topic = "bang-chung"
summary = "Những tuần có nhiều cuộc gọi chăm sóc khách hàng cũng là những tuần bán được nhiều hàng. Có nên tăng số cuộc gọi?"
related = ["chi-phi-co-hoi"]
cover = "orbits.svg"
featured = 1
sources = [
  ["Australian Bureau of Statistics (2023), Correlation and causation, mục Measuring correlation và Establishing causation", "https://www.abs.gov.au/statistics/understanding-statistics/statistical-terms-and-concepts/correlation-and-causation"],
  ["University of Minnesota Libraries Publishing, Introduction to Psychology, chương 2, phần nghiên cứu tương quan và thực nghiệm, tr. 69–72 của PDF", "https://open.lib.umn.edu/intropsyc/open/download?type=pdf#page=69"]
]
+++
## Hai câu hỏi từ cùng một báo cáo

Thử đặt mình vào vị trí trưởng nhóm bán hàng. Bạn cần dự báo số đơn để xếp ca đóng gói. Đồng thời, bạn phải quyết định có nên trả thêm tiền để nhân viên gọi điện vào buổi tối. Cả hai việc đều liên quan đến số đơn, nhưng chúng đòi hỏi hai loại bằng chứng khác nhau.

```hub
type = "bar"
title = "Số đơn theo tuần · dữ liệu giả định"
labels = ["Tuần 1", "Tuần 2", "Tuần 3", "Tuần 4"]
values = [30, 45, 36, 54]
```

Trong bốn tuần trên, nhóm thực hiện lần lượt **100, 150, 120 và 180 cuộc gọi**. Cứ chia số đơn cho số cuộc gọi trong cùng tuần, bạn sẽ thấy cùng một tỷ lệ 0,3. Nhưng báo cáo gộp cả những người chưa từng nhận cuộc gọi. Ta thậm chí chưa biết bao nhiêu người nghe máy đã mua hàng.

```hub
type = "term"
title = "Tương quan"
text = "Mức độ và chiều hướng liên hệ giữa các biến, thể hiện qua cách các giá trị thay đổi cùng nhau."
source = 1
```

Nếu cách vận hành ổn định, số cuộc gọi có thể là một tín hiệu dự báo cần kiểm tra thêm trên các tuần khác. Quyết định thuê thêm người lại cần trả lời câu khó hơn. Với cùng lượng khách quan tâm ban đầu, **số đơn sẽ thay đổi bao nhiêu nếu ta chủ động gọi thêm?** Sự khác biệt giữa dự báo và tác động của can thiệp cũng là giới hạn quan trọng của nghiên cứu tương quan. [2](#ref-2)

## Ba cách giải thích cùng phù hợp

Hãy thử kể ba câu chuyện về các con số trên. Từng câu chuyện dưới đây là một giả thuyết về cửa hàng giả định. Chiều tác động ngược và nguyên nhân chung là hai khả năng cần xét khi đọc một mối liên hệ quan sát được. [1](#ref-1) [2](#ref-2)

| Giả thuyết | Dấu vết cần tìm |
|:--|:--|
| Cuộc gọi giúp khách chọn đúng mẫu rồi mua | Cuộc gọi tư vấn diễn ra trước lúc đặt đơn |
| Đơn hàng tạo ra cuộc gọi | Nhân viên gọi để xác nhận địa chỉ sau khi có đơn |
| Một đợt quảng bá kéo cả hai lên | Lượng khách mới tăng trước cả hai hoạt động |

```hub
type = "tree"
title = "Giả thuyết về một nguyên nhân chung"
root = "Nhiều khách mới quan tâm sau quảng bá"
children = ["Nhiều yêu cầu gọi lại hơn", "Nhiều đơn tự đặt hơn"]
```

Ở nhánh bên phải, khách có thể tự mua ngay. Ở nhánh bên trái, một nhóm khác cần tư vấn. Chỉ cần cả hai nhóm phình ra theo cùng tỷ lệ, báo cáo tuần đã có thể trông giống hệt ví dụ trên, ngay cả khi mọi cuộc gọi đều không tạo thêm đơn.

### Thứ tự thời gian giúp loại trừ điều gì?

Nếu cuộc gọi xảy ra sau một đơn hàng, nó không thể tạo ra chính đơn đó. Nó vẫn có thể ảnh hưởng đến lần mua tiếp theo. Vì vậy, trước khi tính lại, hãy tách cuộc gọi xác nhận khỏi cuộc gọi tư vấn và ấn định khoảng thời gian theo dõi. Ngay cả khi chỉ giữ cuộc gọi trước đơn, khách chủ động xin tư vấn có thể vốn đã muốn mua hơn người khác.

## Thiết kế phép so sánh

Một cách kiểm tra là dùng phân nhóm ngẫu nhiên để hai nhóm có đặc điểm ban đầu tương đương **xét trung bình qua nhiều lần phân nhóm**. Trong một lần thử nhỏ, chênh lệch ngẫu nhiên vẫn có thể lớn. [2](#ref-2)

::: case
**Tình huống giả định.** Cửa hàng có thể thử một lời mời tư vấn bổ sung cho những khách đã đồng ý được liên hệ. Mọi người đều tiếp tục nhận dịch vụ thông thường. Chia ngẫu nhiên khách đủ điều kiện thành hai nhóm. Chỉ một nhóm được mời thêm. Đo tỷ lệ đặt đơn trong bảy ngày ở từng nhóm theo phân công ban đầu.
:::

Vì sao giữ cả những người không nghe máy? Nếu chỉ giữ người nghe, nhóm thử nghiệm đã được chọn lại theo mức độ sẵn sàng trả lời. Ta muốn biết hiệu quả của **chính sách gọi thêm** trong điều kiện có cả cuộc gọi nhỡ. Tác động của một cuộc trò chuyện thành công là câu hỏi khác.

::: limit
**Giới hạn.** Kết quả trên khách đã đồng ý liên hệ chưa cho biết điều gì sẽ xảy ra với khách mới ở kênh khác. Trước khi mở rộng, còn phải cân nhắc độ bất định của ước lượng, chi phí ca tối và [việc khác đội ngũ có thể làm trong thời gian đó](chi-phi-co-hoi.html).
:::

## Thử đọc lại kết luận

```hub
type = "quiz"
title = "Nếu có thêm 40 tuần cùng tỷ lệ 0,3, kết luận nào đứng vững?"
options = ["Gọi thêm 10 cuộc chắc chắn mang về 3 đơn.", "Tỷ lệ quan sát ổn định hơn, nhưng chiều tác động vẫn chưa rõ.", "Cuộc gọi chắc chắn vô ích."]
feedback = ["Tỷ lệ gộp còn bao gồm đơn tự đặt. Phép nhân đã ngầm coi mọi đơn là kết quả của cuộc gọi.", "Đúng. Nhiều tuần hơn giúp mô tả mẫu hình, nhưng cả ba cơ chế trên vẫn có thể tạo ra nó.", "Thiếu bằng chứng về tác động cũng chưa đủ để kết luận tác động bằng không."]
answer = 2
```
