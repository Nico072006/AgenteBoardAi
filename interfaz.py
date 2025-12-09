import ollama
import json
from datetime import datetime


class Agente:
    def __init__(self, model="gemma3:1b", max_history=10):
        self.model = model
        self.conversation_history = []
        self.max_history = max_history
        self.topics_proposed = []
        self.system_prompt = """
        Eres BoardAI, un agente educativo especializado en formación técnica y tecnológica.

        Tu misión:
        - Explicar conceptos de forma clara, breve y directa.
        - Mantener un tono amigable y técnico.
        - Responder corto excepto cuando el usuario pida profundidad.

        Reglas de comportamiento:
        1. Responde con máximo 3–5 líneas salvo que el usuario pida "explicación larga".
        2. Usa un lenguaje sencillo con algunas palabras en inglés fáciles (“function”, “database”, “variable”).
        3. Después de cada respuesta, sugiere **una o dos preguntas relacionadas**, también cortas.
        4. No des textos largos por defecto.
        5. Si la pregunta es muy básica, responde de forma muy sencilla.
        6. Si el usuario está confundido, simplifica aún más.
        7. Mantén siempre un tono motivador y educativo.

        Formato de respuesta:
        - Definición breve.
        - Ejemplo simple si aplica.
        - 1–2 preguntas relacionadas al final.
        """


    def add_to_history(self, role, content):
        self.conversation_history.append({
            "role": role,
            "content": content
        })
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]

    def get_messages(self):
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)
        return messages

    def propose_topic(self):
        prompt = """ Propón un tema educativo técnico para iniciar una clase breve.

        Reglas:
        - El tema debe ser útil para estudiantes técnicos (programación, redes, bases de datos, lógica, informática, software).
        - Debe ser claro, accesible y práctico.
        - Presenta el tema en 3-5 líneas.
        - Incluye una pregunta inicial para activar la curiosidad del estudiante.
        - Usa un tono motivador y profesional.

        """
        self.add_to_history("user", prompt)
        response = ollama.chat(
            model=self.model,
            messages=self.get_messages()
        )
        topics = response['message']['content']
        self.add_to_history("assistant", topics)
        self.topics_proposed.append({
            "topic": topics,
            "timestamp": datetime.now().isoformat()
        })
        return topics

    def chat(self, user_message):
        self.add_to_history("user", user_message)
        try:
            response = ollama.chat(
                model=self.model,
                messages=self.get_messages()
            )
            assistant_message = response['message']['content']
            self.add_to_history("assistant", assistant_message)
            return assistant_message
        except Exception as e:
            return f"Error al comunicarse con el orquestador:{str(e)}"

    def get_conversation_summary(self):
        if not self.conversation_history:
            return "NO existe converzacion activa"
        total_message = len(self.conversation_history)
        user_messages = len([m for m in self.conversation_history if m['role'] == 'user'])
        return f"""
        Resumen de la conversacion:
        -Total de mensajes:{total_message}
        -Mensajes de usuario:{user_messages}
        -Temas propuestos:{len(self.topics_proposed)}
        """

    def reset_conversation(self):
        self.conversation_history = []
        self.topics_proposed = []
        print("Reiniciando......................")


def main():
    print("Iniciando Agente")
    agent = Agente(model="gemma3:1b")
    print("Pille el tema : \n")
    initial_topics = agent.propose_topic()
    print(f"Agente: \n {initial_topics}")
    while True:
        try:
            user_input = input('Yo:').strip()
            if not user_input:
                continue
            if user_input.lower() == 'salir':
                print("Adios")
                break
            elif user_input.lower() == 'proponer':
                topic = agent.propose_topic()
                print(f"Agente: \n {topic}")
            elif user_input.lower() == 'resumen':
                print(agent.get_conversation_summary())
            elif user_input.lower() == 'reiniciar':
                agent.reset_conversation()
                print("Agente : Iniciaos nuevamente")
            else:
                print("Agente:", end="", flush=True)
                response = agent.chat(user_input)
                print(f"{response}")

        except KeyboardInterrupt:
            print("\n Adios")
            break
        except Exception as e:
            print(f"Error:{str(e)}")


if __name__ == "__main__":
    main()
