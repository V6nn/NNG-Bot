from discord.ext import commands

class VoiceTracker(commands.Cog):
    """Tracks voice channel activity."""

    def __init__(self,bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after): # This event is triggered whenever a user's voice state changes, such as joining, leaving, or switching voice channels.
     
        # Ignore bots
        if member.bot:
            return
        
        # User joined VC
        if before.channel is None and after.channel is not None: # Check if the user was not in a voice channel before (before.channel is None) and is now in a voice channel (after.channel is not None).
            print(f"{member} joined {after.channel}") 

        # User left VC
        elif before.channel is not None and after.channel is None: # Check if the user was in a voice channel before (before.channel is not None) and is now not in a voice channel (after.channel is None).
            print(f"{member} left {before.channel}")

        # User switched VC
        elif before.channel != after.channel: # Check if the user was in a different voice channel before (before.channel is not equal to after.channel) and is now in a new voice channel (after.channel is not None).
            print(f"{member} moved from {before.channel} to {after.channel}")

async def setup(bot):
    await bot.add_cog(VoiceTracker(bot)) # Add the VoiceTracker cog to the bot. This function is called when the cog is loaded.