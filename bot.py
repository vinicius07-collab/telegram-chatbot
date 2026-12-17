
import os
import asyncio
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from google import genai

TELEGRAM_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
GEMINI_KEY = os.environ["GEMINI_API_KEY"]

ai = genai.Client(api_key=GEMINI_KEY)

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensagem = update.message
    if not mensagem or not mensagem.text:
        return

    texto = mensagem.text
    usuario_bot = (await context.bot.get_me()).username

    mencionado = f"@{usuario_bot}".lower() in texto.lower()
    comando = texto.startswith("/perguntar")

    if not mencionado and not comando:
        return

    pergunta = texto.replace(f"@{usuario_bot}", "").strip()
    pergunta = pergunta.replace("/perguntar", "").strip()

    if not pergunta:
        await mensagem.reply_text("Pode mandar sua pergunta! 😊")
        return

    try:
        resposta = await asyncio.to_thread(
            lambda: ai.models.generate_content(
                model="gemini-2.5-flash",
                contents=pergunta
            )
        )
        await mensagem.reply_text(resposta.text or "Não consegui responder.")
    except Exception:
        await mensagem.reply_text("Tive um problema ao responder. Tente novamente.")

async def iniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! Sou seu bot inteligente. Me mencione no grupo para conversar comigo!"
    )

app = Application.builder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", iniciar))
app.add_handler(CommandHandler("perguntar", responder))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

app.run_polling()
