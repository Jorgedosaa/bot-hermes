import os
import time
from datetime import datetime
import ollama
from duckduckgo_search import DDGS
from telegram import Update
from telegram.error import RetryAfter
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
# Cargador de variables de entorno para proteger tus claves
from dotenv import load_dotenv

# Cargar el archivo .env automáticamente
load_dotenv()

# ==========================================
# BOT CONFIGURATION
# ==========================================
# Se lee del entorno. Recuerda configurar TELEGRAM_TOKEN en tu archivo .env
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# Usamos Gemma 2 9B que ya tienes descargado y es excelente para tareas bilingües
MODELO_LOCAL = "gemma4:e4b"

def buscar_en_internet(query: str) -> str:
    """Performs a quick internet search using the updated DDGS library."""
    try:
        print(f"🔍 [INTERNET SEARCH] Querying DuckDuckGo for: \"{query}\"")
        with DDGS() as ddgs:
            resultados = [r for r in ddgs.text(query, max_results=3)]
            if resultados:
                texto_resultados = ""
                for res in resultados:
                    texto_resultados += f"Title: {res['title']}\nSnippet: {res['body']}\n\n"
                return texto_resultados
    except Exception as e:
        print(f"❌ [SEARCH ERROR]: {e}")
    return "No internet search results available."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    print(f"🆕 [START] User {user_name} initialized the bot.")
    
    mensaje_bienvenida = (
        f"👋 Hello, {user_name}!\n\n"
        "🤖 I am Hermes, Jorge's personal virtual assistant.\n"
        "🐳 Powered 100% locally via Docker with real-time internet search!\n\n"
        "Please, feel free to ask me anything you need! 🚀"
    )
    await update.message.reply_text(text=mensaje_bienvenida, parse_mode="Markdown")

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    print(f"🛑 [STOP] User {update.effective_user.first_name} stopped the bot.")
    
    mensaje_despedida = (
        f"👋 Goodbye, {user_name}!\n\n"
        "I'll be here whenever you need me again. Have a great day! ✨"
    )
    await update.message.reply_text(text=mensaje_despedida, parse_mode="Markdown")

async def responder_con_ollama_docker(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto_usuario = update.message.text
    user_name = update.effective_user.first_name
    username_telegram = update.effective_user.username or "No username"
    
    print(f"\n💬 [MESSAGE] {user_name} (@{username_telegram}) wrote: \"{texto_usuario}\"")
    
    # Trigger initial typing status
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    ahora = datetime.now()
    fecha_formateada = ahora.strftime("%A, %B %d, %Y (Local time: %H:%M:%S)")

    # Smart internet filter
    texto_minusculas = texto_usuario.lower()
    conceptos_busqueda = [
        "noticias", "news", "tiempo", "clima", "weather", "precio", "dolar", "euro", 
        "búscame", "buscar", "search", "google", "hoy", "today", "partido", "fútbol", 
        "quien es", "quién es", "qué pasó", "que paso", "actualidad"
    ]
    
    necesita_internet = any(palabra in texto_minusculas for palabra in conceptos_busqueda)

    if necesita_internet:
        contexto_internet = buscar_en_internet(texto_usuario)
    else:
        print("⚡ [PURE LOCAL MODE] Skipping web search to prevent latency.")
        contexto_internet = "No internet search was needed for this casual conversation."

    contexto_completo = (
        f"[System Context: Today is {fecha_formateada}]\n"
        f"[Internet Search Results]:\n{contexto_internet}\n\n"
        f"User question: {texto_usuario}"
    )

    try:
        # Conexión local a Ollama
        client = ollama.Client(host='http://localhost:11434')
        
        # Request stream response
        stream = client.chat(
            model=MODELO_LOCAL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Hermes, Jorge's personal virtual assistant. "
                        "Maintain a polite, helpful, and professional tone.\n\n"
                        
                        "CRITICAL SEARCH DIRECTION: You DO have access to real-time information. "
                        "Whenever the user asks about current events, weather, dates, or facts, "
                        "you MUST strictly use the facts provided under '[Internet Search Results]' "
                        "to construct your answer. Do not say you cannot access real-time data.\n\n"
                        
                        "MULTILINGUAL RULE: Detect the language of the user's question. "
                        "If the user writes to you in Spanish (or asks using Spanish words like 'clima', 'tiempo', 'noticias'), "
                        "you MUST reply entirely in Spanish. If the user writes in English or the language is ambiguous, reply in English."
                    )
                },
                {
                    "role": "user",
                    "content": contexto_completo
                }
            ],
            stream=True
        )
        
        # Streaming UX management variables
        mensaje_bot = None
        texto_acumulado = ""
        texto_enviado = ""
        ultima_actualizacion = time.time()
        
        print(f"🤖 [HERMES STREAMING] Generating response via {MODELO_LOCAL} for {user_name}...")

        for chunk in stream:
            fragmento = chunk['message']['content']
            texto_acumulado += fragmento
            
            ahora_tiempo = time.time()
            if len(texto_acumulado.strip()) > len(texto_enviado.strip()) and (ahora_tiempo - ultima_actualizacion > 0.4):
                if mensaje_bot is None:
                    mensaje_bot = await update.message.reply_text(texto_acumulado + " ✍️")
                else:
                    try:
                        await mensaje_bot.edit_text(texto_acumulado + " ✍️")
                        texto_enviado = texto_acumulado
                        ultima_actualizacion = ahora_tiempo
                    except RetryAfter as e:
                        time.sleep(e.retry_after)
                    except Exception:
                        pass 
        
        if mensaje_bot:
            await mensaje_bot.edit_text(texto_acumulado)
        else:
            await update.message.reply_text(texto_acumulado)
            
        print(f"✅ [HERMES] Response successfully delivered.")
        print("-" * 60)

    except Exception as e:
        print(f"❌ [OLLAMA LOCAL ERROR]: {e}")
        await update.message.reply_text(f"Local engine error: {e}")

# ==========================================
# FUNCIÓN PRINCIPAL DE ARRANQUE
# ==========================================
def main():
    if not TELEGRAM_TOKEN:
        print("❌ Error: TELEGRAM_TOKEN environment variable not set. Please check your .env file.")
        return

    # Construir la aplicación con el token seguro
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Registrar los manejadores (handlers)
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder_con_ollama_docker))
    
    print(f"🚀 Bot started using {MODELO_LOCAL}! Streaming UX active, smart bilingual routing initialized.")
    
    # Iniciar la escucha del bot
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()