# 🗼 TNA Tech Lighthouse - AI BI Agent

Một trợ lý trí tuệ nhân tạo chuyên sâu về Business Intelligence (BI), có khả năng phân tích dữ liệu e-commerce thông qua ngôn ngữ tự nhiên, tự động sinh truy vấn SQL và xây dựng Sổ tay kiến thức bằng Vector Database.

## ✨ Tính năng nổi bật

* **Giao tiếp Tự nhiên:** Tương tác với dữ liệu phức tạp thông qua giao diện Chat UI hiện đại.
* **Tự động hóa SQL (Text-to-SQL):** Chuyển đổi câu hỏi của người dùng thành các lệnh truy vấn cơ sở dữ liệu có độ chính xác cao.
* **Trí nhớ Dài hạn (Vector Database):** Tự động học hỏi từ các truy vấn thành công, nén thành "Định luật" và lưu trữ vào ChromaDB để tối ưu hóa độ trễ và tiết kiệm Token API.
* **Cơ chế Tự sửa lỗi (Self-Correction):** Tích hợp Evaluator Node để kiểm tra và tự động viết lại code nếu phát hiện lỗi logic.
* **Hỗ trợ Đa tiền tệ:** Xử lý chuẩn xác các chỉ số tài chính (Ví dụ: báo cáo doanh thu theo BRL).

## 🏗️ Kiến trúc Hệ thống (Tech Stack)

**🧠 AI & Logic Engine:**
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![Llama 3 (Groq)](https://img.shields.io/badge/Llama_3_(Groq)-000000?style=flat-square&logo=meta&logoColor=white)

**⚙️ Hệ sinh thái Backend & Vector:**
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat-square&logo=fastapi&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6B6B?style=flat-square&logo=databricks&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=flat-square&logo=postgresql&logoColor=white)

**🎨 Giao diện Frontend:**
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white)

---
*Dự án được thiết kế theo mô hình Monorepo với sự phân tách rõ ràng:*
* **Core AI Engine:** Xử lý luồng Multi-Agent Workflow, kiểm duyệt dữ liệu và tự động sửa lỗi truy vấn.
* **Vector Memory:** Sử dụng mô hình `all-MiniLM-L6-v2` chạy local để nhúng (embed) các định luật sinh ra từ SQL vào không gian Vector.
* **API Gateway:** FastAPI chịu trách nhiệm giao tiếp giữa Frontend và bộ não LLM thông qua chuẩn RESTful.
## 🚀 Hướng dẫn Cài đặt & Khởi chạy

### 1. Yêu cầu hệ thống
* Python 3.10+
* Node.js 18+ (Khuyến nghị dùng bản LTS)
* API Key từ [Groq Console](https://console.groq.com/)

### 2. Cài đặt Backend (FastAPI)
Mở Terminal và di chuyển vào thư mục `backend`:
```bash
cd backend
# Tạo file môi trường và thêm GROQ_API_KEY
cp .env.example .env

# Khởi động Server (Sẽ mất vài giây ở lần đầu để tải mô hình Embedding)
python -m uvicorn src.main:fastapi_app --reload
```

### 3. Cài đặt Frontend (Next.js)
Mở một Terminal mới và di chuyển vào thư mục `frontend`:
```bash
cd frontend
npm install
npm run dev
```
Truy cập `http://localhost:3000` để bắt đầu trải nghiệm!

## 🧠 Luồng xử lý của AI (Agentic Workflow)

-  Hệ thống hoạt động dựa trên biểu đồ trạng thái (StateGraph) gồm các trạm (Nodes) chuyên biệt:
-  Planner: Phân tích yêu cầu và kiểm duyệt đầu vào (Gatekeeper).
-  Retriever: Truy xuất ngữ cảnh từ Luật gốc và ChromaDB.
-  Coder: Viết truy vấn SQL dựa trên ngữ cảnh.
-  Evaluator: Kiểm tra logic và cú pháp.
-  Reporter: Soạn thảo báo cáo kết quả cho người dùng.
-  Learner (Synthesizer): Phân loại, tổng hợp kinh nghiệm và nhúng vào Vector Space.
