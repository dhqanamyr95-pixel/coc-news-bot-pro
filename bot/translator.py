"""
ترجمه متن به فارسی با کتابخانه deep-translator (روی Google Translate رایگان کار می‌کند،
بدون نیاز به API key). اگر ترجمه شکست بخورد، متن اصلی انگلیسی برگردانده می‌شود.
"""

import logging
from deep_translator import GoogleTranslator

logger = logging.getLogger("coc_bot.translator")

_translator = GoogleTranslator(source="en", target="fa")


def translate_to_fa(text: str) -> str:
    if not text or not text.strip():
        return text
    try:
        if len(text) > 4500:
            text = text[:4500]
        return _translator.translate(text)
    except Exception as exc:
        logger.warning("ترجمه ناموفق بود، متن اصلی استفاده می‌شود: %s", exc)
        return text   
