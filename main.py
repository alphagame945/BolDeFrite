import discord
from discord.ext import commands
import asyncio
import os
from flask import Flask
from threading import Thread

from utils.config import TOKEN
from utils.logger import setup_logger

app = Flask('')

@app.route('/')
def home():
    return "Bot actif"

def run():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True
    t.start()

logger = setup_logger()

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True
        intents.voice_states = True
        intents.message_content = True

        super().__init__(
            command_prefix="!",
            intents=intents
        )

    async def setup_hook(self):
        for file in os.listdir("./cogs"):
            if file.endswith(".py"):
                await self.load_extension(f"cogs.{file[:-3]}")
        await self.tree.sync()
        logger.info("Cogs chargés et slash commands synchronisées")

bot = MyBot()

@bot.event
async def on_ready():
    logger.info(f"Connecté en tant que {bot.user}")

if TOKEN:
    keep_alive()
    bot.run(TOKEN)
else:
    logger.error("Token manquant.")