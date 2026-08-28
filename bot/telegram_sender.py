"""ارسال پست به کانال تلگرام با استفاده مستقیم از Telegram Bot API."""

import logging
import requests

from . import config

logger = logging.getLogger("coc_bot.telegram")

API_BASE = f"https://api.telegram.org/bot{config.BOT_TOKEN}"


def _inline_keyboard(link: str):
    return {
        "inline_keyboard": [[{"text": "🔗 مشاهده منبع", "url": link}]]
    }


def send_post(caption: str, image_url: str, source_link: str) -> bool:
    reply_markup = _inline_keyboard(source_link) if source_link else None

    if image_url:
        ok = _send_photo(image_url, caption, reply_markup)
        if ok:
            return True
        logger.warning("ارسال عکس شکست خورد، تلاش با پیام متنی ساده...")

    return _send_message(caption, reply_markup)


def _send_photo(image_url: str, caption: str, reply_markup) -> bool:
    payload = {
        "chat_id": config.CHANNEL_ID,
        "photo": image_url,
        "caption": caption,
        "parse_mode": "MarkdownV2",
      }   
