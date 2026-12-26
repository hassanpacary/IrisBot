"""Guild admin service for guild cog.

Manage logics functions for admin-only commands. Like purge channel command.

© by hassanpacary
"""

# --- Standard library ---
import logging

# --- Third-party ---
import discord
from discord import TextChannel

# --- Internal ---
from bot.cogs.guild import guild_strings
from bot.services.guild import setup_admin_view
from bot.utils import db_manager


async def purge(
        interaction: discord.Interaction,
        amount: int,
        db: db_manager.DatabaseManager
) -> None:
    """Purges a given number of messages from the current channel.

    Args:
        interaction: The Discord interaction context.
        amount: The number of messages to delete.
        db: The database manager for retrieve guild settings.
    """
    guild_settings = await db.fetchone(
        "fetch_one",
        interaction.guild_id
    )

    if guild_settings is None:
        return

    assert isinstance(interaction.channel, TextChannel)

    if amount <= 0:
        await interaction.response.send_message(
            content=guild_strings.Purge.AMOUNT_TOO_LOW,
            ephemeral=True,
        )
        return

    max_amount = guild_settings["purge_amount"]
    if amount > max_amount:
        await interaction.response.send_message(
            content=guild_strings.Purge.AMOUNT_TOO_HIGH.format(
                max=max_amount,
            ),
            ephemeral=True,
        )
        return

    await interaction.response.defer(ephemeral=True)
    await interaction.channel.purge(limit=amount)
    await interaction.followup.send(
        guild_strings.Purge.WITH_SUCCESS.format(amount=str(amount)),
        ephemeral=True,
    )

    logging.info(
        "%s purged %s message(s) in #%s",
        interaction.user.name,
        amount,
        interaction.channel,
    )


async def setup_guild(
        interaction: discord.Interaction,
        db: db_manager.DatabaseManager
) -> None:
    """Display the guild settings and the buttons for configure it in a view.

    Insert the guild with default settings if is not registered yet.
    Retrieves guild settings in database
    and display the view containing embed and buttons.

    Args:
        interaction: The context instance.
        db: The database manager instance.
    """
    await db.execute("insert_guild", interaction.guild_id)
    settings = await db.fetchone("fetch_one", interaction.guild_id)

    view = setup_admin_view.SetupView(
        interaction=interaction,
        settings=settings,
        db=db
    )
    embed = await view.build_embed()

    await interaction.response.send_message(
        embed=embed,
        view=view,
        ephemeral=True,
    )
