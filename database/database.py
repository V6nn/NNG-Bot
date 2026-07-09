import aiosqlite 

DATABASE_PATH = "database/voice.db" # Set the path to the SQLite database file. This is where the bot will store voice channel statistics for users.

async def setup_database():
    async with aiosqlite.connect(DATABASE_PATH) as db: # Connect to the SQLite database asynchronously using aiosqlite. If the database file does not exist, it will be created automatically.
        await db.execute("""
                CREATE TABLE IF NOT EXISTS voice_stats(
                        guild_id INTEGER NOT NULL,
                        user_id INTEGER NOT NULL,
                        total_seconds INTEGER NOT NULL DEFAULT 0,
                         
                        PRIMARY KEY (guild_id, user_id)
                        )
                """)
           
        await db.commit()
    
    print("Database initialized")