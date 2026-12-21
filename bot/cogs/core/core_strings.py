"""Text strings constants for core cog.

Centralizes bot response or simple labels used by core features.
Strings with placeholders use `str.format` syntax.

© by hassanpacary
"""

# Quoi command executed successfully.
SUGGESTION_SEND = "Suggestion notée. Pas sûr que je la prenne prenne en compte."


class Informations:
    """Strings used by the information feature."""

    # Embed information
    AUTHOR = "Informations pas très utiles"
    TITLE = "Iris"
    DESCRIPTION = ("Iris est un bot discord qui sert à tout et a rien à la fois. "
                   "Vous pouvez retrouver son code source sur son repo github. "
                   "Libre à vous d'en faire ce que vous voulez, c'est gratuit... "
                   "et vous n'êtes pourtant pas le produit.\n")
    LIBELLE_GITHUB = "Github"
    LIBELLE_VERSION = "Version"
