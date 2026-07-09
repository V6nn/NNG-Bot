import discord
from discord.ext import commands
from discord import app_commands

from database.voice import get_voice_time
from utils.time import format_duration
import time

class Stats(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Define a slash command named "voice" that allows users to view their total voice time. The command is registered with the bot and can be invoked by users in Discord.
    @app_commands.guild_only()
    @app_commands.command(
        name="voice",
        description="View yours/other users total voice time."
    )


    async def voice(self, interaction: discord.Interaction, member: discord.Member | discord.User | None = None): # This is the function that will be called when a user invokes the /voice command. It takes an interaction object as an argument, which contains information about the command invocation, such as the user who invoked it and the channel it was invoked in.
        print("/voice command executed")

        if member is None:
            member = interaction.user # If no member is specified in the command, default to the user who invoked the command.

        if interaction.guild is None:
            await interaction.response.send_message(
                "This command can only be used in a server.",
                ephemeral=True
            )
            return
        
        seconds = await get_voice_time(interaction.guild.id, member.id) # Retrieve the total voice time for the specified member from the database using the get_voice_time function. This function queries the database and returns the total time spent in voice channels for the user with the given ID.

        # Get voice_tracker cog
        voice_tracker = self.bot.get_cog("VoiceTracker")
        print("VoiceTracker cog:", voice_tracker)

        if voice_tracker:
            print("Active sessions:", voice_tracker.active_sessions)

        # If member in VC, update current session time
        if voice_tracker and member.id in voice_tracker.active_sessions:
            joined_at = voice_tracker.active_sessions[member.id]
            current_session = int(time.time() - joined_at)
            seconds += current_session

        formatted = format_duration(seconds) # Format the total voice time in seconds into a human-readable string using the format_duration function. This function converts the total seconds into a more user-friendly format, such as hours, minutes, and seconds.

        await interaction.response.send_message( # Send a response message back to the user who invoked the command. The message will contain the user's total voice time in a formatted string.
            f"**Total Gooning Time for {member.display_name}:** {formatted}"
        )

async def setup(bot): # This function is called when the cog is loaded. It adds the Stats cog to the bot, allowing the bot to handle the /voice command and provide users with their total voice time.
    await bot.add_cog(Stats(bot)) 