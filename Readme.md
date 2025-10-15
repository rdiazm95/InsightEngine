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
* **Reverse Proxy:** NGINX
* **Librerías Principales:** `rasa-sdk`, `groq`, `tavily-python`

---

## 🚀 Instalación y Uso

Sigue estos pasos para ejecutar el proyecto localmente.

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

5.  **(Importante) Descargar y Configurar NGINX:**
    * Este paso es necesario para solucionar problemas de comunicación (CORS) entre la interfaz y el servidor de Rasa en algunos entornos locales.
    * Descarga NGINX para Windows desde [nginx.org](https://nginx.org/en/download.html) y descomprímelo (ej: en `C:\nginx`).
    * Reemplaza el contenido del archivo `conf/nginx.conf` con lo siguiente:
        ```nginx
        worker_processes  1;
        events {
            worker_connections  1024;
        }
        http {
            server {
                listen 8888;

                location /webhooks/rest/webhook {
                    add_header 'Access-Control-Allow-Origin' 'http://localhost:8080' always;
                    add_header 'Access-Control-Allow-Methods' 'GET, POST, OPTIONS';
                    add_header 'Access-Control-Allow-Headers' 'DNT,User-Agent,X-Requested-With,If-Modified-Since,Cache-Control,Content-Type,Range';

                    if ($request_method = 'OPTIONS') {
                       return 204;
                    }

                    proxy_pass http://localhost:5005;
                }
            }
        }
        ```
    * **Nota:** Asegúrate de que tu `index.html` apunte al puerto `8888` en la llamada `fetch`.

6.  **Entrena el modelo de Rasa:**
    ```bash
    rasa train
    ```

#### 3. Ejecución

Para que el bot funcione, necesitas ejecutar **4 procesos** en **4 terminales distintas**:

* **Terminal 1 (Servidor de Acciones):**
    ```bash
    rasa run actions
    ```
* **Terminal 2 (Servidor Principal de Rasa):**
    ```bash
    rasa run
    ```
* **Terminal 3 (Servidor Web para la Interfaz):**
    ```bash
    python -m http.server 8080
    ```
* **Terminal 4 (Servidor NGINX):**
    ```bash
    cd C:\nginx
    start nginx
    ```

Una vez que los cuatro servidores estén en marcha, abre tu navegador y ve a **`http://localhost:8080`**.

---

## 🔧 Arquitectura del Flujo de Datos

1.  El **Usuario** interactúa con la **Interfaz Web** (`http://localhost:8080`).
2.  El JavaScript envía la petición al **Servidor NGINX** (`http://localhost:8888`).
3.  NGINX añade las cabeceras de CORS y reenvía la petición al **Servidor Principal de Rasa** (`http://localhost:5005`).
4.  Rasa NLU procesa el texto. Si la intención es `hacer_pregunta`, Rasa Core activa la acción `action_investigar_tema`.
5.  El Servidor de Rasa llama al **Servidor de Acciones** (`http://localhost:5055`).
6.  El código en `actions.py` se ejecuta, llamando a las **APIs externas** (Tavily y Groq).
7.  La respuesta generada por la IA vuelve por el mismo camino hasta la Interfaz Web.