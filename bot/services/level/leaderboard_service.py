"""Leaderboard service for level cog.

Manage logics functions for display users leaderboard of the guild.

© by hassanpacary
"""

# --- Standard library ---
import logging

# --- Third-party ---
import discord

# --- Internal ---
from bot.services.level import leaderboard_view
from bot.utils import db_manager


def _paginate(data: list, page_size: int) -> list[list]:
    """Splits a list into pages of a given size.

    Args:
        data: The flat list to paginate.
        page_size: The maximum number of items per page.

    Returns:
        A list of pages, each being a sublist of at most page_size items.
    """
    return [data[i:i + page_size] for i in range(0, len(data), page_size)]


async def display_leaderboard(
        interaction: discord.Interaction,
        level_db: db_manager.DatabaseManager,
        guild_db: db_manager.DatabaseManager,
) -> None:
    """Displays a paginated leaderboard embed with navigation buttons.

    Args:
        interaction: The Discord interaction context.
        level_db: The database manager for level data.
        guild_db: The database manager for retrieve guild settings.
    """
    guild_settings = await guild_db.fetchone(
        "fetch_one",
        interaction.guild_id
    )
    if guild_settings is None:
        return

    leaderboard_data = await level_db.fetchall(
        "fetch_leaderboard",
        interaction.guild_id
    )

    pages = _paginate(
        data=list(leaderboard_data),
        page_size=guild_settings["leaderboard_page_size"],
    ) or [[]]
    view = leaderboard_view.LeaderboardView(
        ctx=interaction,
        pages=pages,
        author=interaction.user,
    )
    embed = await view.build_embed()

    await interaction.response.send_message(embed=embed, view=view)

    logging.info("Leaderboard displayed with success")
