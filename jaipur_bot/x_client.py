"""Official X (Twitter) API v2 client using pure stdlib OAuth 1.0a HMAC-SHA1."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

X_TWEETS_ENDPOINT = "https://api.x.com/2/tweets"


class XApiError(RuntimeError):
    """Raised when the X API rejects or fails a tweet request."""


def _pct(value: str) -> str:
    return urllib.parse.quote(value, safe="")


def build_oauth1_header(
    method: str,
    url: str,
    consumer_key: str,
    consumer_secret: str,
    access_token: str,
    access_token_secret: str,
    nonce: str | None = None,
    timestamp: str | None = None,
) -> str:
    """Generate an RFC 5849 OAuth 1.0a Authorization header for JSON API calls."""
    oauth_params: dict[str, str] = {
        "oauth_consumer_key": consumer_key,
        "oauth_nonce": nonce or secrets.token_hex(16),
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": timestamp or str(int(time.time())),
        "oauth_token": access_token,
        "oauth_version": "1.0",
    }

    encoded_pairs = sorted((_pct(k), _pct(v)) for k, v in oauth_params.items())
    param_str = "&".join(f"{k}={v}" for k, v in encoded_pairs)
    base_string = "&".join((method.upper(), _pct(url), _pct(param_str)))
    signing_key = f"{_pct(consumer_secret)}&{_pct(access_token_secret)}"

    digest = hmac.new(
        signing_key.encode("utf-8"),
        base_string.encode("utf-8"),
        hashlib.sha1,
    ).digest()
    oauth_params["oauth_signature"] = base64.b64encode(digest).decode("ascii")

    header_parts = ", ".join(
        f'{_pct(k)}="{_pct(v)}"' for k, v in sorted(oauth_params.items())
    )
    return f"OAuth {header_parts}"


class XClient:
    """Posts tweets and optional native polls to X API v2."""

    def __init__(
        self,
        api_key: str,
        api_secret: str,
        access_token: str,
        access_token_secret: str,
        timeout: int = 15,
    ) -> None:
        if not all((api_key, api_secret, access_token, access_token_secret)):
            raise XApiError(
                "Missing X API credentials (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET)."
            )
        self.api_key = api_key
        self.api_secret = api_secret
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        self.timeout = timeout

    def post_tweet(
        self,
        text: str,
        poll_options: list[str] | None = None,
        poll_duration_minutes: int = 1440,
    ) -> dict[str, Any]:
        """Create a post on X via POST /2/tweets."""
        payload: dict[str, Any] = {"text": text.strip()}
        if poll_options:
            payload["poll"] = {
                "options": [opt[:25] for opt in poll_options[:4]],
                "duration_minutes": max(5, min(10080, poll_duration_minutes)),
            }

        auth_header = build_oauth1_header(
            method="POST",
            url=X_TWEETS_ENDPOINT,
            consumer_key=self.api_key,
            consumer_secret=self.api_secret,
            access_token=self.access_token,
            access_token_secret=self.access_token_secret,
        )
        body = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            X_TWEETS_ENDPOINT,
            data=body,
            headers={
                "Authorization": auth_header,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            raise XApiError(f"X API HTTP {exc.code}: {err_body}") from exc
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            raise XApiError(f"X API request failed: {exc}") from exc
