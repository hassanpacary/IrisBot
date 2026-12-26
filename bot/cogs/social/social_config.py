"""Configure metadata constants for the social cog.

Centralize the social feature configuration and commands name - description.

© by hassanpacary
"""


class Avatar:
    """Avatar feature metadata constants."""

    NAME = "avatar"
    DESCRIPTION = (
        "Envoie l'avatar d'un membre du serveur "
        "(ton avatar si aucun membre mentionné)"
    )


class Color:
    """Color feature metadata constants."""

    NAME = "color"
    DESCRIPTION = "Choisis ta propre couleur"


class Profile:
    """Profile feature metadata constants."""

    NAME = "profile"
    DESCRIPTION = "Affiche ton profil ou celui d'un autre membre du serveur"
