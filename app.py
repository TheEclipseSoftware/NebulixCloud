import os
import discord
from discord.ext import commands
from datetime import timedelta

# ---------- CONFIG ----------
TOKEN = os.getenv("DISCORD_TOKEN")  # use env variable
PREFIX = "!"
BOT_NAME = "Nebulix"
OWNER_ID = 1436611268625563681  # your Discord user ID

# ---------- INTENTS ----------
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# ---------- HELPER ----------
def is_owner(ctx):
    return ctx.author.id == OWNER_ID

# ---------- EVENTS ----------
@bot.event
async def on_ready():
    activity = discord.Game(name="☁️ NebulixCloud")
    await bot.change_presence(status=discord.Status.online, activity=activity)
    print(f"✅ {BOT_NAME} is online as {bot.user}")

# ---------- OWNER-ONLY COMMANDS ----------
@bot.command()
@commands.check(is_owner)
async def ping(ctx):
    await ctx.send(f"🏓 Pong! {round(bot.latency*1000)}ms")

@bot.command()
@commands.check(is_owner)
async def ban(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 **{member}** banned\n📝 Reason: {reason}")

@bot.command()
@commands.check(is_owner)
async def kick(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.kick(reason=reason)
    await ctx.send(f"👢 **{member}** kicked\n📝 Reason: {reason}")

@bot.command()
@commands.check(is_owner)
async def mute(ctx, member: discord.Member, minutes: int, *, reason="No reason provided"):
    await member.timeout(timedelta(minutes=minutes), reason=reason)
    await ctx.send(f"🔇 **{member}** muted for **{minutes} minutes**\n📝 Reason: {reason}")

@bot.command()
@commands.check(is_owner)
async def unmute(ctx, member: discord.Member):
    await member.timeout(None)
    await ctx.send(f"🔊 **{member}** unmuted")

# ---------- ERROR HANDLING ----------
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CheckFailure):
        await ctx.send("❌ You are not allowed to use this bot.")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ You don't have permission to use this command.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("⚠️ Missing arguments.")
    else:
        await ctx.send("⚠️ An error occurred.")
        print(error)

# ---------- RUN BOT ----------
bot.run(TOKEN)
