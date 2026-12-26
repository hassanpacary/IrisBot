"""Modal class factory.

Provides a reusable ui.Modal class, with utilities functions
for simply create and manage it.

© by hassanpacary
"""

# --- Third-party ---
import discord
from discord import ui

# --- Internal ---
from bot.cogs.core import core_strings


class ModalFactory(ui.Modal):
    """Generic Modal built from a dict.

    Each field is (label, min, max, kind). A min above 0 makes the field required.
    Channel and role fields return the selected ID, or -1 if left empty.
    """

    def __init__(
            self,
            title: str,
            fields: dict[str, tuple[str, str|int, int, int, type]],
    ) -> None:
        super().__init__(title=title)
        self.values: dict = {}
        self._fields = fields
        self._components: dict[
            str, ui.TextInput | ui.ChannelSelect | ui.RoleSelect
        ] = {}

        for name, (label, default, min_length, max_length, kind) in fields.items():
            required = min_length > 0
            has_default = default != -1

            if kind is discord.TextChannel:
                component = ui.ChannelSelect(
                    channel_types=[discord.ChannelType.text, discord.ChannelType.news],
                    min_values=1 if required else 0,
                    max_values=max_length,
                    required=required,
                    default_values=(
                        [discord.Object(id=default)] if has_default and default else []
                    ),
                )
            elif kind is discord.Role:
                component = ui.RoleSelect(
                    min_values=1 if required else 0,
                    max_values=max_length,
                    required=required,
                    default_values=(
                        [discord.Object(id=default)] if has_default and default else []
                    ),
                )
            elif kind is str:
                component = ui.TextInput(
                    default=str(default) if has_default else None,
                    required=required,
                    min_length=min_length,
                    max_length=max_length,
                )
            else:
                component = ui.TextInput(
                    placeholder=core_strings.ModalFactory.COMPONENT_PLACEHOLDER.format(
                        min=min_length,
                        max=max_length,
                    ),
                    default=str(default) if has_default else None,
                    required=required,
                    min_length=min_length,
                    max_length=max_length,
                )

            self._components[name] = component
            self.add_item(ui.Label(text=label, component=component))

    async def ask(self, interaction: discord.Interaction) -> dict | None:
        """Open the modal and return the news settings values, or None if not submitted.

        Args:
            interaction: The Discord interaction context.

        Returns:
            A dict of {name: value}, or None if canceled, timed out or invalid.
        """
        await interaction.response.send_modal(self)
        await self.wait()
        return self.values or None

    async def on_submit(self, interaction: discord.Interaction) -> None:
        """Validate every field, then store the values or report all errors at once.

        Args:
            interaction: The Discord interaction context.
        """
        values, errors = {}, []

        for name, (label, _, min_length, max_length, kind) in self._fields.items():
            component = self._components[name]

            if isinstance(component, (ui.ChannelSelect, ui.RoleSelect)):
                values[name] = component.values[0].id if component.values else -1
                continue

            raw = component.value.strip()
            if kind is int:
                try:
                    value = int(raw)
                except ValueError:
                    value = None
                if value is None or not min_length <= value <= max_length:
                    errors.append(
                        core_strings.ModalFactory.COMPONENT_INT_ERROR.format(
                            field=label, min=min_length, max=max_length,
                        )
                    )
                values[name] = value
            else:
                values[name] = raw

        if errors:
            await interaction.response.send_message("\n".join(errors), ephemeral=True)
            return

        self.values = values
        await interaction.response.defer()
