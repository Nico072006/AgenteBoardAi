import React, { useState } from "react";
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

  // 👉 Enviar al backend
  const sendMessage = async () => {
    if (!message.trim()) return;

    // Agregar mensaje del usuario al chat
    setMessages((prev) => [...prev, { role: "user", content: message }]);

    try {
      const res = await fetch("http://localhost:5000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();

      // Agregar respuesta del agente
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
          </div>

          <input
            type="text"
            className="Chatinput"
            placeholder="Escribe un mensaje..."
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          />
        </div>
      )}
    </>
  );
}

export default Robot;
