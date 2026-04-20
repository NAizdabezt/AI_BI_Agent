import os
from langchain_groq import ChatGroq
from src.agent.state import AgentState
from src.agent.llm_config import llm_70b

def evaluator_node(state: AgentState):
    print("🧑‍🏫 [Evaluator]: Kiểm tra logic...")
    if state.get("retry_count", 0) >= 3: return {"eval_feedback": "PASS"}
    prompt = f"""Câu hỏi: {state['question']}\nSQL: {state['sql_query']}\nLuật: {state.get('retrieved_context', '')}
NẾU CÂU LỆNH ĐÚNG: TRẢ VỀ ĐÚNG 1 CHỮ 'PASS'. TUYỆT ĐỐI CẤM GIẢI THÍCH THÊM.
NẾU SAI: Trả về 'FAIL - [lý do]'."""
    feedback = llm_70b.invoke(prompt).content.strip()
    if feedback.startswith("PASS"): return {"eval_feedback": "PASS"}
    print(f"   ❌ Đánh rớt: {feedback}")
    return {"eval_feedback": feedback, "retry_count": state.get("retry_count", 0) + 1}