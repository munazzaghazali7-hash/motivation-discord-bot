import discord
from discord.ext import commands, tasks
import asyncio
import random

# --- Setup ---
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# --- Events ---
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

# --- Commands ---

# 1️⃣ Hello command
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hey {ctx.author.mention}! 👋 Let’s get productive today!")

# 2️⃣ Pomodoro command
@bot.command()
async def pomodoro(ctx, work_time: int = 25, break_time: int = 5):
    """Start a pomodoro timer. Example: !pomodoro 25 5"""
    await ctx.send(f" Pomodoro started! {work_time} minutes of focus 🔥")
    await asyncio.sleep(work_time * 60)
    await ctx.send(f"⏰ Time’s up! Take a {break_time}-minute break ☕")
    await asyncio.sleep(break_time * 60)
    await ctx.send("💪 Break over! Ready for another round? Type !pomodoro to restart!")

# 3️⃣ Motivate command
motivations = [
    "Keep going, you’re doing amazing! 💫",
    "Remember why you started. 💪",
    "You’ve got this! Every step counts 🧠",
    "Focus now, flex later 😎"
]

@bot.command()
async def motivate(ctx):
    quote = random.choice(motivations)
    await ctx.send(quote)

# 4️⃣ Remind command
@bot.command()
async def remindme(ctx, minutes: int, *, task: str):
    """Reminds you after X minutes. Example: !remindme 10 submit assignment"""
    await ctx.send(f"⏳ Got it! I’ll remind you in {minutes} minutes to **{task}**.")
    await asyncio.sleep(minutes * 60)
    await ctx.send(f"⏰ Reminder: {ctx.author.mention}, don’t forget to **{task}**!")

# 5️⃣ Stats command
@bot.command()
async def stats(ctx):
    embed = discord.Embed(
        title="📊 Study Bot Stats",
        description="A little productivity boost, one command at a time!",
        color=discord.Color.purple()
    )
    embed.add_field(name="Commands Available", value="!hello, !pomodoro, !motivate, !remindme, !stats")
    embed.add_field(name="Built With", value="Python 🐍 + discord.py 💬", inline=False)
    embed.set_footer(text="Stay focused, stay awesome 🌟")
    await ctx.send(embed=embed)

# --- Run bot ---
bot.run("DISCORD_BOT_TOKEN")

