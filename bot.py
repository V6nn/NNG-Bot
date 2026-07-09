import os
import asyncio

import discord 
from discord.ext import commands # import the commands extension from discord.py, which allows for the creation of command-based bots.
from dotenv import load_dotenv # dotenv is a library that allows you to load environment variables from a .env file into your Python application. This is useful for keeping sensitive information, such as API keys and tokens, out of your source code.
from database.database import setup_database # Import the setup_database function from the database module to initialize the SQLite database.
from config import TOKEN, GUILD_ID, DEV_MODE


# DISCORD INTENTS
# Create an instance of the bot with the specified intents
intents = discord.Intents.default()

intents.members = True  # leaderboards
intents.voice_states = True  # voice channel tracking
intents.message_content = True  # message content tracking

# BOT CLASS
# Define a custom bot class that inherits from commands.Bot. This allows us to customize the bot's behavior and add additional functionality.
class VoiceTrackerBot(commands.Bot):
# TODO Implement graceful shutdown saving
#     - Add shutdown() method to VoiceTracker cog
#     - Save users currently in voice channels before bot closes
#     - Calculate active session duration using join timestamps
#     - Add saved time to voice_stats database 

    async def setup_hook(self):
        await setup_database() # Initialize the database by calling the setup_database function, which creates the necessary tables if they do not exist.

        # Load Cogs
        for filename in os.listdir("./cogs"): # List all files in the "cogs" directory and iterate through them to load each cog (extension) into the bot.
            if filename.endswith(".py") and not filename.startswith("__"): # Check if the file is a Python file (ends with .py) and does not start with "__" (to exclude special files like __init__.py). If both conditions are met, load the cog using await self.load_extension and print a message indicating that the cog has been loaded.
                await self.load_extension(f"cogs.{filename[:-3]}") # Load the cog (extension) by specifying its module path. The filename[:-3] removes the ".py" extension from the filename to get the module name.
                print(f"Loaded cog: {filename}")

# TODO create leaderboards function cogs/leaderboard.py
        # Quick switch system from dev mode(instant updates) to production mode (1 hour updates) updates in dc server cmds
        if DEV_MODE:
            guild = discord.Object(id=GUILD_ID)
            synced = await self.tree.sync(guild=guild)
            print(f"[DEV MODE] Synced {len(synced)} guild command(s).")
        else:
            synced = await self.tree.sync()
            print(f"[PRODUCTION] Synced {len(synced)} guild command(s).")

        for command in synced:
            print(command.name)
        
# MAIN FUNCTIONS
# Create an instance of the VoiceTrackerBot class with the specified command prefix and intents. The command prefix is set to '!', which means that commands will be invoked using this prefix (e.g., !command).
bot = VoiceTrackerBot(
    command_prefix='!',
    intents=intents
)

async def main(): # Define the main function to load the cog and start the bot
    async with bot: # Use an asynchronous context manager to ensure proper cleanup of resources when the bot is stopped.
        await bot.start(TOKEN) # Start the bot using the provided token.    # type: ignore

asyncio.run(main()) # Run the main function to start the bot