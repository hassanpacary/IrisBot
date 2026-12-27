"""Background task scheduler.

Contains all recurring tasks: activity rotation, monthly quote reset,
and deals notifications.

© by hassanpacary
"""

# --- Forward references ---
from __future__ import annotations

# --- Standard library ---
import logging
from typing import TYPE_CHECKING
from datetime import time, timezone, datetime

# --- Third-party ---
import discord
from discord.ext import tasks

# --- Internal ---
from bot.config import bot_config
from bot.services.fun import quote_fest_service
from bot.services.guild import activity_service, deals_service

if TYPE_CHECKING:
    from bot.core import bot as b


class TasksScheduler:
    """Manages and starts all bot background tasks.
    Each task is a discord.ext.tasks loop bound to this instance.

    Attributes:
        bot: The custom Discord bot instance.
    """

    def __init__(self, bot: b.Bot) -> None:
        self.bot = bot

    def start(self) -> None:
        """Starts all background tasks."""
        self.swap_activity_task.start()
        self.fest_end_task.start()
        self.check_deals_task.start()

    @tasks.loop(minutes=15)
    async def check_deals_task(self) -> None:
        """Task loop every hour.

        Checks videos games stores for discounted prices
        and sends them in a Discord channel.
        """
        try:
            await deals_service.check_deals(bot=self.bot, db=self.bot.guilds_db)
            logging.info("Videos games deals checked whis IsThereAnyDeals API.")
        except (KeyError, TypeError, discord.HTTPException):
            logging.error("check_deals_task failed.")

    @tasks.loop(
        time=time(
            hour=bot_config.QUOTE_FEST_RESET_HOUR,
            minute=bot_config.QUOTE_FEST_RESET_MINUTE,
            tzinfo=timezone.utc,
        )
    )
    async def fest_end_task(self) -> None:
        """Runs every day at the reset time, and acts only on the reset day.

        Announces the quote of the month in every guild that has a quotes channel.
        """
        if datetime.now(tz=timezone.utc).day != bot_config.QUOTE_FEST_RESET_DAY:
            return

        for guild_settings in await self.bot.guilds_db.fetchall("fetch_guilds_quotes"):
            guild = self.bot.get_guild(guild_settings["guild"])
            if guild is None:
                continue

            await quote_fest_service.announce_fest_winners(
                guild=guild,
                channel_id=guild_settings["ch_quotes"],
                role_id=guild_settings["quote_role"],
            )
            logging.info("Monthly quote fest ended for %s.", guild.name)


    @tasks.loop(hours=1)
    async def swap_activity_task(self) -> None:
        """Task loop every hour.

        Rotates the bot's Discord activity status.
        """
        await activity_service.set_bot_activity(bot=self.bot)
        logging.info("Bot activity swapped.")

    @check_deals_task.before_loop
    @fest_end_task.before_loop
    @swap_activity_task.before_loop
    async def before_task(self) -> None:
        """Wait until the bot is connected for start tasks."""
        await self.bot.wait_until_ready()
