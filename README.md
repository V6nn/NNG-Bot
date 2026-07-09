# Voice Tracker Bot

A Discord bot built with `discord.py` that tracks members' voice channel activity and stores statistics using SQLite.

## Current Features

### Voice Activity Tracking

* Tracks the amount of time members spend in voice channels.
* Automatically records completed voice sessions.
* Supports tracking multiple users simultaneously.
* Ignores bot accounts.

### Voice Statistics

* `/voice` slash command to view your own total voice time.
* Supports viewing another member's total voice time.
* Displays voice time in a human-readable format (seconds, minutes, hours, and days).

### Database

* Uses SQLite for persistent storage.
* Automatically creates the required database and tables on startup.
* Updates existing records instead of creating duplicate entries.

### Slash Commands

* Built using Discord Application Commands.
* Supports fast guild syncing for development.

### Project Structure

* Modular architecture using Discord.py Cogs.
* Separated command, event, utility, and database modules.
* Environment variables managed through a `.env` file.

### Current Limitations
* Currently configured for a single development server using guild-specific slash command syncing.
* Active voice sessions are not restored if the bot restarts while members are connected to a voice channel.

## Planned Features

* Voice leaderboards
* Voice leveling system
* Join-to-create voice channels
* Temporary voice channels
* AFK system
* Voice achievements
* Statistics dashboard
* Multi-server support
* 24/7 deployment support
