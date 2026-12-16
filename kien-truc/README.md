# Kiến trúc tri thức HUB Academy

Chọn lĩnh vực theo **câu hỏi cần giải quyết**, mở tệp tương ứng rồi tìm chuyên đề theo từ khóa. Nếu yêu cầu còn rộng, chọn phần ưu tiên cao nhất còn thiếu trong [thư viện](../content/). Ưu tiên kiến thức dùng được ở nhiều nghề trực tiếp tại doanh nghiệp. Loại mẹo thiếu căn cứ và nội dung đào tạo nghề thuần số.

## Năm luồng có thể viết đồng thời

| Luồng và lĩnh vực | Làm trước | Đào sâu | Mở rộng |
| --- | --- | --- | --- |
| A · [Tư duy](tu-duy.md), [Tâm lý](tam-ly.md), [Năng lực cá nhân](nang-luc.md) | Lập luận, mẫu số, quan sát hành vi, kỹ năng chuyển nghề | Quyết định khi thiếu thông tin, động cơ, rèn kỹ năng | Giá trị thông tin, chuyển kỹ năng sang nghề khác |
| B · [Giao tiếp](giao-tiep.md), [Đàm phán](dam-phan.md), [Marketing và bán hàng](marketing.md) | Nghe và hỏi, hiểu người mua, chuẩn bị đàm phán | Trình bày, chào bán, trao đổi điều kiện | Đàm phán nhiều bên, xung đột kênh bán |
| C · [Kinh tế](kinh-te.md), [Tài chính](tai-chinh.md) | Đánh đổi, cung cầu, lãi và tiền, hòa vốn | Độ co giãn, sức mua, vốn lưu động, tín dụng | Cú sốc vĩ mô, đầu tư và rủi ro |
| D · [Kinh doanh](kinh-doanh.md), [Quản trị](quan-tri.md) | Đơn hàng, thu mua, phân công và bàn giao | Công suất, chất lượng, chỉ tiêu và dẫn dắt nhóm | Chiến lược, quy mô và thay đổi tổ chức |
| E · [Pháp luật](phap-luat.md), [Xã hội](xa-hoi.md) | Hiệu lực, lao động, chuẩn mực và dân số | Quyền đại diện, hợp đồng, cơ hội việc làm | Thực thi chính sách, biến đổi xã hội và thương mại toàn cầu |

Giữ 12 lĩnh vực vì mỗi lĩnh vực trả lời một câu hỏi riêng. Thống kê đặt ở Tư duy, kế toán ở Tài chính, vận hành ở Kinh doanh và chuyển nghề ở Năng lực cá nhân. A và B có thể dùng lại tình huống giữa các lĩnh vực trong luồng. C cần kiểm tra phép tính, D theo quy trình qua nhiều bộ phận, E đối chiếu văn bản và số liệu theo địa bàn.

## Học và viết theo vấn đề

- Ba cột là ưu tiên biên soạn. Độ sâu tùy câu hỏi. **Nền tảng** phân biệt khái niệm, **cơ chế** giải thích vì sao, **ứng dụng** yêu cầu chọn cách làm, **mở rộng** xét giới hạn và hoàn cảnh phức tạp hơn. Gộp khi một ví dụ giải quyết trọn vấn đề. Tách khi có quyết định hoặc tiền đề riêng.
- Có thể học từ khâu đang vướng. Khi **chuyển sang thu mua**, thử đi từ kiểm kê kỹ năng → hỏi rõ yêu cầu → so báo giá và dòng tiền → thương lượng → kiểm tra quyền ký. Với **đơn hàng trễ**, đi từ kiểm tra tỷ lệ trễ → tìm điểm nghẽn → phân quyền → báo tin khó → thỏa thuận lịch mới.
- Mỗi khái niệm có một nơi giải thích chính. Nơi ứng dụng nêu đủ giả định rồi dẫn sang bài đã có, như [tương quan và nhân quả](../content/tuong-quan.md) thuộc `bang-chung` và [chi phí cơ hội](../content/chi-phi-co-hoi.md) thuộc `lua-chon`. Giữ nguyên slug.

## Đưa bài vào kho

Mỗi tài khoản phụ trách một luồng. Theo [AGENTS](../AGENTS.md) và [AUTHORING](../AUTHORING.md), dùng lại chuyên đề phù hợp hoặc thêm `*.topic.toml` cùng bài đầu tiên. Giá trị `field` là slug của lĩnh vực, trùng tên tệp hướng dẫn bỏ đuôi `.md`. Tra slug toàn kho. Chỉ liên kết bài đã tồn tại. Không cần chờ luồng khác, sửa tệp chung, lập báo cáo hay duyệt chéo.

Mở lại nguồn khi viết và kiểm chứng từng luận điểm. Với Việt Nam, ghi kỳ, địa bàn, đối tượng, đơn vị và phương pháp. Đối chiếu chính sách, pháp luật và dữ liệu tài chính với nguồn chính thức đúng thời điểm. Ghi rõ tình huống giả định.
