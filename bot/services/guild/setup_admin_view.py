"""Discord UI view for the setup command in guild cog.

Display all configuration parameters of the current guild.

© by hassanpacary
"""

# --- Third-party ---
import discord
from discord.ui import button, View
from discord.utils import MISSING

# --- Internal ---
from bot.cogs.guild import guild_strings
from bot.config import colors_config, bot_config
from bot.utils import discord_utils
from bot.utils import db_manager
from bot.utils.modal_factory import ModalFactory


async def _update_guild_db(
        guild_id: int, params: dict, db: db_manager.DatabaseManager
) -> None:
    """Update the current guild setting in the db.

    For each update inject all current guild settings, containing the current or news
    values.

    Args:
        guild_id: The id of the current guild.
        params: The updated guild data.
        db: The database manager.
    """
    params = {**params, "guild_id": guild_id}
    await db.execute("update_guild", params)


class SetupView(View):
    """Current guild setting view.

    Attributes:
        interaction: The Discord interaction context.
        settings: The settings configuration of the current guild.
        db: The database manager
    """

    def __init__(
        self,
        interaction: discord.Interaction,
        settings: dict,
        db: db_manager.DatabaseManager
    ) -> None:
        super().__init__()
        self.settings: dict = dict(settings)
        self.interaction = interaction
        self.db = db

    async def _refresh(self, updated_settings: dict) -> None:
        """Redraw the setting embed with the latest values and call _update_guild_db.

        Args:
            updated_settings: The updated data of the current guild.
        """
        self.settings.update(
            {key: value for key, value in updated_settings.items() if value is not None}
        )

        await _update_guild_db(
            guild_id=self.interaction.guild_id, params=self.settings, db=self.db
        )

        await self.interaction.edit_original_response(embed=await self.build_embed())

    def _get_channel_name(self, guild: discord.Guild, setting_key: str) -> str:
        """Return the name of the channel stored in column, or the 'not set up' text.

        Args:
            guild: The guild to get the channel from.
            setting_key: The setting key for retrieve the channel ID in settings dict.

        Returns:
            Channel name or 'not set up' text.
        """
        channel = guild.get_channel(self.settings[setting_key])
        return (
            channel.name
            if channel is not None
            else guild_strings.Setup.CHANNEL_NOT_SETUP
        )

    async def build_embed(self) -> discord.Embed:
        """Build an embed for the setup command.

        Returns:
            A fully constructed discord.Embed for the current guild configuration.
        """
        guild = self.interaction.guild

        if guild is None:
            return None

        quote_role = guild.get_role(self.settings["quote_role"])
        quote_role_name = (
            quote_role.name
            if quote_role is not None
            else guild_strings.Setup.ROLE_NOT_SETUP
        )

        return await discord_utils.create_discord_embed(
            color=discord.Color(int(colors_config.RED, 16)),
            title=guild_strings.Setup.TITLE.format(
                guild=discord_utils.get_guild_name(guild=self.interaction.guild)
            ),
            description=(
                guild_strings.Setup.DESCRIPTION.format(
                    ch_welcome=self._get_channel_name(guild, setting_key="ch_welcome"),
                    ch_goodbye=self._get_channel_name(guild, setting_key="ch_goodbye"),
                    ch_logs=self._get_channel_name(guild, setting_key="ch_logs"),
                    ch_quotes=self._get_channel_name(guild, setting_key="ch_quotes"),
                    ch_deals=self._get_channel_name(guild, setting_key="ch_deals"),
                    quote_reset_day=bot_config.QUOTE_FEST_RESET_DAY,
                    quote_reset_hours=bot_config.QUOTE_FEST_RESET_HOUR,
                    quote_reaction=self.settings["quote_reaction"],
                    quote_role=quote_role_name,
                    purge_amount=self.settings["purge_amount"],
                    itad_country=self.settings["itad_country"],
                    itad_filter=self.settings["itad_filter"],
                    xp_random=self.settings["xp_random"],
                    xp_multiplier=self.settings["xp_multiplier"],
                    leaderboard_page_size=self.settings["leaderboard_page_size"],
                    color_min_level=self.settings["color_min_level"],
                    color_position=self.settings["color_position"],
                )
            ),
            date=self.interaction.created_at,
            author=self.interaction.user.name,
            icon=str(getattr(self.interaction.user.avatar, "url", MISSING)),
            fields_is_inline=False,
            thumbnail_url=discord_utils.get_guild_icon(guild=self.interaction.guild),
            footer_text=discord_utils.get_guild_name(guild=self.interaction.guild),
            footer_icon_url=discord_utils.get_guild_icon(guild=self.interaction.guild),
        )

    async def build_modal(
        self,
        interaction: discord.Interaction,
        title: str,
        fields: dict[str, tuple[str, int, int, type]],
    ) -> None:
        """Open and manage a modal create with ModalFactory class for guild settings.

        Args:
            interaction: The interaction of the clicked button.
            title: Title of the modal.
            fields: Fields of the modal.
        """
        updated_data = await ModalFactory(title=title, fields=fields).ask(
            interaction=interaction
        )

        if updated_data is None:
            return

        await self._refresh(updated_settings=updated_data)

    @button(
        label=guild_strings.Setup.Modal.QUOTE_TITLE,
        style=discord.ButtonStyle.blurple,
        emoji="🎐"
    )
    async def quotes_button(
        self: "SetupView",
        interaction: discord.Interaction,
        _btn: discord.ui.Button,
    ) -> None:
        """Configure the quotes settings of the guild.

        Args:
            interaction: The interaction of the clicked button.
            _btn: The button that was clicked.
        """
        await self.build_modal(
            interaction,
            title=guild_strings.Setup.Modal.QUOTE_TITLE,
            fields={
                "quote_reset_day": (
                    guild_strings.Setup.Modal.QUOTE_RESET_DAY_LABEL,
                    self.settings["quote_reset_day"],
                    1,
                    31,
                    int,
                ),
                "quote_reset_hours": (
                    guild_strings.Setup.Modal.QUOTE_RESET_HOURS_LABEL,
                    self.settings["quote_reset_hours"],
                    0,
                    23,
                    int,
                ),
                "quote_reaction": (
                    guild_strings.Setup.Modal.QUOTE_REACTION_LABEL,
                    self.settings["quote_reaction"],
                    0,
                    255,
                    str,
                ),
                "ch_quotes": (
                    guild_strings.Setup.Modal.CH_QUOTES_LABEL,
                    self.settings["ch_quotes"],
                    0,
                    1,
                    discord.TextChannel,
                ),
                "quote_role": (
                    guild_strings.Setup.Modal.QUOTE_ROLE_LABEL,
                    self.settings["quote_role"],
                    0,
                    1,
                    discord.Role,
                ),
            },
        )

    @button(
        label=guild_strings.Setup.Modal.MODERATION_TITLE,
        style=discord.ButtonStyle.blurple,
        emoji="🐉",
    )
    async def moderation_button(
        self: "SetupView",
        interaction: discord.Interaction,
        _btn: discord.ui.Button,
    ) -> None:
        """Configure the moderation settings of the guild.

        Args:
            interaction: The interaction of the clicked button.
            _btn: The button that was clicked.
        """
        await self.build_modal(
            interaction,
            title=guild_strings.Setup.Modal.MODERATION_TITLE,
            fields={
                "purge_amount": (
                    guild_strings.Setup.Modal.PURGE_AMOUNT_LABEL,
                    self.settings["purge_amount"],
                    1,
                    50,
                    int,
                ),
                "ch_welcome": (
                    guild_strings.Setup.Modal.CH_WELCOME_LABEL,
                    self.settings["ch_welcome"],
                    0,
                    1,
                    discord.TextChannel,
                ),
                "ch_goodbye": (
                    guild_strings.Setup.Modal.CH_GOODBYE_LABEL,
                    self.settings["ch_goodbye"],
                    0,
                    1,
                    discord.TextChannel,
                ),
                "ch_logs": (
                    guild_strings.Setup.Modal.CH_LOGS_LABEL,
                    self.settings["ch_logs"],
                    0,
                    1,
                    discord.TextChannel,
                ),
            },
        )

    @button(
        label=guild_strings.Setup.Modal.DEALS_TITLE,
        style=discord.ButtonStyle.blurple,
        emoji="🎋",
    )
    async def deals_button(
        self: "SetupView",
        interaction: discord.Interaction,
        _btn: discord.ui.Button,
    ) -> None:
        """Configure the deals settings of the guild.

        Args:
            interaction: The interaction of the clicked button.
            _btn: The button that was clicked.
        """
        await self.build_modal(
            interaction,
            title=guild_strings.Setup.Modal.DEALS_TITLE,
            fields={
                "itad_country": (
                    guild_strings.Setup.Modal.ITAD_COUNTRY_LABEL,
                    self.settings["itad_country"],
                    2,
                    2,
                    str,
                ),
                "itad_filter": (
                    guild_strings.Setup.Modal.ITAD_FILTER_LABEL,
                    self.settings["itad_filter"],
                    1,
                    255,
                    str,
                ),
                "ch_deals": (
                    guild_strings.Setup.Modal.CH_DEALS_LABEL,
                    self.settings["ch_deals"],
                    0,
                    1,
                    discord.TextChannel,
                ),
            },
        )

    @button(
        label=guild_strings.Setup.Modal.XP_TITLE,
        style=discord.ButtonStyle.blurple,
        emoji="🎏",
    )
    async def xp_button(
        self: "SetupView",
        interaction: discord.Interaction,
        _btn: discord.ui.Button,
    ) -> None:
        """Configure the xp settings of the guild.

        Args:
            interaction: The interaction of the clicked button.
            _btn: The button that was clicked.
        """
        await self.build_modal(
            interaction,
            title=guild_strings.Setup.Modal.XP_TITLE,
            fields={
                "xp_random": (
                    guild_strings.Setup.Modal.XP_RANDOM_LABEL,
                    self.settings["xp_random"],
                    1,
                    255,
                    int,
                ),
                "xp_multiplier": (
                    guild_strings.Setup.Modal.XP_MULTIPLIER_LABEL,
                    self.settings["xp_multiplier"],
                    1,
                    255,
                    int,
                ),
                "leaderboard_page_size": (
                    guild_strings.Setup.Modal.LEADERBOARD_LABEL,
                    self.settings["leaderboard_page_size"],
                    1,
                    25,
                    int,
                ),
            },
        )

    @button(
        label=guild_strings.Setup.Modal.COLOR_TITLE,
        style=discord.ButtonStyle.blurple,
        emoji="🎎",
    )
    async def color_button(
        self: "SetupView",
        interaction: discord.Interaction,
        _btn: discord.ui.Button,
    ) -> None:
        """Configure the custom color settings of the guild.

        Args:
            interaction: The interaction of the clicked button.
            _btn: The button that was clicked.
        """
        await self.build_modal(
            interaction,
            title=guild_strings.Setup.Modal.COLOR_TITLE,
            fields={
                "color_min_level": (
                    guild_strings.Setup.Modal.COLOR_MIN_LEVEL_LABEL,
                    self.settings["color_min_level"],
                    1,
                    255,
                    int,
                ),
                "color_position": (
                    guild_strings.Setup.Modal.COLOR_POSITION_LABEL,
                    self.settings["color_position"],
                    1,
                    255,
                    int,
                ),
            },
        )
