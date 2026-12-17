
import os
import requests
import telebot

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
GROQ_API_KEY = os.environ["GROQ_API_KEY"]

bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(func=lambda message: True)
def responder(message):
    try:
        resposta = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "user", "content": message.text}
                ]
            }
        )

        dados = resposta.json()
        texto = dados["choices"][0]["message"]["content"]
        bot.reply_to(message, texto)

    except Exception:
        bot.reply_to(message, "Ops! Tive um problema. Tente novamente.")

bot.infinity_polling()
