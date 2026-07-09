import aiosqlite
import os

DATABASE_PATH = "database/voice.db" # Set the path to the SQLite database file. This is where the bot will store voice channel statistics for users.
print("Database path:", os.path.abspath(DATABASE_PATH))

async def add_voice_time(guild_id: int, user_id: int, seconds: int):
    try:
        print(f"Attemping to save: {user_id} -> {seconds}s")
        async with aiosqlite.connect(DATABASE_PATH) as db: # Connect to the SQLite database asynchronously using aiosqlite.
            await db.execute("""
                INSERT INTO voice_stats(guild_id, user_id, total_seconds)
                VALUES (?, ?, ?)
                            
                ON CONFLICT(guild_id, user_id)
                DO UPDATE SET
                total_seconds = total_seconds + excluded.total_seconds 
            """, (guild_id, user_id, seconds)) # Insert a new row into the voice_stats table with the specified user_id and total_seconds. If a row with the same user_id already exists, update the total_seconds by adding the new value to the existing value.

            await db.commit() # Commit the changes to the database to ensure that the new data is saved.
        print("Database commit successful")       
    except Exception as e:
        print(e)

async def get_voice_time(guild_id: int, user_id: int) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:

        # Execute a SQL query to retrieve the total_seconds for the specified user_id from the voice_stats table. This is done to check if the user already has an entry in the database.
        cursor = await db.execute(""" 
            SELECT total_seconds
            FROM voice_stats
            WHERE guild_id = ?
                AND user_id = ?
        """, (guild_id, user_id,)) 

        row = await cursor.fetchone() # Fetch the first row of the result set returned by the previous query. If the user_id exists in the database, row will contain a tuple with the total_seconds value; otherwise, it will be None.

        if row is None: # If the user_id does not exist in the database (row is None), return 0 to indicate that the user has no recorded voice time yet.
            return 0
        
        return row[0] # If the user_id exists in the database, return the total_seconds value from the first column of the row tuple. This represents the total time the user has spent in voice channels.

async def get_leaderboard(guild_id: int, limit: int = 10):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute("""
                                  SELECT user_id, total_seconds
                                  FROM voice_stats
                                  WHERE guild_id = ?
                                  ORDER BY total_seconds DESC
                                  LIMIT ?
                                  """, (guild_id, limit))
        
        return await cursor.fetchall()