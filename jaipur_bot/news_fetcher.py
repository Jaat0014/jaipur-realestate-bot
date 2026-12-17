"""Free RSS news fetcher and strict Jaipur real estate relevance filter."""

from __future__ import annotations

import html
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import Iterable

from .state import BotState, normalize_url_key

USER_AGENT = "Mozilla/5.0 (compatible; JaipurRealEstateEduBot/1.0)"

JAIPUR_RSS_QUERIES: tuple[str, ...] = (
    "Jaipur real estate OR Jaipur property",
    "JDA Jaipur OR Jaipur Development Authority plot OR housing",
    "RERA Rajasthan Jaipur property",
    "Jaipur Metro OR Jaipur Ring Road infrastructure",
)

LOCATION_KEYWORDS: tuple[str, ...] = (
    "jaipur",
    "jda",
    "rajasthan housing board",
    "rhb",
    "rera rajasthan",
    "jagatpura",
    "vaishali nagar",
    "mansarovar",
    "ajmer road",
    "tonk road",
    "sikar road",
    "pratap nagar",
    "sitapura",
    "malviya nagar",
    "c-scheme",
)

REAL_ESTATE_KEYWORDS: tuple[str, ...] = (
    "real estate",
    "property",
    "housing",
    "plot",
    "plots",
    "flat",
    "flats",
    "apartment",
    "land",
    "patta",
    "registry",
    "stamp duty",
    "dlc",
    "rera",
    "jda",
    "master plan",
    "metro",
    "ring road",
    "elevated road",
    "flyover",
    "infrastructure",
    "colony",
    "township",
    "urban",
    "home loan",
    "rent",
    "rental",
    "commercial",
    "residential",
    "90b",
    "90a",
    "sector",
)

BLOCKED_KEYWORDS: tuple[str, ...] = (
    "sponsored",
    "advertorial",
    "brand connect",
    "press release",
    "book now",
    "limited period offer",
    "call now",
    "cricket",
    "ipl",
    "bollywood",
    "horoscope",
    "rashifal",
    "casino",
    "betting",
    "lottery",
    "stock tip",
)


@dataclass(frozen=True)
class NewsItem:
    """Normalized news article candidate."""

    title: str
    url: str
    source: str
    published: str
    summary: str
    key: str


def build_google_news_rss_url(query: str) -> str:
    """Build a free Google News India RSS search URL."""
    encoded = urllib.parse.quote_plus(query)
    return f"https://news.google.com/rss/search?q={encoded}&hl=en-IN&gl=IN&ceid=IN:en"


def _strip_html(raw: str) -> str:
    text = html.unescape(raw or "")
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _clean_news_title(title: str, source: str) -> str:
    cleaned = _strip_html(title)
    if source and cleaned.endswith(f" - {source}"):
        cleaned = cleaned[: -len(f" - {source}")].strip()
    return cleaned


def is_relevant_jaipur_real_estate(title: str, summary: str = "") -> bool:
    """Return True only for non-promotional Jaipur real estate/infrastructure news."""
    haystack = f"{title} {summary}".lower()
    if any(bad in haystack for bad in BLOCKED_KEYWORDS):
        return False
    has_location = any(loc in haystack for loc in LOCATION_KEYWORDS)
    has_topic = any(kw in haystack for kw in REAL_ESTATE_KEYWORDS)
    return has_location and has_topic


def parse_rss_xml(xml_text: str) -> list[NewsItem]:
    """Parse an RSS XML string into normalized NewsItem records."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []

    items: list[NewsItem] = []
    for elem in root.findall(".//item"):
        raw_title = (elem.findtext("title") or "").strip()
        link = (elem.findtext("link") or "").strip()
        pub_date = (elem.findtext("pubDate") or "").strip()
        description = _strip_html(elem.findtext("description") or "")
        source_elem = elem.find("source")
        source = _strip_html(source_elem.text if source_elem is not None and source_elem.text else "")

        title = _clean_news_title(raw_title, source)
        if not title or not link:
            continue
        if not is_relevant_jaipur_real_estate(title, description):
            continue

        items.append(
            NewsItem(
                title=title,
                url=link,
                source=source or "News Source",
                published=pub_date,
                summary=description[:500],
                key=normalize_url_key(link, title),
            )
        )
    return items


def fetch_url_text(url: str, timeout: int = 12) -> str:
    """Fetch UTF-8 text from an HTTP/HTTPS URL."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_fresh_jaipur_news(
    state: BotState,
    queries: Iterable[str] = JAIPUR_RSS_QUERIES,
    fetcher=fetch_url_text,
) -> list[NewsItem]:
    """Fetch deduplicated Jaipur real estate news not yet posted in BotState."""
    seen_keys = set(state.seen_news_keys)
    seen_titles = {t.lower() for t in state.seen_news_titles}
    batch_keys: set[str] = set()
    fresh: list[NewsItem] = []

    for query in queries:
        rss_url = build_google_news_rss_url(query)
        try:
            xml_text = fetcher(rss_url)
        except (urllib.error.URLError, TimeoutError, OSError):
            continue

        for item in parse_rss_xml(xml_text):
            norm_title = item.title.lower()
            if item.key in seen_keys or item.key in batch_keys or norm_title in seen_titles:
                continue
            batch_keys.add(item.key)
            seen_titles.add(norm_title)
            fresh.append(item)

    return fresh
