"""Persistent JSON state for deduplication, daily caps, and topic rotation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MAX_SEEN_NEWS = 400
MAX_RECENT_TOPICS = 60
MAX_RECENT_POLLS = 25
MAX_RECENT_TYPES = 12


def normalize_url_key(url: str, title: str = "") -> str:
    """Create a stable short hash key from URL or fallback title."""
    base = (url or title).strip().lower()
    return hashlib.sha256(base.encode("utf-8")).hexdigest()[:16]


@dataclass
class BotState:
    """Tracks published items so posts never duplicate and daily limits hold."""

    seen_news_keys: list[str] = field(default_factory=list)
    seen_news_titles: list[str] = field(default_factory=list)
    recent_topic_ids: list[str] = field(default_factory=list)
    recent_poll_ids: list[str] = field(default_factory=list)
    recent_post_types: list[str] = field(default_factory=list)
    last_language: str = "english"
    daily_counts: dict[str, int] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path) -> "BotState":
        """Load state from disk, returning empty state if missing or invalid."""
        if not path.is_file():
            return cls()
        try:
            raw: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return cls()
        return cls(
            seen_news_keys=list(raw.get("seen_news_keys", []))[-MAX_SEEN_NEWS:],
            seen_news_titles=list(raw.get("seen_news_titles", []))[-MAX_SEEN_NEWS:],
            recent_topic_ids=list(raw.get("recent_topic_ids", []))[-MAX_RECENT_TOPICS:],
            recent_poll_ids=list(raw.get("recent_poll_ids", []))[-MAX_RECENT_POLLS:],
            recent_post_types=list(raw.get("recent_post_types", []))[-MAX_RECENT_TYPES:],
            last_language=str(raw.get("last_language", "english")),
            daily_counts={
                str(k): int(v) for k, v in dict(raw.get("daily_counts", {})).items()
            },
        )

    def save(self, path: Path) -> None:
        """Persist trimmed state atomically to JSON."""
        path.parent.mkdir(parents=True, exist_ok=True)
        # Keep only the most recent 14 days of daily counters.
        trimmed_days = dict(sorted(self.daily_counts.items())[-14:])
        payload = {
            "seen_news_keys": self.seen_news_keys[-MAX_SEEN_NEWS:],
            "seen_news_titles": self.seen_news_titles[-MAX_SEEN_NEWS:],
            "recent_topic_ids": self.recent_topic_ids[-MAX_RECENT_TOPICS:],
            "recent_poll_ids": self.recent_poll_ids[-MAX_RECENT_POLLS:],
            "recent_post_types": self.recent_post_types[-MAX_RECENT_TYPES:],
            "last_language": self.last_language,
            "daily_counts": trimmed_days,
        }
        tmp_path = path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp_path.replace(path)

    def posts_today(self, date_str: str) -> int:
        """Return number of posts published on a given YYYY-MM-DD date."""
        return self.daily_counts.get(date_str, 0)

    def record_post(
        self,
        date_str: str,
        post_type: str,
        language: str,
        news_key: str | None = None,
        news_title: str | None = None,
        topic_id: str | None = None,
        poll_id: str | None = None,
    ) -> None:
        """Update counters and deduplication history after a successful post."""
        self.daily_counts[date_str] = self.posts_today(date_str) + 1
        self.last_language = language
        self.recent_post_types = (self.recent_post_types + [post_type])[-MAX_RECENT_TYPES:]
        if news_key and news_key not in self.seen_news_keys:
            self.seen_news_keys = (self.seen_news_keys + [news_key])[-MAX_SEEN_NEWS:]
        if news_title and news_title not in self.seen_news_titles:
            self.seen_news_titles = (self.seen_news_titles + [news_title])[-MAX_SEEN_NEWS:]
        if topic_id:
            updated = [tid for tid in self.recent_topic_ids if tid != topic_id] + [topic_id]
            self.recent_topic_ids = updated[-MAX_RECENT_TOPICS:]
        if poll_id:
            updated_polls = [pid for pid in self.recent_poll_ids if pid != poll_id] + [poll_id]
            self.recent_poll_ids = updated_polls[-MAX_RECENT_POLLS:]
