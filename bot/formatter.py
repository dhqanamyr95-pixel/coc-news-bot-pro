"""ساخت متن نهایی پست تلگرام (فرمت حرفه‌ای، MarkdownV2)."""

from . import config
from .filters import classify_category


def _escape_md(text: str) -> str:
    """فرار دادن کاراکترهای خاص MarkdownV2 تلگرام."""
    special_chars = r"_*[]()~`>#+-=|{}.!"
    for ch in special_chars:
        text = text.replace(ch, f"\\{ch}")
    return text


def build_caption(item: dict, translated_title: str, translated_summary: str) -> str:
    category = classify_category(item)

    title = _escape_md(translated_title.strip())
    summary = _escape_md(translated_summary.strip())
    source = _escape_md(item.get("source", ""))
    footer = _escape_md(config.FOOTER_TEXT)
    hashtags = _escape_md(config.HASHTAGS_DEFAULT)

    parts = [
        f"*{category}*",
        "",
        f"*{title}*",
    ]
    if summary:
        parts += ["", summary]

    parts += [
        "",
        f"منبع: {source}",
        hashtags,
        "",
        footer,
    ]

    caption = "\n".join(parts)
    if len(caption) > config.MAX_TEXT_LENGTH:
        caption = caption[: config.MAX_TEXT_LENGTH - 1] + "…"
    return caption
