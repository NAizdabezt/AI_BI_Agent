# QUY TẮC NGHIỆP VỤ & BÁO CÁO (BẮT BUỘC TUÂN THỦ)

1. **Định dạng Tiền tệ (Google Analytics Micros):**
   - Cột doanh thu `data->'totals'->>'transactionRevenue'` trong database luôn được lưu ở định dạng micros (nhân với 1.000.000).
   - Khi tính toán, BẮT BUỘC phải chia cho 1000000.
   - Ví dụ SQL chuẩn: `SUM((data->'totals'->>'transactionRevenue')::NUMERIC) / 1000000`

2. **Đơn vị Tiền tệ:**
   - Đơn vị tiền tệ mặc định cho toàn bộ báo cáo doanh thu là đồng Real Brazil (BRL).
   - Khi xuất báo cáo, luôn phải gắn kèm chữ "BRL" phía sau con số.

3. **Nguyên tắc Phân rã Dữ liệu (Granularity):**
   - Khi sếp hỏi về một nhóm đối tượng (ví dụ: "5 quốc gia", "các trình duyệt", "hệ điều hành"), TUYỆT ĐỐI KHÔNG gom chung thành một cục tổng duy nhất.
   - BẮT BUỘC phải dùng mệnh đề `GROUP BY` để bóc tách và liệt kê chi tiết doanh thu/lượt truy cập cho TỪNG đối tượng trong nhóm đó.