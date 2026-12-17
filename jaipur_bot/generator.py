"""280-character X (Twitter) post generator with Gemini free tier and built-in fallback."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from typing import Any

from .news_fetcher import NewsItem
from .topics import EducationalTopic, PollTopic

X_MAX_CHARS = 280
X_TCO_URL_LEN = 23
URL_REGEX = re.compile(r"https?://\S+")
LANGUAGE_ROTATION = ("english", "mix", "hindi")


def resolve_language(configured: str, last_language: str) -> str:
    """Resolve target post language from configuration and previous post language."""
    if configured in LANGUAGE_ROTATION:
        return configured
    try:
        idx = LANGUAGE_ROTATION.index(last_language)
        return LANGUAGE_ROTATION[(idx + 1) % len(LANGUAGE_ROTATION)]
    except ValueError:
        return "english"


def x_weighted_length(text: str) -> int:
    """Compute tweet length counting each HTTP(S) URL as 23 t.co characters."""
    def _replace_url(match: re.Match[str]) -> str:
        return "x" * X_TCO_URL_LEN

    return len(URL_REGEX.sub(_replace_url, text))


def clean_plain_tweet(text: str) -> str:
    """Strip accidental Markdown/HTML formatting so tweet renders cleanly on X."""
    cleaned = text.strip()
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    cleaned = re.sub(r"\*\*(.+?)\*\*", r"\1", cleaned)
    cleaned = re.sub(r"__(.+?)__", r"\1", cleaned)
    cleaned = re.sub(r"^#+\s+", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def enforce_tweet_length(text: str, max_len: int = X_MAX_CHARS) -> str:
    """Trim tweet cleanly on word/line boundaries to fit X's character limit."""
    cleaned = clean_plain_tweet(text)
    if x_weighted_length(cleaned) <= max_len:
        return cleaned

    # Preserve trailing URL if present so source link isn't corrupted.
    urls = URL_REGEX.findall(cleaned)
    trailing_url = urls[-1] if urls and cleaned.endswith(urls[-1]) else ""
    body = cleaned[: -len(trailing_url)].rstrip() if trailing_url else cleaned

    reserved = (X_TCO_URL_LEN + 2) if trailing_url else 0
    allowed = max(40, max_len - reserved)

    if len(body) > allowed:
        cut = body[: allowed - 1].rstrip()
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0].rstrip(" ,;:-")
        body = cut + "…"

    result = f"{body}\n{trailing_url}".strip() if trailing_url else body
    while x_weighted_length(result) > max_len and len(result) > 20:
        result = result[:-2].rstrip() + "…"
    return result


def _language_instruction(language: str) -> str:
    if language == "hindi":
        return (
            "Write in crisp, natural Hindi (Devanagari script). Keep common terms like "
            "JDA, RERA, DLC, 90B, FAR in English/acronyms where natural."
        )
    if language == "mix":
        return (
            "Write in natural Hinglish (English + Hindi in Roman script, like Indian creators on X: "
            "'Jaipur me plot lene se pehle JDA Patta aur 90B zaroor check karein')."
        )
    return "Write in crisp, clear Indian English."


def call_gemini(
    prompt: str,
    api_key: str,
    model: str = "gemini-2.5-flash",
    timeout: int = 20,
) -> str | None:
    """Call Google Gemini REST API free tier; return text or None on failure."""
    if not api_key:
        return None
    endpoint = (
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        f"?key={api_key}"
    )
    payload: dict[str, Any] = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.65,
            "maxOutputTokens": 260,
        },
    }
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return None

    candidates = data.get("candidates") or []
    if not candidates:
        return None
    parts = candidates[0].get("content", {}).get("parts") or []
    text = "".join(str(p.get("text", "")) for p in parts).strip()
    return text or None


def _short_hashtags(tags: str, limit: int = 2) -> str:
    found = [t for t in tags.split() if t.startswith("#")]
    return " ".join(found[:limit]) if found else "#JaipurRealEstate"


def build_educational_tweet_fallback(topic: EducationalTopic, language: str) -> str:
    """Format a concise <=280-char educational X post without any LLM API call."""
    tags = _short_hashtags(topic.hashtags, limit=2)
    if language == "hindi":
        candidates = (
            f"{topic.title_hi}\n\n• {topic.key_points_hi[0]}\n\n{topic.takeaway_hi}\n{tags}",
            f"{topic.title_hi}\n\n{topic.takeaway_hi}\n\n{tags}",
            f"{topic.title_hi}\n\n• {topic.key_points_hi[0]}\n\n{tags}",
        )
    elif language == "mix":
        candidates = (
            f"Jaipur Real Estate Tip: {topic.title_en}\n\n• {topic.key_points_en[0]}\n\n{tags}",
            f"{topic.title_en}\n\n{topic.takeaway_en}\n\n{tags}",
        )
    else:
        candidates = (
            f"{topic.title_en}\n\n• {topic.key_points_en[0]}\n\n{topic.takeaway_en}\n{tags}",
            f"{topic.title_en}\n\n{topic.takeaway_en}\n\n{tags}",
            f"{topic.title_en}\n\n• {topic.key_points_en[0]}\n\n{tags}",
        )

    for candidate in candidates:
        if x_weighted_length(candidate) <= X_MAX_CHARS:
            return clean_plain_tweet(candidate)

    # Preserve hashtags at the end if all variants exceed 280 chars.
    core = enforce_tweet_length(candidates[-1].removesuffix(tags).strip(), max_len=X_MAX_CHARS - len(tags) - 2)
    return enforce_tweet_length(f"{core}\n\n{tags}")


def build_news_tweet_fallback(
    item: NewsItem,
    language: str,
    include_link: bool = False,
) -> str:
    """Format a concise <=280-char Jaipur real estate news tweet without an LLM."""
    tags = "#JaipurRealEstate"
    if language == "hindi":
        prefix = "जयपुर रियल एस्टेट अपडेट:"
        source_line = f"स्रोत: {item.source}"
    else:
        prefix = "Jaipur Real Estate Update:"
        source_line = f"Source: {item.source}"

    if include_link:
        suffix = f"({source_line}) {tags}\n{item.url}"
        reserved = x_weighted_length(suffix) + 2
        headline = enforce_tweet_length(f"{prefix} {item.title}", max_len=max(60, X_MAX_CHARS - reserved))
        return enforce_tweet_length(f"{headline}\n{suffix}")

    suffix = f"({source_line})\n{tags}"
    reserved = len(suffix) + 2
    headline = enforce_tweet_length(f"{prefix} {item.title}", max_len=max(60, X_MAX_CHARS - reserved))
    return enforce_tweet_length(f"{headline}\n\n{suffix}")


def generate_educational_tweet(
    topic: EducationalTopic,
    language: str,
    api_key: str = "",
    model: str = "gemini-2.5-flash",
    llm_caller=call_gemini,
) -> str:
    """Generate a <=280-char educational Jaipur real estate X post."""
    if api_key:
        anchors = "\n".join(f"- {pt}" for pt in topic.key_points_en)
        prompt = (
            "Write ONE educational X (Twitter) post for a non-commercial account about Jaipur real estate.\n"
            f"Language: {_language_instruction(language)}\n"
            "Strict rules:\n"
            "1. MUST be under 265 characters total (hard X limit is 280).\n"
            "2. Plain text only—NO Markdown (** or # headings), NO HTML tags, NO URLs.\n"
            "3. Zero promotion of any builder, project, or broker; no fake numbers.\n"
            "4. Include 1–2 relevant hashtags at the end.\n\n"
            f"Topic: {topic.title_en}\n"
            f"Facts:\n{anchors}\n"
            f"Takeaway: {topic.takeaway_en}"
        )
        generated = llm_caller(prompt, api_key=api_key, model=model)
        if generated:
            return enforce_tweet_length(generated)

    return build_educational_tweet_fallback(topic, language)


def generate_news_tweet(
    item: NewsItem,
    language: str,
    api_key: str = "",
    model: str = "gemini-2.5-flash",
    include_link: bool = False,
    llm_caller=call_gemini,
) -> str:
    """Generate a <=280-char Jaipur real estate news summary tweet."""
    if api_key:
        link_rule = (
            f"Include this exact URL at the very end: {item.url}"
            if include_link
            else "Do NOT include any URL/link; just mention the source name."
        )
        prompt = (
            "Write ONE neutral, informative X (Twitter) post summarizing this Jaipur real estate news.\n"
            f"Language: {_language_instruction(language)}\n"
            "Strict rules:\n"
            "1. MUST fit under 265 characters total (counting URLs as 23 chars).\n"
            "2. Plain text only—NO Markdown, NO HTML, NO promotion, NO invented facts.\n"
            f"3. {link_rule}\n"
            "4. End with #JaipurRealEstate.\n\n"
            f"Headline: {item.title}\n"
            f"Source: {item.source}\n"
            f"Snippet: {item.summary}"
        )
        generated = llm_caller(prompt, api_key=api_key, model=model)
        if generated:
            cleaned = clean_plain_tweet(generated)
            if include_link and item.url not in cleaned:
                cleaned = f"{cleaned}\n{item.url}"
            return enforce_tweet_length(cleaned)

    return build_news_tweet_fallback(item, language, include_link=include_link)


def format_poll_tweet_text(poll: PollTopic, language: str) -> str:
    """Format a poll/quiz as a standalone <=280-char conversation tweet (for RSS/IFTTT)."""
    question = poll.question_hi if language == "hindi" else poll.question_en
    options = poll.options_hi if language == "hindi" else poll.options_en
    letters = ("A", "B", "C", "D")
    choices = "\n".join(f"{letters[i]}) {opt}" for i, opt in enumerate(options[:4]))
    footer = (
        "Reply with A/B/C/D! #JaipurRealEstate"
        if language != "hindi"
        else "अपना उत्तर A/B/C/D कमेंट करें! #JaipurRealEstate"
    )
    return enforce_tweet_length(f"{question}\n\n{choices}\n\n{footer}")


def format_native_x_poll(poll: PollTopic, language: str) -> tuple[str, list[str]]:
    """Build (tweet_text, options) for X API v2 native poll (4 options, <=25 chars each)."""
    question = poll.question_hi if language == "hindi" else poll.question_en
    options = poll.options_hi if language == "hindi" else poll.options_en
    short_options = [opt[:25].strip() for opt in options[:4]]
    text = enforce_tweet_length(f"{question}\n#JaipurRealEstate")
    return text, short_options
