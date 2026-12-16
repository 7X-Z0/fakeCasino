import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import random

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

symbols = [1, 2, 3]

def SLOTS():
    roll = []
    results = []
    for i in range (0, 3):
        roll.append(random.choice(symbols))

    if roll[0] == roll[1] == roll[2]:
        results.append(roll)
        results.append("HOLY SHIT")
        return results
    else:
        results.append(roll)
        results.append("AHHH ALMOST ALMOST")
        return results

    
@bot.event
async def on_ready():
    print("Bot is ready")
    print('------')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith('kys'):
        await message.channel.send("Don't do that.")

    await bot.process_commands(message)


# !ping command
@bot.command()
async def ping(ctx):
    await ctx.send(f'Pong! {round(bot.latency * 1000)}ms')

# !roll command
@bot.command()
async def roll(ctx):
    rolling = SLOTS()

    await ctx.send(f'{rolling[0]}')
    await ctx.send(f'{rolling[1]}')

bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)

