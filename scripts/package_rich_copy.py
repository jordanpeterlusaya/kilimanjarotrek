"""Original long-form tourism copy for package detail pages.

Facts stick to widely published Kilimanjaro / TANAPA route geometry
(gates, camps, hut names, Uhuru Peak 5,895 m, Stella / Gilman’s Points,
dry-season windows roughly Jan–Mar and Jun–Oct). Prose is unique to each
package page — not recycled from kilimanjaro.html or third-party mama copy.

Prep / challenges / altitude (AMS) / journey / family / lodging / gear live in
package_trek_prep.py and are merged here.
"""

from __future__ import annotations

from package_trek_prep import SECTION_ORDER, build_prep

# soft() is injected by generate-package-pages.py when building pages.

__all__ = ["SECTION_ORDER", "build_rich"]


def build_rich(soft):
    """Return slug → rich fields using the caller's soft-link helper."""

    def paras(*parts: str) -> list[str]:
        return [p.strip() for p in parts if p and p.strip()]

    prep = build_prep(soft)
    narratives = {
        "5-days-marangu-route": {
            "overview": (
                f"<p>On {soft('Mount Kilimanjaro')}, the Marangu hut trail offers dorm lodges, a rainforest-to-saddle line, "
                f"and a midnight push from Kibo. This five-day plan is a compact "
                f"{soft('Kilimanjaro Climbing Packages')} option for travellers who want a summit attempt without tents — and who accept a tighter acclimatisation window.</p>"
                f"<p>{soft('Climbing Mount Kilimanjaro')} here means Mandara and Horombo nights, then Gilman’s Point toward Uhuru Peak. "
                f"Steady fitness and a calm pace matter more than speed. If your calendar is short but you still want guided "
                f"{soft('Kilimanjaro Trekking')} with a licensed Moshi crew, this is the classic hut answer.</p>"
                f"<p>From <strong>$1,374</strong> — a starting point for {soft('Kilimanjaro Climbing Cost')} planning; confirm park fees and group size when you enquire. "
                f"Add a sixth hut night if you want more buffer before summit morning.</p>"
            ),
            "days_detail": [
                {
                    "title": "Marangu Gate to Mandara Hut",
                    "meta": "Hiking Time: 3–4 hours · 8 km / 5 miles · ~1,870 m → ~2,700 m",
                    "body": paras(
                        "Briefing and kit check in Moshi, then a road transfer to Marangu Gate for park registration. Once stamps are done, the trail enters damp montane forest — mossy trunks, bird calls, and occasional blue or black-and-white colobus moving in the canopy.",
                        "The path is well graded compared with ridge camping starts. Reach Mandara Hut for an early dinner and a short optional walk to Maundi Crater when legs still feel fresh. Night temperatures drop once the forest shade cools; keep a mid-layer handy even on this lower night.",
                    ),
                },
                {
                    "title": "Mandara Hut to Horombo Hut",
                    "meta": "Hiking Time: 5–6 hours · 12 km / 7.5 miles · ~2,700 m → ~3,720 m",
                    "body": paras(
                        "Leave the closed canopy for heather and open moorland. Kibo’s snowy dome and Mawenzi’s jagged summit begin to share the skyline as giant groundsel and lobelia appear beside the path.",
                        "Horombo Hut sits high enough that many climbers notice thinner air for the first time — shorter steps, more water, and an earlier night pay off. On five days there is no dedicated rest night here, so treat this afternoon as your main settle-in window before the saddle.",
                    ),
                },
                {
                    "title": "Horombo Hut to Kibo Hut",
                    "meta": "Hiking Time: 5–7 hours · 9 km / 5.5 miles · ~3,720 m → ~4,703 m",
                    "body": paras(
                        "Cross the alpine saddle between Mawenzi and Kibo. Vegetation thins to dust, rock, and hardy scrub; sun is strong, wind can be sharp, and the last dependable water sources sit behind you on most itineraries.",
                        "Kibo Hut is a short-rest, early-dinner stop before the midnight summit departure. Lay out headlamp, summit layers, and snacks before you try to sleep — even a few hours of rest helps more than a late packing scramble.",
                    ),
                },
                {
                    "title": "Kibo Hut to Uhuru Peak to Horombo Hut",
                    "meta": "Hiking Time: 6–8 hours up · long descent · Uhuru Peak 5,895 m",
                    "body": paras(
                        "Leave around 02:00 under headlamps on steep scree switchbacks. Gilman’s Point marks the crater rim; many groups continue along the rim to Uhuru Peak (5,895 m) for sunrise photographs when conditions allow.",
                        "After summit photos, descend to Kibo for a brief rest, then continue down to Horombo for a proper recovery night. Knee-friendly poles and a patient pace protect the joints on the long afternoon down.",
                    ),
                },
                {
                    "title": "Horombo Hut to Marangu Gate",
                    "meta": "Hiking Time: 4–5 hours · ~20 km / 12.5 miles",
                    "body": paras(
                        "Steady descent through moorland and forest returns you to Marangu Gate. Collect summit certificates, meet your transfer, and roll back to the Moshi hotel for a hot shower and a proper meal off the mountain menu.",
                        "Keep a dry shirt and sandals in your day bag for the gate — forest humidity on the way down often feels warmer than the summit night you just finished.",
                    ),
                },
            ]
        },
        "6-days-marangu-route": {
            "overview": (
                f"<p>Same hut lodges on {soft('Kilimanjaro')} as the five-day plan — with one quieter night added at Horombo. "
                f"That extra day is the practical difference for {soft('Climbing Mount Kilimanjaro')}: more settle time before the "
                f"alpine saddle and the long night from Kibo.</p>"
                f"<p>This six-day hut circuit still sleeps indoors, so it suits travellers who prefer solid beds inside "
                f"{soft('Kilimanjaro Climbing Tours')} rather than tents. Summit morning still aims for Gilman’s Point and Uhuru Peak; "
                f"the buffer simply means more people arrive with energy left for the rim.</p>"
                f"<p>From <strong>$1,629</strong>. Dry months (roughly January–March and June–October) are often named when people "
                f"ask about the {soft('Best Time to Climb Kilimanjaro')} — message our agent to match dates to your group.</p>"
            ),
            "days_detail": [
                {
                    "title": "Marangu Gate to Mandara Hut",
                    "meta": "Hiking Time: 3–4 hours · 8 km / 5 miles · Forest start",
                    "body": paras(
                        "Moshi briefing, gear review, then transfer to Marangu Gate. Registration opens the hut trail into montane forest where the path stays relatively wide and well used.",
                        "Arrive Mandara Hut with time for tea and an optional Maundi Crater stroll for plains views toward Kenya when the cloud lifts. An early night sets the tone for the slower Horombo rhythm ahead.",
                    ),
                },
                {
                    "title": "Mandara Hut to Horombo Hut",
                    "meta": "Hiking Time: 5–6 hours · 12 km / 7.5 miles · ~3,720 m",
                    "body": paras(
                        "Ascend into moorland with Mawenzi and Kibo sharing the skyline. Heather gives way to open slopes and the distinctive giant lobelia that mark mid-mountain Kilimanjaro.",
                        "Horombo is your home for two nights on this plan. Unpack thoughtfully — tomorrow’s lighter day works best if you are not hunting for misplaced layers at dawn.",
                    ),
                },
                {
                    "title": "Acclimatisation day at Horombo Hut",
                    "meta": "Optional hike · light day · sleep at ~3,720 m",
                    "body": paras(
                        "Keep the day purposeful but gentle. Many groups walk toward Zebra Rocks or a nearby viewpoint, then return to Horombo for lunch and an easy afternoon.",
                        "The goal is height exposure without a heavy overnight gain. Drink steadily, eat even if appetite dips, and treat this buffer as the reason you chose six days over five.",
                    ),
                },
                {
                    "title": "Horombo Hut to Kibo Hut",
                    "meta": "Hiking Time: 5–7 hours · 9 km / 5.5 miles · Alpine saddle",
                    "body": paras(
                        "Cross the saddle into alpine desert. Distances look modest on a map; thin air and sun make the afternoon feel longer than the morning forest days.",
                        "Kibo Hut means early dinner, pack checks, and a short sleep before summit departure. Confirm headlamp batteries and summit snacks before you try to rest.",
                    ),
                },
                {
                    "title": "Kibo Hut to Uhuru Peak to Horombo Hut",
                    "meta": "Hiking Time: 6–8 hours up · long descent · 5,895 m",
                    "body": paras(
                        "Midnight departure toward Gilman’s Point and Uhuru Peak. Guides set a slow line; trust it even when the scree feels endless under headlamp beams.",
                        "Photograph on the rim if weather allows, then descend via Kibo to Horombo for a long recovery sleep. The extra Horombo night earlier in the trip often shows its value on this afternoon.",
                    ),
                },
                {
                    "title": "Horombo Hut to Marangu Gate",
                    "meta": "Hiking Time: 4–5 hours · ~20 km / 12.5 miles",
                    "body": paras(
                        "Descend through moorland and forest to Marangu Gate for certificates and the Moshi transfer. Celebrate with a proper meal — hut food is fuel, hotel food can be joy again.",
                        "If knees complain, shorten strides and use poles; the distance is long even though the hard altitude work is behind you.",
                    ),
                },
            ]
        },
        "6-days-machame-route": {
            "overview": (
                f"<p>On {soft('Mount Kilimanjaro')}, the southern Machame line moves through rainforest ridges, the Shira shoulder, Lava Tower’s climb-high sleep-low day, "
                f"then Barranco Wall and a southern-circuit finish. The {soft('Kilimanjaro Machame Route')} in six days is scenic and "
                f"demanding — built for campers who want classic southern views without stretching to a full week-plus.</p>"
                f"<p>You tent each night, so expect a full mountain crew and early starts. This style of "
                f"{soft('Kilimanjaro Trekking')} leaves Barafu for Stella Point and Uhuru Peak, then descends to Mweka. "
                f"It suits fit hikers comfortable with steep days and shared trail traffic.</p>"
                f"<p>From <strong>$1,551</strong> — a mid-range {soft('Kilimanjaro Climbing Cost')} for a camping week. "
                f"Browse other {soft('Kilimanjaro Climbing Packages')} if you want a Karanga rest night before summit morning.</p>"
            ),
            "days_detail": [
                {
                    "title": "Machame Gate to Machame Camp",
                    "meta": "Hiking Time: 5–6 hours · 11 km / 7 miles · ~3,000 m",
                    "body": paras(
                        "Drive through Machame village to the gate for registration. The forest trail climbs an often-muddy ridge; roots and damp soil ask for careful footwork more than speed.",
                        "Machame Camp sits near the forest edge around 3,000 m. Tents, a hot meal, and an early night start the camping rhythm that defines this southern circuit.",
                    ),
                },
                {
                    "title": "Machame Camp to Shira Camp",
                    "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles · ~3,840 m",
                    "body": paras(
                        "Leave the glades for rocky ridges and a river gorge. Vegetation shifts toward heath as views open toward the Shira Plateau and, on clear days, Mount Meru in the distance.",
                        "Shira Camp offers afternoon rest and optional short walks. Use the time to sort layers — nights on the plateau are colder than the forest camp behind you.",
                    ),
                },
                {
                    "title": "Shira Camp to Lava Tower to Barranco Camp",
                    "meta": "Hiking Time: 5–6 hours · 10 km / 6 miles · via ~4,650 m",
                    "body": paras(
                        "Climb toward Lava Tower (around 4,600–4,650 m) for a high lunch stop when conditions allow, then descend into Barranco Camp near 3,950 m. Net overnight gain is modest; the day is classic climb-high, sleep-low design.",
                        "Barranco’s valley walls and the famous Barranco Wall rise above camp. Eat well and hydrate — tomorrow’s scramble starts with fresh legs.",
                    ),
                },
                {
                    "title": "Barranco Camp to Karanga to Barafu Camp",
                    "meta": "Hiking Time: 6–8 hours · ~9 km / 6 miles · Combined southern day",
                    "body": paras(
                        "Scale the Barranco Wall on a non-technical scramble with good handholds when dry, then traverse ridges and valleys through Karanga before continuing to Barafu Camp.",
                        "On six days this is a long combined push: you reach high camp with less recovery than the seven-day split. Keep snacks ready and tell guides early if pace needs adjusting.",
                    ),
                },
                {
                    "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 5–7 hours up / 5–6 hours down · Stella Point → 5,895 m",
                    "body": paras(
                        "Leave near 02:00 for Stella Point on the crater rim, then continue to Uhuru Peak when the group and weather allow. Sunrise above the clouds is the photograph most climbers came for.",
                        "Descend via Barafu to Mweka Camp for the final mountain night. The down can feel longer than the up; poles and patience protect knees after the emotional high of the summit.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles · Forest finish",
                    "body": paras(
                        "Forest descent to Mweka Gate for certificates and transfer to Moshi. Celebrate with the crew — camping circuits run on teamwork you feel every morning when tents are already ahead of you.",
                        "Change into dry clothes at the gate if you can; rainforest humidity on exit often surprises people who summit in freezing air hours earlier.",
                    ),
                },
            ]
        },
        "6-days-umbwe-route": {
            "overview": (
                f"<p>Umbwe is the steep southern ridge of {soft('Kilimanjaro')}: narrow forest, quick height gain, and less social traffic than Machame’s "
                f"opening days. This plan is for strong hikers who want a direct line of {soft('Climbing Mount Kilimanjaro')} "
                f"and already know a compressed schedule means less room for a slow acclimatisation curve.</p>"
                f"<p>After Umbwe Cave and Barranco you join the shared southern circuit — Wall scramble, Karanga, Barafu — "
                f"then Stella Point toward Uhuru Peak. Think of it as a demanding entry among "
                f"{soft('Kilimanjaro Climbing Tours')}, not a gentle first mountain holiday.</p>"
                f"<p>From <strong>$1,560</strong>. If you prefer more nights before summit push, compare quieter "
                f"{soft('Kilimanjaro Climbing Packages')} with our agent before you lock dates.</p>"
            ),
            "days_detail": [
                {
                    "title": "Umbwe Gate to Umbwe Cave Camp",
                    "meta": "Hiking Time: 5–7 hours · 11 km / 7 miles · Steep forest ridge",
                    "body": paras(
                        "Register at Umbwe Gate and climb the narrow ridge between the Umbwe and Lonzo drainages. Forest is dense; the grade is steeper than Machame’s opening day for many walkers.",
                        "Umbwe Camp (often near 2,800–2,900 m depending on exact site) arrives after sustained climbing. Eat and sleep early — tomorrow continues the direct ridge character before Barranco.",
                    ),
                },
                {
                    "title": "Umbwe Cave Camp to Barranco Camp",
                    "meta": "Hiking Time: 4–5 hours · 6 km / 4 miles · ~3,976 m",
                    "body": paras(
                        "Follow Umbwe Ridge as forest yields to heath. Views open quickly; the sense of height gain is part of Umbwe’s reputation.",
                        "Descend through senecio forest into Barranco Camp, joining the southern camping circuit used by Machame and Lemosho groups. From here the trail language becomes shared: Wall, Karanga, Barafu.",
                    ),
                },
                {
                    "title": "Barranco Camp to Karanga Camp",
                    "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles",
                    "body": paras(
                        "Climb the Barranco Wall, then cross the undulating southern slopes toward Karanga Camp. The scramble is exposed in feel but non-technical for hikers comfortable with hands-on rock steps.",
                        "Karanga is a useful sleep for acclimatisation before Barafu. Keep the afternoon quiet even if you feel strong — summit night is still two mornings away.",
                    ),
                },
                {
                    "title": "Karanga Camp to Barafu Camp",
                    "meta": "Hiking Time: 4–5 hours · 4 km / 2 miles · ~4,673 m",
                    "body": paras(
                        "Push through alpine desert to Barafu Camp. Glacier views and a stark high-camp landscape set the mood for summit briefing.",
                        "Early dinner, kit layout, and as much sleep as cold and nerves allow. Check headlamp, gloves, and snack pockets before you zip the tent.",
                    ),
                },
                {
                    "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 6–8 hours up / 4–6 hours down",
                    "body": paras(
                        "Midnight ascent to Stella Point and Uhuru Peak. Umbwe’s steeper approach does not change summit night’s basic demands: slow pace, warm layers, and trust in the guide line.",
                        "Descend to Barafu, then continue to Mweka Camp. Celebrate briefly, then prioritise food and rest — the forest exit still asks for concentration.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                    "body": paras(
                        "Rainforest walk to Mweka Gate, certificates, and Moshi transfer. Umbwe’s quieter start often means your group bonded early; tip and thank the crew with that full-circuit effort in mind.",
                        "Store a clean shirt for the gate photo — mud and sweat are honest souvenirs, but dry clothes feel better for the drive.",
                    ),
                },
            ]
        },
        "7-days-machame-route": {
            "overview": (
                f"<p>Seven days on the {soft('Kilimanjaro Machame Route')} keep the rainforest-to-Barranco drama of the southern camping line, then split "
                f"Karanga and Barafu so summit morning starts with a shorter approach day behind you. Among "
                f"{soft('Kilimanjaro Climbing Packages')}, this is a strong southern camping choice for many private groups.</p>"
                f"<p>Lava Tower still delivers climb-high sleep-low, tents every night, and a midnight departure for Stella Point "
                f"on {soft('Mount Kilimanjaro')}. It suits hikers who want scenery and a sensible buffer without committing to eight or nine days.</p>"
                f"<p>From <strong>$1,786</strong>. Good dry-season windows are often discussed as the "
                f"{soft('Best Time to Climb Kilimanjaro')} — we confirm crew, park fees, and your Moshi hotel nights when you enquire.</p>"
            ),
            "days_detail": [
                {
                    "title": "Machame Gate to Machame Camp",
                    "meta": "Hiking Time: 5–6 hours · 11 km / 7 miles · ~3,000 m",
                    "body": paras(
                        "Forest ridge walking from Machame Gate sets a camping pace: guides ahead, porters moving loads, and a hot meal waiting at Machame Camp.",
                        "Use the afternoon to organise duffel vs daypack habits. Seven days rewards tidy systems more than heroic first-day speed.",
                    ),
                },
                {
                    "title": "Machame Camp to Shira Camp",
                    "meta": "Hiking Time: 4–5 hours · 5 km / 3 miles · Shira shoulder",
                    "body": paras(
                        "Rocky ascent onto the Shira shoulder with widening views. Heath vegetation and cooler air signal that you have left the deep forest behind.",
                        "Afternoon rest at Shira Camp. Optional short walks help legs stay loose without adding a hard second effort.",
                    ),
                },
                {
                    "title": "Shira Camp to Barranco Camp via Lava Tower",
                    "meta": "Hiking Time: 5–6 hours · 10 km / 6 miles · Climb high, sleep lower",
                    "body": paras(
                        "High climb toward Lava Tower, then descend into Barranco for sleep — the signature Machame acclimatisation day. Lunch near the tower is common when weather cooperates.",
                        "Barranco Camp’s amphitheatre setting is a highlight of southern circuits. Hydrate well; the Wall tomorrow is more about focus than raw distance.",
                    ),
                },
                {
                    "title": "Barranco Camp to Karanga Camp",
                    "meta": "Hiking Time: ~4–5 hours · Wall + traverse",
                    "body": paras(
                        "Barranco Wall in the morning, then settle in Karanga Valley overnight. Splitting this stage from Barafu is the seven-day advantage over six-day Machame.",
                        "A quieter afternoon at Karanga helps recovery before high camp. Eat even if altitude dulls hunger — summit night needs fuel in reserve.",
                    ),
                },
                {
                    "title": "Karanga Camp to Barafu Camp",
                    "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles · High camp",
                    "body": paras(
                        "Short rise to Barafu Camp with glacier views. Because yesterday ended at Karanga, this approach feels more controlled than the six-day combined push.",
                        "Early night before summit departure. Layout warm layers in the order you will put them on at 01:00 — cold fingers hate hunting for glove liners in a dark tent.",
                    ),
                },
                {
                    "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 5–7 hours up / 5–6 hours down · 5,895 m",
                    "body": paras(
                        "Stella Point to Uhuru Peak, then the long descent to Mweka Camp. Seven-day staging often means fresher legs at the rim compared with compressed southern plans.",
                        "Still treat the descent with respect: most knee complaints happen after the summit, not before. Poles and short steps are part of summit success, not an afterthought.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                    "body": paras(
                        "Final forest walk, certificates, Moshi hotel transfer. Seven days of camping build a clear crew rhythm — thank porters and cooks as warmly as guides.",
                        "Keep park paperwork and tip envelopes organised the night before so gate morning stays celebratory rather than stressful.",
                    ),
                },
            ]
        },
        "7-days-lemosho-route": {
            "overview": (
                f"<p>West-side forest, the open Shira Plateau, then the southern circuit’s Barranco–Karanga–Barafu rhythm. "
                f"The {soft('Kilimanjaro Lemosho Route')} in seven days balances quieter early {soft('Kilimanjaro Trekking')} "
                f"with enough nights for solid height practice before the night ascent.</p>"
                f"<p>It suits travellers who want western scenery on {soft('Mount Kilimanjaro')} without the full eight-day Shira split — "
                f"couples, friends, and small private groups booking from Moshi or Arusha. Summit morning still "
                f"targets Stella Point and Uhuru Peak, with descent via Mweka.</p>"
                f"<p>From <strong>$1,878</strong>. Compare this plan with other {soft('Kilimanjaro Climbing Packages')} if you "
                f"want an extra Shira night for an even gentler profile.</p>"
            ),
            "days_detail": [
                {
                    "title": "Londorossi Gate to Mti Mkubwa Camp",
                    "meta": "Hiking Time: 2–3 hours · 6 km / 4 miles · ~2,650 m",
                    "body": paras(
                        "Long drive to Londorossi Gate for registration, then a shorter forest approach to Mti Mkubwa (Big Tree) Camp. Western forest can feel wilder and quieter than the busy southern gates.",
                        "Wildlife sightings are never guaranteed, but the habitat supports a different opening mood than Machame. Keep the day easy — the drive already used morning energy.",
                    ),
                },
                {
                    "title": "Mti Mkubwa Camp to Shira 2 Camp",
                    "meta": "Hiking Time: 7–8 hours · 16 km / 10 miles · Long heath day",
                    "body": paras(
                        "A longer heathland day over Shira Ridge with ice-field views when clear. On seven-day Lemosho this stage often combines what eight-day plans split across Shira 1 and Shira 2.",
                        "Camp at Shira 2 near 3,850 m. Eat and hydrate generously; tomorrow’s Lava Tower day builds on how well you recover tonight.",
                    ),
                },
                {
                    "title": "Shira 2 Camp to Barranco Camp via Lava Tower",
                    "meta": "Hiking Time: 5–6 hours · 8 km / 5 miles · via ~4,600 m+",
                    "body": paras(
                        "Climb toward Lava Tower, then descend into Barranco Valley for dinner and rest. The pattern matches other quality southern-circuit days: stress the body high, sleep lower.",
                        "Barranco’s towering senecio and camp amphitheatre make this a favourite overnight for many western-start climbers.",
                    ),
                },
                {
                    "title": "Barranco Camp to Karanga Camp",
                    "meta": "Hiking Time: 3–4 hours · 5 km / 3 miles",
                    "body": paras(
                        "Barranco Wall scramble, then traverse to Karanga Camp. Hands-on sections feel committing; guides coach foot placements when rock is dry or damp.",
                        "Afternoon at Karanga is for recovery and quiet views. Resist the urge to treat a shorter distance as an invitation to race.",
                    ),
                },
                {
                    "title": "Karanga Camp to Barafu Camp",
                    "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles",
                    "body": paras(
                        "Complete the southern circuit into Barafu with summit views. High camp is stark, cold, and purposeful — everything points toward tonight’s departure.",
                        "Brief with guides, organise summit kit, and sleep as best you can. Earplugs help when tents sit close on busy nights.",
                    ),
                },
                {
                    "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                    "body": paras(
                        "Night ascent to Uhuru Peak via Stella Point, then descend to Mweka Camp. Western-start climbers often remark that the quieter early days make this shared summit trail feel earned.",
                        "Keep layers accessible; temperatures swing hard between pre-dawn rim and late-morning descent.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                    "body": paras(
                        "Forest finish, certificates, return to Moshi. Seven-day Lemosho pairs western approach character with a full southern exit — a complete mountain story in one booking.",
                        "Use the drive to drink water and plan a gentle next day; many travellers underestimate post-trek fatigue even after a successful summit.",
                    ),
                },
            ]
        },
        "8-days-lemosho-route": {
            "overview": (
                f"<p>Eight days on the {soft('Kilimanjaro Lemosho Route')} is the western itinerary many climbers choose when summit odds matter most. "
                f"Separate Shira nights, a Lava Tower day, and unhurried Barranco–Karanga–Barafu stages give time for "
                f"{soft('Climbing Mount Kilimanjaro')} without rushing height gain.</p>"
                f"<p>This camping circuit suits first-time high-altitude trekkers who can spare the calendar, and hikers who prefer "
                f"spacious {soft('Kilimanjaro Climbing Tours')}. Summit night still leaves Barafu for Stella Point and Uhuru Peak before the Mweka descent.</p>"
                f"<p>From <strong>$2,120</strong> — a fuller {soft('Kilimanjaro Climbing Cost')} for the gentler western profile. "
                f"Message our agent with preferred months; dry seasons remain the usual answer for clear trail days.</p>"
            ),
            "days_detail": [
                {
                    "title": "Londorossi Gate to Mti Mkubwa Camp",
                    "meta": "Hiking Time: 2–3 hours · 6 km / 4 miles · Montane forest",
                    "body": paras(
                        "Drive to Londorossi, short 4WD toward the Lemosho Glades start, then a forest walk to Mti Mkubwa. Eight days begins gently on purpose — save legs for the plateau sequence.",
                        "Camp under the trees with time to settle tent routines before higher, colder nights arrive.",
                    ),
                },
                {
                    "title": "Mti Mkubwa Camp to Shira 1 Camp",
                    "meta": "Hiking Time: 4–5 hours · 8 km / 5 miles · Moorland",
                    "body": paras(
                        "Rise into giant heather, cross streams and Shira Ridge, and camp near a plateau stream at Shira 1. Splitting Shira nights is the hallmark of this longer western plan.",
                        "Afternoon light on the plateau can be spectacular. Protect skin and lips — UV is stronger than the air temperature suggests.",
                    ),
                },
                {
                    "title": "Shira 1 Camp to Shira 2 Camp",
                    "meta": "Hiking Time: 4–5 hours · 8 km / 5 miles · Acclimatisation",
                    "body": paras(
                        "Gentle plateau day with optional side hikes. Overnight at Shira 2 meadows keeps height gain measured while scenery stays grand.",
                        "Use the easier profile to practice slow breathing and steady hydration. This is working recovery, not a sightseeing skip day.",
                    ),
                },
                {
                    "title": "Shira 2 Camp to Barranco Camp",
                    "meta": "Hiking Time: 5–6 hours · via Lava Tower / Shark’s Tooth",
                    "body": paras(
                        "Climb toward Shark’s Tooth / Lava Tower, then descend to Barranco for sleep-low recovery. The day is demanding but well proven across western and southern circuits.",
                        "Arriving Barranco with an eight-day buffer behind you often feels more controlled than compressed western variants.",
                    ),
                },
                {
                    "title": "Barranco Camp to Karanga Camp",
                    "meta": "Hiking Time: 3–4 hours · 5 km / 3 miles",
                    "body": paras(
                        "Barranco Wall morning into Karanga Valley camp. Scramble carefully; celebrate the views from the wall’s upper edge when cloud allows.",
                        "Karanga’s shorter day is intentional spacing before Barafu — protect it by resting rather than inventing extra efforts.",
                    ),
                },
                {
                    "title": "Karanga Camp to Barafu Camp",
                    "meta": "Hiking Time: 3–4 hours · 4 km / 2 miles",
                    "body": paras(
                        "Alpine desert rise to Barafu. Rest, early dinner, summit briefing. Eight-day climbers often sleep a little better here simply because the approach felt less rushed.",
                        "Still expect cold and nerves. Lay out summit clothing in wear-order and confirm hot-drink plans with the crew.",
                    ),
                },
                {
                    "title": "Barafu Camp to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 5–7 hours up / 5–6 hours down",
                    "body": paras(
                        "Midnight start to Stella Point and Uhuru Peak. Descend to Mweka Camp after summit photos and a careful scree descent.",
                        "The long day is still long — eight nights improve odds; they do not shrink summit geometry. Pace for the whole journey, not only the rim selfie.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · 10 km / 6 miles",
                    "body": paras(
                        "Forest descent, summit certificates, Moshi transfer. Eight-day Lemosho is a full investment of time — enjoy the gate moment without rushing the thank-yous.",
                        "Many climbers add a quiet hotel day after; mention that preference when you {soft('book a Kilimanjaro climb')} so transfers and rooms line up.",
                    ),
                },
            ]
        },
        "7-days-rongai-route": {
            "overview": (
                f"<p>Approach {soft('Kilimanjaro')} from the Kenya-border north: drier air, open moorland, and fewer early-day crowds than the "
                f"southern gates. Rongai suits travellers who want quieter {soft('Kilimanjaro Trekking')} and a "
                f"Gilman’s Point summit line rather than the Stella Point southern approach.</p>"
                f"<p>Seven days give room for Mawenzi Tarn views and a measured saddle crossing to Kibo before the night "
                f"push to Uhuru Peak. Descent finishes on the Marangu side — a different mountain story from "
                f"the {soft('Kilimanjaro Machame Route')} or Lemosho, and a strong alternative among climbing tours.</p>"
                f"<p>From <strong>$1,867</strong>. Ask about the {soft('Best Time to Climb Kilimanjaro')} for northern-flank "
                f"weather; we match private dates from Moshi once you pick your window.</p>"
            ),
            "days_detail": [
                {
                    "title": "Rongai Gate to Simba Camp",
                    "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles · ~2,650 m",
                    "body": paras(
                        "Register via Marangu logistics, then drive toward the Nale Moru / Rongai start. Farm tracks become pine forest and open edges as you approach Simba Camp at the moorland margin.",
                        "Northern approaches often feel drier underfoot than southern rainforest starts. Still pack a shell — weather shifts fast around the massif.",
                    ),
                },
                {
                    "title": "Simba Camp to Second Cave",
                    "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles · ~3,450 m",
                    "body": paras(
                        "Steady ascent across open moorland with Kibo and eastern ice fields in view when skies clear. The walking is continuous rather than technical.",
                        "Second Cave Camp is a mid-mountain pause. Sort warmer sleep clothes tonight; nights cool quickly once you leave the farms below.",
                    ),
                },
                {
                    "title": "Second Cave to Kikelewa Cave",
                    "meta": "Hiking Time: 2–3 hours · ~9 km · Toward Mawenzi",
                    "body": paras(
                        "Cut toward Mawenzi on a quieter path into a sheltered valley with giant senecio near Kikelewa (~3,600 m). Distances vary by exact camp placement; guides brief the day’s true timing each morning.",
                        "The valley setting offers a different mood from exposed saddle camps — enjoy it, then keep hydration habits strict.",
                    ),
                },
                {
                    "title": "Kikelewa Cave to Mawenzi Tarn",
                    "meta": "Hiking Time: 3–4 hours · 6 km / 4 miles · ~4,330 m",
                    "body": paras(
                        "Steep grassy climb to Mawenzi Tarn beneath Mawenzi’s volcanic spires. The tarn setting is one of Rongai’s scenic signatures.",
                        "Afternoon rest or a short acclimatisation walk helps before the saddle day. Sleep can be harder here; earplugs and a warm hat in bed are practical, not fussy.",
                    ),
                },
                {
                    "title": "Mawenzi Tarn to Kibo Camp",
                    "meta": "Hiking Time: 4–5 hours · 9 km / 5 miles · Alpine saddle",
                    "body": paras(
                        "Cross the lunar saddle to Kibo Camp (~4,750 m). The landscape is stark, mineral, and memorable — protect eyes and skin from wind and glare.",
                        "Rest and prepare for midnight departure. Rongai’s summit line aims toward Gilman’s Point, joining the crater rim route familiar to Marangu climbers.",
                    ),
                },
                {
                    "title": "Kibo Camp to Uhuru Peak to Horombo Camp",
                    "meta": "Hiking Time: 6–8 hours up · long descent",
                    "body": paras(
                        "Gilman’s Point to Uhuru Peak, then descend via Kibo toward Horombo for overnight. The northern story finishes on the eastern hut/camping descent corridor.",
                        "Long down days punish knees; poles and patience matter after the emotional peak of sunrise on the rim.",
                    ),
                },
                {
                    "title": "Horombo Camp to Marangu Gate",
                    "meta": "Hiking Time: 4–5 hours · ~20 km / 12.5 miles",
                    "body": paras(
                        "Moorland and forest descent to Marangu Gate, certificates, Moshi transfer. Rongai’s out-and-different-back geometry gives you two faces of the mountain in one trek.",
                        "Celebrate the quieter northern approach — many climbers choose Rongai specifically for that early-trail calm.",
                    ),
                },
            ]
        },
        "2-days-marangu-hike": {
            "overview": (
                f"<p>Not every visit to {soft('Kilimanjaro')} needs a full summit attempt. This short Marangu overnight at Mandara Hut "
                f"is for travellers who want rainforest walking, hut lodging, and clear views of {soft('Mount Kilimanjaro')} "
                f"without committing to five or more high-altitude nights.</p>"
                f"<p>Day one climbs from Marangu Gate through montane forest; day two rises toward moorland viewpoints "
                f"before descending for certificates. It is a gentle introduction to {soft('Kilimanjaro Trekking')} "
                f"rhythm — licensed guides, park fees handled, Moshi transfers included in the from-price.</p>"
                f"<p>From <strong>$480</strong> — a light {soft('Kilimanjaro Climbing Cost')} for one mountain night. "
                f"Use it to test gear before booking longer {soft('Kilimanjaro Climbing Packages')} toward Uhuru Peak.</p>"
            ),
            "days_detail": [
                {
                    "title": "Marangu Gate to Mandara Hut",
                    "meta": "Hiking Time: 3–4 hours · ~8 km · Montane forest",
                    "body": paras(
                        "Register at Marangu Gate and climb through rainforest to Mandara Hut. The path is shared with longer Marangu summit itineraries, but your overnight stops at the first hut zone.",
                        "Optional Maundi Crater walk rewards clear weather with plains views. Dinner and hut lodging keep the night simple — no tents, no high-camp cold.",
                    ),
                },
                {
                    "title": "Mandara Hut to Horombo viewpoint and return to Marangu Gate",
                    "meta": "Hiking Time: 7–9 hours round trip · Moorland & forest",
                    "body": paras(
                        "Morning rise into heath and moorland toward Horombo viewpoints for wide Kilimanjaro perspectives. You sample mid-mountain air without sleeping at Kibo or attempting Uhuru Peak.",
                        "Descend via Mandara through forest to Marangu Gate, collect any applicable certificates for the hike distance, and transfer to Moshi. Legs will feel worked — this is still a real mountain day.",
                    ),
                },
            ]
        },
        "9-days-northern-circuit": {
            "overview": (
                f"<p>Nine days is the long northern loop on {soft('Mount Kilimanjaro')}: western forest start, Shira Plateau, then quiet camps around the "
                f"north side before School Hut. This circuit is for travellers who can give {soft('Kilimanjaro')} "
                f"real time — the fullest profile for gradual height gain and wide crater views.</p>"
                f"<p>Fewer crowded early days, more nights for {soft('Climbing Mount Kilimanjaro')} with patience, and a summit push "
                f"aimed at Uhuru Peak after a long approach. It suits private groups who prefer odds and scenery over a compressed week among "
                f"{soft('Kilimanjaro Climbing Tours')}.</p>"
                f"<p>From <strong>$2,900</strong>. If your calendar allows this complete plan among "
                f"{soft('Kilimanjaro Climbing Packages')}, message our agent to reserve Moshi hotels and crew for your dates.</p>"
            ),
            "days_detail": [
                {
                    "title": "Londorossi Gate to Mti Mkubwa",
                    "meta": "Hiking Time: 3–4 hours · 6 km · Montane forest",
                    "body": paras(
                        "Transfer from Moshi to Londorossi Gate, 4WD toward the Lemosho start, then forest walking to Mti Mkubwa. Nine days begins with the same western forest doorway as Lemosho, then diverges north later.",
                        "Ease into camping routines. The circuit’s value is cumulative nights — no need to prove fitness on afternoon one.",
                    ),
                },
                {
                    "title": "Mti Mkubwa to Shira 1 Camp",
                    "meta": "Hiking Time: 4–5 hours · 8 km · Heath & moorland",
                    "body": paras(
                        "Rise onto the Shira Plateau edge and camp at Shira 1. Heather, open light, and the first real sense of Kilimanjaro’s western amphitheatre arrive together.",
                        "Cooler nights start here. Keep a warm layer dry for evening — plateau wind finds every damp shirt.",
                    ),
                },
                {
                    "title": "Shira 1 Camp to Shira 2 Camp",
                    "meta": "Hiking Time: 4–5 hours · 8 km · Acclimatisation",
                    "body": paras(
                        "Gentle plateau traverse with Meru views when clear. The day is designed to build comfort at height before the northern turn.",
                        "Optional side walks may be offered; keep them optional. Tomorrow’s northern slopes reward a body that rested wisely today.",
                    ),
                },
                {
                    "title": "Shira 2 Camp to Moir Hut",
                    "meta": "Hiking Time: 5–7 hours · 11 km · Alpine desert",
                    "body": paras(
                        "Turn onto the northern slopes toward Moir Hut among volcanic forms. Trail traffic often thins compared with southern highways — part of the circuit’s appeal.",
                        "Alpine desert light can be harsh; sunglasses and SPF stay in the daypack, not the duffel.",
                    ),
                },
                {
                    "title": "Moir Hut to Buffalo / Pofu Camp",
                    "meta": "Hiking Time: 5–7 hours · 12 km · Remote north",
                    "body": paras(
                        "Remote northern circuit walking with wide plains views toward Buffalo / Pofu Camp. Days feel spacious; camps feel purposeful rather than crowded.",
                        "Maintain food and fluid discipline even when the trail mood is relaxed — altitude still rises across the loop.",
                    ),
                },
                {
                    "title": "Buffalo Camp to Third Cave Camp",
                    "meta": "Hiking Time: 5–7 hours · 8 km",
                    "body": paras(
                        "Continue east around the mountain to Third Cave Camp. The geometry is the point: you are wrapping Kilimanjaro rather than rushing a single southern staircase.",
                        "Use the evening to check boots and blister care before the School Hut approach.",
                    ),
                },
                {
                    "title": "Third Cave Camp to School Hut",
                    "meta": "Hiking Time: 4–5 hours · 5 km · Pre-summit camp",
                    "body": paras(
                        "Steady climb to School Hut near the summit zone. Early dinner and briefing prepare you for a night departure aimed at the crater rim and Uhuru Peak.",
                        "Nine days of staging show their value here: you want calm packing and trust in the crew more than last-minute heroics.",
                    ),
                },
                {
                    "title": "School Hut to Uhuru Peak to Mweka Camp",
                    "meta": "Hiking Time: 10–14 hours · long summit day",
                    "body": paras(
                        "Midnight ascent via Gilman’s / Stella approaches to Uhuru Peak (5,895 m), then a long descent to Mweka Camp. This is the biggest single day of the circuit — mentally pace the down as carefully as the up.",
                        "Guides manage turnaround and layering calls. Your role is steady breathing, honest symptoms, and following the line even when fatigue argues for shortcuts.",
                    ),
                },
                {
                    "title": "Mweka Camp to Mweka Gate",
                    "meta": "Hiking Time: 3–4 hours · Forest finish",
                    "body": paras(
                        "Descend to Mweka Gate for certificates and Moshi hotel transfer. Nine days on the Northern Circuit is a substantial trek — leave time afterward to rest before international flights.",
                        "Thank the full crew. Long circuits depend on porters covering remote camps that shorter routes never see.",
                    ),
                },
            ]
        },
    }

    merged = {}
    for slug, narrative in narratives.items():
        if slug not in prep:
            raise SystemExit(f"Missing trek prep for {slug}")
        merged[slug] = {**narrative, **prep[slug]}
    missing = set(prep) - set(narratives)
    if missing:
        raise SystemExit(f"Prep without narrative: {sorted(missing)}")
    return merged
