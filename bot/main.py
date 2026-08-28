"""
نقطه ورود اصلی ربات.
طراحی شده برای اجرا توسط GitHub Actions: یک‌بار اجرا می‌شود، کارش را انجام می‌دهد و خارج می‌شود.
"""

import logging
import sys

from . import config, database, sources, filters, translator, formatter, telegram_sender

logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("coc_bot.main")


def validate_config():
    missing = []
    if not config.BOT_TOKEN:
        missing.append("BOT_TOKEN")
    if not config.CHANNEL_ID:
        missing.append("CHANNEL_ID")
    if missing:
        logger.error("متغیرهای محیطی زیر تنظیم نشده‌اند: %s", ", ".join(missing))
        sys.exit(1)


def run():
    validate_config()
    database.init_db()

    items_found = 0
    items_posted = 0
    error_msg = None

    try:
        raw_items = sources.fetch_all_items()
        items_found = len(raw_items)

        new_items = [it for it in raw_items if not database.is_posted(it["id"])]
        filtered_items = [it for it in new_items if filters.passes_filter(it)]

        logger.info(
            "خام: %d | جدید: %d | بعد از فیلتر: %d",
            items_found, len(new_items), len(filtered_items),
        )

        filtered_items = list(reversed(filtered_items))[: config.MAX_POSTS_PER_RUN]

        for item in filtered_items:
            translated_title = translator.translate_to_fa(item["title"])
            translated_summary = translator.translate_to_fa(item["summary"])
            caption = formatter.build_caption(item, translated_title, translated_summary)

            success = telegram_sender.send_post(caption, item["image_url"], item["link"])
            if success:
                database.mark_posted(item["id"], item["source"], item["title"])
                items_posted += 1
                logger.info("پست شد: %s", item["title"][:60])
            else:
                logger.error("پست ناموفق: %s", item["title"][:60])

    except Exception as exc:
        logger.excepti
