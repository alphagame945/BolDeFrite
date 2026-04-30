import discord
from discord.ext import commands
from utils.config import CATEGORY_NAME, SHIP_TYPES, SHIP_CATEGORY_NAMES

class Voice(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.hub_channels = []

    @commands.Cog.listener()
    async def on_ready(self):
        for guild in self.bot.guilds:

            category = discord.utils.get(
                guild.categories,
                name=CATEGORY_NAME
            )

            if not category:
                category = await guild.create_category(CATEGORY_NAME)

            for name in SHIP_TYPES:
                channel = discord.utils.get(
                    guild.voice_channels,
                    name=name
                )

                if not channel:
                    channel = await guild.create_voice_channel(
                        name,
                        category=category
                    )

                if channel.id not in self.hub_channels:
                    self.hub_channels.append(channel.id)

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):

        if after.channel and after.channel.id in self.hub_channels:
            data = SHIP_TYPES.get(after.channel.name)
            if not data:
                return

            guild = member.guild

            cat = discord.utils.get(
                guild.categories,
                name=data["name"]
            )

            if not cat:
                cat = await guild.create_category(data["name"])

            new_channel = await guild.create_voice_channel(
                name=f"{data['emoji']} {data['name']} de {member.display_name}",
                category=cat,
                user_limit=data["limit"]
            )

            await member.move_to(new_channel)

        if before.channel and before.channel.id not in self.hub_channels:
            category = before.channel.category

            if (
                category
                and category.name in SHIP_CATEGORY_NAMES
                and len(before.channel.members) == 0
            ):
                await before.channel.delete()

                if len(category.channels) == 0:
                    await category.delete()

async def setup(bot):
    await bot.add_cog(Voice(bot))