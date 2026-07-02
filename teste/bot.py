import discord
from discord.ext import commands
import aiohttp

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print('------'*10)
    print(f'IAGO >>>Logged in as {bot.user} (ID: {bot.user.id})')
    print('------'*10)

@bot.command()
async def lembretes(cxt):
    await cxt.send("Não descarte embalagens sem pensar.")

@bot.command()
async def papel_higienico(cxt):
    await cxt.send("Economize na hora de usar papel higienico.")

@bot.command()
async def reutilizar_garrafa(cxt):
    await cxt.send("Reutilize garrafas pet na hora de beber água.")

# Rodar o bot (coloque seu token aqui)
bot.run("")
