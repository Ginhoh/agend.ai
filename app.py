import net_fix
import asyncio
import logging
import os
import sys
from dotenv import load_dotenv
from telebot.async_telebot import AsyncTeleBot

load_dotenv()

obrigatorias = ["TELEBOT_API_KEY", "GOOGLE_API_KEY", "SUPABASE_URL", "SUPABASE_SECRET_KEY"]
faltando = [nome for nome in obrigatorias if not os.getenv(nome)]
if faltando:
    sys.exit(f"Variáveis de ambiente faltando: {', '.join(faltando)}")

from agent.brain import main

# IDs do Telegram autorizados, separados por vírgula. "*" libera para qualquer pessoa.
PERMITIDOS = {i.strip() for i in os.getenv("TELEGRAM_ALLOWED_IDS", "").split(",") if i.strip()}

bot = AsyncTeleBot(os.getenv("TELEBOT_API_KEY"))


def autorizado(msg) -> bool:
    return "*" in PERMITIDOS or str(msg.from_user.id) in PERMITIDOS


@bot.message_handler(commands=['start'])
async def start(msg):
    if not autorizado(msg):
        await bot.reply_to(msg, f"Acesso não autorizado. Seu ID é {msg.from_user.id}.")
        return
    await bot.reply_to(msg, "Bot Funcionando!")


@bot.message_handler(func=lambda message: True)
async def agent(msg):
    if not autorizado(msg):
        await bot.reply_to(msg, f"Acesso não autorizado. Seu ID é {msg.from_user.id}.")
        return
    try:
        # uma memória de conversa separada para cada chat
        resposta = await main(msg.text, f"telegram:{msg.chat.id}")
        await bot.reply_to(msg, resposta)
    except Exception:
        logging.exception("Falha ao responder o chat %s", msg.chat.id)
        await bot.reply_to(msg, "Tive um problema técnico. Tente novamente em alguns minutos.")


# infinity_polling volta a escutar sozinho depois de uma queda de rede
asyncio.run(bot.infinity_polling())
