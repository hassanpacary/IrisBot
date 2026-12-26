"""Commands cog for core slash commands.

Contains commands for user suggestions.

© by hassanpacary
"""

# --- Forward references ---
from __future__ import annotations

# --- Standard library ---
import logging
from typing import TYPE_CHECKING

# --- Third-party ---
import discord
from discord import app_commands
from discord.ext import commands

# --- Internal ---
from bot.cogs.core import core_config
from bot.services.core import core_service

if TYPE_CHECKING:
    from bot.core import bot as b


class CoreCommands(commands.Cog):
    """Cog containing core slash commands.

    Attributes:
        bot: The custom Discord bot instance.
    """

    def __init__(self, bot: b.Bot) -> None:
        self.bot = bot

    @app_commands.command(
        name=core_config.Suggestions.NAME,
        description=core_config.Suggestions.DESCRIPTION,
    )
    @app_commands.allowed_contexts(guilds=True, dms=False, private_channels=False)
    async def suggestion_command(
            self,
            interaction: discord.Interaction,
            title: str,
            description: str,
    ) -> None:
        """Send user suggestion in the suggestions channel.

        Args:
            interaction: The Discord interaction context.
            title: The title of the suggestion.
            description: The description of the suggestion.
        """
        logging.info(
            "%s used /suggestion slash command",
            interaction.user.name,
        )

        await core_service.send_suggestions(
            interaction=interaction,
            title=title,
            description=description
        )


    @app_commands.command(
        name=core_config.Informations.NAME,
        description=core_config.Informations.DESCRIPTION,
    )
    @app_commands.allowed_contexts(guilds=True, dms=False, private_channels=False)
    async def info_command(self, interaction: discord.Interaction) -> None:
        """Display bot information.

        Args:
            interaction: The Discord interaction context.
        """
        logging.info(
            "%s used /info slash command",
            interaction.user.name,
        )

        await core_service.send_informations(interaction=interaction)
