from discord.ext import commands # Import the commands extension from discord.py, which allows for the creation of command-based bots.
from config import DEV_MODE

class Events(commands.Cog):
    """Handles general bot events."""

    def __init__(self, bot): # When bot lods this cog it gives us object and save as self.bot
        self.bot = bot  # Store the bot instance for later use.

    @commands.Cog.listener() # Tell discord.py next function is an event listener for the bot.
    async def on_ready(self):
        print("=" * 40)
        print(f"Logged in as {self.bot.user}")
        print(f"Bot ID: {self.bot.user.id}")
        print(f"Mode: {'Development' if DEV_MODE else 'Production'}")
        print("=" * 40)

async def setup(bot): # Install the cog into the bot. This function is called when the cog is loaded.
    await bot.add_cog(Events(bot))