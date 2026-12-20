#!/usr/bin/env python3
"""Generate package detail pages and rewrite packages.html card links."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

from package_rich_copy import SECTION_ORDER, build_rich
from uprise_urls import (
    PACKAGE_UPRISE,
    UPRISE_INDEX,
    UPRISE_LEMOSHO_8,
    make_soft,
    package_url,
)

ROOT = Path(__file__).resolve().parents[1]
PACKAGES_DIR = ROOT / "packages"
SITE_ORIGIN = "https://www.mountkilimanjarotreks.com"
# Backward-compatible alias: generic itineraries index (fallback / listing CTAs).
UPRISE = UPRISE_INDEX
INCLUDED = [
    "Mountain tents or hut lodging as listed for the route",
    "Hotel nights in Moshi before and after the climb (twin share)",
    "Licensed mountain guides, assistant guides, cook and porters",
    "Kilimanjaro National Park fees and rescue fees",
    "All meals on the mountain",
    "Airport or Moshi hotel transfers for the climb dates",
    "Mess tent, dining gear and purified drinking water",
    "Pulse-oximeter checks and basic first-aid kit",
    "Fair porter treatment and load limits",
    "Sleeping mattress on camping routes",
]
NOT_INCLUDED = [
    "Tanzania entry visa",
    "International flights and travel insurance",
    "Personal trekking gear and sleeping bag hire",
    "Tips for the mountain crew",
    "Meals and drinks in Moshi outside the package plan",
    "Optional side trips or private upgrades",
]

# Module-level soft() defaults to the itineraries index (used only while
# PACKAGES literals are evaluated). Per-package generation uses make_soft().
soft = make_soft(UPRISE_INDEX)


RESP_BASES = {
    "aerial-crater",
    "crater-sun",
    "glacier-shadow",
    "journey-alpine",
    "journey-foothills",
    "journey-forest",
    "journey-heath",
    "journey-prepare",
    "savanna-peaks",
    "scree-porters",
    "snow-ridge",
    "summit-path",
}

EXT_MAP = {
    "karibu-uhuru": "jpg",
    "karibu-giraffe": "jpg",
    "trekker-joy": "jpg",
    "alpine-ridge": "jpg",
    "above-clouds": "jpg",
    "kili-peak-clouds": "jpg",
    "summit-ascent": "jpg",
    "camp-kibo": "jpg",
    "camp-above-clouds": "jpg",
    "camp-tents": "jpg",
    "camp-clouds": "jpg",
    "camp-golden": "jpg",
    "camp-groundsel": "jpg",
    "camp-moorland": "jpg",
    "mountain-climbers": "jpg",
    "mountain-group": "jpg",
    "uhuru-summit": "jpg",
    "journey-foothills": "jpg",
    "journey-forest": "jpg",
    "journey-heath": "jpg",
    "journey-alpine": "jpg",
    "journey-prepare": "jpg",
    "journey-plains": "jpg",
    "kili-plains": "jpg",
    "kili-trail": "jpg",
    "kili-summit": "jpg",
    "kili-ridge": "jpg",
    "kili-camp": "jpg",
    "tanzania-savanna": "jpg",
    "blog-gear": "jpg",
    "blog-acclimatise": "jpg",
    "hero-kilimanjaro": "jpg",
    "hero-video-poster": "jpg",
    "savanna-peaks": "png",
    "aerial-crater": "png",
    "glacier-shadow": "png",
    "snow-ridge": "png",
    "summit-path": "png",
    "crater-sun": "png",
    "scree-porters": "png",
    "lemosho-map": "png",
}


def picture(src_base: str, alt: str, *, eager: bool = False, sizes: str = "100vw") -> str:
    """src_base like 'journey-foothills' or 'summit-path' without extension."""
    ext = EXT_MAP.get(src_base, "jpg")
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    img = (
        f'<img src="../images/{src_base}.{ext}" alt="{html.escape(alt)}" '
        f'width="1000" height="564" decoding="async" {loading}>'
    )
    if src_base not in RESP_BASES:
        return f"<picture>\n      {img}\n    </picture>"
    return f"""<picture>
      <source type="image/avif" srcset="../images/resp/{src_base}-480.avif 480w, ../images/resp/{src_base}-800.avif 800w, ../images/resp/{src_base}-1000.avif 1000w" sizes="{sizes}">
      <source type="image/webp" srcset="../images/resp/{src_base}-480.webp 480w, ../images/resp/{src_base}-800.webp 800w, ../images/resp/{src_base}-1000.webp 1000w" sizes="{sizes}">
      {img}
    </picture>"""


PACKAGES = [
    {
        "slug": "5-days-marangu-route",
        "title": "5 days Marangu Route Kilimanjaro Climb",
        "days": "5 days",
        "route": "Marangu Route",
        "price": "$1,374",
        "image": "trekker-joy",
        "gallery": ["above-clouds", "journey-heath", "summit-path"],
        "card_id": "package-marangu-5",
        "overview": (
            f"<p>Marangu is Kilimanjaro’s hut route: dorm-style park lodges, a clear rainforest-to-saddle line, "
            f"and a midnight push from Kibo. This five-day plan suits travellers who want a complete "
            f"{soft('Marangu route')} summit attempt without camping gear, and who can accept a tighter acclimatisation window.</p>"
            f"<p>Days climb from Marangu Gate through Mandara and Horombo to Kibo, then the night ascent via Gilman’s Point "
            f"toward {soft('Uhuru Peak')}. It rewards steady fitness and a calm “pole pole” pace more than speed. "
            f"If your calendar is short but you still want to {soft('climb Kilimanjaro')} with a licensed Moshi crew, this is the classic hut answer.</p>"
            f"<p>From <strong>$1,374</strong> per person — confirm park fees and group size when you enquire. "
            f"Browse other {soft('Kilimanjaro trek packages')} if you can spare a sixth day for a Horombo rest night.</p>"
        ),
        "days_detail": [
            {
                "title": "Marangu Gate to Mandara Hut",
                "meta": "Hiking Time: 3–4 hours · 8 km / 5 miles",
                "body": "Briefing and gear check in Moshi, then drive to Marangu Gate for registration. The path climbs through damp montane forest with colobus monkeys and river noise. Reach Mandara Hut for dinner; optional side walk to Maundi Crater for Kenya–Tanzania views.",
            },
            {
                "title": "Mandara Hut to Horombo Hut",
                "meta": "Hiking Time: 5–6 hours · 12 km / 7.5 miles",
                "body": "Leave the canopy for open moorland. Mawenzi and Kibo frame the trail as giant groundsel and lobelia appear. Overnight at Horombo Hut (~3,720 m) where thinner air starts to matter — slow steps win.",
            },
            {
                "title": "Horombo Hut to Kibo Hut",
                "meta": "Hiking Time: 5–7 hours · 9 km / 5.5 miles",
                "body": "Cross the saddle between Mawenzi and Kibo into alpine desert. The last reliable water sits behind you. Arrive Kibo Hut for an early dinner and short rest before the midnight summit push.",
            },
            {
                "title": "Kibo Hut to Uhuru Peak to Horombo Hut",
                "meta": "Hiking Time: 6–8 hours · ~6 km up / 15 km down",
                "body": "Leave around 02:00 with headlamps on steep scree. Gilman’s Point sits on the crater rim; continue to Uhuru Peak (5,895 m) for sunrise photographs. Descend to Kibo for a short rest, then continue to Horombo for the night.",
            },
            {
                "title": "Horombo Hut to Marangu Gate",
                "meta": "Hiking Time: 4–5 hours · 20 km / 12.5 miles",
                "body": "Steady descent through moorland and forest back to Marangu Gate. Collect summit certificates and transfer to your Moshi hotel.",
            },
        ],
    },
    {
        "slug": "6-days-marangu-route",
        "title": "6 days Marangu Route Kilimanjaro Climb",
        "days": "6 days",
        "route": "Marangu Route",
        "price": "$1,629",
        "image": "alpine-ridge",
        "gallery": ["kili-peak-clouds", "journey-heath", "summit-path"],
        "card_id": "package-marangu-6",
        "overview": (
            f"<p>Same hut lodges and eastern trail as the five-day plan — with one quieter night added at Horombo. "
            f"That extra day is the practical difference: more time for {soft('acclimatization on Kilimanjaro')} before the "
            f"alpine saddle and the long night from Kibo.</p>"
            f"<p>This {soft('6-day Marangu Route')} still sleeps indoors instead of tents, so it suits climbers who prefer "
            f"solid beds and a familiar forest-to-moorland rhythm. Summit morning still aims for Gilman’s Point and "
            f"{soft('Uhuru Peak')}; the buffer simply means more people arrive with energy left for the rim.</p>"
            f"<p>From <strong>$1,629</strong>. Dry months (roughly January–March and June–October) are often named when people "
            f"ask about the {soft('best time to climb Kilimanjaro')} — message our agent to match dates to your group.</p>"
        ),
        "days_detail": [
            {
                "title": "Marangu Gate to Mandara Hut",
                "meta": "Hiking Time: 3–4 hours · 8 km / 5 miles",
                "body": "Moshi briefing, then forest walking from Marangu Gate to Mandara Hut. Optional Maundi Crater walk for wide plains views.",
            },
            {
                "title": "Mandara Hut to Horombo Hut",
                "meta": "Hiking Time: 5–6 hours · 12 km / 7.5 miles",
                "body": "Ascend into moorland with Mawenzi and Kibo on the skyline. Overnight Horombo Hut among giant lobelia.",
            },
            {
                "title": "Acclimatisation day at Horombo Hut",
                "meta": "Optional hike · light day",
                "body": "Rest day with an optional walk toward Zebra Rocks. Return to Horombo for lunch and an easy afternoon so your body settles higher.",
            },
            {
                "title": "Horombo Hut to Kibo Hut",
                "meta": "Hiking Time: 5–7 hours · 9 km / 5.5 miles",
                "body": "Cross the alpine saddle to Kibo Hut. Early dinner and pack checks for summit morning.",
            },
            {
                "title": "Kibo Hut to Uhuru Peak to Horombo Hut",
                "meta": "Hiking Time: 6–8 hours · ~6 km up / 15 km down",
                "body": "Midnight departure to Gilman’s Point and Uhuru Peak. Photograph, then descend via Kibo to Horombo for a long recovery sleep.",
            },
            {
                "title": "Horombo Hut to Marangu Gate",
                "meta": "Hiking Time: 4–5 hours · 20 km / 12.5 miles",
                "body": "Descend through forest to Marangu Gate, certificates, and transfer back to Moshi.",
            },
        ],
    },
    {
        "slug": "6-days-machame-route",
        "title": "6 days Machame Route Kilimanjaro Climb",
        "days": "6 days",
        "route": "Machame Route",
        "price": "$1,551",
        "image": "above-clouds",
        "gallery": ["summit-ascent", "glacier-shadow", "summit-path"],
        "card_id": "package-machame-6",
        "overview": (
            f"<p>Classic southern camping character: rainforest ridges, the Shira shoulder, Lava Tower’s climb-high sleep-low day, "
            f"then Barranco Wall and a southern-circuit finish. The {soft('Machame route')} in six days is scenic and "
            f"demanding — built for campers who want the classic southern views without stretching to a full week-plus.</p>"
            f"<p>You tent each night, so expect a full mountain crew and early starts. Summit night leaves Barafu for "
            f"Stella Point and {soft('Uhuru Peak')}, then a long descent to Mweka. It suits fit hikers comfortable with "
            f"steep days and shared trail traffic on popular stretches.</p>"
            f"<p>From <strong>$1,551</strong>. Compare this focused week with longer southern plans among our "
            f"{soft('Kilimanjaro camping itinerary')} options, or browse wider {soft('Kilimanjaro trek packages')} "
            f"if you want a Karanga rest night before summit morning.</p>"
        ),
        "days_detail": [
            {
                "title": "Machame Gate to Machame Camp",
                "meta": "Hiking Time: 5–6 hours · 11 km / 7 miles",
                "body": "Drive through Machame village to the gate. Forest trail climbs a muddy ridge to Machame Camp (~3,000 m).",
            },
            {
                "title": "Machame Camp to Shira Camp",
                "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles",
                "body": "Leave the glades for rocky ridges and a river gorge. Reach Shira Camp (~3,840 m) with optional afternoon crater walk.",
            },
            {
                "title": "Shira Camp to Lava Tower to Barranco Camp",
                "meta": "Hiking Time: 5–6 hours · 10 km / 6 miles",
                "body": "Climb toward Lava Tower (~4,650 m) then descend to Barranco Camp (~3,950 m). Net altitude gain is small; the day builds acclimatisation.",
            },
            {
                "title": "Barranco Camp to Karanga to Barafu Camp",
                "meta": "Hiking Time: 6–8 hours · 9 km / 6 miles",
                "body": "Scale the Barranco Wall, traverse Karanga Valley, then continue to Barafu Camp on the southern circuit with glacier views.",
            },
            {
                "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                "body": "Leave near 02:00 for Stella Point and Uhuru Peak (5,895 m). Descend via Barafu to Mweka Camp for the final mountain night.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                "body": "Forest descent to Mweka Gate for certificates and transfer to Moshi.",
            },
        ],
    },
    {
        "slug": "6-days-umbwe-route",
        "title": "6 days Umbwe Route Kilimanjaro Climb",
        "days": "6 days",
        "route": "Umbwe Route",
        "price": "$1,560",
        "image": "kili-peak-clouds",
        "gallery": ["alpine-ridge", "journey-alpine", "snow-ridge"],
        "card_id": "package-umbwe-6",
        "overview": (
            f"<p>Umbwe is the steep southern ridge: narrow forest, quick height gain, and less social traffic than Machame’s "
            f"opening days. This {soft('Umbwe route')} plan is for strong, confident hikers who want a direct line and "
            f"already know a compressed schedule means less room for a slow acclimatisation curve.</p>"
            f"<p>After Umbwe Cave and Barranco you join the shared southern circuit — Wall scramble, Karanga, Barafu — "
            f"then the same Stella Point night toward {soft('Uhuru Peak')}. Think of it as a demanding "
            f"{soft('Kilimanjaro trek package')}, not a gentle first mountain holiday.</p>"
            f"<p>From <strong>$1,560</strong>. If you prefer more nights before summit push, review a longer "
            f"{soft('Kilimanjaro itinerary')} with our agent before you lock dates.</p>"
        ),
        "days_detail": [
            {
                "title": "Umbwe Gate to Umbwe Cave Camp",
                "meta": "Hiking Time: 5–7 hours · 11 km / 7 miles",
                "body": "Register at Umbwe Gate and climb a narrow ridge between the Umbwe and Lonzo rivers through dense rainforest to Umbwe Camp (~2,900 m).",
            },
            {
                "title": "Umbwe Cave Camp to Barranco Camp",
                "meta": "Hiking Time: 4–5 hours · 6 km / 4 miles",
                "body": "Follow Umbwe Ridge as forest gives way to heath. Descend through Senecio forest into Barranco Camp (~3,976 m).",
            },
            {
                "title": "Barranco Camp to Karanga Camp",
                "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles",
                "body": "Climb the Barranco Wall, cross ridges and valleys, then rise to Karanga Camp for an acclimatisation-focused night.",
            },
            {
                "title": "Karanga Camp to Barafu Camp",
                "meta": "Hiking Time: 4–5 hours · 4 km / 2 miles",
                "body": "Push through alpine desert to Barafu Camp (~4,673 m). Early dinner and summit kit layout.",
            },
            {
                "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 6–8 hours up / 4–6 hours down",
                "body": "Midnight ascent to Stella Point and Uhuru Peak. Descend to Barafu, then continue to Mweka Camp.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                "body": "Rainforest walk to Mweka Gate, certificates, and Moshi transfer.",
            },
        ],
    },
    {
        "slug": "7-days-machame-route",
        "title": "7 days Machame Route Kilimanjaro Climb",
        "days": "7 days",
        "route": "Machame Route",
        "price": "$1,786",
        "image": "summit-ascent",
        "gallery": ["camp-above-clouds", "aerial-crater", "summit-path"],
        "card_id": "package-machame-7",
        "overview": (
            f"<p>Seven days on Machame keeps the rainforest-to-Barranco drama of the southern camping line, then splits "
            f"Karanga and Barafu so summit morning starts with a shorter approach day behind you. Among "
            f"{soft('Kilimanjaro climb itineraries')}, this is a strong southern camping choice for many private groups.</p>"
            f"<p>The {soft('Machame route')} still uses Lava Tower for climb-high sleep-low, tents every night, and a "
            f"midnight departure for Stella Point and {soft('Uhuru Peak')}. It suits hikers who want scenery and a "
            f"sensible buffer without committing to eight or nine days.</p>"
            f"<p>From <strong>$1,786</strong>. Good dry-season windows are often discussed as the "
            f"{soft('best time to climb Kilimanjaro')} — we confirm crew, park fees, and your Moshi hotel nights when you enquire.</p>"
        ),
        "days_detail": [
            {
                "title": "Machame Gate to Machame Camp",
                "meta": "Hiking Time: 5–6 hours · 11 km / 7 miles",
                "body": "Forest ridge from Machame Gate to Machame Camp (~3,000 m).",
            },
            {
                "title": "Machame Camp to Shira Camp",
                "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles",
                "body": "Rocky ascent onto the Shira shoulder with afternoon rest.",
            },
            {
                "title": "Shira Camp to Barranco Camp via Lava Tower",
                "meta": "Hiking Time: 5–6 hours · 10 km / 6 miles",
                "body": "High climb to Lava Tower then descend to Barranco for sleep — classic climb-high, sleep-low.",
            },
            {
                "title": "Barranco Camp to Karanga Camp",
                "meta": "Hiking Time: ~4–5 hours",
                "body": "Barranco Wall morning, then settle in Karanga Valley overnight.",
            },
            {
                "title": "Karanga Camp to Barafu Camp",
                "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles",
                "body": "Short rise to Barafu Camp with glacier views. Early night before summit departure.",
            },
            {
                "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                "body": "Stella Point to Uhuru Peak, then long descent to Mweka Camp.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                "body": "Final forest walk, certificates, Moshi hotel transfer.",
            },
        ],
    },
    {
        "slug": "7-days-lemosho-route",
        "title": "7 days Lemosho Route Kilimanjaro Climb",
        "days": "7 days",
        "route": "Lemosho Route",
        "price": "$1,878",
        "image": "camp-above-clouds",
        "gallery": ["alpine-ridge", "journey-heath", "aerial-crater"],
        "card_id": "package-lemosho-7",
        "overview": (
            f"<p>West-side forest, the open Shira Plateau, then the southern circuit’s Barranco–Karanga–Barafu rhythm. "
            f"The {soft('Lemosho route')} in seven days balances quieter early trail with enough nights for solid "
            f"{soft('acclimatization on Kilimanjaro')} before the night ascent.</p>"
            f"<p>It suits travellers who want western scenery without the full eight-day Shira split — couples, friends, "
            f"and small private groups booking a complete summit package from Moshi or Arusha. Summit morning still "
            f"targets Stella Point and {soft('Uhuru Peak')}, with descent via Mweka.</p>"
            f"<p>From <strong>$1,878</strong>. Compare this plan with other {soft('Kilimanjaro trek packages')} if you "
            f"want an extra Shira night for an even gentler profile.</p>"
        ),
        "days_detail": [
            {
                "title": "Londorossi Gate to Mti Mkubwa Camp",
                "meta": "Hiking Time: 2–3 hours · 6 km / 4 miles",
                "body": "Long drive to Londorossi Gate, then a forest track with possible wildlife sightings to Mti Mkubwa (~2,650 m).",
            },
            {
                "title": "Mti Mkubwa Camp to Shira 2 Camp",
                "meta": "Hiking Time: 7–8 hours · 16 km / 10 miles",
                "body": "Long heathland day over Shira Ridge with ice-field views when clear. Camp at Shira 2 (~3,850 m).",
            },
            {
                "title": "Shira 2 Camp to Barranco Camp via Lava Tower",
                "meta": "Hiking Time: 5–6 hours · 8 km / 5 miles",
                "body": "Climb toward Lava Tower then descend into Barranco Valley for dinner and rest.",
            },
            {
                "title": "Barranco Camp to Karanga Camp",
                "meta": "Hiking Time: 3–4 hours · 5 km / 3 miles",
                "body": "Barranco Wall scramble, then traverse to Karanga Camp.",
            },
            {
                "title": "Karanga Camp to Barafu Camp",
                "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles",
                "body": "Complete the southern circuit into Barafu with summit views.",
            },
            {
                "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                "body": "Night ascent to Uhuru Peak, then descend to Mweka Camp.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                "body": "Forest finish, certificates, return to Moshi.",
            },
        ],
    },
    {
        "slug": "8-days-lemosho-route",
        "title": "8 days Lemosho Route Kilimanjaro Climb",
        "days": "8 days",
        "route": "Lemosho Route",
        "price": "$2,120",
        "image": "kili-peak-clouds",
        "gallery": ["karibu-giraffe", "camp-above-clouds", "snow-ridge"],
        "card_id": "package-lemosho-8",
        "overview": (
            f"<p>Eight days on Lemosho is the western itinerary many climbers choose when summit odds matter most. "
            f"Separate Shira nights, a Lava Tower day, and unhurried Barranco–Karanga–Barafu stages give time for "
            f"{soft('acclimatization on Kilimanjaro')} without rushing the mountain.</p>"
            f"<p>This {soft('Lemosho route')} camping circuit suits first-time high-altitude trekkers who can spare the "
            f"calendar, and experienced hikers who simply prefer a spacious {soft('Kilimanjaro itinerary')}. "
            f"Summit night still leaves Barafu for Stella Point and Uhuru Peak before the Mweka descent.</p>"
            f"<p>From <strong>$2,120</strong>. When you are ready to {soft('book a Kilimanjaro climb')}, message our agent "
            f"with preferred months — dry seasons remain the usual answer for clear trail days.</p>"
        ),
        "days_detail": [
            {
                "title": "Londorossi Gate to Mti Mkubwa Camp",
                "meta": "Hiking Time: 2–3 hours · 6 km / 4 miles · Montane forest",
                "body": "Drive to Londorossi, short 4WD to Lemosho Glades, then forest walk to Mti Mkubwa.",
            },
            {
                "title": "Mti Mkubwa Camp to Shira 1 Camp",
                "meta": "Hiking Time: 4–5 hours · 8 km / 5 miles · Moorland",
                "body": "Rise into giant heather, cross streams and Shira Ridge, camp by a plateau stream at Shira 1.",
            },
            {
                "title": "Shira 1 Camp to Shira 2 Camp",
                "meta": "Hiking Time: 4–5 hours · 8 km / 5 miles · Acclimatisation",
                "body": "Gentle plateau day with optional side hikes. Overnight Shira 2 meadows.",
            },
            {
                "title": "Shira 2 Camp to Barranco Camp",
                "meta": "Hiking Time: 5–6 hours · via Lava Tower",
                "body": "Climb toward Shark’s Tooth / Lava Tower, then descend to Barranco for sleep-low recovery.",
            },
            {
                "title": "Barranco Camp to Karanga Camp",
                "meta": "Hiking Time: 3–4 hours · 5 km / 3 miles",
                "body": "Barranco Wall morning into Karanga Valley camp.",
            },
            {
                "title": "Karanga Camp to Barafu Camp",
                "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles",
                "body": "Alpine desert rise to Barafu. Rest, early dinner, summit briefing.",
            },
            {
                "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                "body": "Midnight start to Stella Point and Uhuru Peak. Descend to Mweka Camp.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                "body": "Forest descent, summit certificates, Moshi transfer.",
            },
        ],
    },
    {
        "slug": "7-days-rongai-route",
        "title": "7 days Rongai Route Kilimanjaro Climb",
        "days": "7 days",
        "route": "Rongai Route",
        "price": "$1,867",
        "image": "summit-ascent",
        "gallery": ["trekker-joy", "journey-heath", "summit-path"],
        "card_id": "package-rongai-7",
        "overview": (
            f"<p>Approach from the Kenya-border north: drier air, open moorland, and fewer early-day crowds than the "
            f"southern gates. The {soft('Rongai route')} suits climbers who want a quieter trail character and a "
            f"Gilman’s Point summit line rather than the Stella Point southern approach.</p>"
            f"<p>Seven days give room for Mawenzi Tarn views and a measured saddle crossing to Kibo before the night "
            f"push to {soft('Uhuru Peak')}. Descent finishes on the Marangu side — a different mountain story from "
            f"Machame or Lemosho, and a strong alternative among {soft('Kilimanjaro route')} choices.</p>"
            f"<p>From <strong>$1,867</strong>. Ask about the {soft('best time to climb Kilimanjaro')} for northern-flank "
            f"weather; we match private dates from Moshi once you pick your window.</p>"
        ),
        "days_detail": [
            {
                "title": "Rongai Gate to Simba Camp",
                "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles",
                "body": "Register via Marangu, then drive to Nale Moru start. Farm tracks become pine forest and Simba Camp (~2,650 m) at the moorland edge.",
            },
            {
                "title": "Simba Camp to Second Cave",
                "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles",
                "body": "Steady ascent across open moorland with Kibo and eastern ice fields in view. Overnight Second Cave (~3,450 m).",
            },
            {
                "title": "Second Cave to Kikelewa Cave",
                "meta": "Hiking Time: 2–3 hours · ~9 km",
                "body": "Cut toward Mawenzi on a quieter path into a sheltered valley with giant senecio at Kikelewa (~3,600 m).",
            },
            {
                "title": "Kikelewa Cave to Mawenzi Tarn",
                "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles",
                "body": "Steep grassy climb to Mawenzi Tarn (~4,330 m) beneath Mawenzi’s spires. Afternoon rest or short acclimatisation walk.",
            },
            {
                "title": "Mawenzi Tarn to Kibo Camp",
                "meta": "Hiking Time: 4–5 hours · 9 km / 5 miles",
                "body": "Cross the lunar saddle to Kibo Camp (~4,750 m). Rest and prepare for midnight departure.",
            },
            {
                "title": "Kibo Camp to Uhuru Peak to Horombo Camp",
                "meta": "Hiking Time: 6–8 hours up · long descent",
                "body": "Gilman’s Point to Uhuru Peak, then descend via Kibo to Horombo for overnight.",
            },
            {
                "title": "Horombo Camp to Marangu Gate",
                "meta": "Hiking Time: 4–5 hours · 20 km / 12.5 miles",
                "body": "Moorland and forest descent to Marangu Gate, certificates, Moshi transfer.",
            },
        ],
    },
    {
        "slug": "2-days-marangu-hike",
        "title": "2 days Marangu Route Hike",
        "days": "2 days",
        "route": "Marangu Route",
        "price": "$480",
        "image": "karibu-giraffe",
        "gallery": ["kili-peak-clouds", "journey-foothills", "above-clouds"],
        "card_id": "package-marangu-2",
        "overview": (
            f"<p>Not every visit needs a full summit attempt. This short {soft('Marangu hike')} overnight at Mandara Hut "
            f"is for travellers who want rainforest walking, hut lodging, and clear mountain views without committing "
            f"to five or more high-altitude nights.</p>"
            f"<p>Day one climbs from Marangu Gate through montane forest; day two rises toward moorland viewpoints "
            f"before descending for certificates. It is a gentle introduction to a {soft('Mount Kilimanjaro trek')} "
            f"rhythm — licensed guides, park fees handled, Moshi transfers included in the from-price.</p>"
            f"<p>From <strong>$480</strong>. Treat it as a {soft('Kilimanjaro day hike')} with one mountain night, or use "
            f"it to test gear before booking longer {soft('Kilimanjaro trek packages')} toward Uhuru Peak.</p>"
        ),
        "days_detail": [
            {
                "title": "Marangu Gate to Mandara Hut",
                "meta": "Hiking Time: 3–4 hours · ~8 km · Montane forest",
                "body": "Register at Marangu Gate and climb through rainforest to Mandara Hut. Optional Maundi Crater walk for plains views. Overnight in the hut.",
            },
            {
                "title": "Mandara Hut to Horombo viewpoint and return to Marangu Gate",
                "meta": "Hiking Time: 7–9 hours round trip · Moorland & forest",
                "body": "Morning rise into heath and moorland toward Horombo for wide Kilimanjaro views. Descend via Mandara through forest to Marangu Gate, collect certificates, and transfer to Moshi.",
            },
        ],
    },
    {
        "slug": "9-days-northern-circuit",
        "title": "9 days Northern Circuit Kilimanjaro Climb",
        "days": "9 days",
        "route": "Northern Circuit",
        "price": "$2,900",
        "image": "camp-kibo",
        "gallery": ["camp-above-clouds", "summit-ascent", "summit-path"],
        "card_id": "package-northern-9",
        "overview": (
            f"<p>Nine days is the long northern loop: western forest start, Shira Plateau, then quiet camps around the "
            f"north side before School Hut. The {soft('Northern Circuit')} is for travellers who can give the mountain "
            f"real time — the fullest profile for gradual height gain and wide crater views.</p>"
            f"<p>Fewer crowded early days, more nights for {soft('acclimatization on Kilimanjaro')}, and a summit push "
            f"aimed at {soft('Uhuru Peak')} after a long approach. It suits private groups and first-time high camps "
            f"who prefer odds and scenery over a compressed week.</p>"
            f"<p>From <strong>$2,900</strong>. If your calendar allows this complete {soft('Kilimanjaro itinerary')}, "
            f"message our agent to reserve Moshi hotels and crew for your dates.</p>"
        ),
        "days_detail": [
            {
                "title": "Londorossi Gate to Mti Mkubwa",
                "meta": "Hiking Time: 3–4 hours · 6 km · Montane forest",
                "body": "Transfer from Moshi to Londorossi Gate, 4WD to the Lemosho start, forest walk to Mti Mkubwa.",
            },
            {
                "title": "Mti Mkubwa to Shira 1 Camp",
                "meta": "Hiking Time: 4–5 hours · 8 km · Heath & moorland",
                "body": "Rise onto the Shira Plateau edge and camp at Shira 1.",
            },
            {
                "title": "Shira 1 Camp to Shira 2 Camp",
                "meta": "Hiking Time: 4–5 hours · 8 km · Acclimatisation",
                "body": "Gentle plateau traverse with Meru views when clear.",
            },
            {
                "title": "Shira 2 Camp to Moir Hut",
                "meta": "Hiking Time: 5–7 hours · 11 km · Alpine desert",
                "body": "Turn onto the northern slopes toward Moir Hut among volcanic forms.",
            },
            {
                "title": "Moir Hut to Buffalo / Pofu Camp",
                "meta": "Hiking Time: 5–7 hours · 12 km",
                "body": "Remote northern circuit walking with wide plains views to Buffalo Camp.",
            },
            {
                "title": "Buffalo Camp to Third Cave Camp",
                "meta": "Hiking Time: 5–7 hours · 8 km",
                "body": "Continue east around the mountain to Third Cave Camp.",
            },
            {
                "title": "Third Cave Camp to School Hut",
                "meta": "Hiking Time: 4–5 hours · 5 km",
                "body": "Steady climb to School Hut near the summit zone. Early dinner and briefing.",
            },
            {
                "title": "School Hut to Uhuru Peak to Mweka Camp",
                "meta": "Hiking Time: 10–14 hours · long summit day",
                "body": "Midnight ascent via Gilman’s / Stella to Uhuru Peak (5,895 m), then long descent to Mweka Camp.",
            },
            {
                "title": "Mweka Camp to Mweka Gate",
                "meta": "Hiking Time: 3–4 hours · Forest finish",
                "body": "Descend to Mweka Gate for certificates and Moshi hotel transfer.",
            },
        ],
    },
]


HEADER_WA = """<svg class="wa-btn__icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.52 3.48A11.86 11.86 0 0 0 12.06 0C5.5 0 .16 5.33.16 11.9c0 2.1.55 4.15 1.6 5.96L0 24l6.3-1.65a11.9 11.9 0 0 0 5.75 1.46h.01c6.55 0 11.89-5.33 11.89-11.9 0-3.18-1.24-6.16-3.43-8.43zM12.06 21.8h-.01a9.88 9.88 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.64-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.9-9.88a9.83 9.83 0 0 1 9.88 9.89c0 5.45-4.44 9.87-9.89 9.87zm5.43-7.4c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.08-.3-.15-1.25-.46-2.38-1.47a8.9 8.9 0 0 1-1.64-2.04c-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.2-.24-.58-.5-.5-.67-.5h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.87 1.22 3.07c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>"""


def merge_rich(pkg: dict, rich_by_slug: dict) -> dict:
    """Overlay long-form copy onto the base package record."""
    rich = rich_by_slug.get(pkg["slug"])
    if not rich:
        raise SystemExit(f"Missing rich copy for {pkg['slug']}")
    merged = dict(pkg)
    merged["overview"] = rich["overview"]
    merged["days_detail"] = rich["days_detail"]
    for key, _title, _hid in SECTION_ORDER:
        merged[key] = rich[key]
    return merged


def day_paragraphs(body) -> str:
    parts = body if isinstance(body, (list, tuple)) else [body]
    return "\n".join(f"              <p>{html.escape(p)}</p>" for p in parts)


def advice_sections(pkg: dict, keys: tuple[str, ...] | None = None) -> str:
    wanted = set(keys) if keys is not None else None
    blocks = []
    for key, title, hid in SECTION_ORDER:
        if wanted is not None and key not in wanted:
            continue
        blocks.append(
            f"""          <section class="pkg-detail__block" aria-labelledby="{hid}">
            <h2 id="{hid}">{html.escape(title)}</h2>
            <div class="prose">
              {pkg[key]}
            </div>
          </section>"""
        )
    return "\n\n".join(blocks)


def render_detail(pkg: dict) -> str:
    slug = pkg["slug"]
    title = pkg["title"]
    title_esc = html.escape(title)
    book_url = pkg.get("uprise_url") or package_url(slug)
    canonical = f"{SITE_ORIGIN}/packages/{slug}"
    days_html = []
    for i, day in enumerate(pkg["days_detail"], 1):
        days_html.append(
            f"""          <li class="pkg-chapter">
            <p class="pkg-chapter__kicker">Day {i}</p>
            <h3 class="pkg-chapter__title">{html.escape(day['title'])}</h3>
            <p class="pkg-chapter__meta">{html.escape(day['meta'])}</p>
            <div class="pkg-chapter__copy">
{day_paragraphs(day['body'])}
            </div>
          </li>"""
        )
    gallery = "\n".join(
        f'          <figure class="pkg-detail__shot">{picture(img, f"{title} — trail photo {n}", sizes="(max-width: 799px) 100vw, 33vw")}</figure>'
        for n, img in enumerate(pkg["gallery"], 1)
    )
    included = "\n".join(f"            <li>{html.escape(x)}</li>" for x in INCLUDED)
    excluded = "\n".join(f"            <li>{html.escape(x)}</li>" for x in NOT_INCLUDED)
    story_first = advice_sections(pkg, ("journey", "challenges", "altitude"))
    story_later = advice_sections(pkg, ("prepare", "family", "lodging", "gear"))
    route_angle = {
        "5-days-marangu-route": "hut-to-hut Coca-Cola Route toward Uhuru Peak",
        "6-days-marangu-route": "extra Horombo night on the hut-to-hut Coca-Cola Route",
        "6-days-machame-route": "Whiskey Route camping via Barranco Wall",
        "6-days-umbwe-route": "steep southern ridge approach with camping nights",
        "7-days-machame-route": "classic Whiskey Route with an extra acclimatisation night",
        "7-days-lemosho-route": "western Lemosho approach onto the southern circuit",
        "8-days-lemosho-route": "full western Lemosho with Shira Plateau nights",
        "7-days-rongai-route": "drier northern approach from the Kenya side",
        "2-days-marangu-hike": "short Mandara foothills hike — not a Uhuru Peak summit attempt",
        "9-days-northern-circuit": "longest circuit around Kibo for gradual altitude gain",
    }.get(slug, f"{pkg['route']} itinerary")
    desc = (
        f"Mount Kilimanjaro Treks {html.escape(pkg['days'])} {html.escape(pkg['route'])} package "
        f"from Moshi — {html.escape(route_angle)}. From {html.escape(pkg['price'])}. "
        f"Altitude notes, lodging and WhatsApp booking +255756218184."
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_esc} | Mount Kilimanjaro Treks</title>
  <meta name="description" content="{desc}">
  <meta name="keywords" content="kilimanjaro trek packages, {html.escape(pkg['route'].lower())}, climb kilimanjaro, uhuru peak, {html.escape(pkg['days'])}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Mount Kilimanjaro Treks">
  <meta property="og:title" content="{title_esc} | Mount Kilimanjaro Treks">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE_ORIGIN}/images/{pkg['image']}.{'png' if pkg['image'] in ('savanna-peaks','aerial-crater','glacier-shadow','snow-ridge','summit-path','crater-sun','scree-porters','lemosho-map') else 'jpg'}">
  <meta property="og:image:width" content="1000">
  <meta property="og:image:height" content="564">
  <meta property="og:image:alt" content="{title_esc} — Mount Kilimanjaro Treks package photo">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title_esc} | Mount Kilimanjaro Treks">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE_ORIGIN}/images/{pkg['image']}.{'png' if pkg['image'] in ('savanna-peaks','aerial-crater','glacier-shadow','snow-ridge','summit-path','crater-sun','scree-porters','lemosho-map') else 'jpg'}">
  <meta name="twitter:image:alt" content="{title_esc} — Mount Kilimanjaro Treks">
  <meta name="geo.region" content="TZ-09">
  <meta name="geo.placename" content="Moshi, Kilimanjaro Region, Tanzania">
  <meta name="language" content="English">
  <meta name="author" content="Mount Kilimanjaro Treks">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png?v=2">
  <link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png?v=2">
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png?v=2">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2">
  <link rel="preload" href="../fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="../fonts/karla-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../css/fonts.css">
  <link rel="stylesheet" href="../css/tokens.css">
  <link rel="stylesheet" href="../css/styles.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "WebPage",
        "@id": "{canonical}#webpage",
        "url": "{canonical}",
        "name": {json.dumps(title)},
        "description": {json.dumps(f"{title} — day-by-day Kilimanjaro climb itinerary from Moshi.")},
        "inLanguage": "en",
        "isPartOf": {{ "@id": "{SITE_ORIGIN}/#website" }},
        "about": {{ "@id": "{SITE_ORIGIN}/#kilimanjaro" }},
        "publisher": {{ "@id": "{SITE_ORIGIN}/#organization" }},
        "breadcrumb": {{ "@id": "{canonical}#breadcrumb" }}
      }},
      {{
        "@type": "TouristTrip",
        "@id": "{canonical}#trip",
        "name": {json.dumps(title)},
        "description": {json.dumps(f"{title} — day-by-day Kilimanjaro climb itinerary from Moshi.")},
        "touristType": "Trekkers",
        "url": "{canonical}",
        "itinerary": {{
          "@type": "ItemList",
          "numberOfItems": {len(pkg['days_detail'])}
        }},
        "provider": {{ "@id": "{SITE_ORIGIN}/#organization" }},
        "image": {{
          "@type": "ImageObject",
          "url": "{SITE_ORIGIN}/images/{pkg['image']}.{'png' if pkg['image'] in ('savanna-peaks','aerial-crater','glacier-shadow','snow-ridge','summit-path','crater-sun','scree-porters','lemosho-map') else 'jpg'}",
          "contentUrl": "{SITE_ORIGIN}/images/{pkg['image']}.{'png' if pkg['image'] in ('savanna-peaks','aerial-crater','glacier-shadow','snow-ridge','summit-path','crater-sun','scree-porters','lemosho-map') else 'jpg'}",
          "width": 1000,
          "height": 564,
          "caption": {json.dumps(title + " — Mount Kilimanjaro Treks")}
        }},
        "offers": {{
          "@type": "Offer",
          "priceCurrency": "USD",
          "price": "{pkg['price'].replace('$','').replace(',','')}",
          "availability": "https://schema.org/InStock",
          "url": "{canonical}"
        }}
      }},
      {{
        "@type": "BreadcrumbList",
        "@id": "{canonical}#breadcrumb",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "{SITE_ORIGIN}/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Packages", "item": "{SITE_ORIGIN}/packages" }},
          {{ "@type": "ListItem", "position": 3, "name": {json.dumps(title)}, "item": "{canonical}" }}
        ]
      }}
    ]
  }}
  </script>
</head>
<body class="packages-page package-detail-page">
  <a class="skip" href="#main">Skip to content</a>

  <header class="page-hero page-hero--packages page-hero--packages-short">
    {picture(pkg['image'], title, eager=True).replace('../images', '../images')}
    <div class="shade"></div>
    <div class="site-header" data-overlay="true">
      <div class="container site-header__inner">
        <a class="brand" href="/">Mount Kilimanjaro Treks</a>
        <div class="header-tools">
          <a class="wa-btn wa-btn--header" href="https://wa.me/255756218184" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp +255756218184">
            {HEADER_WA}
            <span class="wa-btn__text">+255756218184</span>
          </a>
          <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span class="nav-toggle__bars" aria-hidden="true"></span></button>
        </div>
      </div>
      <nav class="site-nav" id="site-nav" aria-label="Primary" aria-hidden="true">
        <div class="site-nav__backdrop" data-nav-close tabindex="-1"></div>
        <div class="site-nav__drawer" role="dialog" aria-modal="true" aria-label="Site menu">
          <div class="site-nav__head">
            <p class="site-nav__label">Explore</p>
            <button class="nav-close" type="button" aria-label="Close menu"><span class="nav-close__icon" aria-hidden="true"></span><span class="nav-close__text">Close</span></button>
          </div>
          <ul class="nav-list">
            <li><a href="/">Home</a></li>
            <li><a href="/kilimanjaro">Kilimanjaro</a></li>
            <li><a href="/packages" aria-current="page">Packages</a></li>
            <li><a href="/cost">Climbing cost</a></li>
            <li><a href="/best-time">Best time</a></li>
            <li><a href="/blog">Blog</a></li>
          </ul>
          <div class="site-nav__footer">
            <a class="wa-btn wa-btn--drawer" href="https://wa.me/255756218184" target="_blank" rel="noopener noreferrer">
              {HEADER_WA}
              <span class="wa-btn__text">WhatsApp <small>+255756218184</small></span>
            </a>
            <p class="site-nav__note">Message our agent to book your Kilimanjaro trek from Moshi or Arusha.</p>
          </div>
        </div>
      </nav>
    </div>
    <div class="page-hero__content page-hero__content--packages">
      <h1>{title_esc}</h1>
      <nav class="packages-breadcrumb" aria-label="Breadcrumb">
        <a href="/">Home</a>
        <span aria-hidden="true">»</span>
        <a href="/packages">Packages</a>
        <span aria-hidden="true">»</span>
        <span class="packages-breadcrumb__current">{html.escape(pkg['route'])}</span>
      </nav>
    </div>
  </header>

  <main id="main">
    <article class="section pkg-detail">
      <div class="container pkg-detail__layout">
        <div class="pkg-detail__main">
          <header class="pkg-detail__intro">
            <p class="pkg-detail__eyebrow">Private departure · Moshi &amp; Arusha</p>
            <h2 class="pkg-detail__title">{title_esc}</h2>
            <p class="pkg-detail__lede">Route overview, day-by-day plan, altitude notes, and a Book Now button at the end when you are ready.</p>
            <dl class="pkg-detail__facts" aria-label="Package facts">
              <div><dt>Days on trail</dt><dd>{html.escape(pkg['days'])}</dd></div>
              <div><dt>Route line</dt><dd>{html.escape(pkg['route'])}</dd></div>
              <div><dt>From price</dt><dd>{html.escape(pkg['price'])}</dd></div>
            </dl>
          </header>

          <section class="pkg-detail__block" aria-labelledby="overview-heading">
            <h2 id="overview-heading">About this climb</h2>
            <div class="prose">
              {pkg['overview']}
            </div>
          </section>

{story_first}

          <section class="pkg-detail__block" aria-labelledby="photos-heading">
            <h2 id="photos-heading">Trail photos</h2>
            <div class="pkg-detail__gallery">
{gallery}
            </div>
          </section>

          <section class="pkg-detail__block" aria-labelledby="itinerary-heading">
            <h2 id="itinerary-heading">Day-by-day itinerary</h2>
            <ol class="pkg-chapters">
{chr(10).join(days_html)}
            </ol>
          </section>

{story_later}

          <section class="pkg-detail__block pkg-detail__includes" aria-labelledby="includes-heading">
            <h2 id="includes-heading">What’s included</h2>
            <div class="pkg-detail__include-col">
              <h3>Included</h3>
              <ul>
{included}
              </ul>
            </div>
            <div class="pkg-detail__include-col">
              <h3>Not included</h3>
              <ul>
{excluded}
              </ul>
            </div>
          </section>

          <section class="pkg-detail__book" aria-labelledby="book-heading">
            <h2 id="book-heading">Ready to reserve these days?</h2>
            <p>Secure your departure for the {html.escape(pkg['route'])} — from <strong>{html.escape(pkg['price'])}</strong> per person.</p>
            <a class="btn btn--forest pkg-detail__book-btn" href="{book_url}" target="_blank" rel="noopener noreferrer">Book Now <span class="arrow" aria-hidden="true">→</span></a>
          </section>
        </div>
      </div>
    </article>

    <div class="invite-wrap">
      <div class="invite">
        <div>
          <p class="script-accent">More routes</p>
          <h2 class="anim-words" data-anim="words">Compare every climb package side by side.</h2>
        </div>
        <a class="btn btn--line" href="/packages">Back to packages <span class="arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </main>

  <footer class="footer">
    <div class="container footer__grid">
      <div>
        <p class="footer__tag">Mount Kilimanjaro Treks · www.mountkilimanjarotreks.com · Moshi, Kilimanjaro Region, Tanzania. Tourism booking for climbs from Moshi, Arusha and travellers connecting via Dar es Salaam.</p>
        <p class="footer__nap"><span class="footer__nap-label">Web</span> <a href="https://www.mountkilimanjarotreks.com/">www.mountkilimanjarotreks.com</a></p>
        <p class="footer__nap"><span class="footer__nap-label">WhatsApp</span> <a href="https://wa.me/255756218184" target="_blank" rel="noopener noreferrer">+255756218184</a></p>
        <p class="footer__nap"><span class="footer__nap-label">Email</span> <a href="mailto:info@biafratourssafari.com">info@biafratourssafari.com</a></p>
        <a class="wa-btn" href="https://wa.me/255756218184" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp +255756218184">
          {HEADER_WA}
          <span class="wa-btn__text">+255756218184</span>
        </a>
      </div>
      <div>
        <h2 class="footer__heading">Explore</h2>
        <ul class="footer__list">
          <li><a href="/">Home</a></li>
          <li><a href="/kilimanjaro">Kilimanjaro</a></li>
          <li><a href="/packages">Packages</a></li>
          <li><a href="/cost">Climbing cost</a></li>
          <li><a href="/best-time">Best time to climb</a></li>
          <li><a href="/blog">Blog</a></li>
        </ul>
      </div>
      <div>
        <h2 class="footer__heading">Book</h2>
        <ul class="footer__list">
          <li><a href="/packages#itineraries">Climb itineraries</a></li>
          <li><a class="soft-link" href="{UPRISE_INDEX}" target="_blank" rel="noopener noreferrer"><strong>Book a climb package</strong></a></li>
          <li><a class="soft-link" href="{UPRISE_LEMOSHO_8}" target="_blank" rel="noopener noreferrer"><strong>Book the western approach</strong></a></li>
          <li><a href="/kilimanjaro#altitude">Safety</a></li>
        </ul>
      </div>
    </div>
    <div class="container footer__base">
      <span>© 2026 · Mount Kilimanjaro Treks · Moshi · Kilimanjaro Region · Tanzania</span>
      <em>Pole pole · Summit · Return</em>
    </div>
  </footer>

  <script src="../js/main.js" defer></script>
</body>
</html>
"""


def sync_card_titles(path: Path, detail_prefix: str) -> None:
    """Rewrite package card titles inside a listing HTML file."""
    text = path.read_text(encoding="utf-8")
    for pkg in PACKAGES:
        marker = f'id="{pkg["card_id"]}"'
        start = text.find(marker)
        if start < 0:
            raise SystemExit(f"Missing card {pkg['card_id']} in {path.name}")
        end = text.find("</article>", start)
        block = text[start:end]
        # Prefer clean canonical paths; also match legacy *.html hrefs.
        detail_clean = f"/packages/{pkg['slug']}"
        detail_legacy = f"{detail_prefix}{pkg['slug']}.html"
        title = html.escape(pkg["title"])
        # Replace the visible card title link text (keep surrounding markup).
        block2, n = re.subn(
            rf'(<h3 class="pkg-card__title">\s*<a href="(?:{re.escape(detail_clean)}|{re.escape(detail_legacy)})">\s*<strong>)(.*?)(</strong>\s*</a>)',
            rf"\g<1>{title}\g<3>",
            block,
            count=1,
            flags=re.S,
        )
        if n != 1:
            # Fallback: any strong inside the title link for this card.
            block2, n = re.subn(
                rf'(<h3 class="pkg-card__title">\s*<a href="[^"]*{re.escape(pkg["slug"])}(?:\.html)?">\s*<strong>)(.*?)(</strong>\s*</a>)',
                rf"\g<1>{title}\g<3>",
                block,
                count=1,
                flags=re.S,
            )
        if n != 1:
            raise SystemExit(f"Could not rewrite title for {pkg['card_id']} in {path.name}")
        text = text[:start] + block2 + text[end:]
    path.write_text(text, encoding="utf-8")
    print(f"Updated titles in {path}")


def rewrite_listing() -> None:
    path = ROOT / "packages.html"
    text = path.read_text(encoding="utf-8")

    # Card-by-card rewrite using unique titles / ids
    for pkg in PACKAGES:
        detail = f"/packages/{pkg['slug']}"
        legacy = f"packages/{pkg['slug']}.html"
        # Find article block
        marker = f'id="{pkg["card_id"]}"'
        start = text.find(marker)
        if start < 0:
            raise SystemExit(f"Missing card {pkg['card_id']}")
        end = text.find("</article>", start)
        block = text[start:end]
        # Replace Uprise links inside this card with detail page (media, title, cta)
        block2 = block.replace(
            f'href="{UPRISE}" target="_blank" rel="noopener noreferrer"',
            f'href="{detail}"',
        )
        # Normalize any leftover legacy .html card hrefs to clean paths
        block2 = block2.replace(f'href="{legacy}"', f'href="{detail}"')
        # Title soft-link styling: keep as normal internal link (not soft-link to Uprise)
        block2 = block2.replace('class="soft-link" href="' + detail + '"', f'href="{detail}"')
        # CTA label
        block2 = block2.replace(">View More <", ">See More <")
        block2 = block2.replace('class="pkg-card__cta soft-link"', 'class="pkg-card__cta"')
        # Keep listing cards meta-free (days live in the title, Uprise-style)
        text = text[:start] + block2 + text[end:]

    path.write_text(text, encoding="utf-8")
    print(f"Updated {path}")
    sync_card_titles(path, "packages/")
    sync_card_titles(ROOT / "index.html", "packages/")


def main() -> None:
    PACKAGES_DIR.mkdir(exist_ok=True)
    for base in PACKAGES:
        slug = base["slug"]
        uprise = package_url(slug)
        soft_fn = make_soft(uprise, package_slug=slug)
        rich_by_slug = build_rich(soft_fn)
        pkg = merge_rich(base, rich_by_slug)
        pkg["uprise_url"] = uprise
        # Re-bind overview soft-links that were baked with the index default
        # when PACKAGES was defined at import time — rich copy already replaced
        # overview/days; keep uprise_url for Book Now.
        assert slug in PACKAGE_UPRISE, f"Missing Uprise URL mapping for {slug}"
        out = PACKAGES_DIR / f"{pkg['slug']}.html"
        out.write_text(render_detail(pkg), encoding="utf-8")
        print(f"Wrote {out.relative_to(ROOT)} → {uprise}")
    rewrite_listing()

    # sitemap (www host, lastmod + optional image entries; never *.vercel.app)
    from datetime import date

    sm = ROOT / "sitemap.xml"
    today = date.today().isoformat()
    png_bases = {
        "savanna-peaks",
        "aerial-crater",
        "glacier-shadow",
        "snow-ridge",
        "summit-path",
        "crater-sun",
        "scree-porters",
        "lemosho-map",
    }
    primary = [
        (f"{SITE_ORIGIN}/", "1.0", "hero-video-poster.jpg", "Mount Kilimanjaro above the clouds — Mount Kilimanjaro Treks"),
        (f"{SITE_ORIGIN}/kilimanjaro", "0.9", "savanna-peaks.png", "Kibo and Mawenzi rising above the Tanzanian savanna"),
        (f"{SITE_ORIGIN}/packages", "0.9", "summit-path.png", "Kilimanjaro summit path — Climbing Packages"),
        (f"{SITE_ORIGIN}/cost", "0.85", "camp-above-clouds.jpg", "Camp above the clouds — Kilimanjaro climbing cost"),
        (f"{SITE_ORIGIN}/best-time", "0.85", "crater-sun.png", "Crater rim light — best time to climb Kilimanjaro"),
        (f"{SITE_ORIGIN}/blog", "0.7", None, None),
    ]
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    ]

    def append_url(loc: str, pri: str, image_file: str | None, image_title: str | None) -> None:
        body.append("  <url>")
        body.append(f"    <loc>{loc}</loc>")
        body.append(f"    <lastmod>{today}</lastmod>")
        body.append("    <changefreq>weekly</changefreq>")
        body.append(f"    <priority>{pri}</priority>")
        if image_file and image_title:
            body.append("    <image:image>")
            body.append(f"      <image:loc>{SITE_ORIGIN}/images/{image_file}</image:loc>")
            body.append(f"      <image:title>{html.escape(image_title)}</image:title>")
            body.append("    </image:image>")
        body.append("  </url>")

    for loc, pri, image_file, image_title in primary:
        append_url(loc, pri, image_file, image_title)
    for pkg in PACKAGES:
        ext = "png" if pkg["image"] in png_bases else "jpg"
        append_url(
            f"{SITE_ORIGIN}/packages/{pkg['slug']}",
            "0.7",
            f"{pkg['image']}.{ext}",
            pkg["title"],
        )
    body.append("</urlset>")
    sm.write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"Updated {sm}")


if __name__ == "__main__":
    main()
