# Biên soạn và xuất bản

Đọc [quy chuẩn nghiên cứu](AGENTS.md) trước khi viết. Ví dụ hoàn chỉnh nằm ở [bài về tương quan](content/tuong-quan.md) và [bài về lựa chọn](content/chi-phi-co-hoi.md). Các đoạn cấu hình dưới đây chỉ minh họa cú pháp.

## Tổ chức dữ liệu

Bộ dựng duyệt đệ quy `content/`. Có thể nhóm thư mục tùy ý. Phần tên trước dấu chấm đầu là slug duy nhất toàn kho, gồm chữ thường ASCII, số và dấu gạch nối giữa các nhóm. Không dùng tên trang hệ thống `index`, `thu-vien`, `da-luu`, `thuat-ngu`, `tim-kiem`. Tên tệp xác định URL và khóa ghi chú. Khi tổ chức lại, giữ slug, đổi quan hệ cha hoặc chuyển thư mục. Khi nhiều nhánh cùng viết, mỗi nhánh thêm tệp riêng.

| Tệp | Dữ liệu |
| --- | --- |
| `tu-duy.field.toml` | `title`, `summary`, `order` tùy chọn |
| `bang-chung.topic.toml` | `title`, `summary`, `field = "tu-duy"`, `order` tùy chọn |
| `ten-bai.md` | Khối TOML giữa hai dòng `+++` rồi đến Markdown |
| `media/ten-bai/anh.svg` | Ảnh nội bộ, giữ tên riêng cho từng bài |

`order` là số nguyên tăng dần trong cùng cấp, mặc định 9999. Trùng thứ tự sẽ xếp theo slug. Không phải đánh số lại các bài khác. Đặt `featured` khi có chủ đích biên tập, trang chủ chọn tối đa hai bài theo giá trị tăng dần, nếu không có thì lấy hai bài đầu.

```markdown
+++
title = "Tên bài"
summary = "Câu hỏi hoặc tình huống dẫn nhập"
topic = "bang-chung"
order = 30
related = ["chi-phi-co-hoi"]
cover = "orbits.svg"
sources = [
  ["Australian Bureau of Statistics (2023), Correlation and causation, Measuring correlation", "https://www.abs.gov.au/statistics/understanding-statistics/statistical-terms-and-concepts/correlation-and-causation"]
]
+++
## Đọc một hệ số

Tự hệ số tương quan chưa xác định được chiều nhân quả. [1](#ref-1)
```

Bắt buộc có `title`, `summary`, `topic`, `sources` và thân bài. `cover` là đường dẫn tương đối trong media, có thể bỏ. Dẫn từng nguồn bằng `[1](#ref-1)`, `[2](#ref-2)` gần luận điểm. Danh mục sinh theo thứ tự khai báo. Nguồn cần URL HTTPS thật, truy cập được khi biên soạn. Build chỉ kiểm tra cấu trúc và liên kết cục bộ. Người viết chịu trách nhiệm đối chiếu nội dung nguồn.

## Markdown và thành phần

- Dùng Markdown của Pandoc, tiêu đề từ `##`. Mục lục lấy cấp 2–4. Dùng `## Câu hỏi {#cau-hoi}` để giữ neo ổn định. Liên kết chéo bằng `[nhãn](ten-bai.html#cau-hoi)` hoặc `related` theo slug.
- Công thức TeX nội dòng `$r^2$` hoặc khối riêng `$$PV=\frac{F}{(1+r)^n}$$` được xuất thành MathML. Nêu ý nghĩa biến, đơn vị, điều kiện và cách đọc kết quả. Trình duyệt cũ có thể hỗ trợ MathML hạn chế.
- Hình dùng `![Mô tả hữu ích](media/ten-bai/anh.svg)` trên dòng riêng, ghi nguồn và giấy phép bên dưới. Hỗ trợ cả PNG, JPEG và WebP. Không nhúng script, HTML thô hoặc tệp không tin cậy.
- Trích dẫn ngắn dùng `> Nội dung` kèm tham chiếu. Bảng so sánh và ma trận dùng bảng Markdown, tên cột và tên hàng rõ ràng. Bảng rộng tự cuộn trong khung. Dùng khối có tên `example` (ví dụ), `case` (tình huống), `claim` (luận điểm), `limit` (giới hạn) hoặc `note` (lưu ý). Viết nhãn cụ thể ở trong khối.

```markdown
| Tiêu chí | Phương án A | Phương án B |
|:--|:--|:--|
| Thời gian giả định | 2 giờ | 3 giờ |

::: case
**Tình huống giả định.** Nêu bối cảnh, phương án, hệ quả và giới hạn.
:::
```

Các khối dữ liệu dùng một hàng rào `hub` cho mỗi khối, đặt riêng đầu dòng, cách đoạn văn bằng dòng trống. Bên trong là TOML thuần, luôn có `type` và `title`. Nhãn và giải thích trong TOML là văn bản thuần.

````markdown
```hub
type = "line"
title = "Số đơn theo tháng · minh họa giả định"
labels = ["Tháng 1", "Tháng 2", "Tháng 3"]
values = [10, 12, 11]
```
````

| type | Trường bổ sung và ý nghĩa |
| --- | --- |
| `term` | `text = "Định nghĩa"` và `source = 1` dẫn nguồn thứ nhất. Tiêu đề trở thành mục thuật ngữ có đường dẫn về bài. |
| `line`, `bar` | Một chuỗi số hữu hạn, ít nhất hai cặp nhãn và giá trị. Trục bao gồm 0. Ghi đơn vị và xuất xứ. |
| `flow`, `cause`, `relation` | `items = ["A", "B", "C"]` lần lượt cho quy trình, chuỗi nguyên nhân, quan hệ hai chiều. Chỉ gắn chiều nhân quả khi có cơ sở hoặc ghi rõ giả thuyết. |
| `timeline` | `items = ["2024 · Mốc A", "2025 · Mốc B"]` theo trật tự thời gian. |
| `tree` | `root = "Nhóm"` và `children = ["Nhánh A", "Nhánh B"]`. Dùng danh sách lồng hoặc SVG cho cây nhiều tầng. |
| `product` | Một thanh trượt nguyên từ 0 đến `max`, bắt đầu tại `value`, nhân với `rate`. Thêm `label` và `unit`. Xem bài chi phí cơ hội. |
| `reflect` | Câu hỏi tình huống hoặc tự suy luận trong `title`, hướng giải thích mở được trong `text`. |
| `quiz` | `options = ["A", "B"]`, `answer = 2` tính từ 1, `feedback = ["Vì sao A sai", "Vì sao B đúng"]`. Một phản hồi mỗi đáp án. |

Sau khi viết, chạy các lệnh trong README, kiểm tra trực tiếp nội dung và nguồn. Không cần sửa giao diện, chỉ mục hoặc menu.
