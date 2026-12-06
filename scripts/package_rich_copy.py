"""Original long-form tourism copy for package detail pages.

Facts stick to widely published Kilimanjaro / TANAPA route geometry
(gates, camps, hut names, Uhuru Peak 5,895 m, Stella / Gilman’s Points,
dry-season windows roughly Jan–Mar and Jun–Oct). Prose is unique to each
package page — not recycled from kilimanjaro.html or third-party mama copy.
"""

from __future__ import annotations

# soft() is injected by generate-package-pages.py when building pages.


def build_rich(soft):
    """Return slug → rich fields using the caller's soft-link helper."""

    def paras(*parts: str) -> list[str]:
        return [p.strip() for p in parts if p and p.strip()]

    return {
        "5-days-marangu-route": {
            "overview": (
                f"<p>The Coca-Cola trail is Kilimanjaro’s hut route: dorm-style park lodges, a clear rainforest-to-saddle line, "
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
            ],
            "who": (
                f"<p>Book this plan if you want hut lodging instead of tents, a clear southeast approach, and a complete "
                f"{soft('Marangu route')} summit package inside five mountain days. It fits travellers with solid walking "
                f"fitness who already understand that shorter schedules leave less buffer for a slow altitude response.</p>"
                f"<p>It is less ideal as a first high-altitude holiday if you can stretch to six days, or if you prefer "
                f"camping scenery on Machame or Lemosho. Families and friends who value indoor nights and a Moshi-based "
                f"crew often choose this when the calendar is tight but Uhuru Peak is still the goal.</p>"
            ),
            "altitude": (
                f"<p>Five days compress height gain from rainforest (~1,870 m at the gate) to Uhuru Peak (5,895 m). "
                f"There is no dedicated Horombo rest day, so “pole pole” pacing, hydration, and honest communication with "
                f"guides matter more than ambitious daily speed.</p>"
                f"<p>Expect pulse-oximeter checks with a responsible crew. Mild headache or poor sleep can appear above "
                f"Horombo; summit night adds cold and fatigue on top of altitude. If you want more "
                f"{soft('acclimatization on Kilimanjaro')}, step up to the six-day Marangu plan before you pay deposits.</p>"
            ),
            "weather": (
                f"<p>Many climbers favour clearer trail windows roughly January–March and June–October. Shoulder and wetter "
                f"months still run; expect mud in the forest, cloud on the moorland, and colder summit nights whenever "
                f"moisture and wind stack up.</p>"
                f"<p>Marangu’s hut nights shelter you from tent condensation, but summit morning on the scree is still "
                f"wind-exposed. Ask our agent about the {soft('best time to climb Kilimanjaro')} for your group size and "
                f"flight dates before you lock park fees.</p>"
            ),
            "packing": (
                f"<p>Train with back-to-back hill walks carrying a daypack. You need aerobic base and strong knees more than "
                f"technical climbing skill. Break in boots before Moshi; blister care is easier than mid-trail improvisation.</p>"
                f"<p>Pack layers for rainforest humidity and summit cold: moisture-wicking base, insulating mid-layers, "
                f"waterproof shell, warm hat, gloves, headlamp with spare batteries, and a four-season sleeping bag rated "
                f"for sub-zero nights (hire available in Moshi). Trekking poles help on the long day-five descent. Personal "
                f"medications, sunscreen, and high-energy snacks round out a practical daypack.</p>"
            ),
        },
        "6-days-marangu-route": {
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
            ],
            "who": (
                f"<p>Choose the {soft('6-day Marangu Route')} if you like hut lodging, want a measurable acclimatisation buffer, "
                f"and still prefer the southeast Coca-Cola trail over camping circuits. It suits couples, friends, and "
                f"private groups who can add one night versus the five-day plan.</p>"
                f"<p>Skip it only if you specifically want Machame-style camping scenery, or if you need the longest "
                f"western profiles (eight-day Lemosho / Northern Circuit) for maximum altitude margin.</p>"
            ),
            "altitude": (
                f"<p>The Horombo rest day is the structural upgrade: sleep twice near ~3,720 m before the saddle and Kibo. "
                f"That pattern supports better {soft('acclimatization on Kilimanjaro')} than the five-day hut schedule for many climbers.</p>"
                f"<p>Summit night remains the hardest single effort — cold, darkness, and 5,895 m. Guides monitor pace and "
                f"oxygen saturation; your job is honest reporting of headache, nausea, or unusual fatigue.</p>"
            ),
            "weather": (
                f"<p>Dry-season windows roughly January–March and June–October remain the most requested for clearer trails. "
                f"Wet months bring mud below and more cloud higher up; huts still operate, but waterproof shells earn their "
                f"pack weight.</p>"
                f"<p>Summit winds can bite in any month. Layer systems matter more than a single heavy coat — you will open "
                f"and close zippers from forest heat to crater cold within the same trip.</p>"
            ),
            "packing": (
                f"<p>Build fitness with consecutive hiking days and some elevation gain; six days still ask for stamina on "
                f"summit night and the long exit. Practice eating and drinking on the move.</p>"
                f"<p>Bring the same cold-weather summit kit as longer climbs: insulated jacket, warm gloves, balaclava or "
                f"buff, gaiters optional for scree, and a sleeping bag suited to hut nights that still feel cold at altitude. "
                f"Soft duffel for porters (where used on approaches) plus a comfortable daypack keeps the system tidy.</p>"
            ),
        },
        "6-days-machame-route": {
            "overview": (
                f"<p>Whiskey Route character: rainforest ridges, the Shira shoulder, Lava Tower’s climb-high sleep-low day, "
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
                    "meta": "Hiking Time: 5–6 hours · 11 km / 7 miles · ~3,000 m",
                    "body": paras(
                        "Drive through Machame village to the gate for registration. The forest trail climbs a often-muddy ridge; roots and damp soil ask for careful footwork more than speed.",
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
            ],
            "who": (
                f"<p>This {soft('Machame route')} week fits strong hikers who want camping scenery, Barranco Wall drama, and "
                f"a complete southern-circuit summit without adding a seventh night. Private groups comfortable with "
                f"longer combined days before Barafu do well here.</p>"
                f"<p>If you prefer a shorter day into high camp, choose the seven-day Machame split. If you want quieter "
                f"western forest first, look at Lemosho instead of this classic whiskey-trail start.</p>"
            ),
            "altitude": (
                f"<p>Lava Tower’s high point followed by sleep at Barranco is the key acclimatisation move. The six-day "
                f"plan then compresses Karanga and Barafu, so summit morning arrives with less buffer than longer "
                f"{soft('Kilimanjaro camping itinerary')} versions.</p>"
                f"<p>Monitor how you feel after Lava Tower. Guides may adjust timing; your honesty about symptoms matters "
                f"more than keeping up with the fastest walker in the group.</p>"
            ),
            "weather": (
                f"<p>Southern slopes see popular dry-season traffic in roughly January–March and June–October. Machame’s "
                f"forest can stay muddy after rain; waterproof boots and gaiters earn their place.</p>"
                f"<p>Shira and Barafu nights are cold and often windy. Summit morning on the scree is the coldest hour of "
                f"the trip — dress for winter hiking even when Moshi felt tropical at breakfast a week earlier.</p>"
            ),
            "packing": (
                f"<p>Train on consecutive hilly days with a loaded daypack; Barranco Wall and summit night reward leg "
                f"strength and balance. Include some stair or incline sessions if you live somewhere flat.</p>"
                f"<p>Camping kit cues: four-season sleeping bag, sleeping bag liner optional, warm camp clothes that stay "
                f"dry in a stuff sack, headlamp, and a soft duffel within porter weight limits. Daypack holds water, "
                f"layers, camera, and personal meds. Hire sleeping bags or poles in Moshi if you prefer to travel light internationally.</p>"
            ),
        },
        "6-days-umbwe-route": {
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
            ],
            "who": (
                f"<p>Book Umbwe if you are already a strong hiker, comfortable on steep trails, and specifically want this "
                f"direct southern ridge rather than Machame’s more gradual opening. It is a specialist "
                f"{soft('Kilimanjaro trek package')} for confidence and fitness, not a soft introduction.</p>"
                f"<p>First-time high-altitude travellers usually do better on seven- or eight-day Lemosho or seven-day "
                f"Machame. Ask our agent frankly about recent hiking history before you choose Umbwe for the challenge alone.</p>"
            ),
            "altitude": (
                f"<p>Umbwe gains height quickly in the first two days. That profile is part of the appeal and the risk: "
                f"less gentle staging than western approaches designed for {soft('acclimatization on Kilimanjaro')}.</p>"
                f"<p>Once you join Barranco, the southern circuit’s climb-high habits help, but the overall six-day frame "
                f"remains compressed. Turn around decisions belong with your guides — ego has no place above 4,000 m.</p>"
            ),
            "weather": (
                f"<p>Steep forest holds moisture; expect mud and roots after rain. Dry-season bookings remain popular, yet "
                f"Umbwe’s ridge can feel windier once you leave the canopy.</p>"
                f"<p>Summit conditions match other southern routes: freezing temperatures, possible windchill, and scree "
                f"underfoot. Waterproof shells and insulated gloves are non-negotiable kit, not optional extras.</p>"
            ),
            "packing": (
                f"<p>Prioritise ankle-supporting boots with aggressive tread and proven break-in time. Steep forest days "
                f"punish brand-new footwear. Add balance and downhill training to your prep plan.</p>"
                f"<p>Carry the full camping summit kit: warm layers, quality sleeping bag, headlamp, poles, and blister "
                f"care. Because Umbwe is demanding, err toward experienced-hiker gear rather than minimalist travel packing.</p>"
            ),
        },
        "7-days-machame-route": {
            "overview": (
                f"<p>Seven days on Machame keeps the rainforest-to-Barranco drama of the whiskey trail, then splits "
                f"Karanga and Barafu so summit morning starts with a shorter approach day behind you. Among "
                f"{soft('Kilimanjaro climb itineraries')}, this is the southern camping sweet spot for many private groups.</p>"
                f"<p>The {soft('Machame route')} still uses Lava Tower for climb-high sleep-low, tents every night, and a "
                f"midnight departure for Stella Point and {soft('Uhuru Peak')}. It suits hikers who want scenery and a "
                f"sensible buffer without committing to eight or nine days.</p>"
                f"<p>From <strong>$1,786</strong>. Good dry-season windows are often discussed as the "
                f"{soft('best time to climb Kilimanjaro')} — we confirm crew, park fees, and your Moshi hotel nights when you enquire.</p>"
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
            ],
            "who": (
                f"<p>Ideal for travellers comparing {soft('Kilimanjaro climb itineraries')} who want Machame scenery with a "
                f"smarter pre-summit split than six days. Couples and private groups who can spare the seventh night "
                f"usually prefer this balance of views and recovery.</p>"
                f"<p>Choose Lemosho if you want a quieter western start; choose Northern Circuit if you can give nine days. "
                f"Choose six-day Machame only if the calendar truly cannot stretch.</p>"
            ),
            "altitude": (
                f"<p>Lava Tower plus separate Karanga and Barafu nights form a stronger acclimatisation ladder than the "
                f"six-day whiskey plan. Many operators treat seven-day Machame as a reliable mid-length southern answer.</p>"
                f"<p>Altitude still dominates summit night. The extra camp does not remove risk; it improves the odds that "
                f"you arrive at Barafu with something left for Stella Point and Uhuru Peak.</p>"
            ),
            "weather": (
                f"<p>Ask about the {soft('best time to climb Kilimanjaro')} for southern-slope conditions matching your flights. "
                f"Dry seasons remain the default recommendation; wetter months need stricter waterproof discipline.</p>"
                f"<p>Expect warm humid forest, cool Shira nights, and freezing Barafu mornings in the same week. Pack for "
                f"all three, not for the Moshi hotel garden.</p>"
            ),
            "packing": (
                f"<p>Fitness: back-to-back hikes, some elevation, and practice walking slowly on purpose. “Pole pole” is a "
                f"skill, not only a slogan — train your patience as well as your quads.</p>"
                f"<p>Gear: full camping layering system, quality sleeping bag, gaiters optional, sun protection for alpine "
                f"desert glare, and a daypack that sits stably when you scramble the Barranco Wall. Label dry bags for "
                f"summit clothes vs camp clothes so midnight packing is automatic.</p>"
            ),
        },
        "7-days-lemosho-route": {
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
            ],
            "who": (
                f"<p>Book seven-day Lemosho if you want western forest and Shira scenery, solid "
                f"{soft('acclimatization on Kilimanjaro')}, and a complete camping summit without the eighth night. It is a "
                f"strong default for many private groups comparing western {soft('Kilimanjaro trek packages')}.</p>"
                f"<p>Step up to eight days if summit odds are your absolute priority and the calendar allows. Choose "
                f"Machame if you specifically want the whiskey-trail southern start instead of Londorossi.</p>"
            ),
            "altitude": (
                f"<p>Western access plus Lava Tower and split Karanga/Barafu nights give a reputable acclimatisation shape. "
                f"The long day into Shira 2 is the main seven-day compromise versus eight-day Shira staging.</p>"
                f"<p>Listen to your body after that long heath day. Guides would rather slow tomorrow than push through "
                f"ignored warning signs on the way to Barafu.</p>"
            ),
            "weather": (
                f"<p>Shira Plateau can be brilliantly clear or socked in within the same afternoon. Wind is common; warm "
                f"camp clothes matter as much as summit down jackets.</p>"
                f"<p>Dry-season bookings remain popular for photography and trail comfort. Wet months are workable with "
                f"strict rain layers and patience around cloud photography goals.</p>"
            ),
            "packing": (
                f"<p>Prepare for a long day two: train with six- to eight-hour hikes, not only short gym sessions. Western "
                f"approaches reward endurance as much as steep power.</p>"
                f"<p>Pack camping essentials plus sun protection for open plateau light, and keep a dedicated dry bag for "
                f"summit night clothes. Moshi hire shops can supply bags and poles if you prefer not to fly with bulky kit.</p>"
            ),
        },
        "8-days-lemosho-route": {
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
            ],
            "who": (
                f"<p>Best for travellers who can give the mountain a full week-plus and want a trusted western "
                f"{soft('Lemosho route')} profile. First-time high camps, milestone birthdays, and private groups focused "
                f"on summit probability often land here.</p>"
                f"<p>If nine days are possible and you want northern-flank solitude, compare the Northern Circuit. If "
                f"budget and time are tighter, seven-day Lemosho remains a strong sibling plan.</p>"
            ),
            "altitude": (
                f"<p>Separate Shira nights plus Lava Tower and unhurried southern camps are why this itinerary is widely "
                f"recommended for {soft('acclimatization on Kilimanjaro')}. Height gain is staged rather than stacked.</p>"
                f"<p>You still summit at 5,895 m after a night departure. Treat medical screening, insurance, and honest "
                f"symptom reporting as part of the package — not optional paperwork.</p>"
            ),
            "weather": (
                f"<p>Plateau wind, forest moisture, and summit cold all appear across eight days. Dry-season clarity helps "
                f"photography; any month can deliver a white-out hour on Shira.</p>"
                f"<p>Build contingency into flights: a buffer day in Moshi after the trek softens weather delays or simple "
                f"exhaustion.</p>"
            ),
            "packing": (
                f"<p>Train across multiple weekends, not a single long hike. Eight days reward consistency: sleep, food "
                f"routine, and back-to-back walking fitness.</p>"
                f"<p>Bring redundant warm gloves and spare headlamp batteries. Longer trips mean more nights for kit to "
                f"get damp — dry bags and a small tent towel help morale as much as comfort.</p>"
            ),
        },
        "7-days-rongai-route": {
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
            ],
            "who": (
                f"<p>Pick Rongai if you want a drier northern feel, Mawenzi views, and a Gilman’s Point summit line among "
                f"{soft('Kilimanjaro route')} options. It suits travellers who prefer fewer early crowds than Machame’s "
                f"popular southern gate.</p>"
                f"<p>If Barranco Wall and Stella Point are must-see goals, choose Machame or Lemosho instead. Rongai is a "
                f"different classic, not a lesser copy of the whiskey trail.</p>"
            ),
            "altitude": (
                f"<p>Seven days with Mawenzi Tarn staging give a thoughtful northern ladder before Kibo. Saddle crossing "
                f"days are high and exposed — treat them as altitude work, not only scenery.</p>"
                f"<p>Summit night via Gilman’s Point still reaches 5,895 m. The quieter approach does not reduce the need "
                f"for slow pacing and clear communication with guides.</p>"
            ),
            "weather": (
                f"<p>Northern flanks are often described as drier, yet cloud and wind still define high camps. Ask our "
                f"agent about the {soft('best time to climb Kilimanjaro')} for your dates rather than assuming any month is empty of weather risk.</p>"
                f"<p>Open moorland means less tree shelter — windproof layers earn their weight from day two onward.</p>"
            ),
            "packing": (
                f"<p>Train for steady incline days and one very long summit-plus-descent effort. Include sun management "
                f"practice: hat, sunglasses, SPF — northern open slopes are bright.</p>"
                f"<p>Pack camping-warm sleep kit, gaiters optional for dust/scree, and a daypack with easy-access gloves. "
                f"Because descent exits via Marangu, keep certificate-day clothes and tip envelopes ready before Horombo’s final morning.</p>"
            ),
        },
        "2-days-marangu-hike": {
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
            ],
            "who": (
                f"<p>Book this {soft('Marangu hike')} if you have only a short Moshi window, are travelling with mixed fitness "
                f"levels, or want a hut overnight without a summit push. It also suits travellers testing boots and "
                f"altitude comfort before committing to longer {soft('Kilimanjaro trek packages')}.</p>"
                f"<p>It is not a summit package. If Uhuru Peak is mandatory on this trip, choose a five- to nine-day "
                f"itinerary instead of stretching expectations on a two-day forest-and-moorland walk.</p>"
            ),
            "altitude": (
                f"<p>Mandara sits near 2,700 m — enough for some people to notice lighter breath, not enough to mimic "
                f"summit-night stress. Move steadily and hydrate; treat mild symptoms seriously even on a short trek.</p>"
                f"<p>Day-two viewpoint walking enters higher moorland briefly. Turn around times matter: guides will "
                f"protect the descent so you exit the gate in good light and good condition.</p>"
            ),
            "weather": (
                f"<p>Forest days can be warm, humid, and muddy after rain. Carry a light shell even when the gate feels "
                f"hot. Moorland viewpoints may sit in cloud — views are a bonus, not a guarantee.</p>"
                f"<p>Short trips still benefit from clearer seasonal windows, but this hike runs year-round with "
                f"appropriate clothing. Ask WhatsApp for weekend or midweek private timing.</p>"
            ),
            "packing": (
                f"<p>Daypack, broken-in shoes or light boots, rain layer, warm fleece for the hut night, headlamp, water "
                f"bottles, and snacks. You do not need a full summit down suit for this itinerary.</p>"
                f"<p>If you are using the hike as gear rehearsal, bring the boots and pack you plan to use on a later "
                f"summit attempt — better to learn hotspots now than on the way to Kibo.</p>"
            ),
        },
        "9-days-northern-circuit": {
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
            ],
            "who": (
                f"<p>Choose the {soft('Northern Circuit')} when your calendar and budget allow the longest common camping "
                f"loop and you value gradual height gain plus quieter northern camps. Ideal for travellers who treat "
                f"summit probability and scenery as equal priorities.</p>"
                f"<p>If you cannot spare nine days, eight-day Lemosho is the usual shorter cousin. Do not compress this "
                f"circuit’s spirit into a rushed week — that is a different product entirely.</p>"
            ),
            "altitude": (
                f"<p>More nights at progressive elevations make this one of the strongest itineraries for "
                f"{soft('acclimatization on Kilimanjaro')}. Western start, northern wrap, then a high pre-summit camp "
                f"spread the stress across the week.</p>"
                f"<p>Summit day remains extreme in duration. Extra acclimatisation improves readiness; it does not shrink "
                f"the vertical or the cold. Insurance and medical readiness still apply.</p>"
            ),
            "weather": (
                f"<p>Nine days expose you to forest moisture, plateau wind, northern remoteness, and summit cold. Pack "
                f"for variety rather than a single climate fantasy.</p>"
                f"<p>Dry-season clarity helps the long photographic circuit; wetter periods need patience and waterproof "
                f"discipline. Build a Moshi buffer day after the trek when flights are fixed.</p>"
            ),
            "packing": (
                f"<p>Train for consecutive hiking days across two weekends minimum. Long circuits reward durable habits: "
                f"foot care, sleep routine, and packing discipline every morning.</p>"
                f"<p>Bring reliable camping sleep kit, redundant warm gloves, blister supplies for many days, and organised "
                f"dry bags. Label summit clothing early in the trek so School Hut night is calm. Soft duffels must respect "
                f"porter weight limits — ask our agent for the current guidance when you enquire.</p>"
            ),
        },
    }


SECTION_ORDER = (
    ("who", "Who should book this package", "who-heading"),
    ("altitude", "Altitude and acclimatisation", "altitude-heading"),
    ("weather", "Weather and season tips", "weather-heading"),
    ("packing", "Fitness, gear and packing cues", "packing-heading"),
)
