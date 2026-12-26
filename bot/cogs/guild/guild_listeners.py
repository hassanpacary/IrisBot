"""Listeners cog for guild events.

Contains listeners for user join (welcome messager), user remove (goodbye message),
user message delete or edited (logs).

© by hassanpacary
"""

# --- Forward references ---
from __future__ import annotations

# --- Standard library ---
import logging
from typing import TYPE_CHECKING

# --- Third-party ---
import discord
from discord.ext import commands

# --- Internal ---
from bot.services.guild import guild_service

if TYPE_CHECKING:
    from bot.core import bot as b


class GuildListeners(commands.Cog):
    """Cog containing passive guild listeners.

    Attributes:
        bot: The custom Discord bot instance.
    """

    def __init__(self, bot: b.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild) -> None:
        """Listen for the bot joining a new guild.

        Registers the guild with default settings.

        Args:
            guild: The guild the bot just joined.
        """
        logging.info("Bot joined guild: %s (%s)", guild.name, guild.id)
        await self.bot.guilds_db.execute("insert_guild", guild.id)

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        """Listen for user joins the server.

        Sends a welcome message when a new user joins the server.

        Args:
            member: The guild member who joined the guild.
        """
        logging.info("New user joined: %s", member.name)
        await guild_service.welcome(bot=self.bot, member=member, db=self.bot.guilds_db)

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member) -> None:
        """Listen for user leaves the server.

        Sends a goodbye message when a user leaves the server.

        Args:
            member: The guild member who left the guild.
        """
        logging.info("User left server: %s", member.name)
        await guild_service.goodbye(bot=self.bot, member=member, db=self.bot.guilds_db)

    @commands.Cog.listener()
    async def on_message_delete(self, message: discord.Message) -> None:
        """Listen for deleted message.

        Logs a message when it is deleted.

        Args:
            message: The deleted Discord message.
        """
        if message.author.bot:
            return

        logging.info(
            "Message deleted in #%s by %s",
            message.channel,
            message.author.name,
        )
        await guild_service.log_deleted_message(
            bot=self.bot, message=message, db=self.bot.guilds_db
        )

    @commands.Cog.listener()
    async def on_message_edit(
        self,
        message_before: discord.Message,
        message_after: discord.Message,
    ) -> None:
        """Listen for edited message.

        Logs a message when it is edited.

        Args:
            message_before: The message content before the edit.
            message_after: The message content after the edit.
        """
        if message_before.author.bot:
            return

        logging.info(
            "Message edited in #%s by %s",
            message_before.channel,
            message_before.author.name,
        )
        await guild_service.log_edited_message(
            bot=self.bot,
            message_before=message_before,
            message_after=message_after,
            db=self.bot.guilds_db
        )
