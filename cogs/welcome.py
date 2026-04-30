import discord
from discord.ext import commands
from utils.config import WELCOME_CHANNEL_ID, ROLE_ID

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        role = member.guild.get_role(ROLE_ID)

        if role:
            try:
                await member.add_roles(role)
            except Exception as e:
                print(e)

        channel = self.bot.get_channel(WELCOME_CHANNEL_ID)

        if channel:
            await channel.send(f"👋 Bienvenue {member.mention} !")

async def setup(bot):
    await bot.add_cog(Welcome(bot))