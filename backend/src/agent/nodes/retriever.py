import os
import glob
from langchain_chroma import Chroma
from src.agent.state import AgentState
from src.agent.llm_config import embeddings

def retriever_node(state: AgentState):
    print("📚 [Retriever]: Đang nạp Luật Gốc và quét Vector Database...")
    
    current_dir = os.path.dirname(__file__)
    backend_dir = os.path.abspath(os.path.join(current_dir, "../../../.."))
    knowledge_base_dir = os.path.join(backend_dir, "knowledge_base")
    
    # 1. Khởi tạo kết nối đến ChromaDB (nằm trong knowledge_base/vector_db)
    vector_db_path = os.path.join(knowledge_base_dir, "vector_db")
    vector_store = Chroma(
        collection_name="master_rules",
        embedding_function=embeddings,
        persist_directory=vector_db_path
    )
    
    context = ""
    
    # 2. Vẫn BẮT BUỘC đọc các Luật Gốc (01_cau_truc...)
    core_files = glob.glob(os.path.join(knowledge_base_dir, '*.md'))
    for f_path in core_files:
        with open(f_path, 'r', encoding='utf-8') as f:
            context += f"\n--- QUY TẮC CỐT LÕI TỪ {os.path.basename(f_path)} ---\n{f.read()}\n"
            
    # 3. Quét Vector Database để lấy 2 Luật Master liên quan nhất
    # Đo khoảng cách toán học giữa câu hỏi và các tài liệu trong DB
    try:
        relevant_docs = vector_store.similarity_search(state["question"], k=2)
        if relevant_docs:
            print("   🎯 [Retriever]: Đã tìm thấy Bí kíp liên quan trong Vector DB!")
            for idx, doc in enumerate(relevant_docs):
                context += f"\n--- BÍ KÍP VECTOR {idx+1} (Nhóm: {doc.metadata.get('category', 'Unknown')}) ---\n{doc.page_content}\n"
        else:
             print("   🎯 [Retriever]: Vector DB hiện đang trống, chỉ dùng Luật Gốc.")
    except Exception as e:
        print(f"   ⚠️ [Retriever]: Lỗi đọc DB (Có thể DB chưa được tạo): {e}")
        
    return {"retrieved_context": context}