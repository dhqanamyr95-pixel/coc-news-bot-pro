"""نقطه ورود اصلی ربات."""

import sys
import traceback

print("=== شروع اجرای ربات ===", flush=True)

try:
    from . import config, database, sources, filters, translator, formatter, telegram_sender
    print("=== ماژول‌ها با موفقیت import شدند ===", flush=True)
except Exception:
    print("!!! خطا در import ماژول‌ها !!!", flush=True)
    traceback.print_exc()
    sys.exit(1)


def validate_config():
    missing = []
    if not config.BOT_TOKEN:
        missing.append("BOT_TOKEN")
    if not config.CHANNEL_ID:
        missing.append("CHANNEL_ID")
    if missing:
        print(f"!!! متغیرهای محیطی زیر تنظیم نشده‌اند: {', '.join(missing)} !!!", flush=True)
        sys.exit(1)
    print("=== تنظیمات معتبر است ===", flush=True)


def run():
    validate_config()
    database.init_db()
    print("=== دیتابیس آماده شد ===", flush=True)

    items_found = 0
    items_posted = 0
    error_msg = None

    try:
        print("=== شروع گرفتن اخبار از منابع ===", flush=True)
        raw_items = sources.fetch_all_items()
        items_found = len(raw_items)
        print(f"=== تعداد آیتم خام دریافت‌شده: {items_found} ===", flush=True)

        new_items = [it for it in raw_items if not database.is_posted(it["id"])]
        filtered_items = [it for it in new_items if filters.passes_filter(it)]
        print(f"=== جدید: {len(new_items)} | بعد از فیلتر: {len(filtered_items)} ===", flush=True)

        filtered_items = list(reversed(filtered_items))[: config.MAX_POSTS_PER_RUN]

        for item in filtered_items:
            print(f"--- در حال پردازش: {item['title'][:60]} ---", flush=True)
            translated_title = translator.translate_to_fa(item["title"])
            translated_summary = translator.translate_to_fa(item["summary"])
            caption = formatter.build_caption(item, translated_title, translated_summary)

            success = telegram_sender.send_post(caption, item["image_url"], item["link"])
            if success:
                database.mark_posted(item["id"], item["source"], item["title"])
                items_posted += 1
                print(f"=== پست شد: {item['title'][:60]} ===", flush=True)
            else:
                print(f"!!! پست ناموفق: {item['title'][:60]} !!!", flush=True)

    except Exception as exc:
        print("!!! خطای غیرمنتظره در اجرای ربات !!!", flush=True)
        traceback.print_exc()
        error_msg = str(exc)

    database.log_run(items_found, items_posted, error_msg)
    print(f"=== پایان اجرا. پست‌شده: {items_posted} ===", flush=True)


if __name__ == "__main__":
    run()
