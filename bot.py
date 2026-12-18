
import os
import requests
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
GROQ_API_KEY = os.environ["GROQ_API_KEY"]

bot = telebot.TeleBot(TELEGRAM_TOKEN)


# Mensagem inicial do gerente
@bot.message_handler(commands=["start"])
def inicio(message):

    teclado = InlineKeyboardMarkup()

    botao = InlineKeyboardButton(
        "📲 Falar com Raul",
        url="https://t.me/reidosraul7"
    )

    teclado.add(botao)

    bot.send_message(
        message.chat.id,
        "Fala, bigode! 😎🤝\n\n"
        "Vou te passar para meu contato pessoal. "
        "Lá você resolve tudo diretamente comigo!\n\n"
        "Às vezes posso não estar disponível na hora, "
        "mas logo vou te responder.\n\n"
        "Vem com nós que é sucesso! 🔥🚀",
        reply_markup=teclado
    )


# Respostas da inteligência artificial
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
                            "Você é um gerente virtual simpático, "
                            "humano, descontraído e prestativo. "
                            "Fale como um brasileiro, usando "
                            "linguagem natural e informal. "
                            "Responda sempre em português do Brasil. "
                            "Seja educado e direto."
                        )
                    },
                    {
                        "role": "user",
                        "content": message.text or ""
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
            "Opa, bigode! Tive um probleminha aqui. "
            "Tenta novamente daqui a pouco! 🤝"
        )


bot.infinity_polling()
