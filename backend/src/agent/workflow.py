from langgraph.graph import StateGraph, END
from src.agent.state import AgentState

# Import các trạm từ thư mục nodes
from src.agent.nodes.planner import planner_node
from src.agent.nodes.retriever import retriever_node
from src.agent.nodes.coder import coder_node
from src.agent.nodes.evaluator import evaluator_node
from src.agent.nodes.reporter import reporter_node
from src.agent.nodes.learner import learner_node

workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_node)
workflow.add_node("retriever", retriever_node)
workflow.add_node("coder", coder_node)
workflow.add_node("evaluator", evaluator_node)
workflow.add_node("reporter", reporter_node)
workflow.add_node("learner", learner_node)

workflow.set_entry_point("planner")

# ==========================================
# 🛑 PHANH 1: BẢO VỆ GATEKEEPER
# ==========================================
def route_from_planner(state: AgentState):
    # Nếu planner báo có lỗi (câu hỏi ngoài lề), DỪNG NGAY LẬP TỨC!
    if state.get("error") != "none" and state.get("error") is not None:
        return END  
    return "retriever"

workflow.add_conditional_edges(
    "planner",
    route_from_planner,
    {
        "retriever": "retriever",
        END: END
    }
)

workflow.add_edge("retriever", "coder")

# ==========================================
# 🛑 PHANH 2: CHỐNG LẶP VÔ TẬN (MAX RETRY)
# ==========================================
def check_eval(state: AgentState):
    if state.get("error") == "none":
        return "reporter"
    elif state.get("retry_count", 0) >= 3: 
        # Cố sửa code 3 lần không được -> Bỏ cuộc, đẩy ra cho Reporter báo cáo lỗi
        print("   ⚠️ [System]: Quá giới hạn thử lại (Max retries). Bỏ cuộc!")
        return "reporter"
    else:
        return "coder"

workflow.add_conditional_edges(
    "evaluator",
    check_eval,
    {
        "reporter": "reporter",
        "coder": "coder"
    }
)

workflow.add_edge("reporter", "learner")
workflow.add_edge("learner", END)

# Đóng gói hệ thống
app = workflow.compile()