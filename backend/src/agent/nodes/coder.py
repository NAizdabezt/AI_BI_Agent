import os
from langchain_groq import ChatGroq
from src.agent.state import AgentState
from src.agent.llm_config import llm_70b

def coder_node(state: AgentState):
    print("💻 [Coder]: Đang viết lệnh SQL...")
    history_str = "\n".join(state.get("chat_history", []))
    prompt = f"""Lịch sử chat: {history_str}
Câu hỏi hiện tại: '{state['question']}'
Tài liệu được cấp: {state.get('retrieved_context', '')}
Lỗi cũ: {state.get('error', '')} | Góp ý: {state.get('eval_feedback', '')}

Viết DUY NHẤT 1 lệnh SQL PostgreSQL. Dùng JSONB path chuẩn.
LƯU Ý TỬ HUYỆT BẮT BUỘC TUÂN THỦ:
1. CẤM DỊCH THUẬT: Tuyệt đối không dịch các giá trị tìm kiếm trong mệnh đề WHERE sang tiếng Việt (VD: Giữ nguyên 'United States', cấm dùng 'Hoa Kỳ').
2. NGUYÊN TẮC PHÂN RÃ: NẾU câu hỏi nhắc đến một nhóm đối tượng (VD: "Trong 5 quốc gia đó", "các trình duyệt"), BẮT BUỘC phải dùng mệnh đề GROUP BY để bóc tách dữ liệu cho từng đối tượng. TUYỆT ĐỐI KHÔNG gom tất cả lại tính thành 1 cục tổng duy nhất.

CHỈ TRẢ VỀ SQL, KHÔNG MARKDOWN, BẮT ĐẦU BẰNG SELECT."""
    return {"sql_query": llm_70b.invoke(prompt).content.strip()}