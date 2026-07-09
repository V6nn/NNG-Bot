import os
from dotenv import load_dotenv

# ENVIRONMENT VARIABLES
load_dotenv() # Load environment variables from the .env file
TOKEN = os.getenv("TOKEN") 
guild_id = os.getenv("GUILD_ID")
DEV_MODE = os.getenv("DEV_MODE", "true").lower() == "true"

# Check if the TOKEN environment variable is set. If not, raise a RuntimeError. (TYPE CHECK BULLSHIT)
if TOKEN is None:
    raise RuntimeError("TOKEN was not found in the .env file.")

if guild_id is None:
    raise RuntimeError("GUILD_ID was not found in the .env file")

GUILD_ID = int(guild_id)