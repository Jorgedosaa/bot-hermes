# 🤖 Bot Hermes - Intelligent Virtual Assistant (Telegram + Local AI)

An interactive, bilingual Telegram bot built as an autonomous virtual assistant. Developed entirely in **Python**, the system runs **100% locally**, prioritizing data privacy and leveraging local hardware performance without relying on cloud-based subscriptions or external APIs for language processing.

## 🚀 Key Features

* **Local Language Processing:** Native integration with **Ollama** utilizing the advanced `gemma4:e4b` model, delivering coherent, mature, and logically advanced responses.
* **Streaming UX (Smooth User Experience):** Real-time response delivery via text streaming, significantly mitigating perceived latency when executing Large Language Models on local hardware.
* **Real-Time Web Search (Hybrid RAG):** An intelligent intent filter that autonomously detects when the user requires updated data (weather, news, current events) and performs dynamic queries via DuckDuckGo to inject fresh context into the model.
* **Smart Bilingual Routing:** Dynamic, on-the-fly language adaptation. The bot operates in English by default but detects Spanish or other language queries instantly, responding natively in the same interaction language.
* **Asynchronous Architecture:** Built on top of `python-telegram-bot` leveraging `asyncio` to ensure optimal concurrency management and prevent blocking the main execution thread.
* **Security & Configuration:** Strict credential management via environment variables (`python-dotenv`) to completely secure sensitive API tokens from being leaked.

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Telegram Framework:** `python-telegram-bot` (Asynchronous)
* **AI Orchestrator:** `ollama` (Model: `gemma4:e4b`)
* **Search Engine:** `duckduckgo_search` (DDGS)
* **Environment:** Backed on Linux (Containers / Local Environments)

## 📦 Local Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Jorgedosaa/bot-hermes.git](https://github.com/Jorgedosaa/bot-hermes.git)
   cd bot-hermes