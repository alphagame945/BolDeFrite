import discord
from discord.ext import commands
from discord import app_commands
import asyncio
from datetime import datetime, timedelta

from utils.config import PARIS

class PostManagerModal(discord.ui.Modal):

    def __init__(self, channel, target_time=None):
        super().__init__(title="Post")

        self.channel = channel
        self.target_time = target_time

        self.title_input = discord.ui.TextInput(label="Titre")
        self.content_input = discord.ui.TextInput(
            label="Message",
            style=discord.TextStyle.paragraph
        )

        self.add_item(self.title_input)
        self.add_item(self.content_input)

    async def on_submit(self, interaction: discord.Interaction):

        await interaction.response.send_message(
            "✅ Programmé",
            ephemeral=True
        )

        if self.target_time:
            wait = (self.target_time - datetime.now(PARIS)).total_seconds()
            if wait > 0:
                await asyncio.sleep(wait)

        embed = discord.Embed(
            title=self.title_input.value,
            description=self.content_input.value,
            color=discord.Color.blue()
        )

        await self.channel.send(embed=embed)

class Posts(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="post_now")
    async def post_now(self, interaction: discord.Interaction, salon: discord.TextChannel):
        await interaction.response.send_modal(PostManagerModal(salon))

    @app_commands.command(name="post_at")
    async def post_at(self, interaction: discord.Interaction, salon: discord.TextChannel, heure: str):

        try:
            parsed = datetime.strptime(heure, "%H:%M")
            now = datetime.now(PARIS)

            target = now.replace(
                hour=parsed.hour,
                minute=parsed.minute,
                second=0,
                microsecond=0
            )

            if target <= now:
                target += timedelta(days=1)

            await interaction.response.send_modal(PostManagerModal(salon, target))

        except:
            await interaction.response.send_message("Format HH:MM", ephemeral=True)

async def setup(bot):
    await bot.add_cog(Posts(bot))