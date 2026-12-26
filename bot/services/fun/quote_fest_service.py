"""Quote fest service for fun cog.

Manage logics functions for ending the quote festival task
(reset quote channel and announcement of the month winners).

© by hassanpacary
"""

# --- Standard library ---
from datetime import datetime, timezone

# --- Third-party ---
import discord
from dateutil.relativedelta import relativedelta

# --- Internal ---
from bot.cogs.fun import fun_strings
from bot.config import assets_config


async def _get_messages_of_month(channel: discord.TextChannel) -> list[discord.Message]:
    """Retrieves all messages posted in the fest channel during the last month.

    Args:
        channel: The Discord TextChannel to fetch history from.

    Returns:
        A list of discord.Message objects from the past month.
    """
    end_date = datetime.now(tz=timezone.utc)
    start_date = end_date - relativedelta(months=1)

    return [
        message async for message in channel.history(after=start_date, before=end_date)
    ]


async def _get_top_quoted_message(
    channel: discord.TextChannel,
) -> discord.Message:
    """Returns the most reacted message in the channel from the past month.

    Args:
        channel: The Discord TextChannel to search.

    Returns:
        The message with the highest total reaction count, or None if the
        channel has no messages from the past month.

    Raises:
        ValueError: If no quoted messages were found in the past month.
    """
    messages = await _get_messages_of_month(channel=channel)

    if not messages:
        raise ValueError("No quoted messages found for this month")

    return max(
        messages,
        key=lambda m: sum(reaction.count for reaction in m.reactions),
    )


async def announce_fest_winners(
        guild: discord.Guild, channel_id: int, role_id: int
) -> None:
    """Announces the most quoted message of the month in a guild and moves the role.

    Args:
        guild: The guild to announce the winners in.
        channel_id: ID of the guild's quotes channel.
        role_id: ID of the guild's "quote of the month" role, or 0/-1 if not set.
    """
    channel = guild.get_channel(channel_id)

    top_message = await _get_top_quoted_message(channel)
    if top_message is None or not top_message.embeds:
        return

    embed = top_message.embeds[0]
    ctx_user = embed.fields[0].value
    author_user = embed.fields[1].value

    quote_role = guild.get_role(role_id) if role_id > 0 else None
    if quote_role is not None:
        for member in quote_role.members:
            await member.remove_roles(quote_role, reason="Monthly quote reset")

        for member in (guild.get_member(ctx_user), guild.get_member(author_user)):
            if member is not None:
                await member.add_roles(quote_role, reason="Quote of the month")

    if isinstance(channel, discord.TextChannel):
        await channel.send(file=discord.File(fp=assets_config.SPLITTER_PATH))
        result_message = await channel.send(
            content=fun_strings.Quote.MONTH_RESULT.format(
                month=datetime.now(tz=timezone.utc).strftime("%B"),
                discloser=ctx_user,
                author=author_user,
            )
        )
        await result_message.reply(embed=embed)
        await channel.send(file=discord.File(fp=assets_config.SPLITTER_PATH))
