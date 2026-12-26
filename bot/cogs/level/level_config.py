"""Configure metadata constants for the level cog.

Centralize the level feature configuration and commands name - description.

© by hassanpacary
"""


class Leaderboard:
    """Leaderboard feature metadata constants."""

    NAME = "leaderboard"
    DESCRIPTION = "Classements par level et experience des membres du discord"


class AdminCommands:
    """Groups the admin-only features metadata constants of the level cog."""

    class Give:
        """Give feature metadata constants."""

        NAME = "give"
        DESCRIPTION = "Give de l'expérience à un utilisateur"

    class Reset:
        """Reset feature metadata constants."""

        NAME = "reset"
        DESCRIPTION = "Remets à zéro les levels d'un utilisateur"
