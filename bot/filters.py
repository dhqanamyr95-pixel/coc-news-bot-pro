"""فیلتر کردن آیتم‌ها بر اساس کلمات کلیدی مجاز/ممنوع."""

from . import config


def passes_filter(item: dict) -> bool:
    text = f"{item.get('title', '')} {item.get('summary', '')}".lower()

    for blocked in config.BLOCKED_WORDS:
        if blocked.lower() in text:
            return False

    if not config.KEYWORDS:
        return True

    return any(keyword.lower() in text for keyword in config.KEYWORDS)


def classify_category(item: dict) -> str:
    """دسته‌بندی ساده خبر برای نمایش در پست (اختیاری)."""
    text = f"{item.get('title', '')} {item.get('summary', '')}".lower()
    if any(w in text for w in ["balance", "patch", "update"]):
        return "🛠️ آپدیت"
    if any(w in text for w in ["event", "season", "sneak peek"]):
        return "🎉 رویداد"
    if any(w in text for w in ["cwl", "clan war", "tournament"]):
        return "⚔️ جنگ کلن"
    if any(w in text for w in ["capital"]):
        return "🏰 کپیتال"
    return "📰 خبر"    
