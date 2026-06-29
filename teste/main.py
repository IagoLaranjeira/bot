import discord
from discord.ext import commands
import aiohttp

bot = commands.Bot(command_prefix="$")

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
bot.run("MTUyMTIzOTQwMTU0NjM4NzQ3Ng.GwbpFZ.Lotp1rnuLrGg3LkompWVD6JRuujvMYt2PhQOE0")
