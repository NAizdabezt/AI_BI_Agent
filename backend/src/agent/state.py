from typing import TypedDict, List

class AgentState(TypedDict):
    chat_history: List[str]
    question: str
    retrieved_context: str  # <--- THÊM DÒNG NÀY (Hành trang Thủ thư mang về)
    sql_query: str
    final_report: str
    retry_count: int
    error: str
    eval_feedback: str