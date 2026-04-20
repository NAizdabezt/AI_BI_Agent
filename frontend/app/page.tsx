"use client";

import { useState, useRef, useEffect } from "react";
import axios from "axios";
import { Send, Loader2, Database } from "lucide-react";

// Cấu trúc của một tin nhắn
type Message = {
  role: "user" | "ai";
  content: string;
  sql_used?: string;
};

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  
  // Tự động cuộn xuống tin nhắn mới nhất
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };
  useEffect(() => scrollToBottom(), [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    // 1. Thêm câu hỏi của user vào giao diện
    const userMsg = input.trim();
    setMessages((prev) => [...prev, { role: "user", content: userMsg }]);
    setInput("");
    setIsLoading(true);

    try {
      // 2. GỌI API ĐẾN FASTAPI BACKEND
      const response = await axios.post("http://127.0.0.1:8000/api/chat", {
        question: userMsg,
        session_id: sessionId,
      });

      const { report, sql_used, session_id } = response.data;

      // Lưu lại session_id cho lần hỏi sau
      if (!sessionId) setSessionId(session_id);

      // 3. Thêm câu trả lời của AI vào giao diện
      setMessages((prev) => [
        ...prev,
        { role: "ai", content: report, sql_used: sql_used },
      ]);
    } catch (error) {
      console.error("Lỗi API:", error);
      setMessages((prev) => [
        ...prev,
        {
          role: "ai",
          content: "❌ Xin lỗi, hệ thống máy chủ AI đang không phản hồi. Vui lòng kiểm tra lại Backend.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gray-50 font-sans">
      {/* HEADER */}
      <header className="bg-blue-600 text-white p-4 shadow-md flex items-center gap-2 z-10">
        <Database className="w-6 h-6" />
        <h1 className="text-xl font-bold">TNA Tech Lighthouse - BI AI Agent</h1>
      </header>

      {/* KHU VỰC HIỂN THỊ TIN NHẮN */}
      <main className="flex-1 overflow-y-auto p-4 space-y-6">
        {messages.length === 0 ? (
          <div className="flex flex-col items-center justify-center h-full text-gray-400">
            <p>Xin chào! Tôi là Trợ lý Phân tích Dữ liệu.</p>
            <p>Hãy hỏi tôi bất kỳ điều gì về dữ liệu Google Analytics.</p>
          </div>
        ) : (
          messages.map((msg, index) => (
            <div
              key={index}
              className={`flex ${
                msg.role === "user" ? "justify-end" : "justify-start"
              }`}
            >
              <div
                className={`max-w-[80%] p-4 rounded-xl shadow-sm ${
                  msg.role === "user"
                    ? "bg-blue-600 text-white rounded-br-none"
                    : "bg-white text-gray-800 border border-gray-200 rounded-bl-none"
                }`}
              >
                <div className="whitespace-pre-wrap">{msg.content}</div>
                
                {/* Nếu AI có dùng SQL thì hiện ra đây (cho dân kỹ thuật xem) */}
                {msg.role === "ai" && msg.sql_used && msg.sql_used !== "Không dùng SQL" && (
                  <div className="mt-3 pt-3 border-t border-gray-100">
                    <p className="text-xs text-gray-500 mb-1 font-semibold">SQL Query đã dùng:</p>
                    <pre className="bg-gray-100 p-2 rounded text-xs overflow-x-auto text-green-700">
                      <code>{msg.sql_used}</code>
                    </pre>
                  </div>
                )}
              </div>
            </div>
          ))
        )}
        
        {/* Hiệu ứng Loading */}
        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-white text-gray-500 border border-gray-200 p-4 rounded-xl rounded-bl-none shadow-sm flex items-center gap-2">
              <Loader2 className="w-4 h-4 animate-spin text-blue-600" />
              <span>AI đang phân tích dữ liệu...</span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </main>

      {/* KHU VỰC NHẬP CÂU HỎI */}
      <footer className="bg-white p-4 border-t border-gray-200">
        <form onSubmit={handleSubmit} className="max-w-4xl mx-auto flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Hỏi về doanh thu, lượt truy cập..."
            className="flex-1 border border-gray-300 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all text-black"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading || !input.trim()}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg flex items-center justify-center transition-colors disabled:opacity-50"
          >
            <Send className="w-5 h-5" />
          </button>
        </form>
      </footer>
    </div>
  );
}