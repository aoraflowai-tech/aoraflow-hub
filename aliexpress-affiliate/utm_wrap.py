#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""أداة مفتوحة المصدر لوسم روابط التسويق بالعمولة من علي إكسبريس.

الرابط العمولة نفسه يولد من منصة الشركاء Portals؛ هذه الأداة تضيف فوقه
وسوم تتبع utm حتى تعرف أي قناة جلبت النقرة، ثم تطبع النتيجة جاهزة للنشر.

الاستخدام:
  python3 utm_wrap.py links.csv
  تنسيق الملف: رأس من source_url,source,campaign
  مثل: "https://s.click.aliexpress.com/XXXX",tiktok,deals-1224

الحقل source اختياري ويكون tiktok افتراضيا، وcampaign اختياري ويكون daily.
"""
import csv
import sys
import urllib.parse


def add_utm(url: str, source: str = "tiktok", campaign: str = "daily",
            medium: str = "video") -> str:
    parts = urllib.parse.urlparse(url)
    if not parts.scheme:
        raise ValueError(f"رابط غير صالح: {url}")
    query = dict(urllib.parse.parse_qsl(parts.query))
    query.update({
        "utm_source": source,
        "utm_medium": medium,
        "utm_campaign": campaign,
    })
    return urllib.parse.urlunparse(parts._replace(query=urllib.parse.urlencode(query)))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    with open(argv[1], newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            link = add_utm(
                row["source_url"].strip(),
                (row.get("source") or "tiktok").strip(),
                (row.get("campaign") or "daily").strip(),
            )
            print(link)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
