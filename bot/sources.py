"""گرفتن و نرمال‌سازی خبرها از چند منبع RSS."""

import logging
import feedparser
import requests

from . import config

logger = logging.getLogger("coc_bot.sources")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CoCNewsBot/1.0; +https://github.com/)"
}


def fetch_all_items():
    all_items = []
    for source in config.SOURCES:
        if not source.get("enabled", True):
            continue
        try:
            items = _fetch_source(source)
            logger.info("منبع '%s': %d آیتم دریافت شد", source["name"], len(items))
            all_items.extend(items)
        except Exception as exc:
            logger.error("خطا در گرفتن منبع '%s': %s", source["name"], exc)
    return all_items


def _fetch_source(source: dict):
    resp = requests.get(source["url"], headers=HEADERS, timeout=config.REQUEST_TIMEOUT)
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)

    items = []
    for entry in feed.entries:
        ite
