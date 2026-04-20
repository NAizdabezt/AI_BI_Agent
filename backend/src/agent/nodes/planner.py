import os
from langchain_groq import ChatGroq
from src.agent.state import AgentState
from src.agent.llm_config import llm_70b

def planner_node(state: AgentState):
    print(f"\n🧠 [Planner]: Đang phân tích yêu cầu -> '{state['question']}'")
    history_str = "\n".join(state.get("chat_history", []))
    
    prompt = f"""Lịch sử trò chuyện:\n{history_str}\n\nCâu hỏi mới: '{state['question']}'
Dựa vào ngữ cảnh trên, phân loại câu hỏi mới.
- Nếu câu hỏi liên quan đến dữ liệu, doanh thu, truy cập, Google Analytics, database, hoặc là câu hỏi nối tiếp -> TRẢ VỀ ĐÚNG 1 CHỮ: DATA. KHÔNG ĐƯỢC GIẢI THÍCH HAY VIẾT THÊM BẤT CỨ TỪ NÀO KHÁC.
- Nếu là câu hỏi xàm, không liên quan -> Trả lời lịch sự từ chối bằng tiếng Việt."""
    
    response = llm_70b.invoke(prompt).content.strip()
    
    # Sửa lại logic Python: Chỉ cần TRONG CÂU có chữ DATA là cho qua, bất chấp AI lỡ mồm
    if "DATA" in response.upper():
        return state
    else:
        print("   ⛔ [Gatekeeper]: Phát hiện câu hỏi ngoài lề. Đang ngắt luồng!")
        return {"error": "IRRELEVANT", "final_report": response}