import { useState } from "react";

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessage = { sender: "user", text: input };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/agent/query", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ prompt: input }),
      });

      const data = await response.json();

      const agentMessage = {
        sender: "agent",
        text: data.response
          ? JSON.stringify(data.response)
          : "No response",
      };

      setMessages((prev) => [...prev, agentMessage]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { sender: "agent", text: "Server Error 😢" },
      ]);
    }

    setLoading(false);
    setInput("");
  };

  return (
    <div className="min-h-screen flex flex-col bg-gray-100">

      {/* Chat Area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-3">
        {messages.map((msg, index) => (
          <div
            key={index}
            className={`p-3 rounded-lg max-w-sm ${
              msg.sender === "user"
                ? "bg-blue-500 text-white ml-auto"
                : "bg-gray-300 text-black"
            }`}
          >
            {msg.text}
          </div>
        ))}

        {loading && (
          <div className="bg-gray-300 text-black p-3 rounded-lg w-fit">
            Agent is typing...
          </div>
        )}
      </div>

      {/* Input Section */}
      <div className="p-4 bg-white flex gap-2 border-t">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Ask something..."
          className="flex-1 border p-2 rounded-lg"
        />
        <button
          onClick={handleSend}
          className="bg-blue-500 text-white px-5 rounded-lg"
        >
          Send
        </button>
      </div>

    </div>
  );
}
