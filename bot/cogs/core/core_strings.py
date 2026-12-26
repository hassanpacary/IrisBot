"""Text strings constants for core cog.

Centralizes bot response or simple labels used by core features.
Strings with placeholders use `str.format` syntax.

© by hassanpacary
"""

# Suggestion command executed successfully.
SUGGESTION_SEND = (
    "Suggestion notée et envoyée ! Par contre je ne te promet pas de la "
    "prendre en compte."
)


class Informations:
    """Strings used by the information embed feature."""

    AUTHOR = "Iris informations"
    TITLE = "『 Iris 』"
    DESCRIPTION = (
        "Bot discord utilitaire. `/setup` pour configurer votre Guilde.\n"
        "\n"
        "―――――――――――――――――――――\n"
        "\n"
        "-# Vous retrouverez son code source sur le repo github joint. Libre à vous "
        "d'en faire ce que vous voulez, c'est gratuit... et pourtant vous n'êtes pas "
        "le produit.\n"
        "\n"
        "―――――――――――――――――――――"
    )
    LIBELLE_GITHUB = "Github"
    LIBELLE_VERSION = "Version"

class ModalFactory:
    """Strings used by the modal factory."""

    COMPONENT_PLACEHOLDER = "Valeur comprise entre {min} et {max}"
    COMPONENT_INT_ERROR = (
        "{field} doit être comprit entre {min} et {max} ! "
        "... Gros nul"
    )
