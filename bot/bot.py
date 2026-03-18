import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def load_extensions():
    await bot.load_extension("events")

@bot.event
async def setup_hook():
    await load_extensions()

if __name__ == "__main__":
    
    import sys
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from database import db_manager

    db_manager.init_db()
    
    if TOKEN:
        bot.run(TOKEN)
    else:
        print("Erreur : Le token Discord est introuvable. Verifie ton fichier .env.")