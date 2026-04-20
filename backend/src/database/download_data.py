import requests
import os

def download_ga_data():
    # URL này chứa bộ dữ liệu GA mẫu khách quan (dạng JSONL)
    # Đây là dữ liệu thực tế từ Google Merchandise Store
    url = "https://raw.githubusercontent.com/rhuijmans/google-analytics-sample/master/data/ga_sessions_sample.json"
    
    save_path = "data/raw/ga_sessions_sample.json"
    
    # Tạo thư mục nếu chưa có
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    print("⏳ Đang tải dữ liệu GA khách quan từ GitHub...")
    response = requests.get(url)
    
    if response.status_code == 200:
        with open(save_path, "wb") as f:
            f.write(response.content)
        print(f"✅ Tải thành công! File lưu tại: {save_path}")
    else:
        print(f"❌ Lỗi tải dữ liệu. Mã lỗi: {response.status_code}")

if __name__ == "__main__":
    download_ga_data()