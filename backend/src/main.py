from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
from typing import Dict, List, Optional

# Nhúng "Bộ não" LangGraph của Anh vào đây
from src.agent.workflow import app

# 1. KHỞI TẠO SERVER FASTAPI
fastapi_app = FastAPI(
    title="TNA Tech Lighthouse - BI Agent API",
    description="Core API kết nối Next.js Frontend với LangGraph AI",
    version="1.0.0"
)

# 2. CẤU HÌNH CORS (BẮT BUỘC ĐỂ NEXT.JS GỌI ĐƯỢC)
fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Chỉ cho phép Next.js ở cổng 3000 gọi vào
    allow_credentials=True,
    allow_methods=["*"], # Cho phép GET, POST, PUT, DELETE...
    allow_headers=["*"],
)

# 3. ĐỊNH NGHĨA KIỂU DỮ LIỆU VÀO / RA (Pydantic Schema)
class ChatRequest(BaseModel):
    question: str
    session_id: Optional[str] = None  # Frontend có thể gửi kèm ID để giữ mạch chat

class ChatResponse(BaseModel):
    session_id: str
    report: str
    sql_used: str
    status: str

# 4. RAM TẠM LƯU TRÍ NHỚ NGẮN HẠN (Phân lập theo từng User)
# Trong thực tế, cái này sẽ được lưu vào Redis hoặc Database
sessions: Dict[str, List[str]] = {}

# 5. MỞ CỔNG CHAT API
@fastapi_app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    # Nếu Frontend chưa gửi session_id (người mới), cấp cho họ 1 mã UUID
    session_id = request.session_id or str(uuid.uuid4())
    
    # Khởi tạo trí nhớ trống cho người mới
    if session_id not in sessions:
        sessions[session_id] = []
        
    print(f"\n🚀 [API] Đang xử lý câu hỏi từ Session [{session_id[:8]}...]: {request.question}")

    # Đóng gói hành trang gửi cho LangGraph
    initial_state = {
        "chat_history": sessions[session_id],
        "question": request.question,
        "retry_count": 0,
        "error": "none",
        "eval_feedback": "none"
    }

    final_state = None
    try:
        # KÍCH HOẠT LANGGRAPH
        for output in app.stream(initial_state):
            for node_name, node_state in output.items():
                final_state = node_state
    except Exception as e:
        print(f"❌ [API] Lỗi Core Agent: {e}")
        raise HTTPException(status_code=500, detail=f"Hệ thống nội bộ sập nguồn: {str(e)}")

    # XỬ LÝ KẾT QUẢ TRẢ VỀ CHO FRONTEND
    if final_state:
        report = final_state.get('final_report', "Hệ thống không thể tạo báo cáo.")
        sql_used = final_state.get("sql_query", "Không có lệnh SQL nào được sinh ra.")
        
        # Lưu vào trí nhớ ngắn hạn trên RAM server
        sessions[session_id].append(f"User: {request.question}")
        sessions[session_id].append(f"AI: {report}")

        return ChatResponse(
            session_id=session_id,
            report=report,
            sql_used=sql_used,
            status="success"
        )
        
    raise HTTPException(status_code=500, detail="AI Agent không trả về Output state.")

# Endpoint kiểm tra sức khỏe Server
@fastapi_app.get("/")
async def health_check():
    return {"message": "TNA Tech Lighthouse API is running perfectly!"}