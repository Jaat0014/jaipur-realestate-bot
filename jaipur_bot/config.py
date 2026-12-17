"""Configuration loader for Jaipur real estate X (Twitter) automation."""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone, tzinfo
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_STATE_PATH = BASE_DIR / "data" / "state.json"
DEFAULT_FEED_PATH = BASE_DIR / "docs" / "feed.xml"

IST_FALLBACK = timezone(timedelta(hours=5, minutes=30), name="IST")
VALID_LANGUAGES = ("english", "hindi", "mix", "rotate")
VALID_PUBLISH_MODES = ("rss", "x_api", "both")


def load_dotenv(env_path: Path | None = None) -> None:
    """Load key=value pairs from a .env file into os.environ if unset."""
    path = env_path or (BASE_DIR / ".env")
    if not path.is_file():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def get_tz(tz_name: str = "Asia/Kolkata") -> tzinfo:
    """Return ZoneInfo when available, falling back to fixed IST on Windows."""
    try:
        return ZoneInfo(tz_name)
    except (ZoneInfoNotFoundError, Exception):
        if tz_name in ("Asia/Kolkata", "Asia/Calcutta", "IST"):
            return IST_FALLBACK
        return timezone.utc


def now_ist() -> datetime:
    """Return current timezone-aware datetime in IST."""
    return datetime.now(get_tz("Asia/Kolkata"))


def _parse_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in ("1", "true", "yes", "on")


def _parse_int(value: str | None, default: int, minimum: int = 1, maximum: int = 50) -> int:
    if not value:
        return default
    try:
        parsed = int(value.strip())
    except ValueError:
        return default
    return max(minimum, min(maximum, parsed))


@dataclass(frozen=True)
class BotConfig:
    """Runtime settings for the Jaipur real estate X automation."""

    publish_mode: str
    feed_path: Path
    feed_title: str
    feed_link: str
    x_api_key: str
    x_api_secret: str
    x_access_token: str
    x_access_token_secret: str
    gemini_api_key: str
    gemini_model: str
    post_language: str
    max_posts_per_day: int
    include_polls: bool
    include_news_links: bool
    dry_run: bool
    state_path: Path

    @classmethod
    def from_env(cls, env_path: Path | None = None) -> "BotConfig":
        """Build configuration from environment variables and optional .env file."""
        load_dotenv(env_path)

        lang = os.environ.get("POST_LANGUAGE", "rotate").strip().lower()
        if lang not in VALID_LANGUAGES:
            lang = "rotate"

        mode = os.environ.get("PUBLISH_MODE", "rss").strip().lower()
        if mode not in VALID_PUBLISH_MODES:
            mode = "rss"

        state_override = os.environ.get("STATE_PATH", "").strip()
        state_path = Path(state_override) if state_override else DEFAULT_STATE_PATH

        feed_override = os.environ.get("FEED_PATH", "").strip()
        feed_path = Path(feed_override) if feed_override else DEFAULT_FEED_PATH

        return cls(
            publish_mode=mode,
            feed_path=feed_path,
            feed_title=os.environ.get("FEED_TITLE", "Jaipur Real Estate Info & Education").strip(),
            feed_link=os.environ.get("FEED_LINK", "https://example.github.io/jaipur-realestate-bot/").strip(),
            x_api_key=os.environ.get("X_API_KEY", "").strip(),
            x_api_secret=os.environ.get("X_API_SECRET", "").strip(),
            x_access_token=os.environ.get("X_ACCESS_TOKEN", "").strip(),
            x_access_token_secret=os.environ.get("X_ACCESS_TOKEN_SECRET", "").strip(),
            gemini_api_key=os.environ.get("GEMINI_API_KEY", "").strip(),
            gemini_model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash",
            post_language=lang,
            max_posts_per_day=_parse_int(os.environ.get("MAX_POSTS_PER_DAY"), default=12, minimum=1, maximum=20),
            include_polls=_parse_bool(os.environ.get("INCLUDE_POLLS"), default=True),
            include_news_links=_parse_bool(os.environ.get("INCLUDE_NEWS_LINKS"), default=False),
            dry_run=_parse_bool(os.environ.get("DRY_RUN"), default=False),
            state_path=state_path,
        )
