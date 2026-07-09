import discord
from discord.ext import commands
from discord import app_commands

from database.voice import get_leaderboard
from utils.time import format_duration

class Leaderboard(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # ! Untested
    # Define a slash command named "leaderboard" that allows users to view the top 10 leaderboards. The command is registered with the bot and can be invoked by users in Discord.
    @app_commands.guild_only()
    @app_commands.command(
        name="leaderboard",
        description="View the voice leaderboard."
    )
        
    async def leaderboard(self, interaction: discord.Interaction): 
        if interaction.guild is None: # Type checker bullshit
            return
            
        rows = await get_leaderboard(interaction.guild.id)
        print(rows)

        await interaction.response.send_message(
            "Leaderboard coming soon..."
        )

async def setup(bot: commands.Bot): 
    await bot.add_cog(Leaderboard(bot))

