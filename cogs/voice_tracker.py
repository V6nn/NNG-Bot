from discord.ext import commands
from database.voice import add_voice_time
from utils.time import format_duration
import time

class VoiceTracker(commands.Cog):
    """Tracks voice channel activity."""

    def __init__(self,bot):
        self.bot = bot

        # Tracks users in voice channels
        self.active_sessions = {}  # Dictionary to track active voice sessions. The keys are user IDs, and the values are the datetime when the user joined the voice channel.

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after): # This event is triggered whenever a user's voice state changes, such as joining, leaving, or switching voice channels.
     
        # Ignore bots
        if member.bot:
            return
        
        # User joined VC
        if before.channel is None and after.channel is not None: # Check if the user was not in a voice channel before (before.channel is None) and is now in a voice channel (after.channel is not None).
            self.active_sessions[member.id] = time.time() # Record the current UTC time when the user joined the voice channel.
            print(f"{member} joined {after.channel}")
            print(self.active_sessions) 

        # User left VC
        elif before.channel is not None and after.channel is None: # Check if the user was in a voice channel before (before.channel is not None) and is now not in a voice channel (after.channel is None).
            joined_at = self.active_sessions.pop(member.id, None) # Remove the user's entry from the active_sessions dictionary and get the time they joined. If the user was not tracked, joined_at will be None.
            
            if joined_at is None: # If the user was not tracked (joined_at is None), it means they were not recorded as having joined a voice channel, so we cannot calculate the duration they spent in the channel. In this case, we simply return and do not proceed with further calculations or database updates.
                return            

            duration = int(time.time() - joined_at) # Calculate the duration the user spent in the voice channel by subtracting the time they joined (joined_at) from the current time (datetime.now()).

            await add_voice_time(member.guild.id, member.id, duration) # type: ignore # Call the add_voice_time function to update the user's total voice time in the database.

            print(f"{member} spent {format_duration(duration)} gooning") 

        # User switched VC
        elif before.channel != after.channel: # Check if the user was in a different voice channel before (before.channel is not equal to after.channel) and is now in a new voice channel (after.channel is not None).
            print(f"{member} moved from {before.channel} to {after.channel}")

async def setup(bot):
    await bot.add_cog(VoiceTracker(bot)) # Add the VoiceTracker cog to the bot. This function is called when the cog is loaded.