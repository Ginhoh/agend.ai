import net_fix
import os, asyncio, logging
import telebot
from dotenv import load_dotenv
from telebot.async_telebot import AsyncTeleBot

load_dotenv(override=True)                    # o .env passa a valer sobre o ambiente
telebot.logger.setLevel(logging.DEBUG)
logging.basicConfig(level=logging.DEBUG)

TOKEN = os.getenv("TELEBOT_API_KEY")
print("Token:", (TOKEN or "NÃO ENCONTRADO")[:10] + "...", "| tamanho:", len(TOKEN or ""))

bot = AsyncTeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
async def eco(message):
    print("RECEBI:", message.text)
    await bot.reply_to(message, "eco: " + message.text)

async def main():
    me = await bot.get_me()
    print("Conectado como @" + me.username)
    await bot.delete_webhook(drop_pending_updates=True)   # só para este teste
    await bot.polling()

asyncio.run(main())

# import socket, ssl, time

# host = "api.telegram.org"
# ctx = ssl.create_default_context()

# for fam, nome in ((socket.AF_INET, "IPv4"), (socket.AF_INET6, "IPv6")):
#     try:
#         ip = socket.getaddrinfo(host, 443, fam, socket.SOCK_STREAM)[0][4][0]
#         t = time.time()
#         with socket.create_connection((ip, 443), timeout=10) as s:
#             print(nome, "- TCP conectou em", ip)
#             with ctx.wrap_socket(s, server_hostname=host) as ss:
#                 print(nome, "- TLS OK", ss.version(), f"{time.time() - t:.1f}s")
#     except Exception as e:
#         print(nome, "- FALHOU:", type(e).__name__, e)