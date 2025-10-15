import yaml
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

from groq import Groq
from tavily import TavilyClient

# --- Carga de las API Keys ---
try:
    with open("api_keys.yml", "r") as f:
        keys = yaml.safe_load(f)
        GROQ_API_KEY = keys.get("groq_api_key")
        TAVILY_API_KEY = keys.get("tavily_api_key")
except FileNotFoundError:
    print("Error: El archivo api_keys.yml no se encontró.")
    GROQ_API_KEY = None
    TAVILY_API_KEY = None

groq_client = Groq(api_key=GROQ_API_KEY)
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)


class ActionInvestigarTema(Action):

    def name(self) -> Text:
        return "action_investigar_tema"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # --- LÓGICA DE HISTORIAL DE CONVERSACIÓN ---
        # 1. Obtenemos los últimos 5 eventos para entender el contexto
        historial_eventos = tracker.events[-5:]
        
        # 2. Construimos un historial de chat legible para la IA
        historial_chat = ""
        for event in historial_eventos:
            if event['event'] == 'user':
                historial_chat += f"Usuario: {event['text']}\n"
            elif event['event'] == 'bot':
                # Extraemos el texto de las respuestas del bot de forma segura
                if event.get('text'):
                    historial_chat += f"Bot: {event['text']}\n"

        pregunta_usuario = tracker.latest_message.get('text')
        dispatcher.utter_message(text="Analizando tu pregunta y buscando información... 🧐")

        try:
            # 3. La búsqueda se hace siempre con la última pregunta del usuario
            contexto_busqueda = tavily_client.search(query=pregunta_usuario, max_results=3)
            contenido = "\n".join([result["content"] for result in contexto_busqueda['results']])
            
            # --- PROMPT MEJORADO CON HISTORIAL ---
            prompt = f"""
            Eres "InsightEngine", un asistente de IA conversacional. Tu misión es responder a la PREGUNTA MÁS RECIENTE DEL USUARIO.

            Para entender el contexto de la pregunta, tienes acceso al HISTORIAL DE CONVERSACIÓN. Úsalo para deducir la información que falta en preguntas cortas.
            Por ejemplo, si el historial es "Usuario: Cuanto se tarda de España a Italia?" y la nueva pregunta es "y hasta Francia?", debes entender que la pregunta completa es "Cuanto se tarda de España a Francia?".

            Basa tu respuesta final únicamente en el CONTEXTO DE BÚSQUEDA que se te proporciona.

            SIGUE ESTAS REGLAS DE FORMATO ESTRICTAMENTE:
            1.  Usa títulos en negrita (**Título**).
            2.  Usa listas con guiones (`-`) o asteriscos (`*`).
            3.  NO uses símbolos como `+`, `=`, o `---`.
            4.  Si el contexto no es suficiente, responde: "Lo siento, la información encontrada no es suficiente para dar una respuesta precisa."

            ---
            HISTORIAL DE CONVERSACIÓN:
            {historial_chat}
            ---
            CONTEXTO DE BÚSQUEDA (sobre la pregunta más reciente):
            {contenido}
            ---
            PREGUNTA MÁS RECIENTE DEL USUARIO:
            {pregunta_usuario}
            ---

            RESPUESTA FORMATEADA Y CONTEXTUAL:
            """

            chat_completion = groq_client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.1-8b-instant",
                temperature=0.2, # Reducimos la creatividad para respuestas más directas
            )

            respuesta_final = chat_completion.choices[0].message.content
            dispatcher.utter_message(text=respuesta_final)

        except Exception as e:
            print(f"Ha ocurrido un error: {e}")
            dispatcher.utter_message(response="utter_error")

        return []
    
    