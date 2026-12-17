"""Publishes generated X posts into a valid RSS 2.0 feed for free GitHub Pages + IFTTT automation."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

MAX_FEED_ITEMS = 40


@dataclass(frozen=True)
class FeedEntry:
    """Single item stored in docs/feed.xml."""

    guid: str
    title: str
    description: str
    link: str
    pub_date: str


def _make_guid(text: str, timestamp: datetime) -> str:
    digest = hashlib.sha256(f"{timestamp.isoformat()}:{text}".encode("utf-8")).hexdigest()[:16]
    return f"jaipur-re-{digest}"


def _read_existing_entries(feed_path: Path) -> list[FeedEntry]:
    if not feed_path.is_file():
        return []
    try:
        root = ET.fromstring(feed_path.read_text(encoding="utf-8"))
    except (ET.ParseError, OSError):
        return []

    entries: list[FeedEntry] = []
    for item in root.findall("./channel/item"):
        guid = (item.findtext("guid") or "").strip()
        title = (item.findtext("title") or "").strip()
        desc = (item.findtext("description") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        if desc or title:
            entries.append(
                FeedEntry(
                    guid=guid or _make_guid(desc or title, datetime.now(timezone.utc)),
                    title=title or desc[:80],
                    description=desc or title,
                    link=link,
                    pub_date=pub_date,
                )
            )
    return entries


def append_to_rss_feed(
    feed_path: Path,
    tweet_text: str,
    headline: str,
    feed_title: str = "Jaipur Real Estate Info & Education",
    feed_link: str = "https://example.github.io/jaipur-realestate-bot/",
    item_link: str = "",
    now: datetime | None = None,
) -> FeedEntry:
    """Prepend a new X post to the RSS 2.0 XML feed and write atomically."""
    ts = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    pub_date = format_datetime(ts)
    guid = _make_guid(tweet_text, ts)
    resolved_link = item_link or f"{feed_link.rstrip('/')}#{guid}"
    short_title = headline.strip()[:100] if headline.strip() else tweet_text.splitlines()[0][:100]

    new_entry = FeedEntry(
        guid=guid,
        title=short_title,
        description=tweet_text.strip(),
        link=resolved_link,
        pub_date=pub_date,
    )

    existing = [e for e in _read_existing_entries(feed_path) if e.guid != guid]
    entries = [new_entry, *existing][:MAX_FEED_ITEMS]

    rss = ET.Element("rss", {"version": "2.0"})
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = feed_title
    ET.SubElement(channel, "link").text = feed_link
    ET.SubElement(channel, "description").text = (
        "Automated educational & news updates on Jaipur real estate (English, Hindi & Hinglish)."
    )
    ET.SubElement(channel, "language").text = "en-in"
    ET.SubElement(channel, "lastBuildDate").text = pub_date

    for entry in entries:
        item_el = ET.SubElement(channel, "item")
        ET.SubElement(item_el, "title").text = entry.title
        ET.SubElement(item_el, "description").text = entry.description
        ET.SubElement(item_el, "link").text = entry.link
        guid_el = ET.SubElement(item_el, "guid", {"isPermaLink": "false"})
        guid_el.text = entry.guid
        ET.SubElement(item_el, "pubDate").text = entry.pub_date

    ET.indent(rss, space="  ")
    xml_bytes = ET.tostring(rss, encoding="utf-8", xml_declaration=True)
    feed_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = feed_path.with_suffix(".tmp")
    tmp_path.write_bytes(xml_bytes + b"\n")
    tmp_path.replace(feed_path)
    return new_entry
