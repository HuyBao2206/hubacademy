# HUB Academy

Thư viện tri thức ứng dụng bằng tiếng Việt. HTML tĩnh, CSS, JavaScript thuần và SVG lưu cùng website. Hai bài mẫu có nguồn và ví dụ giả định. 12 lĩnh vực là khung phân loại mở.

## Chạy từ thư mục gốc

Dùng Python 3.11+ và Pandoc 3. Nếu đã có `pandoc` trên PATH, bỏ qua lệnh pip. Nếu chưa, gói trong requirements kèm trình chuyển đổi.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory dist
```

Mở [localhost:8000](http://localhost:8000/). Dùng HTTP để tải chỉ mục. Build lại sau khi chỉnh nội dung. Thư mục `dist/` được tạo lại mỗi lần, không lưu bản thảo ở đó.

## Thêm bài

Đọc [AGENTS.md](AGENTS.md) và [AUTHORING.md](AUTHORING.md). Tạo một tệp Markdown trong `content/`, khai báo chuyên đề, tóm tắt và nguồn rồi viết nội dung. Mỗi lĩnh vực và chuyên đề có tệp TOML riêng. Đặt ảnh trong `media/`. Danh mục, mục lục, điều hướng, thuật ngữ và tìm kiếm sinh lúc build. Giao diện ở `site/`, bộ dựng ở `build.py` và `components.py`.

## Kiểm thử

```sh
python -m unittest discover -s tests
node --check site/reader.js
# Kiểm thử trình duyệt tùy chọn sau khi build
python -m pip install playwright
python -m playwright install chromium
python tests/browser.py
```

## Triển khai

- **GitHub Pages**. Chọn Settings → Pages → Source → GitHub Actions trước khi merge. Workflow kiểm tra PR và chỉ triển khai từ `main` khi push hoặc chạy thủ công. Xem [hướng dẫn GitHub](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
- **Cloudflare Pages**. Kết nối kho, chọn nhánh `main`, không chọn framework, Python 3.12, lệnh `python -m pip install -r requirements.txt && python build.py`, đầu ra `dist`. Cũng có thể tải trực tiếp nội dung thư mục đã build. Xem [cấu hình Pages](https://developers.cloudflare.com/pages/configuration/build-configuration/).
- Các liên kết tương đối dùng được dưới đường dẫn con. Bài viết đọc được trực tiếp từ HTML. Tìm kiếm, tương tác và dữ liệu cá nhân cần JavaScript. Chỉ mục toàn văn tải ở các trang tra cứu, đã lưu và khi cần tìm bài đọc tiếp. Theo dõi dung lượng chỉ mục khi thư viện tăng lớn.
- Dữ liệu cục bộ theo trình duyệt, tên miền và thư mục triển khai. Vị trí đọc lưu theo tỷ lệ cuộn, có thể xê dịch sau khi sửa bài. Vào **Aa** để xuất JSON trước khi xóa dữ liệu, đổi máy hoặc đổi tên miền. Tệp chứa ghi chú dạng văn bản rõ. Nhập sẽ thay dữ liệu hiện có sau xác nhận.
