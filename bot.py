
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
                "model": "openai/gpt-oss-120b",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Você é um assistente virtual inteligente, "
                            "simpático e prestativo. "
                            "Responda sempre em português do Brasil. "
                            "Nunca responda em outro idioma, "
                            "a menos que o usuário peça."
                        )
                    },
                    {
                        "role": "user",
                        "content": message.text
                    }
                ]
            },
            timeout=60
        )

        resposta.raise_for_status()

        dados = resposta.json()
        texto = dados["choices"][0]["message"]["content"]

        bot.reply_to(message, texto)

    except Exception as erro:
        print("ERRO:", str(erro))
        bot.reply_to(
            message,
            "Tive um problema ao responder. Tente novamente."
        )

bot.infinity_polling()
