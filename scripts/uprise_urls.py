"""Uprise Africa Explorer booking URLs for soft-links and Book Now CTAs.

Prefer package-specific detail pages. Use the itineraries index only for
generic “compare packages / book a climb” CTAs that do not name a route.
"""

from __future__ import annotations

import html

UPRISE_INDEX = "https://www.upriseafricaexplorer.com/kilimanjaro-climb-itineraries.php"
UPRISE_BEST_TIME = "https://www.upriseafricaexplorer.com/best-time-to-climb-kilimanjaro.php"
UPRISE_LEMOSHO_7 = "https://www.upriseafricaexplorer.com/7-days-lemosho-route.php"
UPRISE_LEMOSHO_8 = "https://www.upriseafricaexplorer.com/8_days_lemosho_route.php"
UPRISE_MACHAME_6 = "https://www.upriseafricaexplorer.com/6-days-machame-route.php"
UPRISE_MACHAME_7 = "https://www.upriseafricaexplorer.com/7-days-machame-route.php"
UPRISE_MARANGU_5 = "https://www.upriseafricaexplorer.com/5-days-marangu-route.php"
UPRISE_MARANGU_6 = "https://www.upriseafricaexplorer.com/6-days-marangu-route.php"
UPRISE_UMBWE_6 = "https://www.upriseafricaexplorer.com/6-days-umbwe-route.php"
UPRISE_RONGAI_7 = "https://www.upriseafricaexplorer.com/7-days-rongai-route.php"
UPRISE_NORTHERN_9 = (
    "https://www.upriseafricaexplorer.com/9-days-northern-circuit-kilimanjaro-route"
)
UPRISE_MARANGU_2 = (
    "https://www.upriseafricaexplorer.com/2-days-hike-marangu-kilimanjaro-route"
)

# Our package slug → matching Uprise detail URL (scraped from their listing).
PACKAGE_UPRISE: dict[str, str] = {
    "5-days-marangu-route": UPRISE_MARANGU_5,
    "6-days-marangu-route": UPRISE_MARANGU_6,
    "6-days-machame-route": UPRISE_MACHAME_6,
    "6-days-umbwe-route": UPRISE_UMBWE_6,
    "7-days-machame-route": UPRISE_MACHAME_7,
    "7-days-lemosho-route": UPRISE_LEMOSHO_7,
    "8-days-lemosho-route": UPRISE_LEMOSHO_8,
    "7-days-rongai-route": UPRISE_RONGAI_7,
    "2-days-marangu-hike": UPRISE_MARANGU_2,
    "9-days-northern-circuit": UPRISE_NORTHERN_9,
}

# Phrase → URL overrides (case-insensitive match on soft-link visible text).
# Only generic / topic phrases — route names inherit the page’s package URL
# (or are set explicitly in static HTML on listing / journey pages).
TOPIC_UPRISE: dict[str, str] = {
    "best time to climb kilimanjaro": UPRISE_BEST_TIME,
    "compare kilimanjaro trek packages": UPRISE_INDEX,
    "kilimanjaro climb itineraries": UPRISE_INDEX,
    "book a climb package": UPRISE_INDEX,
    "book the western approach": UPRISE_LEMOSHO_8,
    "book the western lemosho approach": UPRISE_LEMOSHO_8,
}


def soft_link(text: str, url: str) -> str:
    return (
        f'<a class="soft-link" href="{url}" target="_blank" '
        f'rel="noopener noreferrer"><strong>{html.escape(text)}</strong></a>'
    )


def resolve_uprise_url(text: str, default: str | None = None) -> str:
    """Pick a Uprise URL for soft-link phrase text."""
    key = " ".join(text.strip().lower().split())
    if key in TOPIC_UPRISE:
        return TOPIC_UPRISE[key]
    if "best time" in key:
        return UPRISE_BEST_TIME
    return default or UPRISE_INDEX


def make_soft(default_url: str | None = None):
    """Return a soft(text) helper that prefers default_url (usually a package page)."""
    fallback = default_url or UPRISE_INDEX

    def soft(text: str) -> str:
        return soft_link(text, resolve_uprise_url(text, fallback))

    return soft


def package_url(slug: str) -> str:
    return PACKAGE_UPRISE.get(slug, UPRISE_INDEX)
