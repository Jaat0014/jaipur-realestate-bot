"""CLI entry point for the Jaipur real estate X (Twitter) automation."""

from __future__ import annotations

import argparse
from dataclasses import replace

from jaipur_bot.config import BotConfig
from jaipur_bot.runner import run_batch


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Automated Jaipur real estate educational & news X (Twitter) bot."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Generate and print tweets without updating RSS or posting to X.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of posts to generate in this run (default: 1).",
    )
    parser.add_argument(
        "--language",
        choices=("english", "hindi", "mix", "rotate"),
        default=None,
        help="Override POST_LANGUAGE for this run.",
    )
    parser.add_argument(
        "--mode",
        choices=("rss", "x_api", "both"),
        default=None,
        help="Override PUBLISH_MODE for this run.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config = BotConfig.from_env()
    if args.dry_run:
        config = replace(config, dry_run=True)
    if args.language:
        config = replace(config, post_language=args.language)
    if args.mode:
        config = replace(config, publish_mode=args.mode)

    results = run_batch(config, count=args.count)
    print(f"Completed run: {len(results)} X post(s) processed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
