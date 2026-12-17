"""Unit tests for the Jaipur real estate X (Twitter) automation."""

from __future__ import annotations

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from jaipur_bot.config import BotConfig
from jaipur_bot.generator import (
    X_MAX_CHARS,
    enforce_tweet_length,
    format_native_x_poll,
    format_poll_tweet_text,
    generate_educational_tweet,
    generate_news_tweet,
    resolve_language,
    x_weighted_length,
)
from jaipur_bot.news_fetcher import (
    NewsItem,
    fetch_fresh_jaipur_news,
    is_relevant_jaipur_real_estate,
    parse_rss_xml,
)
from jaipur_bot.rss_publisher import append_to_rss_feed
from jaipur_bot.runner import run_once
from jaipur_bot.state import BotState
from jaipur_bot.topics import POLLS, TOPICS
from jaipur_bot.x_client import build_oauth1_header

SAMPLE_RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <item>
      <title>JDA approves new sector road plan near Jagatpura in Jaipur - Jaipur Chronicle</title>
      <link>https://example.com/jda-jagatpura-road</link>
      <pubDate>Thu, 17 Dec 2026 06:00:00 GMT</pubDate>
      <description>&lt;p&gt;Jaipur Development Authority cleared civic infrastructure works.&lt;/p&gt;</description>
      <source>Jaipur Chronicle</source>
    </item>
    <item>
      <title>Jaipur cricket team wins domestic trophy - Sports Daily</title>
      <link>https://example.com/jaipur-cricket</link>
      <description>Big win in domestic tournament.</description>
      <source>Sports Daily</source>
    </item>
    <item>
      <title>Sponsored: Book now luxury Jaipur flats with limited period offer - AdWire</title>
      <link>https://example.com/sponsored-ad</link>
      <description>Call now for discounts.</description>
      <source>AdWire</source>
    </item>
  </channel>
</rss>
"""


class FakeXClient:
    """In-memory X API client stub for end-to-end runner verification."""

    def __init__(self) -> None:
        self.tweets: list[dict] = []

    def post_tweet(
        self,
        text: str,
        poll_options: list[str] | None = None,
        poll_duration_minutes: int = 1440,
    ) -> dict:
        self.tweets.append({"text": text, "poll_options": poll_options})
        return {"data": {"id": f"tweet-{len(self.tweets)}"}}


class JaipurXBotTests(unittest.TestCase):
    def test_relevance_filter_rejects_sports_and_ads(self) -> None:
        self.assertTrue(
            is_relevant_jaipur_real_estate("RERA Rajasthan issues new Jaipur housing rules")
        )
        self.assertFalse(is_relevant_jaipur_real_estate("Jaipur cricket match highlights"))
        self.assertFalse(
            is_relevant_jaipur_real_estate("Sponsored: Book now plots in Jaipur limited period offer")
        )

    def test_rss_parsing_and_deduplication(self) -> None:
        items = parse_rss_xml(SAMPLE_RSS)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].title, "JDA approves new sector road plan near Jagatpura in Jaipur")
        self.assertEqual(items[0].source, "Jaipur Chronicle")

        state = BotState()
        fresh_first = fetch_fresh_jaipur_news(state, queries=("q1",), fetcher=lambda _: SAMPLE_RSS)
        self.assertEqual(len(fresh_first), 1)

        state.seen_news_keys.append(fresh_first[0].key)
        fresh_second = fetch_fresh_jaipur_news(state, queries=("q1",), fetcher=lambda _: SAMPLE_RSS)
        self.assertEqual(fresh_second, [])

    def test_language_rotation(self) -> None:
        self.assertEqual(resolve_language("rotate", "english"), "mix")
        self.assertEqual(resolve_language("rotate", "mix"), "hindi")
        self.assertEqual(resolve_language("rotate", "hindi"), "english")
        self.assertEqual(resolve_language("hindi", "english"), "hindi")

    def test_tweet_length_enforced_under_280_with_or_without_url(self) -> None:
        long_text = "**Jaipur** " + ("word " * 80) + "https://example.com/very/long/url/path/article"
        trimmed = enforce_tweet_length(long_text)
        self.assertLessEqual(x_weighted_length(trimmed), X_MAX_CHARS)
        self.assertNotIn("**", trimmed)
        self.assertTrue(trimmed.endswith("https://example.com/very/long/url/path/article"))

    def test_fallback_generators_all_languages_fit_x_limit(self) -> None:
        for topic in TOPICS:
            for lang in ("english", "mix", "hindi"):
                tweet = generate_educational_tweet(topic, language=lang, api_key="")
                self.assertLessEqual(x_weighted_length(tweet), X_MAX_CHARS)
                self.assertIn("#", tweet)

        item = NewsItem(
            title="JDA updates Master Plan notice for Jaipur",
            url="https://example.com/jda-notice",
            source="Local Daily",
            published="2026-12-17",
            summary="Public notice issued for sector roads.",
            key="abc123",
        )
        for lang in ("english", "mix", "hindi"):
            tweet = generate_news_tweet(item, language=lang, api_key="", include_link=False)
            self.assertLessEqual(x_weighted_length(tweet), X_MAX_CHARS)
            self.assertNotIn("https://", tweet)
            self.assertIn("#JaipurRealEstate", tweet)

    def test_poll_formatting(self) -> None:
        poll = POLLS[0]
        rss_poll = format_poll_tweet_text(poll, "english")
        self.assertLessEqual(x_weighted_length(rss_poll), X_MAX_CHARS)
        self.assertIn("A)", rss_poll)

        native_text, native_opts = format_native_x_poll(poll, "english")
        self.assertLessEqual(x_weighted_length(native_text), X_MAX_CHARS)
        self.assertEqual(len(native_opts), 4)
        self.assertTrue(all(len(o) <= 25 for o in native_opts))

    def test_oauth1_header_contains_required_fields(self) -> None:
        header = build_oauth1_header(
            method="POST",
            url="https://api.x.com/2/tweets",
            consumer_key="ck",
            consumer_secret="cs",
            access_token="at",
            access_token_secret="ats",
            nonce="fixednonce",
            timestamp="1700000000",
        )
        self.assertTrue(header.startswith("OAuth "))
        for field in (
            'oauth_consumer_key="ck"',
            'oauth_nonce="fixednonce"',
            'oauth_signature_method="HMAC-SHA1"',
            'oauth_timestamp="1700000000"',
            'oauth_token="at"',
            'oauth_signature="',
        ):
            self.assertIn(field, header)

    def test_rss_feed_publisher_appends_valid_xml(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            feed_path = Path(tmp) / "docs" / "feed.xml"
            append_to_rss_feed(feed_path, "First Jaipur tweet #JaipurRealEstate", "First")
            append_to_rss_feed(feed_path, "Second Jaipur tweet #JaipurRealEstate", "Second")

            root = ET.fromstring(feed_path.read_text(encoding="utf-8"))
            items = root.findall("./channel/item")
            self.assertEqual(len(items), 2)
            self.assertEqual(items[0].findtext("description"), "Second Jaipur tweet #JaipurRealEstate")

    def test_runner_both_modes_and_daily_cap(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            state_path = Path(tmp) / "state.json"
            feed_path = Path(tmp) / "feed.xml"
            config = BotConfig(
                publish_mode="both",
                feed_path=feed_path,
                feed_title="Jaipur RE Feed",
                feed_link="https://example.github.io/jaipur-bot/",
                x_api_key="ck",
                x_api_secret="cs",
                x_access_token="at",
                x_access_token_secret="ats",
                gemini_api_key="",
                gemini_model="gemini-2.5-flash",
                post_language="rotate",
                max_posts_per_day=12,
                include_polls=True,
                include_news_links=False,
                dry_run=False,
                state_path=state_path,
            )
            fake_x = FakeXClient()
            news_calls = 0

            def fake_news_fetcher(st: BotState) -> list[NewsItem]:
                nonlocal news_calls
                news_calls += 1
                if news_calls <= 3:
                    return [
                        NewsItem(
                            title=f"Jaipur JDA update #{news_calls}",
                            url=f"https://example.com/news-{news_calls}",
                            source="Jaipur News",
                            published="2026-12-17",
                            summary="Jaipur real estate development update.",
                            key=f"key-{news_calls}",
                        )
                    ]
                return []

            results = []
            for _ in range(12):
                res = run_once(config, news_fetcher=fake_news_fetcher, x_client=fake_x)
                self.assertIsNotNone(res)
                assert res is not None
                self.assertLessEqual(x_weighted_length(res.text), X_MAX_CHARS)
                results.append(res)

            skipped = run_once(config, news_fetcher=fake_news_fetcher, x_client=fake_x)
            self.assertIsNone(skipped)
            self.assertEqual(len(fake_x.tweets), 12)

            root = ET.fromstring(feed_path.read_text(encoding="utf-8"))
            self.assertEqual(len(root.findall("./channel/item")), 12)
            self.assertEqual({r.language for r in results}, {"english", "mix", "hindi"})


if __name__ == "__main__":
    unittest.main()
