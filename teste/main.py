import discord
from discord.ext import commands
import aiohttp

# Define o prefixo do bot (ex: !comando)
bot = commands.Bot(command_prefix="!")

# Função que pega piada da API
async def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as res:
            data = await res.json()
            return f"{data['setup']}\n{data['punchline']}"

# Comando
@bot.command()
async def piada(ctx):
    joke = await get_joke()
    await ctx.send(joke)

# Rodar o bot (coloque seu token aqui)
bot.run("SEU_TOKEN_AQUI")