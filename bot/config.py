"""
تنظیمات مرکزی ربات اخبار کلش اف کلنز
تمام مقادیر حساس از GitHub Secrets / متغیرهای محیطی خوانده می‌شوند.
"""

import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
CHANNEL_ID = os.environ.get("CHANNEL_ID", "")

SOURCES = [
    {
        "name": "Reddit - r/ClashOfClans",
        "url": "https://www.reddit.com/r/ClashOfClans/.rss",
        "lang": "en",
        "enabled": True,
    },
    {
        "name": "Reddit - ClashOfClans Announcements",
        "url": "https://www.reddit.com/r/ClashOfClans/search.rss?q=flair%3A%22Official%22&restrict_sr=1&sort=new",
        "lang": "en",
        "enabled": True,
    },
]

KEYWORDS = [
    "update", "event", "balance", "season", "cwl", "clan war",
    "troop", "hero", "equipment", "town hall", "builder base",
    "sneak peek", "patch", "maintenance", "tournament", "capital",
    "آپدیت", "رویداد", "بروزرسانی",
]

BLOCKED_WORDS = [
    "looking for clan", "lfc", "giveaway scam", "nsfw",
]

MAX_POSTS_PER_RUN = 5
MAX_TEXT_LENGTH = 1024
REQUEST_TIMEOUT = 15

FOOTER_TEXT = "📢 عضو شوید: @Clash1sk"
HASHTAGS_DEFAULT = "#کلش_اف_کلنز #ClashOfClans"

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "bot.db")

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID", "")    
