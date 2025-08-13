import discord
from discord.ext import commands
import os
import json

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

# Simple JSON database
DB_FILE = "data.json"
if not os.path.exists(DB_FILE):
    with open(DB_FILE, "w") as f:
        json.dump({"users": {}}, f)

def get_db():
    with open(DB_FILE) as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)

@bot.event
async def on_ready():
    print(f"{bot.user.name} is online! 🚀")

@bot.tree.command(name="profile", description="Check your balance")
async def profile(interaction: discord.Interaction):
    data = get_db()
    user_id = str(interaction.user.id)
    
    if user_id not in data["users"]:
        data["users"][user_id] = {"money": 0, "tasks": 0}
        save_db(data)
    
    await interaction.response.send_message(
        f"**{interaction.user.name}'s Profile**\n"
        f"💰 Money: ${data['users'][user_id]['money']}\n"
        f"✅ Tasks Done: {data['users'][user_id]['tasks']}"
    )

@bot.tree.command(name="daily", description="Claim daily reward")
async def daily(interaction: discord.Interaction):
    data = get_db()
    user_id = str(interaction.user.id)
    
    if user_id not in data["users"]:
        data["users"][user_id] = {"money": 0, "tasks": 0}
    
    data["users"][user_id]["money"] += 2
    save_db(data)
    await interaction.response.send_message("✅ You claimed **$2 daily reward!**")

bot.run(os.getenv("DISCORD_TOKEN"))
