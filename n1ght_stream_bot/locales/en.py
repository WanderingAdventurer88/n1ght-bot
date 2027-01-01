"""English translations. Key = Slovak source text/template.

Split into parts for maintainability (UI, bot chat messages,
server/widget/patch-notes texts); merged here into one dictionary.
"""
from .en_bot import TRANSLATIONS as _BOT
from .en_server import TRANSLATIONS as _SERVER
from .en_ui import TRANSLATIONS as _UI

TRANSLATIONS: dict[str, str] = {**_UI, **_SERVER, **_BOT}
