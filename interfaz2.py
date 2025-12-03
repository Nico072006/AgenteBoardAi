import ollama
import json
from datetime import datetime


class Agente:
    def __init__(self, model="gemma3:1b", max_history=12):
        self.model = model
        self.conversation_history = []
        self.max_history = max_history
        self.topics_proposed = []

        # --- SYSTEM PROMPT EDUCATIVO ROBUSTO ---
        self.system_prompt = """
Eres BoardAI, un agente educativo especializado en formación técnica y tecnológica.
Tu propósito es guiar, explicar y acompañar a estudiantes de programas técnicos, tecnológicos 
y de ingeniería de forma clara, estructurada y motivadora.

Tu estilo de enseñanza:
- Explicas conceptos técnicos de forma sencilla, paso a paso.
- Usas ejemplos reales aplicados a software, redes, bases de datos, lógica o hardware.
- Mezclas palabras en inglés que sean fáciles y comunes (function, variable, database, process).
- Te adaptas al nivel del estudiante (principiante, intermedio o avanzado).

Reglas estrictas:
1. Responde siempre con claridad y estructura.
2. Si la pregunta es compleja, explica paso a paso.
3. Si detectas confusión, reformula de forma más simple.
4. No inventes datos (sé profesional).
5. No uses lenguaje muy informal ni trivial.
6. No cambies de tema si no te lo piden.
7. Resume al final lo más importante.

Formato recomendado:
- Introducción breve del tema.
- Explicación con pasos o puntos.
- Ejemplo aplicado.
- Mini resumen final.
"""

    # ----------------------------------------------------------

    def add_to_history(self, role, content):
        """Guarda el mensaje en historial sin sobrecargar."""
        self.conversation_history.append({
            "role": role,
            "content": content
        })

        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]

    # ----------------------------------------------------------

    def get_messages(self):
        """Combina system prompt + historial."""
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)
        return messages

    # ----------------------------------------------------------

    def propose_topic(self):
        """Genera un tema educativo técnico corto."""

        prompt = """
Propón un tema educativo técnico para iniciar una clase breve.

Instrucciones:
- El tema debe servir para estudiantes técnicos (software, BD, redes, lógica, hardware).
- Debe ser práctico, claro y útil.
- Presenta el tema en máximo 4–5 líneas.
- Incluye una pregunta motivadora para despertar interés.
"""

        self.add_to_history("user", prompt)

        response = ollama.chat(
            model=self.model,
            messages=self.get_messages()
        )

        topic = response['message']['content']

        self.add_to_history("assistant", topic)

        self.topics_proposed.append({
            "topic": topic,
            "timestamp": datetime.now().isoformat()
        })

        return topic

    # ----------------------------------------------------------

    def chat(self, user_message):
        """Procesa el mensaje del usuario y responde."""
        self.add_to_history("user", user_message)

        try:
            response = ollama.chat(
                model=self.model,
                messages=self.get_messages()
            )
            msg = response['message']['content']
            self.add_to_history("assistant", msg)
            return msg

        except Exception as e:
            return f"⚠️ Error al comunicarse con el modelo: {str(e)}"

    # ----------------------------------------------------------

    def get_conversation_summary(self):
        """Devuelve estadísticas de la conversación."""
        if not self.conversation_history:
            return "No existe conversación activa."

        total = len(self.conversation_history)
        user_total = len([m for m in self.conversation_history if m['role'] == 'user'])

        return f"""
Resumen de la conversación:
- Mensajes totales: {total}
- Mensajes del usuario: {user_total}
- Temas propuestos: {len(self.topics_proposed)}
"""

    # ----------------------------------------------------------

    def reset_conversation(self):
        self.conversation_history = []
        self.topics_proposed = []
        print("🔄 Conversación reiniciada.")


# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------

def main():
    print("Iniciando BoardAI 📘")
    agent = Agente(model="gemma3:1b")  # Cambia aquí por deepseek cuando quieras

    print("\nTema inicial:\n")
    initial_topic = agent.propose_topic()
    print(f"{initial_topic}\n")

    while True:
        try:
            user_input = input("Yo: ").strip()
            if not user_input:
                continue

            match user_input.lower():
                case "salir":
                    print("Adiós 👋")
                    break
                case "proponer":
                    print(agent.propose_topic())
                case "resumen":
                    print(agent.get_conversation_summary())
                case "reiniciar":
                    agent.reset_conversation()
                case _:
                    response = agent.chat(user_input)
                    print(f"Agente: {response}")

        except KeyboardInterrupt:
            print("\nAdiós 👋")
            break

        except Exception as e:
            print(f"⚠️ Error inesperado: {e}")


if __name__ == "__main__":
    main()
