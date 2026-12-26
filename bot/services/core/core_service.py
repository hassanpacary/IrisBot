"""Core service for core bot configuration.

Manage logics functions for database initialization
and Discord intents configuration.

© by hassanpacary
"""

# --- Forward references ---
from __future__ import annotations

# --- Standard library ---
import logging
from importlib.metadata import metadata, version
from typing import TYPE_CHECKING

# --- Third-party ---
import discord
from discord.utils import MISSING

# --- Internal ---
from bot.cogs.core import core_strings
from bot.config import assets_config, bot_config, colors_config
from bot.utils import discord_utils

if TYPE_CHECKING:
    from bot.core import bot as b


def build_intents() -> discord.Intents:
    """Builds a discord.Intents instance from bot_config.py.

    Only recognized intent names are applied, unknown keys are silently
    ignored to avoid AttributeError on invalid config entries.

    Returns:
        A configured discord.Intents instance.
    """
    intents = discord.Intents.default()
    for name, enabled in bot_config.INTENTS.items():
        if hasattr(intents, name):
            setattr(intents, name, enabled)
    return intents


async def init_databases(bot: b.Bot) -> None:
    """Connects to db and initializes all bot databases.

    Creates the required tables if they do not already exist.
    Called from setup_hook before any cog accesses the DBs.

    Args:
        bot: A bot instance exposing color_db and level_db managers.
    """
    await bot.colors_db.connect()
    bot.colors_db.load_queries(filename="colors.sql")
    await bot.colors_db.execute(query_name="create_table_colors")

    await bot.guilds_db.connect()
    bot.guilds_db.load_queries(filename="guilds.sql")
    await bot.guilds_db.execute(query_name="create_table_guilds")

    await bot.levels_db.connect()
    bot.levels_db.load_queries(filename="levels.sql")
    await bot.levels_db.execute(query_name="create_table_levels")

    logging.info("Databases initialized successfully")

async def send_suggestions(
        interaction: discord.Interaction,
        title: str,
        description: str
) -> None:
    """Send the user suggestion in the suggestions channel of the bot.

    Args:
        interaction: A discord.Interaction instance.
        title: The title of the suggestion.
        description: The description of the suggestion.
    """
    guild = interaction.client.get_guild(bot_config.BOT_GUILD)

    if guild is None:
        return

    channel = guild.get_channel(bot_config.CH_SUGGESTIONS)

    if not isinstance(channel, discord.TextChannel):
        return

    embed = await discord_utils.create_discord_embed(
        color=discord.Color(int(colors_config.RED, 16)),
        title=title,
        description=description,
        date=interaction.created_at,
        author=interaction.user.name,
        icon=interaction.user.avatar,
        footer_text=discord_utils.get_guild_name(guild=interaction.guild),
        footer_icon_url=discord_utils.get_guild_icon(guild=interaction.guild),
    )

    await channel.send(embed=embed)

    await interaction.response.send_message(
        content=core_strings.SUGGESTION_SEND,
        ephemeral=True,
    )


async def send_informations(interaction: discord.Interaction) -> None:
    """Send the information of the bot in an embed message.

    Args:
        interaction: A discord.Interaction instance.
    """
    banner = discord.File(assets_config.BANNER_PATH, filename="banner.png")
    iris_icon = discord.File(assets_config.IRIS_ICON_PATH, filename="iris_icon.png")

    embed = await discord_utils.create_discord_embed(
        color=discord.Color(int(colors_config.ORANGE, 16)),
        title=core_strings.Informations.TITLE,
        description=core_strings.Informations.DESCRIPTION,
        date=interaction.created_at,
        author=core_strings.Informations.AUTHOR,
        icon=str(getattr(interaction.user.avatar, "url", MISSING)),
        fields=[
            (core_strings.Informations.LIBELLE_VERSION, version("iris-bot")),
            (core_strings.Informations.LIBELLE_GITHUB, metadata("iris-bot")['summary']),
        ],
        thumbnail_url="attachment://iris_icon.png",
        image_url="attachment://banner.png",
        footer_text=discord_utils.get_guild_name(guild=interaction.guild),
        footer_icon_url=discord_utils.get_guild_icon(guild=interaction.guild),
    )

    await interaction.response.send_message(
        embed=embed,
        files=[banner, iris_icon],
    )
