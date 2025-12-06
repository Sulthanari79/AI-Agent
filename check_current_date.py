#!/usr/bin/env python3
"""Simple CLI utility to print the current date.

Examples
--------
    # Basic usage (defaults to Indonesian output)
    ./check_current_date.py

    # English output without the time portion
    ./check_current_date.py --language en --hide-time

    # Force a specific timezone
    ./check_current_date.py --timezone Asia/Jakarta
"""
from __future__ import annotations

import argparse
from datetime import datetime
from typing import Dict, Sequence

try:  # Python 3.9+
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:  # pragma: no cover - for older Python versions
    ZoneInfo = None  # type: ignore

    class ZoneInfoNotFoundError(Exception):
        """Compatibility fallback when zoneinfo is missing."""

LANGUAGE_DATA: Dict[str, Dict[str, Sequence[str] | str]] = {
    "en": {
        "days": (
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday",
        ),
        "months": (
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ),
        "template": "{day_name}, {day} {month_name} {year}",
        "time_prefix": "at",
    },
    "id": {
        "days": (
            "Senin",
            "Selasa",
            "Rabu",
            "Kamis",
            "Jumat",
            "Sabtu",
            "Minggu",
        ),
        "months": (
            "Januari",
            "Februari",
            "Maret",
            "April",
            "Mei",
            "Juni",
            "Juli",
            "Agustus",
            "September",
            "Oktober",
            "November",
            "Desember",
        ),
        "template": "{day_name}, {day} {month_name} {year}",
        "time_prefix": "pukul",
    },
}

DEFAULT_LANGUAGE = "id"


def human_readable_datetime(
    dt: datetime, language: str = DEFAULT_LANGUAGE, include_time: bool = True
) -> str:
    """Return a human friendly date string in the requested language."""

    language_key = language if language in LANGUAGE_DATA else DEFAULT_LANGUAGE
    config = LANGUAGE_DATA[language_key]

    day_name = config["days"][dt.weekday()]
    month_name = config["months"][dt.month - 1]
    base_message = config["template"].format(
        day_name=day_name, day=dt.day, month_name=month_name, year=dt.year
    )

    if include_time:
        time_part = dt.strftime("%H:%M:%S")
        base_message = f"{base_message} {config['time_prefix']} {time_part}"

    return base_message


def current_datetime(timezone_name: str | None = None) -> datetime:
    """Return the current datetime, optionally in a specific timezone."""

    if timezone_name:
        if ZoneInfo is None:
            raise ValueError(
                "Timezone support is not available on this Python interpreter."
            )

        try:
            tzinfo = ZoneInfo(timezone_name)
        except ZoneInfoNotFoundError as exc:  # pragma: no cover - pass-through
            raise ValueError(
                f"Timezone '{timezone_name}' is not a valid IANA identifier."
            ) from exc

        return datetime.now(tzinfo)

    return datetime.now().astimezone()


def build_output(dt: datetime, language: str, include_time: bool) -> str:
    """Build the message printed to the terminal."""

    human_line = human_readable_datetime(dt, language, include_time)
    iso_line = dt.isoformat(timespec="seconds")
    return f"{human_line}\nISO: {iso_line}"


def parse_arguments() -> tuple[argparse.ArgumentParser, argparse.Namespace]:
    """Parse CLI arguments."""

    parser = argparse.ArgumentParser(
        description="Print the current date in Indonesian or English."
    )
    parser.add_argument(
        "-l",
        "--language",
        choices=sorted(LANGUAGE_DATA.keys()),
        default=DEFAULT_LANGUAGE,
        help="Language to use for the human-readable message (default: Indonesian).",
    )
    parser.add_argument(
        "-t",
        "--timezone",
        help=(
            "Optional IANA timezone such as 'Asia/Jakarta'. "
            "Defaults to your local timezone."
        ),
    )
    parser.add_argument(
        "--hide-time",
        action="store_true",
        help="Only show the date, omitting the time portion.",
    )
    return parser, parser.parse_args()


def main() -> None:
    """Entry point for the CLI."""

    parser, args = parse_arguments()

    try:
        now = current_datetime(args.timezone)
    except ValueError as exc:
        parser.error(str(exc))

    message = build_output(now, args.language, include_time=not args.hide_time)
    print(message)


if __name__ == "__main__":
    main()
