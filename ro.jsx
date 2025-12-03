import React, { useState, useEffect, useRef } from "react";
import "../style/Robot.css";

function Robot({ image }) {
  const [open, setOpen] = useState(false);
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "¡Hello! I'm Board AI, your assistant. How can I help you?",
    },
  ]);

  const messageEndRef = useRef(null);

  // 👉 Auto scroll hacia el último mensaje
  useEffect(() => {
    messageEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  // 👉 Enviar mensaje al backend
  const sendMessage = async () => {
    if (!message.trim()) return;

    setMessages((prev) => [...prev, { role: "user", content: message }]);

    try {
      const res = await fetch("http://localhost:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();

      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: data.response },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "⚠ Error al conectar con el agente" },
      ]);
    }

    setMessage("");
  };

  return (
    <>
      <div className="btnRobot" onClick={() => setOpen(!open)}>
        <img src={image} alt="Robot" className="ImgRobot" />
      </div>

      {open && (
        <div className="ChatRobot">
          <div className="HeaderRobot">
            <span>Board AI</span>
            <button className="btnRobotClose" onClick={() => setOpen(false)}>
              X
            </button>
          </div>

          <div className="ChatMesage">
            {messages.map((msg, i) => (
              <p
                key={i}
                className={msg.role === "user" ? "MesageUser" : "Mesage"}
              >
                {msg.content}
              </p>
            ))}
            <div ref={messageEndRef} />
          </div>

          <div className="InputContainer">
            <input
              type="text"
              className="Chatinput"
              placeholder="Escribe un mensaje..."
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            />
            <button className="SendBtn" onClick={sendMessage}>
              ➤
            </button>
          </div>
        </div>
      )}
    </>
  );
}

export default Robot;
