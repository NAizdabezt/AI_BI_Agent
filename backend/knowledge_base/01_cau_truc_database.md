# Cấu trúc CSDL Google Analytics (ga_sessions)

## 1. Thông tin chung
- Bảng dữ liệu chính được sử dụng để phân tích là `ga_sessions`.
- Mỗi dòng đại diện cho một phiên truy cập của người dùng trên website.




## 2. Quy tắc truy xuất dữ liệu từ cột JSONB (data)
Toàn bộ thông tin chi tiết được lưu lồng nhau trong cột `data` dưới định dạng JSONB. Dưới đây là các đường dẫn (path) bắt buộc phải dùng khi viết SQL:


### CHI TIẾT CÁC ĐƯỜNG DẪN JSONB CHUẨN (BẮT BUỘC DÙNG)

**1. Nhóm Thiết bị (DEVICE):**
- Trình duyệt (Browser): `data->'device'->>'browser'` (VD: 'Chrome', 'Safari')
- Hệ điều hành (OS): `data->'device'->>'operatingSystem'` (VD: 'Windows', 'Macintosh')
- Phân loại thiết bị: `data->'device'->>'deviceCategory'` (VD: 'desktop', 'mobile', 'tablet')
- Thiết bị di động (Boolean): `data->'device'->>'isMobile'` (Lưu ý: giá trị là chuỗi 'true' hoặc 'false')

**2. Nhóm Địa lý (GEONETWORK):**
- Lục địa: `data->'geoNetwork'->>'continent'`
- Lục địa con: `data->'geoNetwork'->>'subContinent'`
- Quốc gia: `data->'geoNetwork'->>'country'`
- Thành phố: `data->'geoNetwork'->>'city'`

**3. Nhóm Chỉ số (TOTALS):**
- Số trang đã xem: `(data->'totals'->>'pageviews')::NUMERIC`
- Số lượt tương tác (Hits): `(data->'totals'->>'hits')::NUMERIC`
- Doanh thu: `(data->'totals'->>'transactionRevenue')::NUMERIC / 1000000` (Đơn vị BRL)

## 3. QUY TẮC SẮP XẾP SỐ LIỆU (BẮT BUỘC): 
Khi sử dụng ORDER BY kết hợp với DESC để xếp hạng (Top n), BẮT BUỘC phải thêm cụm NULLS LAST vào cuối câu lệnh để đẩy các dòng không có dữ liệu xuống dưới cùng. (Ví dụ: ORDER BY tong_doanh_thu DESC NULLS LAST).

## 4. Cảnh báo quan trọng
- TUYỆT ĐỐI KHÔNG giả định có các cột như `browser`, `country` đứng độc lập. Chúng luôn phải được trích xuất từ cột `data`.
- Kết quả SQL phải luôn sử dụng bí danh (ALIAS) dễ đọc, ví dụ: `data->'device'->>'browser' AS ten_trinh_duyet`.