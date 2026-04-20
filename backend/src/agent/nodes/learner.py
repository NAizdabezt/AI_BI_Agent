import os
import re
import glob
from langchain_chroma import Chroma
from src.agent.state import AgentState
from src.agent.llm_config import llm_8b, embeddings

def learner_node(state: AgentState):
    if state.get("error") != "none":
        return {"retry_count": state.get("retry_count", 0)}

    print("🧠 [Learner]: Đang kiểm tra và phân loại trí nhớ...")
    
    current_dir = os.path.dirname(__file__)
    backend_dir = os.path.abspath(os.path.join(current_dir, "../../../.."))
    memory_dir = os.path.join(backend_dir, "knowledge_base", "memory")
    vector_db_path = os.path.join(backend_dir, "knowledge_base", "vector_db")
    os.makedirs(memory_dir, exist_ok=True)

    # 1. Phân loại bài học
    category_prompt = f"""Phân loại câu lệnh SQL này thuộc nhóm JSONB nào CHÍNH?
    SQL: {state.get('sql_query')}
    Chỉ trả về 1 từ khóa duy nhất trong list sau: DEVICE, GEONETWORK, TOTALS. Nếu không thuộc, trả về OTHER."""
    
    category = llm_8b.invoke(category_prompt).content.strip().upper()
    category = re.sub(r'[^A-Z]', '', category)
    
    if category not in ["DEVICE", "GEONETWORK", "TOTALS"]:
        print("   ⏭️ Không thuộc nhóm cốt lõi, bỏ qua ghi chép.")
        return {"retry_count": state.get("retry_count", 0)}

    # 2. Lưu file lesson tạm thời
    import time
    timestamp = time.strftime("%H%M%S")
    lesson_filename = f"lesson_{category.lower()}_{timestamp}.md"
    lesson_path = os.path.join(memory_dir, lesson_filename)
    
    with open(lesson_path, "w", encoding="utf-8") as f:
        f.write(f"Kinh nghiệm truy vấn nhóm {category}:\nSQL đã dùng:\n{state.get('sql_query')}")
    print(f"   ✅ Đã lưu bài học nhóm [{category}]")

    # 3. Nén bài học và NHÉT VÀO VECTOR DB
    lesson_files = glob.glob(os.path.join(memory_dir, f"lesson_{category.lower()}_*.md"))
    
    if len(lesson_files) >= 3:
        print(f"   ✨ [Synthesizer]: Nén {len(lesson_files)} bài học [{category}] và đẩy lên Vector DB...")
        
        combined_content = ""
        for lf in lesson_files:
            with open(lf, "r", encoding="utf-8") as file:
                combined_content += file.read() + "\n"

        synthesis_prompt = f"""Bạn là Chuyên gia Quản trị Dữ liệu (Data Steward).
Trích xuất các đường dẫn JSONB để tạo Sổ tay cho nhóm '{category}'.
🚨 LUẬT THÉP CÁCH LY:
1. CHỈ trích xuất các đường dẫn bắt đầu bằng: data->'{category.lower()}'
2. BỎ QUA VÀ XÓA BỎ các đường dẫn thuộc phòng ban khác.
Dữ liệu thô:
{combined_content}"""

        master_content = llm_8b.invoke(synthesis_prompt).content.strip()
        
        # --- ĐÂY LÀ PHÉP MÀU CỦA VECTOR DB ---
        vector_store = Chroma(
            collection_name="master_rules",
            embedding_function=embeddings,
            persist_directory=vector_db_path
        )
        
        # Bắn trực tiếp kiến thức vào DB kèm theo thẻ (metadata)
        vector_store.add_texts(
            texts=[master_content],
            metadatas=[{"category": category, "timestamp": timestamp}]
        )
        # ------------------------------------
            
        # Dọn dẹp rác: Xóa hết các file lesson sau khi đã nhét kiến thức vào não
        for lf in lesson_files:
            os.remove(lf)
            
        print(f"   🧹 Đã nén và nhúng thành công {category} vào Không gian Vector!")

    return {"retry_count": state.get("retry_count", 0)}