import os
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings

# Cấu hình AI sinh Text
llm_70b = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
llm_8b = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.1)
llm_default = llm_8b

# Cấu hình AI mã hóa Vector (Chạy Offline 100%)
# Mô hình này siêu nhẹ, phù hợp cho CPU
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")