import os
from langchain_groq import ChatGroq
from src.agent.state import AgentState
from src.agent.llm_config import llm_8b

def reporter_node(state: AgentState):
    print("📊 [Reporter]: Đang soạn báo cáo cho sếp...")
    
    prompt = f"""Câu hỏi của sếp: '{state['question']}'
Kết quả từ Database (Raw): '{state.get("sql_result", "Không có dữ liệu")}'
Lỗi hệ thống: '{state.get("error", "none")}'

QUY TẮC BÁO CÁO KINH DOANH:
1. ĐÚNG TRỌNG TÂM: NẾU sếp CHỈ hỏi về "số lượt truy cập", tuyệt đối KHÔNG đề cập đến "doanh thu" hay "0 BRL" trong báo cáo. Chỉ nhắc đến tiền khi sếp có hỏi.
2. DIỄN GIẢI DOANH THU: NẾU sếp hỏi về tiền, mà Database trả về 'None' hoặc rỗng ở cột doanh thu, nghĩa là DOANH THU BẰNG 0 BRL (Khách chỉ xem, không mua). KHÔNG được nói là "thiếu dữ liệu".
3. ĐƠN VỊ: Mặc định doanh thu là Real Brazil (BRL).
4. VĂN PHONG: Chuyên nghiệp, trực diện, không dài dòng.

Hãy viết báo cáo bằng tiếng Việt."""
    
    return {"final_report": llm_8b.invoke(prompt).content.strip()}