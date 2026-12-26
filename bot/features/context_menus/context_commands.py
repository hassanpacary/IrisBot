"""Context menus commands.

Contains context commands for quote a specific user with the context menu.
Context menu commands appear when a user right-clicks a message or user.

© by hassanpacary
"""

# --- Forward references ---
from __future__ import annotations

# --- Standard library ---
import logging
from typing import cast, TYPE_CHECKING

# --- Third-party ---
import discord
from discord import app_commands

# --- Internal ---
from bot.cogs.fun import fun_config
from bot.services.fun import quote_service

if TYPE_CHECKING:
    from bot.core import bot as b


@app_commands.context_menu(name=fun_config.Quote.CONTEXT_MENU)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=False)
async def quote_context(
        interaction: discord.Interaction,
        message: discord.Message,
) -> None:
    """Quotes a message via the right-click context menu.

    Args:
        interaction: The Discord interaction context.
        message: The target message to quote.
    """
    logging.info(
        "%s used quote context menu command on a message",
        interaction.user.name,
    )

    bot = cast("b.Bot", interaction.client)
    await quote_service.quote_user_by_context(
        interaction=interaction, message=message, db=bot.guilds_db
    )
