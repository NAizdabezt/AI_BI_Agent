import pandas as pd
import json
import psycopg2
from psycopg2.extras import execute_batch, Json

def ingest_local_ga_data():
    # Đường dẫn tới file bạn vừa tải về
    csv_path = "data/raw/ga_train.csv"
    
    print(f"⏳ Đang đọc dữ liệu từ {csv_path}...")
    
    # Chỉ đọc 10,000 dòng đầu tiên để bảo vệ RAM của máy MSI
    try:
        df = pd.read_csv(csv_path, dtype={'fullVisitorId': 'str'}, nrows=10000)
    except FileNotFoundError:
        print("❌ Không tìm thấy file! Hãy chắc chắn bạn đã để file vào data/raw/ga_train.csv")
        return

    # Các cột chứa chuỗi JSON lồng nhau
    json_columns = ['device', 'geoNetwork', 'totals', 'trafficSource']
    for col in json_columns:
        df[col] = df[col].apply(json.loads)

    # Kết nối tới Database trong Docker
    conn = psycopg2.connect(
        dbname="ga_analytics",
        user="admin",
        password="password123",
        host="localhost",
        port="5433"
    )
    cur = conn.cursor()

    # Tạo bảng và nạp dữ liệu
    cur.execute("CREATE TABLE IF NOT EXISTS ga_sessions (id SERIAL PRIMARY KEY, visitor_id TEXT, visit_id TEXT, data JSONB);")
    cur.execute("TRUNCATE TABLE ga_sessions;") # Làm sạch bảng trước khi nạp

    insert_query = "INSERT INTO ga_sessions (visitor_id, visit_id, data) VALUES (%s, %s, %s)"
    data_to_insert = [
        (row['fullVisitorId'], str(row['visitId']), Json({
            "device": row['device'], "geoNetwork": row['geoNetwork'], 
            "totals": row['totals'], "trafficSource": row['trafficSource']
        })) for _, row in df.iterrows()
    ]

    print("🚀 Đang bơm dữ liệu vào Docker...")
    execute_batch(cur, insert_query, data_to_insert, page_size=1000)
    
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Hoàn thành! 10,000 dòng dữ liệu thật đã sẵn sàng trong PostgreSQL.")

if __name__ == "__main__":
    ingest_local_ga_data()