# Trang bán hàng nháp cho tripxinchao.com

Năm trang nháp, dùng lại kiểu dáng và khung đầu trang, chân trang của trang đang chạy.

## Cách đưa lên

Chép các tệp vào đúng thư mục gốc của trang web (cùng chỗ với `index.html`, `tour.html`, `hoi.html`):

- `travel.html`, `ban-tour.html`, `nhan-qua.html`, `giu-cho.html`, `cam-on.html`
- `css/ban-hang.css`
- `js/lead.js`

Không ghi đè tệp nào đang có.

## Đường đi của khách

- `travel.html`: danh sách hành trình, lấy tên và giá từ màn Giá tour của back-office.
- `ban-tour.html?ma=<mã tour>`: trang bán một tour. Một tệp dùng cho mọi tour.
- `nhan-qua.html?qua=cam-nang-sa-pa`: nhận cẩm nang (còn `cam-nang-ha-khau`, `cam-nang-van-nam`).
- `giu-cho.html?ma=<mã tour>`: xin giữ chỗ.
- `cam-on.html`: trang sau khi gửi.

## Nối vào hệ thống

Mọi biểu mẫu gửi về `/api/yeu-cau`, cùng cửa với `hoi.html`, nên lead vào thẳng CRM ở `/noibo/`.

Cửa này hiện nhận: `ten`, `lien_he`, `email`, `thoi_gian`, `noi_dung`, `dong_y`.
Loại yêu cầu, tên tour, số người, ngân sách, nguồn quảng cáo (utm) và mã giới thiệu (ref)
được ghi thành từng dòng trong `noi_dung`, đồng thời gửi kèm thành trường riêng
(`loai`, `tuyen`, `ma_tour`, `so_nguoi`, `ngan_sach`, `nguon`) để sau này máy chủ đọc thẳng.

## Chưa kiểm tra

Chưa gửi thử lead nào vào hệ thống thật. Đã chạy thử với máy chủ giả: biểu mẫu báo lỗi đúng,
gửi đúng dữ liệu, chuyển sang trang cảm ơn.
