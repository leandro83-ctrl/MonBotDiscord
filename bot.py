import os
import discord
from discord import app_commands

TOKEN = os.getenv("TOKEN")

class Client(discord.Client):    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = Client()

@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user}")

@client.tree.command(name="ping", description="Teste le bot")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong !")

client.run(TOKEN)