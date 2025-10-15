# InsightEngine: Agente de IA para Investigación en Tiempo Real

**InsightEngine** es un agente conversacional avanzado construido con Rasa, capaz de responder preguntas complejas y mantener el contexto de la conversación. Utiliza una arquitectura moderna de "Agentes que usan Herramientas" para realizar búsquedas en la web en tiempo real y sintetizar la información con un Gran Modelo de Lenguaje (LLM).

![Project Demo GIF](https://i.imgur.com/9WEyE0d.gif) 

---

## 📝 Descripción

Este proyecto va más allá de un chatbot tradicional. InsightEngine funciona como un verdadero asistente de investigación:
1.  **Entiende** la pregunta del usuario en lenguaje natural.
2.  **Identifica** si es una pregunta de seguimiento y utiliza el **historial de la conversación** para entender el contexto.
3.  **Busca** información actualizada en internet utilizando una API optimizada para IA (Tavily).
4.  **Razona** sobre la información encontrada y genera una respuesta coherente y bien formateada utilizando un LLM de alto rendimiento (Llama 3 vía Groq).
5.  **Presenta** la respuesta en una interfaz de chat limpia y funcional.

---

## ✨ Características Principales

* **Procesamiento de Lenguaje Natural (NLU):** Construido sobre Rasa para una clasificación de intenciones robusta.
* **Memoria Conversacional:** Capaz de entender preguntas de seguimiento y mantener el hilo de la conversación.
* **Búsqueda en Tiempo Real:** Se conecta a la API de Tavily para obtener información que no está pre-programada.
* **Síntesis con IA Generativa:** Utiliza la API de Groq para acceder a Llama 3, generando respuestas fluidas y precisas.
* **Arquitectura Híbrida:** Combina respuestas predefinidas para eficiencia con la potencia de la IA generativa para flexibilidad.
* **Interfaz Web Personalizada:** Una interfaz de chat limpia y autosuficiente construida desde cero con HTML, CSS y JavaScript.

---

## 🛠️ Stack Tecnológico

* **Framework de IA Conversacional:** Rasa Open Source
* **Modelo de Lenguaje (LLM):** Llama 3 (a través de Groq API)
* **API de Búsqueda:** Tavily AI API
* **Lenguaje:** Python 3.10
* **Frontend:** HTML, CSS, JavaScript (sin frameworks)
* **Librerías Principales:** `rasa-sdk`, `groq`, `tavily-python`

---

## 🚀 Instalación y Uso

Sigue estos pasos para ejecutar el proyecto en tu máquina local.

#### 1. Prerrequisitos
* Tener Python 3.10 instalado.
* Tener Git instalado.

#### 2. Instalación

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/tu-usuario/InsightEngine.git](https://github.com/tu-usuario/InsightEngine.git)
    cd InsightEngine
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    python -m venv .venv
    .\.venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configura tus API Keys:**
    * Crea un archivo llamado `api_keys.yml` en la raíz del proyecto.
    * Añade tus claves con el siguiente formato:
        ```yaml
        groq_api_key: "TU_CLAVE_DE_GROQ"
        tavily_api_key: "TU_CLAVE_DE_TAVILY"
        ```

5.  **Entrena el modelo de Rasa:**
    ```bash
    rasa train
    ```

#### 3. Ejecución

Para que el bot funcione, necesitas ejecutar **3 servidores** en **3 terminales distintas**:

* **Terminal 1 (Servidor de Acciones):**
    ```bash
    rasa run actions
    ```
* **Terminal 2 (Servidor Principal de Rasa):**
    ```bash
    rasa run --enable-api
    ```
* **Terminal 3 (Servidor Web para la Interfaz):**
    ```bash
    python -m http.server 8080
    ```

Una vez que los tres servidores estén en marcha, abre tu navegador y ve a **`http://localhost:8080`**.

---

## 🔧 Arquitectura del Flujo de Datos

1.  El **Usuario** interactúa con la **Interfaz Web** (`http://localhost:8080`).
2.  El JavaScript envía la petición al **Servidor Principal de Rasa** (`http://localhost:5005`).
3.  Rasa NLU procesa el texto. Si la intención es `hacer_pregunta`, Rasa Core activa la acción `action_investigar_tema`.
4.  El Servidor de Rasa llama al **Servidor de Acciones** (`http://localhost:5055`).
5.  El código en `actions.py` se ejecuta, llamando a las **APIs externas** (Tavily y Groq).
6.  La respuesta generada por la IA vuelve por el mismo camino hasta la Interfaz Web.