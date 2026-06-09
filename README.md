# 🤖 Bot Hermes - Assistant Virtual Inteligente (Telegram + Local AI)

Bot de Telegram interactivo y bilingüe concebido como un asistente virtual autónomo. El sistema está desarrollado completamente en **Python** y diseñado para ejecutarse **100% de manera local**, priorizando la privacidad de los datos y aprovechando la potencia del hardware local sin depender de suscripciones o APIs externas en la nube para el procesamiento del lenguaje.

## 🚀 Características Principales

* **Procesamiento de Lenguaje Local:** Integración nativa con **Ollama** utilizando el modelo avanzado `gemma4:e4b`, garantizando respuestas coherentes, maduras y con capacidades lógicas avanzadas.
* **Experiencia de Usuario Fluida (Streaming UX):** Implementación de respuestas en tiempo real mediante *streaming* de texto, mitigando la latencia percibida al interactuar con modelos de lenguaje masivos en hardware local.
* **Búsqueda en Internet en Tiempo Real (Hybrid RAG):** Filtro de intenciones inteligente que detecta de forma autónoma cuándo el usuario requiere datos actualizados (clima, noticias, actualidad) y realiza búsquedas dinámicas mediante DuckDuckGo para inyectar contexto fresco al modelo.
* **Ruteo Bilingüe Inteligente:** Capacidad de adaptación idiomática en caliente. El bot opera por defecto en inglés, pero detecta de forma dinámica las consultas en español u otros idiomas, respondiendo de manera nativa en la misma lengua de interacción.
* **Arquitectura Asíncrona:** Desarrollado sobre `python-telegram-bot` utilizando `asyncio` para garantizar una gestión óptima de la concurrencia y mitigar bloqueos en el hilo principal.
* **Seguridad y Configuración:** Gestión estricta de credenciales mediante variables de entorno (`python-dotenv`) para evitar la fuga de tokens sensibles.

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python 3.10+
* **Framework de Telegram:** `python-telegram-bot` (Asíncrono)
* **Orquestador de IA:** `ollama` (Modelo: `gemma4:e4b`)
* **Motor de Búsqueda:** `duckduckgo_search` (DDGS)
* **Entorno:** Respaldado sobre Linux (Contenedores/Entornos Locales)

## 📦 Instalación y Configuración Local

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Jorgedosaa/bot-hermes.git](https://github.com/Jorgedosaa/bot-hermes.git)
   cd bot-hermes