import os
from zoneinfo import ZoneInfo

TOKEN = os.getenv("DISCORD_TOKEN")

WELCOME_CHANNEL_ID = int(os.getenv("WELCOME_CHANNEL_ID", 0))
ROLE_ID = int(os.getenv("ROLE_ID", 0))

CATEGORY_NAME = "Crée une voc"

SHIP_TYPES = {
    "Créer un sloop": {
        "emoji": "🛶",
        "name": "Sloop",
        "limit": 2
    },
    "Créer un brigantin": {
        "emoji": "⛵",
        "name": "Brigantin",
        "limit": 3
    },
    "Créer un galion": {
        "emoji": "⚓",
        "name": "Galion",
        "limit": 4
    }
}

SHIP_CATEGORY_NAMES = ["Sloop", "Brigantin", "Galion"]

PARIS = ZoneInfo("Europe/Paris")