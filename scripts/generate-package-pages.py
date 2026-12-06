#!/usr/bin/env python3
"""Generate package detail pages and rewrite packages.html card links."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGES_DIR = ROOT / "packages"
UPRISE = "https://www.upriseafricaexplorer.com/kilimanjaro-climb-itineraries.php"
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

SOFT = (
    '<a class="soft-link" href="'
    + UPRISE
    + '" target="_blank" rel="noopener noreferrer"><strong>{text}</strong></a>'
)


def soft(text: str) -> str:
    return SOFT.format(text=html.escape(text))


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
        "title": "5 days Marangu Route Kilimanjaro climb",
        "days": "5 days",
        "route": "Marangu Route",
        "price": "$1,374",
        "image": "journey-foothills",
        "gallery": ["journey-forest", "journey-heath", "summit-path"],
        "card_id": "package-marangu-5",
        "overview": (
            f"Walk the classic hut trail on a compact schedule. This "
            f"{soft('5-day Marangu Route Kilimanjaro climb')} moves from rainforest to alpine desert, "
            f"sleeping in park huts instead of tents. Pace stays deliberate so you can "
            f"{soft('climb Kilimanjaro')} toward Uhuru Peak with a licensed Moshi crew."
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
        "title": "6 days Marangu Route Kilimanjaro",
        "days": "6 days",
        "route": "Marangu Route",
        "price": "$1,629",
        "image": "journey-forest",
        "gallery": ["journey-foothills", "journey-heath", "summit-path"],
        "card_id": "package-marangu-6",
        "overview": (
            f"Add an acclimatisation day on the hut trail. This "
            f"{soft('6-day Marangu Route')} keeps the same rainforest-to-saddle story as the shorter plan, "
            f"with an extra night at Horombo so more climbers arrive stronger for the "
            f"{soft('Kilimanjaro summit night')}."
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
        "title": "6 days Machame Route Kilimanjaro climb",
        "days": "6 days",
        "route": "Machame Route",
        "price": "$1,551",
        "image": "scree-porters",
        "gallery": ["journey-heath", "glacier-shadow", "summit-path"],
        "card_id": "package-machame-6",
        "overview": (
            f"Camp the scenic southern flank on a focused week. The "
            f"{soft('6-day Machame Route Kilimanjaro climb')} climbs rainforest ridges to Shira, "
            f"tags Lava Tower for acclimatisation, then pushes for Uhuru via Stella Point — a classic "
            f"{soft('Kilimanjaro camping itinerary')}."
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
        "title": "6 days Umbwe Route Kilimanjaro climb",
        "days": "6 days",
        "route": "Umbwe Route",
        "price": "$1,560",
        "image": "glacier-shadow",
        "gallery": ["scree-porters", "journey-alpine", "snow-ridge"],
        "card_id": "package-umbwe-6",
        "overview": (
            f"Choose the steep southern ridge when you want a direct line. This "
            f"{soft('6-day Umbwe Route')} joins the Machame trail system at Barranco, then shares the "
            f"southern circuit to the summit — a demanding {soft('Kilimanjaro trek package')} for strong hikers."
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
        "title": "7 days Machame Route Kilimanjaro",
        "days": "7 days",
        "route": "Machame Route",
        "price": "$1,786",
        "image": "journey-heath",
        "gallery": ["scree-porters", "aerial-crater", "summit-path"],
        "card_id": "package-machame-7",
        "overview": (
            f"Spread the southern circuit across seven nights for better recovery. This "
            f"{soft('7-day Machame Route')} splits Karanga and Barafu into separate days so summit morning "
            f"starts fresher — a strong pick among {soft('Kilimanjaro climb itineraries')}."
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
        "title": "7 days Lemosho Route Kilimanjaro climb",
        "days": "7 days",
        "route": "Lemosho Route",
        "price": "$1,878",
        "image": "savanna-peaks",
        "gallery": ["journey-alpine", "journey-heath", "aerial-crater"],
        "card_id": "package-lemosho-7",
        "overview": (
            f"Approach from the quieter west. This "
            f"{soft('7-day Lemosho Route Kilimanjaro climb')} starts at Londorossi Gate, crosses the Shira Plateau, "
            f"and joins the southern circuit — a balanced {soft('western Kilimanjaro package')} for acclimatisation and scenery."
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
        "title": "8 days Lemosho Route itinerary Kilimanjaro",
        "days": "8 days",
        "route": "Lemosho Route",
        "price": "$2,120",
        "image": "aerial-crater",
        "gallery": ["savanna-peaks", "journey-prepare", "snow-ridge"],
        "card_id": "package-lemosho-8",
        "overview": (
            f"Give the western approach a full acclimatisation buffer. This "
            f"{soft('8-day Lemosho Route itinerary')} splits Shira nights and keeps Barranco–Karanga–Barafu spacious — "
            f"one of the most trusted ways to {soft('book a Kilimanjaro climb')} when summit success matters."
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
        "title": "7 days Rongai Route Kilimanjaro climb",
        "days": "7 days",
        "route": "Rongai Route",
        "price": "$1,867",
        "image": "journey-alpine",
        "gallery": ["crater-sun", "journey-heath", "summit-path"],
        "card_id": "package-rongai-7",
        "overview": (
            f"Start on the drier northern flank near Kenya. This "
            f"{soft('7-day Rongai Route Kilimanjaro climb')} offers quieter trails, Mawenzi views, and a "
            f"Gilman’s Point summit line — ideal when you want a different {soft('Kilimanjaro route')} feel."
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
        "title": "2 days hike Marangu Kilimanjaro route",
        "days": "2 days",
        "route": "Marangu Route",
        "price": "$480",
        "image": "crater-sun",
        "gallery": ["journey-forest", "journey-foothills", "savanna-peaks"],
        "card_id": "package-marangu-2",
        "overview": (
            f"Sample the mountain without a full summit push. This "
            f"{soft('2-day Marangu hike')} overnight at Mandara Hut gives rainforest trails and clear mountain views — "
            f"a short {soft('Kilimanjaro day-hike package')} from Moshi."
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
        "title": "9 days Northern Circuit Kilimanjaro route",
        "days": "9 days",
        "route": "Northern Circuit",
        "price": "$2,900",
        "image": "snow-ridge",
        "gallery": ["aerial-crater", "journey-alpine", "summit-path"],
        "card_id": "package-northern-9",
        "overview": (
            f"Take the long northern loop for space and summit odds. This "
            f"{soft('9-day Northern Circuit')} uses western access, then quiet northern flanks before School Hut — "
            f"the fullest {soft('Kilimanjaro itinerary')} when your calendar allows."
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


def render_detail(pkg: dict) -> str:
    slug = pkg["slug"]
    title = pkg["title"]
    title_esc = html.escape(title)
    canonical = f"https://kilimanjarotrek.vercel.app/packages/{slug}"
    days_html = []
    for i, day in enumerate(pkg["days_detail"], 1):
        num = f"{i:02d}"
        days_html.append(
            f"""          <li class="pkg-day">
            <div class="pkg-day__badge" aria-hidden="true">{num}</div>
            <div class="pkg-day__body">
              <p class="pkg-day__label">Day {i}</p>
              <h3 class="pkg-day__title">{html.escape(day['title'])}</h3>
              <p class="pkg-day__meta">{html.escape(day['meta'])}</p>
              <p>{html.escape(day['body'])}</p>
            </div>
          </li>"""
        )
    gallery = "\n".join(
        f'          <figure class="pkg-detail__shot">{picture(img, f"{title} — trail photo {n}", sizes="(max-width: 799px) 100vw, 33vw")}</figure>'
        for n, img in enumerate(pkg["gallery"], 1)
    )
    included = "\n".join(f"            <li>{html.escape(x)}</li>" for x in INCLUDED)
    excluded = "\n".join(f"            <li>{html.escape(x)}</li>" for x in NOT_INCLUDED)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_esc} | Kilimanjaro Treks</title>
  <meta name="description" content="Day-by-day {title_esc} — from {html.escape(pkg['price'])}. Route details, photos and booking from Moshi or Arusha.">
  <meta name="keywords" content="kilimanjaro trek packages, {html.escape(pkg['route'].lower())}, climb kilimanjaro, uhuru peak, {html.escape(pkg['days'])}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Kilimanjaro Treks">
  <meta property="og:title" content="{title_esc}">
  <meta property="og:description" content="Full itinerary for the {title_esc}. From {html.escape(pkg['price'])} — view days, then book.">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://kilimanjarotrek.vercel.app/images/{pkg['image']}.{'png' if pkg['image'] in ('savanna-peaks','aerial-crater','glacier-shadow','snow-ridge','summit-path','crater-sun','scree-porters','lemosho-map') else 'jpg'}">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title_esc}">
  <meta name="twitter:description" content="Day-by-day Kilimanjaro itinerary with photos. From {html.escape(pkg['price'])}.">
  <meta name="geo.region" content="TZ">
  <meta name="geo.placename" content="Mount Kilimanjaro, Moshi, Tanzania">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="../css/tokens.css">
  <link rel="stylesheet" href="../css/styles.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "TouristTrip",
        "name": {json.dumps(title)},
        "description": {json.dumps(f"{title} — day-by-day Kilimanjaro climb itinerary from Moshi.")},
        "touristType": "Trekkers",
        "url": "{canonical}",
        "itinerary": {{
          "@type": "ItemList",
          "numberOfItems": {len(pkg['days_detail'])}
        }},
        "offers": {{
          "@type": "Offer",
          "priceCurrency": "USD",
          "price": "{pkg['price'].replace('$','').replace(',','')}",
          "availability": "https://schema.org/InStock"
        }}
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://kilimanjarotrek.vercel.app/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Packages", "item": "https://kilimanjarotrek.vercel.app/packages" }},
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
        <a class="brand" href="../index.html">Kilimanjaro Treks</a>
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
            <li><a href="../index.html">Home</a></li>
            <li><a href="../kilimanjaro.html">Kilimanjaro</a></li>
            <li><a href="../packages.html" aria-current="page">Packages</a></li>
            <li><a href="../blog/index.html">Blog</a></li>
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
        <a href="../index.html">Home</a>
        <span aria-hidden="true">»</span>
        <a href="../packages.html">Packages</a>
        <span aria-hidden="true">»</span>
        <span class="packages-breadcrumb__current">{html.escape(pkg['route'])}</span>
      </nav>
    </div>
  </header>

  <main id="main">
    <article class="section pkg-detail">
      <div class="container pkg-detail__layout">
        <div class="pkg-detail__main reveal">
          <figure class="pkg-detail__hero-shot">
            {picture(pkg['image'], title, sizes="(max-width: 899px) 100vw, 70vw")}
          </figure>

          <header class="pkg-detail__intro">
            <p class="pkg-card__place"><span class="pkg-card__pin" aria-hidden="true"></span> Tanzania</p>
            <h2 class="pkg-detail__title">{title_esc}</h2>
            <p class="pkg-card__rating"><span class="pkg-card__stars" aria-hidden="true">★ 5.0</span> <span class="pkg-card__excellent">Excellent</span> <span class="pkg-card__rated">(Top Rated)</span></p>
            <ul class="pkg-detail__facts" aria-label="Package facts">
              <li><span class="pkg-detail__fact-label">Days</span> <strong>{html.escape(pkg['days'])}</strong></li>
              <li><span class="pkg-detail__fact-label">Route</span> <strong>{html.escape(pkg['route'])}</strong></li>
              <li><span class="pkg-detail__fact-label">From</span> <strong>{html.escape(pkg['price'])}</strong></li>
              <li><span class="pkg-detail__fact-label">Dates</span> <strong>Any date</strong></li>
              <li><span class="pkg-detail__fact-label">Group</span> <strong>1 – 6+ people</strong></li>
              <li><span class="pkg-detail__fact-label">Type</span> <strong>Private</strong></li>
            </ul>
          </header>

          <section class="pkg-detail__block" aria-labelledby="overview-heading">
            <h2 id="overview-heading">Tour overview</h2>
            <div class="prose">
              <p>{pkg['overview']}</p>
              <p>Prices are “from” guides and confirm when you enquire. Park fees and crew ratios can shift with season and group size — message our agent after you {soft('compare Kilimanjaro trek packages')}.</p>
            </div>
          </section>

          <section class="pkg-detail__block" aria-labelledby="itinerary-heading">
            <h2 id="itinerary-heading">Full itinerary</h2>
            <ol class="pkg-days">
{chr(10).join(days_html)}
            </ol>
          </section>

          <section class="pkg-detail__block pkg-detail__includes" aria-labelledby="includes-heading">
            <h2 id="includes-heading" class="visually-hidden">What’s included</h2>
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

          <section class="pkg-detail__block" aria-labelledby="photos-heading">
            <h2 id="photos-heading">Trail photos</h2>
            <div class="pkg-detail__gallery">
{gallery}
            </div>
          </section>

          <section class="pkg-detail__book" aria-labelledby="book-heading">
            <h2 id="book-heading">Ready to reserve these days?</h2>
            <p>Secure your departure for the {html.escape(pkg['route'])} — from <strong>{html.escape(pkg['price'])}</strong> per person.</p>
            <a class="btn btn--forest pkg-detail__book-btn" href="{UPRISE}" target="_blank" rel="noopener noreferrer">Book Now <span class="arrow" aria-hidden="true">→</span></a>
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
        <a class="btn btn--line" href="../packages.html">Back to packages <span class="arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </main>

  <footer class="footer">
    <div class="container footer__grid">
      <div>
        <p class="footer__tag">Premium Kilimanjaro treks from Moshi and Arusha, Tanzania.</p>
        <a class="wa-btn" href="https://wa.me/255756218184" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp +255756218184">
          {HEADER_WA}
          <span class="wa-btn__text">+255756218184</span>
        </a>
      </div>
      <div>
        <h2 class="footer__heading">Explore</h2>
        <ul class="footer__list">
          <li><a href="../index.html">Home</a></li>
          <li><a href="../kilimanjaro.html">Kilimanjaro</a></li>
          <li><a href="../packages.html">Packages</a></li>
          <li><a href="../blog/index.html">Blog</a></li>
        </ul>
      </div>
      <div>
        <h2 class="footer__heading">Book</h2>
        <ul class="footer__list">
          <li><a href="../packages.html#itineraries">Climb itineraries</a></li>
          <li><a class="soft-link" href="{UPRISE}" target="_blank" rel="noopener noreferrer"><strong>Book a climb package</strong></a></li>
          <li><a class="soft-link" href="https://www.ultimatekilimanjaro.com/lemosho-route/" target="_blank" rel="noopener noreferrer"><strong>Book the western approach</strong></a></li>
        </ul>
      </div>
    </div>
    <div class="container footer__base">
      <span>© 2026 · Tanzania</span>
      <em>Pole pole · Summit · Return</em>
    </div>
  </footer>

  <script src="../js/main.js"></script>
</body>
</html>
"""


def rewrite_listing() -> None:
    path = ROOT / "packages.html"
    text = path.read_text(encoding="utf-8")
    for pkg in PACKAGES:
        detail = f"packages/{pkg['slug']}.html"
        # Replace CTA See More → View More with local link for this card block by card id
        # Simpler: replace all See More and retarget each card's three hrefs
        pass

    # Card-by-card rewrite using unique titles / ids
    for pkg in PACKAGES:
        detail = f"packages/{pkg['slug']}.html"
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
        # Title soft-link styling: keep as normal internal link (not soft-link to Uprise)
        block2 = block2.replace('class="soft-link" href="' + detail + '"', f'href="{detail}"')
        # Fix title link that still has soft-link + strong
        block2 = block2.replace(
            f'<a href="{detail}"><strong>',
            f'<a href="{detail}"><strong>',
        )
        # CTA label
        block2 = block2.replace(">See More <", ">View More <")
        block2 = block2.replace('class="pkg-card__cta soft-link"', 'class="pkg-card__cta"')
        # Insert meta row after rating if missing
        if "pkg-card__meta" not in block2:
            meta = (
                f'\n              <p class="pkg-card__meta">'
                f'<span>{html.escape(pkg["days"])}</span>'
                f'<span aria-hidden="true">·</span>'
                f'<span>{html.escape(pkg["route"])}</span>'
                f"</p>"
            )
            block2 = block2.replace(
                '<p class="pkg-card__rating">',
                meta + '\n              <p class="pkg-card__rating">',
            )
        text = text[:start] + block2 + text[end:]

    path.write_text(text, encoding="utf-8")
    print(f"Updated {path}")


def main() -> None:
    PACKAGES_DIR.mkdir(exist_ok=True)
    for pkg in PACKAGES:
        out = PACKAGES_DIR / f"{pkg['slug']}.html"
        out.write_text(render_detail(pkg), encoding="utf-8")
        print(f"Wrote {out.relative_to(ROOT)}")
    rewrite_listing()

    # sitemap
    sm = ROOT / "sitemap.xml"
    urls = [
        "https://kilimanjarotrek.vercel.app/",
        "https://kilimanjarotrek.vercel.app/kilimanjaro",
        "https://kilimanjarotrek.vercel.app/packages",
        "https://kilimanjarotrek.vercel.app/blog/",
    ] + [f"https://kilimanjarotrek.vercel.app/packages/{p['slug']}" for p in PACKAGES]
    body = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for i, u in enumerate(urls):
        pri = "1.0" if i == 0 else ("0.9" if i < 3 else "0.7")
        body += [
            "  <url>",
            f"    <loc>{u}</loc>",
            "    <changefreq>weekly</changefreq>",
            f"    <priority>{pri}</priority>",
            "  </url>",
        ]
    body.append("</urlset>")
    sm.write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"Updated {sm}")


if __name__ == "__main__":
    main()
