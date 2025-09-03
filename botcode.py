import discord
import asyncio
import os

intents = discord.Intents.default()
intents.members = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_member_join(member):
    await asyncio.sleep(120)  # wait 2 minutes
    role = discord.utils.get(member.guild.roles, name="Civilian")
    if role not in member.roles:
        try:
            await member.kick(reason="No Civilian role in 2 minutes")
            print(f"⛔ Kicked {member.name}")
        except:
            print("❌ Could not kick (permissions or role issue).")

bot.run(os.getenv("TOKEN"))
