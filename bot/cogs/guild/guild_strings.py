"""Text strings constants for guild cog.

Centralizes bot response or simple labels used by guild features.
Strings with placeholders use `str.format` syntax.

© by hassanpacary
"""

# Welcome message for new member of the guild.
WELCOME_MESSAGES = [
    "Konnichiwassup {user}",
    "{user} domo 🙇‍♀️",
]

# Goodbye message for former member of the guild.
GOODBYE_MESSAGES = [
    "Seeyanara {user} 🧙‍♀️",
]

class Activity:
    """Strings used by the activity feature (bot Discord presence)."""

    # List of presets games activities.
    PRESET_GAME = [
        ("GoogooBabies Game", "Hmm mm les googoo"),
        ("Ethorn", "En maintenance depuis 2017 ..."),
    ]

    # List of presets watching activities.
    PRESET_WATCHING = [
        ("Zero no Tsukaima", "Louise my beloved <3"),
        (
            "KONOSUBA - God's blessing on this wonderful world !",
            "Darkness blacker than black and darker than dark, I beseech thee, "
            "combine with my deep crimson"
        ),
    ]

    class WatchingStateInfo:
        """Used for construct the watching state of the activity
        when the bot is watching an anime from the AniList API.
        """

        EPISODE = "episode"
        MEAN_SCORE = "score moyen"
        GENRE = "genre"
        SEPARATOR = " | "

class DealsEmbedFields:
    """Strings used by the deals feature.
    Used for construct the embed deal message.
    """

    AUTHOR = "{store}"
    DESCRIPTION = "Promotion de **{pourcent}%** jusqu'au {date}."
    DESCRIPTION_WITH_NO_DATE = (
        "Promotion de **{pourcent}%** jusqu'au *date manquante*."
    )
    HISTORY_LOW_PRICE = "{history_price}€"
    HISTORY_LOW_PRICE_LABEL = "**Prix historique**"
    NEW_PRICE = "{new_price}€"
    NEW_PRICE_LABEL = "Prix avec réduction"
    OLD_PRICE = "~~{old_price}€~~"
    OLD_PRICE_LABEL = "Prix standard"

class Logs:
    """Strings used by the logs feature.
    Used for construct the log embed message."""

    DELETED_MESSAGE = "Message supprimé"
    EDITED_MESSAGE = "Message édité"
    NEW_MESSAGE_FIELD = "Modifications"

class Purge:
    """Strings used by the purge feature."""

    # Response to the user if the amount a message is too high (ephemeral).
    AMOUNT_TOO_HIGH = (
        "Tu as tant de chose que ça à cacher ? "
        "Je ne peux pas purger plus de {max} messages"
    )

    # Response to the user if the amount a message is too low (ephemeral).
    AMOUNT_TOO_LOW = (
        "J'ai besoin d'au moins un pauvre petit message pour pouvoir le supprimer"
    )

    # Purge command executed successfully (ephemeral).
    WITH_SUCCESS = "J'ai supprimée {amount} messages"

class Setup:
    """Strings used by the setup feature."""

    TITLE = "『 Configuration de {guild} 』"
    DESCRIPTION = (
        "### 📸 》 Citations\n"
        "-# Configuration de la fonctionnalités de Citations et de son festival "
        "*(mensuel)*\n"
        "- *Fin des festivités pour toutes les guildes le {quote_reset_day} de chaque "
        "mois à {quote_reset_hours} heure !*\n"
        "- **Réaction :** {quote_reaction}\n"
        "- **Canal de citations :** {ch_quotes}\n"
        "- **Rôle :** {quote_role}\n"
        "\n"
        "―――――――――――――――――――――\n"
        "\n"
        "### 🎐 》 Modération\n"
        "-# Configuration des commandes de modération\n"
        "- **Messages maximum supprimés par purge :** {purge_amount}\n"
        "- **Canal de bienvenue :** {ch_welcome}\n"
        "- **Canal de départs :** {ch_goodbye}\n"
        "- **Canal de logs :** {ch_logs}\n"
        "\n"
        "―――――――――――――――――――――\n"
        "\n"
        "### 🎋 》 Deals\n"
        "-# Par le biais de l'API de IsThereAnyDeals *(tout renseignement dans leur "
        "documentation)*\n"
        "- **Pays :** {itad_country}\n"
        "- **Filtre :** `{itad_filter}`\n"
        "- **Canal de deals :** {ch_deals}\n"
        "\n"
        "―――――――――――――――――――――\n"
        "\n"
        "### 🎏 》 Warmas\n"
        "-# L'expérience gagnée en discutant\n"
        "- **Gains aléatoires :** {xp_random}\n"
        "-# L'expérience gagnée par les utilisateur sera entre 1 et ce chiffre "
        "à chaque message\n"
        "- **Multiplicateur :** x{xp_multiplier} à chaque niveau\n"
        "- **Taille des pages du leaderboard :** {leaderboard_page_size}\n"
        "\n"
        "―――――――――――――――――――――\n"
        "\n"
        "### 🎎 》 Couleur personnalisée des membres\n"
        "-# Configuration de la personnalisation des membres\n"
        "- **Niveau minimum requis :** {color_min_level}\n"
        "- **Position du rôle :** {color_position}\n"
        "-# 1 = tout en bas de la liste des rôles"
    )
    CHANNEL_NOT_SETUP = "*Canal non configuré*"
    ROLE_NOT_SETUP = "*Rôle non configuré*"

    class Modal:
        """Strings used by all the modals views for guild setup."""

        QUOTE_TITLE = "Citations"
        QUOTE_RESET_DAY_LABEL = "Jour de la fin des festivités"
        QUOTE_RESET_HOURS_LABEL = "Heure de la fin des festivités"
        QUOTE_REACTION_LABEL = "Réaction pour citer un message"
        QUOTE_ROLE_LABEL = "Rôle des gagnants des festivités"

        MODERATION_TITLE = "Moderation"
        PURGE_AMOUNT_LABEL = "Nombre de messages supprimé par /purge"

        DEALS_TITLE = "Deals"
        ITAD_COUNTRY_LABEL = "Pays cible - format type 'FR'"
        ITAD_FILTER_LABEL = "Filtre pour l'API IsThereAnyDeals"

        XP_TITLE = "Warmas (xp)"
        XP_RANDOM_LABEL = "Nombre d'expérience gagnées"
        XP_MULTIPLIER_LABEL = "Multiplier d'expérience"
        LEADERBOARD_LABEL = "Nombre de membres par page au leaderboard"

        COLOR_TITLE = "Couleur personnalisée"
        COLOR_MIN_LEVEL_LABEL = "Niveau requit pour le rôle personnalisé"
        COLOR_POSITION_LABEL = "Position du rôle"

        CHANNEL_TITLE = "Canaux utilisés par Iris"
        CH_SELECTOR_PLACEHOLDER = "Canal {channel}"
        CH_WELCOME_LABEL = "Canal de bienvenue"
        CH_GOODBYE_LABEL = "Canal de départ"
        CH_LOGS_LABEL = "Canal de logs"
        CH_QUOTES_LABEL = "Canal de citations"
        CH_DEALS_LABEL = "Canal de deals"
