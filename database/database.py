import aiosqlite 

DATABASE_PATH = "database/voice.db" # Set the path to the SQLite database file. This is where the bot will store voice channel statistics for users.

async def setup_database():
    async with aiosqlite.connect(DATABASE_PATH) as db: # Connect to the SQLite database asynchronously using aiosqlite. If the database file does not exist, it will be created automatically.
        await db.execute("""
                        CREATE TABLE IF NOT EXISTS voice_stats(
                            user_id INTEGER PRIMARY KEY, 
                            total_seconds INTEGER NOT NULL DEFAULT 0
                        )
                    """) # user_id INTEGER PRIMARY KEY = Discord IDs are integers(Primary key means 1 row per user)
                         # total_seconds INTEGER NOT NULL DEFAULT 0 = Total time spent in voice channels in seconds. It cannot be NULL and defaults to 0 if not specified.
               
        await db.commit()
    
    print("Database initialized")