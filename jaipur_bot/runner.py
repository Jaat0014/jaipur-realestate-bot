"""Orchestration logic for Jaipur real estate X (Twitter) automation."""

from __future__ import annotations

import random
from dataclasses import dataclass

from .config import BotConfig, now_ist
from .generator import (
    format_native_x_poll,
    format_poll_tweet_text,
    generate_educational_tweet,
    generate_news_tweet,
    resolve_language,
)
from .news_fetcher import NewsItem, fetch_fresh_jaipur_news
from .rss_publisher import append_to_rss_feed
from .state import BotState
from .topics import POLLS, TOPICS, EducationalTopic, PollTopic
from .x_client import XClient


@dataclass(frozen=True)
class PostResult:
    """Summary of a single executed or dry-run X post."""

    post_type: str
    language: str
    title: str
    text: str
    publish_mode: str
    published: bool
    dry_run: bool


def _pick_next_topic(state: BotState, rng: random.Random) -> EducationalTopic:
    recent = set(state.recent_topic_ids[-min(len(TOPICS) - 1, 18) :])
    candidates = [t for t in TOPICS if t.topic_id not in recent]
    if not candidates:
        candidates = list(TOPICS)
    return rng.choice(candidates)


def _pick_next_poll(state: BotState, rng: random.Random) -> PollTopic:
    recent = set(state.recent_poll_ids[-min(len(POLLS) - 1, 4) :])
    candidates = [p for p in POLLS if p.poll_id not in recent]
    if not candidates:
        candidates = list(POLLS)
    return rng.choice(candidates)


def _should_post_poll(state: BotState, config: BotConfig) -> bool:
    if not config.include_polls or not POLLS:
        return False
    recent = state.recent_post_types[-5:]
    return len(recent) >= 5 and "poll" not in recent


def _should_prefer_news(state: BotState, fresh_news: list[NewsItem]) -> bool:
    if not fresh_news:
        return False
    return state.recent_post_types[-2:] != ["news", "news"]


def _deliver_post(
    config: BotConfig,
    tweet_text: str,
    headline: str,
    item_link: str = "",
    poll_options: list[str] | None = None,
    x_client: XClient | None = None,
) -> None:
    if config.publish_mode in ("rss", "both"):
        append_to_rss_feed(
            feed_path=config.feed_path,
            tweet_text=tweet_text,
            headline=headline,
            feed_title=config.feed_title,
            feed_link=config.feed_link,
            item_link=item_link,
        )

    if config.publish_mode in ("x_api", "both"):
        client = x_client or XClient(
            api_key=config.x_api_key,
            api_secret=config.x_api_secret,
            access_token=config.x_access_token,
            access_token_secret=config.x_access_token_secret,
        )
        client.post_tweet(tweet_text, poll_options=poll_options)


def run_once(
    config: BotConfig,
    news_fetcher=fetch_fresh_jaipur_news,
    x_client: XClient | None = None,
    rng: random.Random | None = None,
) -> PostResult | None:
    """Create and publish one X post (to RSS feed and/or X API) within daily cap."""
    rng = rng or random.Random()
    state = BotState.load(config.state_path)
    today_str = now_ist().strftime("%Y-%m-%d")

    if state.posts_today(today_str) >= config.max_posts_per_day:
        print(
            f"[SKIP] Daily limit reached ({state.posts_today(today_str)}/{config.max_posts_per_day}) for {today_str} IST."
        )
        return None

    language = resolve_language(config.post_language, state.last_language)

    if _should_post_poll(state, config):
        poll = _pick_next_poll(state, rng)
        tweet_text = format_poll_tweet_text(poll, language)
        poll_options: list[str] | None = None
        if config.publish_mode == "x_api":
            tweet_text, poll_options = format_native_x_poll(poll, language)

        if config.dry_run:
            print(f"[DRY RUN][POLL][{language}] ({len(tweet_text)} chars)\n{tweet_text}\n")
        else:
            _deliver_post(
                config=config,
                tweet_text=tweet_text,
                headline=poll.question_en,
                poll_options=poll_options,
                x_client=x_client,
            )

        state.record_post(today_str, "poll", language, poll_id=poll.poll_id)
        state.save(config.state_path)
        return PostResult("poll", language, poll.question_en, tweet_text, config.publish_mode, not config.dry_run, config.dry_run)

    fresh_news = news_fetcher(state)
    if _should_prefer_news(state, fresh_news):
        item = fresh_news[0]
        tweet_text = generate_news_tweet(
            item,
            language=language,
            api_key=config.gemini_api_key,
            model=config.gemini_model,
            include_link=config.include_news_links,
        )
        if config.dry_run:
            print(f"[DRY RUN][NEWS][{language}] ({len(tweet_text)} chars)\n{tweet_text}\n")
        else:
            _deliver_post(
                config=config,
                tweet_text=tweet_text,
                headline=item.title,
                item_link=item.url,
                x_client=x_client,
            )

        state.record_post(
            today_str,
            "news",
            language,
            news_key=item.key,
            news_title=item.title,
        )
        state.save(config.state_path)
        return PostResult("news", language, item.title, tweet_text, config.publish_mode, not config.dry_run, config.dry_run)

    topic = _pick_next_topic(state, rng)
    tweet_text = generate_educational_tweet(
        topic,
        language=language,
        api_key=config.gemini_api_key,
        model=config.gemini_model,
    )
    if config.dry_run:
        print(f"[DRY RUN][EDU:{topic.category}][{language}] ({len(tweet_text)} chars)\n{tweet_text}\n")
    else:
        _deliver_post(
            config=config,
            tweet_text=tweet_text,
            headline=topic.title_en,
            x_client=x_client,
        )

    state.record_post(today_str, f"edu:{topic.category}", language, topic_id=topic.topic_id)
    state.save(config.state_path)
    return PostResult(f"edu:{topic.category}", language, topic.title_en, tweet_text, config.publish_mode, not config.dry_run, config.dry_run)


def run_batch(config: BotConfig, count: int = 1) -> list[PostResult]:
    """Run one or more posting cycles sequentially."""
    results: list[PostResult] = []
    for _ in range(max(1, count)):
        res = run_once(config)
        if res is None:
            break
        results.append(res)
    return results
