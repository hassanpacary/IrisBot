"""Configure metadata constants for the fun cog.

Centralize the fun feature configuration and commands name - description.

© by hassanpacary
"""


class Quoi:
    """quoi feature metadata constants."""

    NAME = "quoi"
    DESCRIPTION = "Répond 'feur'"


class Quote:
    """Quote feature metadata constants."""

    NAME = "quote"
    DESCRIPTION = "Expose un utilisateur grâce à une capture d'écran (requise)"
    CONTEXT_MENU = "Quote"


class Roll:
    """Roll feature metadata constants."""

    NAME = "roll"
    DESCRIPTION = (
        "Lance un dés pour déterminer un nombre aléatoire... "
        "Si Iris ne pipe pas le dés (Défaut 6)"
    )


class Say:
    """Repeat feature metadata constants."""

    NAME = "say"
    DESCRIPTION = "Répète ta phrase mot pour mot"
