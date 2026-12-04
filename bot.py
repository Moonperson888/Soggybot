import os
import random
import discord
from discord.ext import commands

TOKEN = os.environ["DISCORD_TOKEN"]
CAT_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cats")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

def get_cat_images():
    return [
        f for f in os.listdir(CAT_FOLDER)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp"))
    ]

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Soggybot online as {bot.user}!")

@bot.tree.command(name="soggy", description="Summon a soggy cat")
async def soggy(interaction: discord.Interaction, name: str = None):
    images = get_cat_images()
    if not images:
        await interaction.response.send_message("No soggy cats in the `cats` folder yet!")
        return

    if name:
        match = next((f for f in images if os.path.splitext(f)[0].lower() == name.lower()), None)
        chosen = match if match else random.choice(images)
    else:
        chosen = random.choice(images)

    await interaction.response.send_message(file=discord.File(os.path.join(CAT_FOLDER, chosen)))

bot.run(TOKEN)

