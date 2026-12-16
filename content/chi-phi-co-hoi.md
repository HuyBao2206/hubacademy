+++
title = "Chi phí cơ hội của một lựa chọn"
topic = "lua-chon"
summary = "Một buổi chiều trống có đáng giá bằng tiền làm thêm? Hãy tìm phương án tốt nhất mà bạn thực sự phải từ bỏ."
cover = "balance.svg"
featured = 2
related = ["tuong-quan"]
sources = [
 ["OpenStax, Principles of Economics 3e, mục 2.1, The Concept of Opportunity Cost", "https://openstax.org/books/principles-economics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint"],
 ["Federal Reserve Education, Opportunity Cost, bản ghi âm và lời thoại, bài 3–4", "https://www.federalreserveeducation.org/teaching-resources/economics/scarcity/opportunity-cost"]
]
+++
## Một buổi chiều chỉ dùng được một lần

Bạn được mời dự một buổi hướng dẫn nghề nghiệp miễn phí vào chiều thứ Bảy. Cùng lúc đó, một khách quen đề nghị trả 900.000 đồng để bạn sửa bản thảo. Bạn cũng đã định dành cả buổi để nghỉ. Cả ba phương án trong tình huống giả định này đều cần trọn ba giờ.

Học phí bằng không. Thế nhưng, khi nhận lời đi học, bạn đã mất quyền sử dụng ba giờ ấy vào việc khác. Cách nhìn này xuất phát từ sự khan hiếm của nguồn lực, kể cả khi chẳng có khoản tiền nào được trả tại cửa. [1](#ref-1) [2](#ref-2)

```hub
type = "term"
title = "Chi phí cơ hội"
text = "Giá trị của phương án khả thi tốt nhất bị bỏ qua khi ta lựa chọn."
source = 1
```

## Xác định phương án thay thế

Thử bỏ buổi học khỏi lịch. Nếu lúc ấy bạn sẽ nhận sửa bản thảo, giá trị ròng của việc sửa bài là mốc so sánh. Nếu vừa trải qua một tuần kiệt sức và bạn sẽ chọn nghỉ, chính buổi nghỉ mới là thứ bạn đánh đổi. Người ngoài nhìn thấy giá dịch vụ sửa bài, nhưng khó quan sát được cách bạn xếp hạng hai lựa chọn này.

```hub
type = "flow"
title = "Cách tự kiểm tra trước khi nhận lời"
items = ["Xác định nguồn lực bị chiếm dụng", "Loại phương án không thể làm", "Chọn phương án tốt nhất còn lại"]
```

### Vì sao không cộng cả hai?

Bạn không thể vừa nghỉ trọn buổi vừa sửa bài trọn buổi. Cộng giá trị của chúng sẽ tạo ra một phương án không tồn tại. Ngược lại, nếu khách chỉ cần một giờ, phương án “sửa bài một giờ rồi nghỉ hai giờ” lại đáng đưa vào so sánh. Đơn vị cần so là **cả lịch sử dụng ba giờ**, kể cả khi một lịch gồm nhiều hoạt động. Đây là cách áp dụng nguyên tắc phương án tốt nhất tiếp theo. [1](#ref-1)

## Khi nào có thể tính bằng tiền?

Giả sử bạn thích nhận sửa bài hơn nghỉ, có thể nhận đủ việc theo giờ và mỗi giờ đều mang lại cùng một khoản thu ròng. Gọi $h$ là số giờ làm có thu nhập bị mất và $r$ là thu nhập ròng mỗi giờ. Trong mô hình đơn giản này, giá trị thu nhập bị bỏ qua là

$$C = h \times r.$$

```hub
type = "product"
title = "Thu nhập bỏ qua · giả định 300.000 đồng mỗi giờ"
label = "Số giờ làm bị mất"
max = 6
value = 3
rate = 300000
unit = "đồng"
```

Kéo từ ba lên bốn giờ làm số tiền tăng thêm 300.000 đồng. Điều gì xảy ra nếu hợp đồng ban đầu chỉ trả trọn gói 900.000 đồng và yêu cầu đủ ba giờ liên tục? Lúc này, chỉ cần buổi học chiếm một giờ ở giữa, bạn có thể mất cả hợp đồng. Quan hệ tuyến tính trong phép tính đã mất cơ sở.

::: note
**Đừng tính hai lần.** Nếu 900.000 đồng đã là thu nhập sau khi trừ chi phí đi lại của công việc, hãy dùng con số ròng đó một lần. Chi phí đi đến lớp, nếu có, là khoản phát sinh riêng của phương án học.
:::

## Đổi quyết định khi điều kiện đổi

Giả sử một đồng nghiệp cho rằng người đến lớp thường được trả cao hơn, nên buổi học chắc hẳn đáng giá. Mức lương quan sát được còn có thể phản ánh kinh nghiệm sẵn có của người tham gia. [Phân biệt tương quan với tác động của việc đi học](tuong-quan.html) giúp ta thận trọng khi ước lượng phía lợi ích.

Thử trả lời bằng chính lịch tuần này. Nếu một cuộc họp biến mất, bạn sẽ dùng khoảng trống ấy vào việc gì? Câu trả lời “hoàn thành đề xuất cho khách trước hạn” có ích hơn phép nhân số giờ với lương tháng quy đổi, nhất là khi bạn vẫn nhận cùng một mức lương dù có họp hay không.

```hub
type = "reflect"
title = "Khách cho phép giao bản thảo vào tối Chủ nhật. Chi phí cơ hội của buổi học có về không?"
text = "Hãy so cả hai ngày. Nếu chuyển việc sang Chủ nhật, bạn giữ được khoản thu nhưng có thể phải bỏ bữa tối cùng gia đình. Cần tìm lịch tốt nhất khi có và khi không có buổi học. Chỉ nhìn khoản tiền giữ lại sẽ bỏ sót sự đánh đổi mới."
```
