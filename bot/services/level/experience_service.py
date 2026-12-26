"""experience service for level cog.

Manage logics functions for granting experience on user by on_message event
(or giving admin-only command).

© by hassanpacary
"""

# --- Standard library ---
import random

# --- Third-party ---
import discord

# --- Internal ---
from bot.cogs.level import level_strings
from bot.utils import db_manager, discord_utils


async def _calcul_next_level(
        guild_id: int,
        level: int,
        next_level: int,
        guild_db: db_manager.DatabaseManager
) -> int:
    """Calculate the XP required to reach the next level.

    Formula: next_level + (level * _XP_PER_LEVEL_MULTIPLIER)

    Args:
        guild_id: The ID of the guild the user is leveling up in.
        level: The current level after leveling up.
        next_level: The previous XP threshold.
        guild_db: The database manager for retrieve guild settings

    Returns:
        The new XP threshold for the next level.
    """
    guild_settings = await guild_db.fetchone(
        "fetch_one",
        guild_id
    )

    if guild_settings is None:
        return None

    return int(
        next_level + (level * guild_settings["xp_multiplier"]),
    )


async def _check_level_up(  # pylint: disable=too-many-arguments, too-many-positional-arguments
        ctx: discord.Message | discord.Interaction,
        guild_id: int,
        xp: int,
        level: int,
        next_level: int,
        user: discord.Member | discord.User,
        level_db: db_manager.DatabaseManager,
        guild_db: db_manager.DatabaseManager,
) -> bool:
    """Checks if the user has leveled up and updates the database accordingly.

    Loops until XP is below the next level threshold, incrementing the level
    and recalculate the threshold each iteration.

    Args:
        ctx: The Discord message or interaction context.
        guild_id: The ID of the guild the level belongs to.
        xp: The user's current XP after the addition.
        level: The user's current level.
        next_level: The XP required to reach the next level.
        user: The Discord user or member being checked.
        level_db: The level database manager for level data.
        guild_db: The guild database manager for retrieve guild settings.

    Returns:
        True if the user leveled up at least once, False otherwise.
    """
    level_up = False

    while xp >= next_level:
        xp -= next_level
        level += 1
        next_level = await _calcul_next_level(
            guild_id=guild_id, level=level, next_level=next_level, guild_db=guild_db
        )

        await level_db.execute(
            "update_level",
            xp,
            level,
            next_level,
            guild_id,
            user.id,
        )

        level_up = True

    if level_up:
        if isinstance(ctx.channel, discord.TextChannel):
            channel = await discord_utils.get_channel_by_ctx(
                ctx=ctx,
                channel_id=ctx.channel.id,
            )
            await channel.send(
                content=level_strings.LEVEL_UP.format(
                    user=user.display_name,
                    level=level,
                )
            )

    return level_up


async def apply_xp( # pylint: disable=too-many-arguments, too-many-positional-arguments
        ctx: discord.Message | discord.Interaction,
        guild_id: int,
        user_id: int,
        xp_add: int,
        user: discord.Member | discord.User,
        level_db: db_manager.DatabaseManager,
        guild_db: db_manager.DatabaseManager
) -> None:
    """Fetches the user from DB, inserts if absent, applies XP and checks level up.

    Args:
        ctx: The Discord message or interaction context.
        guild_id: The ID of the guild the XP is earned in.
        user_id: The Discord user ID to update.
        xp_add: The amount of XP to add.
        user: The Discord user or member instance.
        level_db: The level database manager for level data.
        guild_db: The guild database manager for retrieve guild settings.
    """
    user_db = await level_db.fetchone("fetch_one", guild_id, user_id)

    if not user_db:
        await level_db.execute("insert_user", guild_id, user_id)
        user_db = await level_db.fetchone("fetch_one", guild_id, user_id)

    if user_db is not None:
        xp = int(user_db["xp"]) + xp_add
        level = user_db["level"]
        next_level = user_db["next_level"]

        level_up = await _check_level_up(
            ctx=ctx,
            guild_id=guild_id,
            xp=xp,
            level=level,
            next_level=next_level,
            user=user,
            level_db=level_db,
            guild_db=guild_db
        )

        if not level_up:
            await level_db.execute("update_xp", xp, guild_id, user_id)


async def grant_xp_on_message(
        message: discord.Message,
        level_db: db_manager.DatabaseManager,
        guild_db: db_manager.DatabaseManager
) -> None:
    """Grants a random amount of XP to the message author.

    Called on every user message via on_message listener.

    Args:
        message: The incoming Discord message.
        level_db: The level database manager for level data
        guild_db: The guild database manager for retrieve guild settings.
    """
    if message.guild is None:
        return

    guild_settings = await guild_db.fetchone(
        "fetch_one",
        message.guild.id
    )

    if guild_settings is None:
        return

    xp_add = random.randint(1, guild_settings["xp_random"])

    await apply_xp(
        ctx=message,
        guild_id=message.guild.id,
        user_id=message.author.id,
        xp_add=xp_add,
        user=message.author,
        level_db=level_db,
        guild_db=guild_db
    )
