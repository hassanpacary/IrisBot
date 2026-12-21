"""Core cog package.

Registers the CoreListeners cog, which handles bot lifecycle events.

© by hassanpacary
"""

# --- Standard library ---
import logging
import os

# --- Internal ---
from bot.cogs.core import core_commands, core_listeners


async def setup(bot) -> None:
    """Loads core cogs into the bot if its ACTIVE flag is TRUE
    in .env.

    Args:
        bot: The Discord bot instance.
    """
    if os.getenv("CORE_COG_ACTIVE"):
        await bot.add_cog(core_commands.CoreCommands(bot))
        await bot.add_cog(core_listeners.CoreListeners(bot))
        logging.info("Core cog loaded successfully")
