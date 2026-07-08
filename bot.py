import os
import asyncio

import discord 
from discord.ext import commands # import the commands extension from discord.py, which allows for the creation of command-based bots.
from dotenv import load_dotenv # dotenv is a library that allows you to load environment variables from a .env file into your Python application. 
                               #This is useful for keeping sensitive information, such as API keys and tokens, out of your source code.

load_dotenv() # Load environment variables from the .env file
TOKEN = os.getenv("TOKEN") 

# Check if the TOKEN environment variable is set. If not, raise a RuntimeError.
if TOKEN is None:
    raise RuntimeError("TOKEN was not found in the .env file.")

# Create an instance of the bot with the specified intents
intents = discord.Intents.default()

intents.members = True  # leaderboards
intents.voice_states = True  # voice channel tracking
intents.message_content = True  # message content tracking

# Create an instance of the bot with the specified command prefix and intents
bot = commands.Bot(
    command_prefix='!', 
    intents=intents
)

async def main(): # Define the main function to load the cog and start the bot
    async with bot: # Use an asynchronous context manager to ensure proper cleanup of resources when the bot is stopped.
        await bot.load_extension("cogs.events") # Load the events cog,(event listeners for the bot.)
        await bot.load_extension("cogs.voice_tracker") # Load the voice_tracker cog,(tracking voice channel activity.)
        await bot.start(TOKEN)  # Start the bot using the provided token.

asyncio.run(main())  # Run the main function to start the bot