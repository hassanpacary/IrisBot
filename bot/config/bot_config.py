"""Core bot and guild configuration constants.

© by hassanpacary
"""

# Discord Intents list required by the bot.
INTENTS = {
    "members": True,
    "messages": True,
    "message_content": True,
}

# Guild of the bot - use for send users suggestions in this guild
BOT_GUILD = 594579103806390313

# Canal where the bot send users suggestion
CH_SUGGESTIONS = 1530882135601320096

# Reset time for the monthly quote festival.
# The festival resets on the first of every month at 6 p.m.
QUOTE_FEST_RESET_DAY = 1
QUOTE_FEST_RESET_HOUR = 18
QUOTE_FEST_RESET_MINUTE = 0
