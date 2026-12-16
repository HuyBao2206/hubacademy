# HUB Academy — quy tắc cho mọi tác vụ

HUB Academy là thư viện tri thức ứng dụng bằng tiếng Việt dành cho người trưởng thành. Mục tiêu lâu dài là hiểu sâu và vận dụng tốt trong đời sống, xã hội, doanh nghiệp và nghề nghiệp. Sau TASK 01, ưu tiên nghiên cứu và biên soạn. Không sửa code nếu hệ thống hiện có đáp ứng yêu cầu.

Trước tác vụ nội dung, tra [kiến trúc tri thức](kien-truc/README.md) rồi đọc `kien-truc/<slug-lĩnh-vực>.md` tương ứng để chọn chuyên đề, thứ tự, nguồn và ranh giới với các lĩnh vực khác. Chỉ mở thêm phần giao thoa cần dùng.

## Nghiên cứu và tính xác thực

- Trước khi viết, đọc bài và chuyên đề liên quan trong `content/`. Liên kết hoặc mở rộng hợp lý thay vì nghiên cứu và viết lại nội dung đã có.
- Thực sự mở, đọc và đối chiếu nguồn hỗ trợ từng luận điểm quan trọng. Ưu tiên giáo trình chuyên ngành, nghiên cứu gốc, tổng quan nghiên cứu, tài liệu đại học, tổ chức chuyên môn và nguồn chính thức. Đọc phần liên quan của tài liệu gốc, kiểm tra đối tượng, phương pháp, thời gian và điều kiện. Kết quả tìm kiếm hay một đường dẫn đơn thuần chưa đủ.
- Tuyệt đối không bịa lý thuyết, hiệu ứng tâm lý, thuật ngữ, tác giả, công trình, số liệu hay nguồn. Không tuyên bố đã truy cập, đối chiếu hoặc kiểm chứng nếu chưa làm. Bỏ, hoãn hoặc nói rõ giới hạn của luận điểm chưa kiểm chứng được. Không đưa tri thức chưa xác minh vào thư viện chính thức.
- Phân biệt phát hiện thực nghiệm, mô hình lý thuyết, giả thuyết, quan điểm, suy luận của người viết và khuyến nghị thực hành. Với kiến thức thay đổi, ghi mốc thời gian, địa bàn, đối tượng và phạm vi áp dụng thích hợp. Kiểm tra văn bản hiện hành cho nội dung pháp luật và nguồn chính thức cho thông tin rủi ro cao.
- Dẫn nguồn ngay gần ý được hỗ trợ và khai báo danh mục cuối bài bằng `sources`. Nêu tác giả hoặc tổ chức, tên tài liệu, năm hoặc phiên bản nếu xác định được, mục hoặc trang và URL. Đọc lại câu cạnh mỗi tham chiếu để chắc rằng nguồn thực sự nói điều đó.
- Ghi rõ ví dụ hay dữ liệu giả định ngay tại nơi dùng. Tình huống có thật phải có nguồn. Tôn trọng bản quyền và giấy phép hình ảnh, tự diễn giải, chỉ trích ngắn khi cần và ghi xuất xứ. Không sao chép trái phép giáo trình hay tài liệu.

## Chiều sâu và diễn đạt

- Đi từ nền tảng đến bản chất rồi ứng dụng khi phù hợp. Giải thích cơ chế, nguyên nhân, hệ quả, quan hệ giữa các yếu tố, điều kiện áp dụng, điểm dễ hiểu sai và giới hạn. Nêu góc nhìn khác khi có ý nghĩa.
- Không suy nhân quả chỉ từ tương quan. Không tuyệt đối hóa nhận định tâm lý, xã hội hay kinh tế. Kiểm tra đơn vị, giả định, phép tính và cách suy từ bằng chứng sang quyết định cụ thể.
- Viết tiếng Việt tự nhiên, có logic, dễ hiểu và chính xác. Tránh lý thuyết suông, mẹo thiếu căn cứ, văn SEO, khẩu hiệu tự lực, lặp ý hoặc kéo dài câu chữ. Không áp đặt số từ, số bài hay khung tiêu đề. Chất lượng quan trọng hơn số lượng.
- Chọn hình thức theo nội dung. Chỉ dùng bảng, sơ đồ, hình, mô phỏng khi giúp hiểu hơn. Câu hỏi là tùy chọn, thường 1–3 câu để phát hiện ngộ nhận, hiểu cơ chế hay ứng dụng. Giải thích từng đáp án. Không chấm điểm, tạo ngân hàng đề, trò chơi hay bảng thành tích.

## Quy trình gọn

- Một tác vụ có thể tự nghiên cứu, hệ thống hóa, biên soạn, đối chiếu nguồn và cập nhật bài hoàn chỉnh. Không mặc định kiểm tra chéo giữa nhiều AI, không tạo nhiều bản lựa chọn, viết lại nhiều vòng hay sinh báo cáo trung gian và đề cương dư thừa.
- Sau đối chiếu bắt buộc ban đầu, chỉ kiểm chứng bổ sung khi có nghi vấn cụ thể, nguồn mâu thuẫn hoặc rủi ro cao. Tiết kiệm token ở quy trình, giữ chiều sâu tri thức.
- Đọc [hướng dẫn nội dung](AUTHORING.md). Mỗi mục có tệp riêng, slug ổn định. Giữ tài nguyên và nguồn sát bài, tránh sửa tệp chung. Không tạo bài rỗng, tiêu đề chờ hoặc sửa danh mục tự sinh. Không commit `dist/`.
- Chạy `python build.py`, `python -m unittest discover -s tests` và xem bài ở cả hai chiều rộng nếu có thể. Kiểm tra liên kết nguồn thủ công, ký hiệu toán, chú thích, phản hồi và khả năng đọc trên điện thoại. Báo trung thực điều đã thử, giới hạn và phần chưa kiểm tra. Đưa thay đổi vào PR đúng phạm vi.
- Giữ website tĩnh, nhẹ, không tài khoản, backend, API AI, dịch vụ trả phí hoặc theo dõi người đọc. Dữ liệu cá nhân ở trình duyệt. Nếu thật sự thiếu khả năng trình bày, thay đổi tối thiểu, bổ sung kiểm thử và cập nhật hướng dẫn trong cùng PR.
