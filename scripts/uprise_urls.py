"""Uprise Africa Explorer URLs for soft-links and Book Now CTAs.

Matching rule: every soft-linked keyword goes to the MOST RELEVANT Uprise page
for that keyword’s topic — not a catch-all itineraries dump.

  booking / Book Now (generic)  → contact / booking page
  packages / Climbing Packages  → climb itineraries index
  best time                     → best-time page
  cost                          → costs & tips guide
  Kilimanjaro / Mount …         → Info Kilimanjaro (about the climb)
  Machame / Lemosho / Marangu…  → that route’s package page
  Book Now on a package detail  → that package’s Uprise URL (button only)

Route-named phrases must never land on the generic itineraries index when a
specific Uprise route page exists. “Kilimanjaro trek” is not a catch-all for
route names.
"""

from __future__ import annotations

import html
import re

# --- Verified Uprise pages (HTTP 200, scraped 2026-12-06) ---

UPRISE_HOME = "https://www.upriseafricaexplorer.com/"
UPRISE_INDEX = "https://www.upriseafricaexplorer.com/kilimanjaro-climb-itineraries.php"
UPRISE_BOOKING = "https://www.upriseafricaexplorer.com/contactus.php"
UPRISE_ABOUT_CLIMB = "https://www.upriseafricaexplorer.com/kilimanjaro-climb.php"
UPRISE_ROUTES = "https://www.upriseafricaexplorer.com/kilimanjaro-climb-routes.php"
UPRISE_BEST_TIME = "https://www.upriseafricaexplorer.com/best-time-to-climb-kilimanjaro.php"
UPRISE_COST = (
    "https://www.upriseafricaexplorer.com/"
    "mount-kilimanjaro-climbing-routes-costs-and-tips-for-reaching-africas-highest-peak"
)
UPRISE_PACKAGES_GUIDE = (
    "https://www.upriseafricaexplorer.com/"
    "best-kilimanjaro-tanzania-tour-packages-routes-costs-and-climbing-guide"
)
UPRISE_HEALTH = "https://www.upriseafricaexplorer.com/health-and-medical-kilimanjaro-climb.php"
UPRISE_EQUIPMENT = "https://www.upriseafricaexplorer.com/kilimanjaro-climb-equipments.php"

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

# Canonical route landing pages (when phrase names a route but not a day count).
ROUTE_CANONICAL = {
    "marangu": UPRISE_MARANGU_6,
    "machame": UPRISE_MACHAME_7,
    "lemosho": UPRISE_LEMOSHO_8,
    "rongai": UPRISE_RONGAI_7,
    "umbwe": UPRISE_UMBWE_6,
    "northern": UPRISE_NORTHERN_9,
}

# Our package slug → matching Uprise detail URL.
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

SLUG_ROUTE: dict[str, str] = {
    "5-days-marangu-route": "marangu",
    "6-days-marangu-route": "marangu",
    "2-days-marangu-hike": "marangu",
    "6-days-machame-route": "machame",
    "7-days-machame-route": "machame",
    "7-days-lemosho-route": "lemosho",
    "8-days-lemosho-route": "lemosho",
    "7-days-rongai-route": "rongai",
    "6-days-umbwe-route": "umbwe",
    "9-days-northern-circuit": "northern",
}

# Exact phrase → URL (normalized lowercase). Longest phrases win via sort in resolver.
KEYWORD_UPRISE: dict[str, str] = {
    # Operator / home (Karibu and brand-operator phrases)
    "trusted local kilimanjaro tour operator": UPRISE_HOME,
    # Booking
    "book now": UPRISE_BOOKING,
    "booking": UPRISE_BOOKING,
    "book a climb": UPRISE_BOOKING,
    "book a climb package": UPRISE_INDEX,
    "book a kilimanjaro climb": UPRISE_BOOKING,
    "book your climb": UPRISE_BOOKING,
    "book a guided kilimanjaro trek": UPRISE_INDEX,
    # Packages / itineraries
    "climbing packages": UPRISE_INDEX,
    "kilimanjaro climbing packages": UPRISE_INDEX,
    "kilimanjaro trek packages": UPRISE_INDEX,
    "kilimanjaro trek package": UPRISE_INDEX,
    "compare kilimanjaro trek packages": UPRISE_INDEX,
    "kilimanjaro climb itineraries": UPRISE_INDEX,
    "kilimanjaro itinerary": UPRISE_INDEX,
    "kilimanjaro camping itinerary": UPRISE_INDEX,
    # Best time
    "best time to climb": UPRISE_BEST_TIME,
    "best time to climb kilimanjaro": UPRISE_BEST_TIME,
    # Cost
    "climbing cost": UPRISE_COST,
    "kilimanjaro climbing cost": UPRISE_COST,
    "cost": UPRISE_COST,
    # About the mountain / climb
    "kilimanjaro": UPRISE_ABOUT_CLIMB,
    "mount kilimanjaro": UPRISE_ABOUT_CLIMB,
    "climbing mount kilimanjaro": UPRISE_ABOUT_CLIMB,
    "climb kilimanjaro": UPRISE_ABOUT_CLIMB,
    "kilimanjaro trek": UPRISE_ABOUT_CLIMB,
    "mount kilimanjaro trek": UPRISE_ABOUT_CLIMB,
    "uhuru peak": UPRISE_ABOUT_CLIMB,
    # Tours / trekking (general activity, not a named route)
    "climbing tours": UPRISE_ABOUT_CLIMB,
    "kilimanjaro climbing tours": UPRISE_ABOUT_CLIMB,
    "trekking": UPRISE_ABOUT_CLIMB,
    "kilimanjaro trekking": UPRISE_ABOUT_CLIMB,
    # Routes overview
    "kilimanjaro route": UPRISE_ROUTES,
    "kilimanjaro routes": UPRISE_ROUTES,
    # Health / acclimatization
    "acclimatization on kilimanjaro": UPRISE_HEALTH,
    "health and medical": UPRISE_HEALTH,
    "altitude sickness": UPRISE_HEALTH,
    # Gear
    "kilimanjaro packing list": UPRISE_EQUIPMENT,
    "packing list": UPRISE_EQUIPMENT,
    # Named routes (canonical day-count pages)
    "machame route": UPRISE_MACHAME_7,
    "kilimanjaro machame route": UPRISE_MACHAME_7,
    "lemosho route": UPRISE_LEMOSHO_8,
    "kilimanjaro lemosho route": UPRISE_LEMOSHO_8,
    "marangu route": UPRISE_MARANGU_6,
    "6-day marangu route": UPRISE_MARANGU_6,
    "5-day marangu route": UPRISE_MARANGU_5,
    "marangu hike": UPRISE_MARANGU_2,
    "kilimanjaro day hike": UPRISE_MARANGU_2,
    "rongai route": UPRISE_RONGAI_7,
    "umbwe route": UPRISE_UMBWE_6,
    "northern circuit": UPRISE_NORTHERN_9,
    # Western / Lemosho booking CTAs used on journey + footer
    "book the western approach": UPRISE_LEMOSHO_8,
    "book the western lemosho approach": UPRISE_LEMOSHO_8,
    "book a longer western climb": UPRISE_LEMOSHO_8,
    "book a longer western package": UPRISE_LEMOSHO_8,
    "book a longer western schedule": UPRISE_LEMOSHO_8,
    "book a western itinerary with more days": UPRISE_LEMOSHO_8,
    "book nights across the shira plateau": UPRISE_LEMOSHO_8,
    "book the londorosi forest start": UPRISE_LEMOSHO_8,
    "book the western camping circuit": UPRISE_LEMOSHO_8,
    "book the western forest path": UPRISE_LEMOSHO_8,
    "choose a longer western booking": UPRISE_LEMOSHO_8,
    "book that path": UPRISE_LEMOSHO_8,
}

# Topic hint patterns (ordered: first match with highest specificity via sorted length).
_TOPIC_HINTS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bbest time\b"), UPRISE_BEST_TIME),
    (re.compile(r"\b(climbing )?cost\b|\bprice\b|\bfees?\b"), UPRISE_COST),
    (re.compile(r"\b(packag|itinerar|compare .+trek)"), UPRISE_INDEX),
    (re.compile(r"\b(book(ing)?|reserve|enquire|enquir)\b"), UPRISE_BOOKING),
    (re.compile(r"\b(acclimat|altitude|ams|health|medical)\b"), UPRISE_HEALTH),
    (re.compile(r"\b(packing|equipment|gear list)\b"), UPRISE_EQUIPMENT),
    (re.compile(r"\bnorthern circuit\b"), UPRISE_NORTHERN_9),
    (re.compile(r"\bumabwe\b"), UPRISE_UMBWE_6),
    (re.compile(r"\brongai\b"), UPRISE_RONGAI_7),
    (re.compile(r"\blemosho\b|\bwestern (approach|forest|camping|lemosho)\b|\bshira\b|\blondoros"), UPRISE_LEMOSHO_8),
    (re.compile(r"\bmachame\b"), UPRISE_MACHAME_7),
    (re.compile(r"\bmarangu hike\b|\bday hike\b"), UPRISE_MARANGU_2),
    (re.compile(r"\bmarangu\b"), UPRISE_MARANGU_6),
    (re.compile(r"\broutes?\b"), UPRISE_ROUTES),
    (re.compile(r"\b(kilimanjaro|uhuru|trekking|climbing tours|mount kilimanjaro)\b"), UPRISE_ABOUT_CLIMB),
]


def _norm(text: str) -> str:
    return " ".join(text.strip().lower().split())


def soft_link(text: str, url: str) -> str:
    return (
        f'<a class="soft-link" href="{url}" target="_blank" '
        f'rel="noopener noreferrer"><strong>{html.escape(text)}</strong></a>'
    )


def _route_named_in(key: str, route: str) -> bool:
    if route == "northern":
        return "northern" in key
    return route in key


def resolve_uprise_url(
    text: str,
    default: str | None = None,
    package_slug: str | None = None,
) -> str:
    """Pick the most relevant Uprise URL for soft-link phrase text."""
    key = _norm(text)
    pkg_url = PACKAGE_UPRISE.get(package_slug) if package_slug else None
    route = SLUG_ROUTE.get(package_slug) if package_slug else None

    # On a package page: phrases that name THIS package’s route → that package URL.
    if pkg_url and route and _route_named_in(key, route):
        # Don’t steal other-route comparisons (“unlike Machame…” on Rongai).
        other_routes = [r for r in ROUTE_CANONICAL if r != route]
        if not any(_route_named_in(key, r) for r in other_routes):
            return pkg_url

    # Exact keyword map (prefer longer keys when multiple could apply — callers
    # usually pass the full phrase, so exact lookup is enough).
    if key in KEYWORD_UPRISE:
        return KEYWORD_UPRISE[key]

    # Longest exact substring among known keywords.
    for phrase in sorted(KEYWORD_UPRISE, key=len, reverse=True):
        if phrase in key and len(phrase) >= 8:
            return KEYWORD_UPRISE[phrase]

    # Topic / route hint patterns.
    for pattern, url in _TOPIC_HINTS:
        if pattern.search(key):
            return url

    return default or UPRISE_INDEX


def make_soft(default_url: str | None = None, package_slug: str | None = None):
    """Return a soft(text) helper. Prefer package_slug for route-family overrides."""
    fallback = default_url or (
        PACKAGE_UPRISE.get(package_slug) if package_slug else None
    ) or UPRISE_INDEX

    def soft(text: str) -> str:
        return soft_link(text, resolve_uprise_url(text, fallback, package_slug))

    return soft


def package_url(slug: str) -> str:
    return PACKAGE_UPRISE.get(slug, UPRISE_INDEX)
