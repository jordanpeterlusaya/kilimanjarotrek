"""Route-specific prep sections for package detail pages.

Seven advisory blocks per package (original English tourism copy):
prepare, challenges, altitude (AMS), journey, family, lodging, gear.
Facts follow widely published Kilimanjaro / TANAPA geometry only.
AMS notes are factual tourism guidance, not personal medical advice.
"""

from __future__ import annotations


# Story order intentionally differs from Uprise detail pages
# (which run overview → numbered itinerary → includes → sidebar book).
SECTION_ORDER = (
    ("journey", "From airport road to the mountain", "journey-heading"),
    ("challenges", "What this trail asks of you", "challenges-heading"),
    ("altitude", "Altitude sickness on this climb", "altitude-heading"),
    ("prepare", "Before you lace up in Moshi", "prepare-heading"),
    ("family", "Travelling with family or friends", "family-heading"),
    ("lodging", "Where you sleep each night", "lodging-heading"),
    ("gear", "Clothes and gear that earn their space", "gear-heading"),
)


def _checklist(*items: str) -> str:
    lis = "".join(f"<li>{item}</li>" for item in items)
    return f"<ul class=\"pkg-checklist\">{lis}</ul>"


def build_prep(soft):
    """Return slug → six prep HTML strings using soft-link helper."""

    return {
        "5-days-marangu-route": {
            "prepare": (
                f"<p>Confirm a Tanzania visa plan, travel insurance that covers trekking to 6,000 m, and flights that land you in Moshi with at least one recovery night before Marangu Gate. "
                f"Break in boots on hills at home, practice walking slowly with a daypack, and share any altitude history with your doctor before you "
                f"{soft('climb Kilimanjaro')}.</p>"
                f"<p>Pack for hut lodging rather than tents: a warm sleeping bag still matters at Kibo, and a dry change of clothes for the Moshi hotel return. "
                f"Agree tip budgets and private-group size early when you compare {soft('Kilimanjaro trek packages')}.</p>"
            ),
            "challenges": (
                f"<p>Five mountain days leave little buffer if altitude hits hard above Horombo. The saddle day into Kibo is dry, bright and windy, then summit night adds steep scree, cold and fatigue on the "
                f"{soft('Marangu route')} line via Gilman’s Point to {soft('Uhuru Peak')}.</p>"
                f"<p>Hut dorms mean shared sleeping space and earlier nights. The day-five descent is long on tired knees — poles and short steps matter as much as the midnight push.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Acute mountain sickness (AMS) can appear once you sleep above roughly 2,500–3,000 m. Common early signs include headache, nausea or vomiting, unusual fatigue, dizziness, loss of appetite and restless sleep. "
                f"Severe warning signs — confusion, inability to walk a straight line, extreme breathlessness at rest, or a wet cough with frothy sputum — can point toward high-altitude cerebral or pulmonary edema and need immediate action.</p>"
                f"<p><strong>Prevention.</strong> Walk <em>pole pole</em>, drink steadily, eat even when appetite dips, and rest at Horombo without racing the hut schedule. Fitness helps stamina; it does not immunise you against AMS. Ask your own doctor before travel about preventive medication such as acetazolamide — guides cannot prescribe for you. "
                f"Pulse-oximeter checks on this {soft('Marangu route')} package are monitoring tools, not a guarantee.</p>"
                f"<p><strong>When to descend.</strong> Tell your guide at the first persistent headache or nausea. Mild AMS may improve with rest, fluids and a slower pace; worsening symptoms, neurological changes or breathing distress mean turn around and go down — often toward Horombo or Marangu Gate — even if {soft('Uhuru Peak')} is close. Summit photographs never outrank safe descent.</p>"
                f"<p><strong>On this five-day plan.</strong> There is no dedicated Horombo rest night, so height gain to Kibo is compressed. Many climbers who want more buffer "
                f"{soft('compare Kilimanjaro trek packages')} with six hut days before committing to this shorter summit attempt.</p>"
            ),
            "journey": (
                f"<p>Most travellers from Europe and other international hubs fly into Kilimanjaro International Airport (JRO) near Kilimanjaro’s southern flank. "
                f"Dar es Salaam (DAR) works as an alternate hub with a connecting flight to JRO or a long road transfer north. After immigration and a Moshi hotel night, your crew briefs and checks kit.</p>"
                f"<p>Transfer to Marangu Gate for park registration, then walk the hut trail Mandara → Horombo → Kibo. The night ascent aims for Gilman’s Point and "
                f"{soft('Uhuru Peak')} (5,895 m). Descend via Kibo to Horombo, finish through forest to Marangu Gate for certificates, then return to Moshi — ready to "
                f"{soft('book a Kilimanjaro climb')} follow-on safari or fly home from JRO.</p>"
            ),
            "family": (
                f"<p>Hut nights and a clear trail suit multi-generational groups who prefer indoor lodging over camping — provided every summiting climber meets fitness needs and park age rules. "
                f"TANAPA materials state children under 10 may not go above about 3,700&nbsp;m, so a full Uhuru Peak attempt is for ages 10 and up who are fit and well prepared. Younger children can still enjoy lower forest walks while adults climb; confirm age plans with our agent.</p>"
                f"<p>Private departures help families keep one pace. Share medical notes and pacing preferences when you message our agent so the Moshi crew can plan rest stops honestly.</p>"
            ),
            "lodging": (
                f"<p>Marangu is the park’s hut route: Mandara, Horombo and Kibo offer dorm-style rooms with mattresses (bring your sleeping bag). Solar lighting and shared dining spaces vary by hut; expect simple, busy lodges rather than private chalets.</p>"
                f"<p>Moshi hotel nights before and after the climb (twin share in the from-price) give hot showers and a soft bed. There are no tents on this itinerary — porters still move group kit between huts.</p>"
            ),
            "gear": (
                f"<p>Tailor kit to rainforest humidity, hut nights and a cold Gilman’s summit push:</p>"
                + _checklist(
                    "Broken-in waterproof trekking boots and spare socks",
                    "Moisture-wicking base layers; insulating mid-layers; down or synthetic warm jacket",
                    "Waterproof shell jacket and trousers",
                    "Warm hat, buff, liner gloves and insulated gloves",
                    "Four-season sleeping bag (hut mattresses provided; bag still essential at Kibo)",
                    "Headlamp with spare batteries for summit night",
                    "Trekking poles, 2–3 L water capacity, personal snacks",
                    "Sunglasses, high-SPF sunscreen, lip balm, blister kit",
                    "Daypack (~25–35 L); soft duffel within porter weight limits",
                    "Light sandals and dry clothes for Moshi after the gate",
                )
            ),
        },
        "6-days-marangu-route": {
            "prepare": (
                f"<p>Use the sixth day as intentional recovery planning: schedule flights so you arrive via JRO (or DAR + connection) with a Moshi buffer night, then treat the Horombo rest day as part of "
                f"{soft('acclimatization on Kilimanjaro')}, not a free sightseeing afternoon only.</p>"
                f"<p>Confirm hut packing (sleeping bag, earplugs for dorms) and a slow training plan of back-to-back walks. Message our agent about the "
                f"{soft('best time to climb Kilimanjaro')} for your group size before deposits.</p>"
            ),
            "challenges": (
                f"<p>Even with a Horombo buffer, the alpine saddle and midnight scree remain demanding. Shared hut space, early wake-ups and a long final descent still tax knees and sleep.</p>"
                f"<p>Appetite often dips above 3,700 m — eating and drinking on purpose is part of completing the "
                f"{soft('6-day Marangu Route')} to {soft('Uhuru Peak')}.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> AMS often shows as headache plus nausea, light-headedness, poor sleep or sudden loss of appetite after Horombo or on the saddle toward Kibo. "
                f"Treat new confusion, ataxia (wobbly walking), severe breathlessness at rest or a productive frothy cough as emergencies — those patterns can signal HACE or HAPE.</p>"
                f"<p><strong>Prevention.</strong> Use the Horombo rest day for a short “climb high, sleep low” stroll, then return to the hut — not a forced march. Keep hydrated, salt food lightly if you sweat, and maintain "
                f"{soft('acclimatization on Kilimanjaro')} habits every afternoon. Discuss any altitude drugs with your clinician before you fly; never share leftover tablets on the trail.</p>"
                f"<p><strong>When to descend.</strong> Report symptoms early. Guides may hold you at Horombo, skip the summit push, or evacuate down the hut trail if signs worsen. Agree before the climb that turning back is success when health requires it — reaching "
                f"{soft('Uhuru Peak')} is optional; descending safely is not.</p>"
                f"<p><strong>On this six-day hut plan.</strong> The extra Horombo night is the main AMS buffer versus five days. Still respect midnight cold and scree stress on the "
                f"{soft('6-day Marangu Route')} — rest days reduce risk; they do not erase it.</p>"
            ),
            "journey": (
                f"<p>Fly internationally into JRO whenever possible; DAR is a backup with onward flight or road time. Meet your transfer, settle in Moshi, and complete briefing and gear hire the day before the gate.</p>"
                f"<p>Drive to Marangu Gate, climb Mandara → Horombo (two nights with an acclimatisation walk), continue to Kibo, then the night push via Gilman’s to "
                f"{soft('Uhuru Peak')}. Descend to Horombo, exit Marangu Gate with certificates, and transfer to Moshi for showers before your JRO departure or onward Tanzania plans when you "
                f"{soft('book a Kilimanjaro climb')}.</p>"
            ),
            "family": (
                f"<p>The extra Horombo night makes this friendlier than five days for mixed-fitness adult groups who still want hut lodging. Keep private pacing so faster walkers do not pull relatives into a summit they are not ready for.</p>"
                f"<p>Grandparents and first-time high-altitude travellers often prefer six days when the calendar allows. Non-climbing family can base in Moshi while climbers are on the mountain.</p>"
            ),
            "lodging": (
                f"<p>Same Mandara–Horombo–Kibo hut chain as the five-day plan, with two nights at Horombo. Dorm bunks, shared wash areas and simple dining rooms are the norm — bring a silk or fleece liner if you like a personal sleep layer.</p>"
                f"<p>Moshi hotels bookend the trek. No camping tents; crews still move bags between huts under park porter rules.</p>"
            ),
            "gear": (
                f"<p>Checklist for the hut route with a rest night — same cold summit kit, slightly more spare socks for six days:</p>"
                + _checklist(
                    "Waterproof boots broken in on consecutive training days",
                    "Layering system from forest humidity to sub-zero summit night",
                    "Waterproof shell set; warm insulated jacket",
                    "Hat, buff, dual glove system",
                    "Cold-rated sleeping bag for hut nights at Horombo and Kibo",
                    "Headlamp + spare batteries; trekking poles",
                    "2–3 L hydration, electrolytes, high-energy snacks",
                    "Sun protection for the saddle; blister and personal meds kit",
                    "Daypack and soft duffel within stated porter limits",
                    "Moshi recovery clothes and sandals for gate exit",
                )
            ),
        },
        "6-days-machame-route": {
            "prepare": (
                f"<p>Train on consecutive hill days with a loaded daypack and practice using poles on descents — the "
                f"{soft('Machame route')} camps and Barranco Wall reward stable footing. Confirm JRO arrival with a Moshi night before Machame Gate.</p>"
                f"<p>Arrange camping sleep kit (bag rated for freezing nights), gaiters optional for dust, and tip envelopes for a full camping crew when you review "
                f"{soft('Kilimanjaro camping itinerary')} options.</p>"
            ),
            "challenges": (
                f"<p>Six days compress the southern circuit: Lava Tower acclimatisation helps, yet Karanga and Barafu often share a long push before summit night. Barranco Wall is a scramble with exposure — hands on rock, not technical climbing, but focus is required.</p>"
                f"<p>Summit night from Barafu to Stella Point and {soft('Uhuru Peak')} is cold and steep; the same day continues down to Mweka Camp. Muddy forest on entry and exit can soak boots if shells stay in the bag.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Watch for headache, nausea, unusual tiredness, dizziness or appetite loss after Shira or Barranco nights — classic AMS patterns on the southern circuit. "
                f"Worsening balance, confusion, resting breathlessness or a wet cough require urgent descent planning for possible HACE or HAPE.</p>"
                f"<p><strong>Prevention.</strong> Honour the Lava Tower “climb high, sleep low” day even when legs feel strong. Sip water hourly, keep eating, and sleep when the mess tent closes. "
                f"Review {soft('acclimatization on Kilimanjaro')} pacing before this camping week, and ask your doctor — not WhatsApp strangers — about preventive medication.</p>"
                f"<p><strong>When to descend.</strong> Speak up early; guides may drop you to a lower camp on the Mweka or southern line rather than push Barafu or the midnight start. "
                f"Refusing {soft('Uhuru Peak')} because AMS is escalating is the correct call.</p>"
                f"<p><strong>On this six-day Machame plan.</strong> Combining Karanga and Barafu shortens recovery before summit night. Climbers who want more buffer often "
                f"{soft('compare Kilimanjaro trek packages')} on the seven-day Machame cousin.</p>"
            ),
            "journey": (
                f"<p>Arrive from Europe or other hubs into JRO (preferred) or via DAR with a connection. Transfer to Moshi for briefing, then drive through Machame village to Machame Gate for registration.</p>"
                f"<p>Camp Machame → Shira → Barranco (via Lava Tower) → Karanga/Barafu staging → midnight ascent to Stella Point and "
                f"{soft('Uhuru Peak')}. Descend to Mweka Camp, exit Mweka Gate for certificates, and return to Moshi before flying out of JRO. Compare dates among "
                f"{soft('Kilimanjaro trek packages')} if you can add a seventh night.</p>"
            ),
            "family": (
                f"<p>Camping suits adventurous adult groups comfortable sharing mess tents and early starts. Families with mixed fitness often do better on seven-day Machame so Karanga and Barafu split cleanly.</p>"
                f"<p>Private groups can match pace on the Wall and summit night. Keep one medical summary for the guide team and agree a turnaround plan before you leave Moshi.</p>"
            ),
            "lodging": (
                f"<p>Mountain nights are in crew-pitched tents at designated camps (Machame, Shira, Barranco, Karanga/Barafu, Mweka) with sleeping mattresses provided on camping packages. Mess tents handle meals; expect cold mornings at Barafu.</p>"
                f"<p>Moshi hotel nights before and after frame the trek. There are no park huts on this itinerary — weatherproof personal sleep kit is essential.</p>"
            ),
            "gear": (
                f"<p>Camping-focused checklist for the Machame trail:</p>"
                + _checklist(
                    "Sturdy waterproof boots with good tread for mud and scree",
                    "Full layering system including warm summit jacket",
                    "Rain shell jacket and trousers for forest days",
                    "Four-season sleeping bag; sleeping mattress is usually supplied",
                    "Warm hat, gloves (liner + insulated), buff",
                    "Headlamp, trekking poles, gaiters optional",
                    "Sunglasses and sunscreen for alpine desert glare",
                    "Daypack with rain cover; soft duffel for porters",
                    "2–3 L water capacity; snacks and personal meds",
                    "Dry camp clothes separated from summit layers in labelled dry bags",
                )
            ),
        },
        "6-days-umbwe-route": {
            "prepare": (
                f"<p>Only choose Umbwe if your recent hiking includes steep, sustained climbs. Train ankles, grip strength for forest roots, and downhill control — then confirm a Moshi buffer after JRO before Umbwe Gate.</p>"
                f"<p>Brief your agent on prior altitude experience when you {soft('book a Kilimanjaro climb')}; this "
                f"{soft('Umbwe route')} week is a demanding {soft('Kilimanjaro trek package')} for strong hikers, not a casual first high-altitude holiday.</p>"
            ),
            "challenges": (
                f"<p>The opening ridge between the Umbwe and Lonzo drainages is steep and direct with less gentle warm-up than Machame. You join the southern circuit at Barranco, then face the Wall, alpine desert and a long summit-plus-descent day.</p>"
                f"<p>Six days leave limited recovery if the first two days empty your legs. Turnaround discipline with guides matters as much as fitness on the way to "
                f"{soft('Uhuru Peak')}.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> AMS still presents as headache, nausea, fatigue, dizziness or insomnia once camps climb past roughly 3,000 m — even for strong hikers. "
                f"Neurological changes, inability to walk heel-to-toe, resting dyspnea or pink frothy sputum are red flags for HACE/HAPE and demand immediate descent.</p>"
                f"<p><strong>Prevention.</strong> Do not treat steep fitness as altitude immunity. Keep a slow ridge pace, hydrate, and rest fully at Barranco before the Wall. "
                f"Share prior altitude history when you {soft('book a Kilimanjaro climb')} so the crew can plan honest check-ins.</p>"
                f"<p><strong>When to descend.</strong> On Umbwe, going down may mean reversing toward lower camps or exiting via the southern/Mweka system once you join that circuit. "
                f"Agree in Moshi that guides can cancel the summit push without argument if AMS escalates.</p>"
                f"<p><strong>On this six-day Umbwe plan.</strong> The direct start gives less gentle staging than Machame or Lemosho. First-time high-altitude travellers usually do better choosing a longer "
                f"{soft('Kilimanjaro trek package')} with more nights before Barafu.</p>"
            ),
            "journey": (
                f"<p>International arrivals usually land at JRO; DAR remains a secondary gateway with onward travel to Moshi. After hotel rest and briefing, transfer to Umbwe Gate for registration.</p>"
                f"<p>Climb Umbwe Cave Camp → Barranco → Karanga → Barafu, summit via Stella Point to "
                f"{soft('Uhuru Peak')}, descend to Mweka Camp, exit Mweka Gate, and return to Moshi for your flight home from JRO or a safari extension.</p>"
            ),
            "family": (
                f"<p>Umbwe is a poor fit for mixed-ability family trips or first-time altitude travellers. Keep it for cohesive private groups of strong hikers who accept a steeper southern start.</p>"
                f"<p>If relatives want shared Kilimanjaro time with gentler staging, point them to seven-day Machame or eight-day Lemosho instead.</p>"
            ),
            "lodging": (
                f"<p>Full camping: tents at Umbwe, Barranco, Karanga, Barafu and Mweka with crew mess facilities. Nights feel exposed on the ridge and cold at Barafu — quality sleep kit is non-negotiable.</p>"
                f"<p>Moshi hotels cover pre- and post-trek nights. No hut alternative on this line.</p>"
            ),
            "gear": (
                f"<p>Err toward experienced-hiker camping kit:</p>"
                + _checklist(
                    "Aggressive-tread boots with proven break-in on steep trails",
                    "Durable rain shell and quick-dry trekking trousers",
                    "Warm insulated jacket rated for summit cold",
                    "Cold-weather sleeping bag; expect freezing Barafu nights",
                    "Gloves, hat, buff; spare warm layer for camp",
                    "Headlamp, poles, blister care for steep forest days",
                    "Sun protection for alpine sections after Barranco",
                    "Stable daypack for Barranco Wall hands-on sections",
                    "Hydration 2–3 L; electrolytes; personal meds",
                    "Dry bags separating wet forest kit from summit clothes",
                )
            ),
        },
        "7-days-machame-route": {
            "prepare": (
                f"<p>Plan JRO arrival (or DAR connection) with a Moshi night, then treat the split Karanga and Barafu days as recovery you already paid for — do not fill them with unnecessary side strain. "
                f"Train “pole pole” pacing on hills when you compare {soft('Kilimanjaro climb itineraries')}.</p>"
                f"<p>Confirm camping hire lists, tip pools and private dates for the {soft('Machame route')} before park fees lock.</p>"
            ),
            "challenges": (
                f"<p>Forest mud, Barranco Wall focus, alpine sun and a freezing summit night still apply. Seven days improve readiness; they do not shorten the vertical to "
                f"{soft('Uhuru Peak')} or the long Mweka descent.</p>"
                f"<p>Ask about the {soft('best time to climb Kilimanjaro')} for southern-slope storms versus clearer dry-season windows matching your flights.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Expect AMS screening after Shira and Barranco: headache, nausea, dizziness, heavy fatigue or lost appetite are the usual early cluster. "
                f"Confusion, ataxia, severe resting breathlessness or a wet cough can mark HACE or HAPE — medical emergencies that override itinerary pride.</p>"
                f"<p><strong>Prevention.</strong> Split Karanga and Barafu so sleep comes before the midnight push. Keep {soft('acclimatization on Kilimanjaro')} habits — fluids, food, early nights — and walk "
                f"<em>pole pole</em> on the Lava Tower day. Personal altitude medication belongs in a pre-trip doctor conversation, not trail improvisation.</p>"
                f"<p><strong>When to descend.</strong> Tell the lead guide at the first stubborn symptom. Teams may hold a lower camp, skip summit night, or evacuate toward Mweka Gate. "
                f"Turning back from Barafu still ends a serious {soft('Machame route')} trek safely.</p>"
                f"<p><strong>On this seven-day Machame plan.</strong> Extra staging versus six days is the AMS advantage. Use it — do not “make up time” on rest afternoons before "
                f"{soft('Uhuru Peak')}.</p>"
            ),
            "journey": (
                f"<p>Fly into JRO from European or other international hubs when you can; use DAR only with a clear onward plan to northern Tanzania. Moshi briefing precedes the Machame Gate drive.</p>"
                f"<p>Camp Machame → Shira → Barranco via Lava Tower → Karanga → Barafu as separate nights, then summit via Stella Point to "
                f"{soft('Uhuru Peak')}. Descend to Mweka Camp, exit Mweka Gate with certificates, and transfer to Moshi for your JRO departure.</p>"
            ),
            "family": (
                f"<p>Seven-day Machame is a strong private-group choice for couples and friends who want southern scenery with a saner pre-summit split than six days. Align wake-up and Wall pacing so nobody feels rushed.</p>"
                f"<p>Families with a wide fitness spread should still screen every adult honestly; Moshi companions can wait off-mountain.</p>"
            ),
            "lodging": (
                f"<p>Camping throughout: Machame, Shira, Barranco, Karanga, Barafu and Mweka. Separate Karanga and Barafu nights mean one quieter high camp before summit departure.</p>"
                f"<p>Moshi hotel bookends included in typical from-pricing (twin share). Mattress supplied; bring your bag and liner preferences.</p>"
            ),
            "gear": (
                f"<p>Seven-day southern camping checklist:</p>"
                + _checklist(
                    "Waterproof boots and spare socks for a full week",
                    "Base, mid and insulated layers plus rain shell set",
                    "Summit-ready warm jacket, hat and dual gloves",
                    "Four-season sleeping bag for tent nights",
                    "Headlamp, poles, optional gaiters",
                    "Sun hat and glacier glasses for Shira and Barafu",
                    "Daypack with rain cover; porter duffel within limits",
                    "2–3 L water; snacks; blister and personal meds",
                    "Dry bags labelling summit vs camp clothing",
                    "Moshi clothes and flip-flops for post-gate comfort",
                )
            ),
        },
        "7-days-lemosho-route": {
            "prepare": (
                f"<p>Budget a longer Londorossi transfer day: fly JRO, rest in Moshi, then expect an early road start west. Train for a long heath day onto Shira as well as Barranco Wall skills.</p>"
                f"<p>Study {soft('acclimatization on Kilimanjaro')} habits — eat, drink, sleep routines — before this "
                f"{soft('Lemosho route')} week among other {soft('Kilimanjaro trek packages')}.</p>"
            ),
            "challenges": (
                f"<p>Western access means more vehicle time before boots hit trail. Mti Mkubwa to Shira can be a long scenic day; later you share southern circuit challenges — Wall, alpine desert, summit night to "
                f"{soft('Uhuru Peak')} via Stella Point.</p>"
                f"<p>Wildlife awareness applies in lower forest; walk with the group and follow guide instructions at dusk and dawn.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> AMS commonly appears as headache with nausea, unusual fatigue, dizziness, poor sleep or appetite loss once you camp on Shira or after the Lava Tower day. "
                f"Severe signs — mental confusion, inability to walk straight, gasping at rest, or frothy cough — can indicate HACE or HAPE and require immediate descent.</p>"
                f"<p><strong>Prevention.</strong> Treat the western approach as gradual height practice: slow forest and plateau days, deliberate hydration, and full rest after Lava Tower’s climb-high profile. "
                f"Study {soft('acclimatization on Kilimanjaro')} routines before this {soft('Lemosho route')} week, and speak with your clinician about prevention drugs if appropriate.</p>"
                f"<p><strong>When to descend.</strong> Flag symptoms early so guides can hold Barranco/Karanga, cancel the Barafu midnight start, or move you toward Mweka Gate. "
                f"Skipping {soft('Uhuru Peak')} to protect your health is part of a successful trek.</p>"
                f"<p><strong>On this seven-day Lemosho plan.</strong> Western quiet trails help, but one fewer Shira night than the eight-day version means less buffer. Travellers wanting maximum staging often "
                f"{soft('compare Kilimanjaro trek packages')} on the longer Lemosho itinerary.</p>"
            ),
            "journey": (
                f"<p>International flights into JRO serve Moshi best; DAR travellers connect by air or accept a long transfer. After Moshi briefing, drive to Londorossi Gate, then short 4WD toward the Lemosho start.</p>"
                f"<p>Camp Mti Mkubwa → Shira → Barranco via Lava Tower → Karanga → Barafu → summit "
                f"{soft('Uhuru Peak')} → Mweka Camp → Mweka Gate exit, certificates, Moshi hotel, then JRO homebound.</p>"
            ),
            "family": (
                f"<p>Seven-day Lemosho suits adult groups who want a quieter western start without committing to eight or nine days. Keep private departures if ages and paces differ.</p>"
                f"<p>First-time altitude travellers often prefer the eight-day Lemosho cousin when holidays allow — discuss honestly before you pay deposits.</p>"
            ),
            "lodging": (
                f"<p>Camping on western and southern camps (Mti Mkubwa, Shira, Barranco, Karanga, Barafu, Mweka). Plateau nights can be windy; Barafu is cold and purposeful before summit.</p>"
                f"<p>Moshi hotels before/after. No huts on Lemosho — full tent rhythm with mess dining.</p>"
            ),
            "gear": (
                f"<p>Western-approach camping checklist:</p>"
                + _checklist(
                    "Broken-in boots for forest and rocky plateau",
                    "Full layering and waterproof shell system",
                    "Warm sleeping bag for windy Shira and cold Barafu",
                    "Insulated jacket, hat, gloves, buff",
                    "Headlamp and trekking poles",
                    "Sun protection for open plateau light",
                    "Daypack; soft duffel respecting porter limits",
                    "2–3 L hydration and trail snacks",
                    "Blister kit and personal medications",
                    "Separate dry bags for wet forest kit and summit layers",
                )
            ),
        },
        "8-days-lemosho-route": {
            "prepare": (
                f"<p>Block nine to ten calendar days including Moshi buffers when you {soft('book a Kilimanjaro climb')}. Use the split Shira nights for true "
                f"{soft('acclimatization on Kilimanjaro')}, not extra mileage for its own sake.</p>"
                f"<p>Confirm long-transfer logistics to Londorossi and camping hire lists early — this "
                f"{soft('Lemosho route')} itinerary is popular in dry-season windows.</p>"
            ),
            "challenges": (
                f"<p>Eight days reduce rush but add consecutive camping discipline: sleep, foot care and appetite management every morning. Summit night and the Mweka descent remain the hardest single day.</p>"
                f"<p>Weather variety across forest, plateau and alpine desert means packing for three climates in one "
                f"{soft('Kilimanjaro itinerary')}.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Track headache, nausea, dizziness, insomnia and appetite drop across Shira 1 and Shira 2 — early AMS often shows on the plateau before Barranco. "
                f"Any confusion, stumbling gait, resting breathlessness or wet cough is an emergency signal for possible HACE/HAPE.</p>"
                f"<p><strong>Prevention.</strong> Use both Shira nights as true recovery, not sightseeing marathons. Keep fluids and calories up, walk slowly to Lava Tower, and sleep lower at Barranco afterward — classic "
                f"{soft('acclimatization on Kilimanjaro')} geometry. Confirm personal meds with your doctor before you {soft('book a Kilimanjaro climb')}.</p>"
                f"<p><strong>When to descend.</strong> Mild AMS may settle with rest and a slower day; progressive symptoms mean abandon the summit plan and move down the southern/Mweka line under guide direction. "
                f"Do not hide symptoms to “keep the group happy.”</p>"
                f"<p><strong>On this eight-day Lemosho plan.</strong> Split Shira nights plus Barranco–Karanga–Barafu spacing give one of the stronger AMS profiles among camping "
                f"{soft('Kilimanjaro itinerary')} options — still respect summit-night cold and fatigue.</p>"
            ),
            "journey": (
                f"<p>Fly into JRO from Europe or intercontinental hubs; DAR is secondary. Moshi rest and briefing precede the Londorossi Gate transfer and Lemosho Glades start.</p>"
                f"<p>Progress Mti Mkubwa → Shira 1 → Shira 2 → Barranco (Lava Tower) → Karanga → Barafu → "
                f"{soft('Uhuru Peak')} via Stella Point → Mweka Camp → Mweka Gate, then Moshi and your JRO departure.</p>"
            ),
            "family": (
                f"<p>One of the better camping choices for adult family groups who can spare the time: gradual height gain and private pacing support shared success goals.</p>"
                f"<p>Still screen fitness per person. Younger teens and elders need individual medical advice; Uhuru Peak is not a casual family stroll.</p>"
            ),
            "lodging": (
                f"<p>Tent camps across Shira’s two nights plus Barranco, Karanga, Barafu and Mweka. Extra Shira night is for settling, not luxury — expect alpine wind and simple mess dining.</p>"
                f"<p>Moshi hotels frame the expedition. Mattress supplied on camping packages; bring a bag rated for cold.</p>"
            ),
            "gear": (
                f"<p>Eight-day Lemosho checklist — pack spares for a longer circuit:</p>"
                + _checklist(
                    "Waterproof boots and generous spare sock supply",
                    "Complete layering system with insulated summit jacket",
                    "Rain shell set; softshell optional for windy plateau",
                    "Cold-rated sleeping bag for multi-night camping",
                    "Hat, dual gloves, buff; spare warm layer",
                    "Headlamp, poles, sun protection",
                    "Daypack and porter duffel within weight rules",
                    "2–3 L water capacity; electrolytes; snacks",
                    "Blister care, tape, personal meds for eight days",
                    "Moshi recovery kit for post-Mweka Gate",
                )
            ),
        },
        "7-days-rongai-route": {
            "prepare": (
                f"<p>Expect a longer approach drive: fly JRO, overnight Moshi, register via Marangu logistics, then continue toward the Nale Moru / Rongai start near the Kenya border. Train for steady moorland miles and a Gilman’s-style summit night.</p>"
                f"<p>Ask our agent about the {soft('best time to climb Kilimanjaro')} on the drier northern flank when you choose this "
                f"{soft('Rongai route')} among other {soft('Kilimanjaro route')} options.</p>"
            ),
            "challenges": (
                f"<p>Northern trails are often quieter and feel drier underfoot, yet Mawenzi Tarn and the saddle to Kibo are high and exposed. Summit night still climbs steep scree toward Gilman’s Point and "
                f"{soft('Uhuru Peak')}.</p>"
                f"<p>Descent finishes the Marangu hut/camp trail to Marangu Gate — a long final day on tired legs after the northern approach.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> AMS signs — headache, nausea, fatigue, dizziness, poor sleep, lost appetite — often appear around Second Cave, Kikelewa or Mawenzi Tarn as northern camps rise. "
                f"Severe neurological or breathing changes can signal HACE or HAPE and require immediate downward movement.</p>"
                f"<p><strong>Prevention.</strong> Keep a patient moorland pace even when the trail feels gentle. Hydrate in the drier northern air, eat through appetite dips, and rest fully before the Kibo saddle. "
                f"Ask your doctor about prevention medication before travel, and treat daily pulse checks as early warning — not proof you are fine.</p>"
                f"<p><strong>When to descend.</strong> Tell guides promptly. Evacuation may reverse toward lower northern camps or continue down the Marangu-side trail toward Horombo and the gate. "
                f"Skipping the Gilman’s push to {soft('Uhuru Peak')} is mandatory if AMS worsens.</p>"
                f"<p><strong>On this seven-day Rongai plan.</strong> Quieter trails do not mean thinner altitude risk. The high Mawenzi–Kibo saddle still demands the same honesty as southern routes when you choose this "
                f"{soft('Rongai route')} among other {soft('Kilimanjaro route')} options.</p>"
            ),
            "journey": (
                f"<p>International arrivals prefer JRO; DAR travellers connect onward to Moshi. After briefing, transfer north for Rongai Gate registration and the walk to Simba Camp.</p>"
                f"<p>Continue Second Cave → Kikelewa → Mawenzi Tarn → Kibo Camp, summit via Gilman’s to "
                f"{soft('Uhuru Peak')}, descend toward Horombo, exit Marangu Gate with certificates, and return to Moshi for JRO flights home.</p>"
            ),
            "family": (
                f"<p>Rongai suits private adult groups who want quieter trails and can handle camping with a Marangu-side exit. Mixed fitness groups should keep a patient pace on the saddle day.</p>"
                f"<p>Not a children’s summit route. Non-climbing relatives can remain in Moshi while climbers circle the north.</p>"
            ),
            "lodging": (
                f"<p>Camping on the northern approach (Simba, Second Cave, Kikelewa, Mawenzi Tarn, Kibo) with descent lodging toward Horombo before the Marangu Gate finish. Tents and mess dining follow camping package norms.</p>"
                f"<p>Moshi hotels before and after. Remote northern camps feel spacious — pack for cold clear nights.</p>"
            ),
            "gear": (
                f"<p>Northern-flank camping checklist:</p>"
                + _checklist(
                    "Broken-in boots for moorland and scree",
                    "Layering system with warm summit jacket",
                    "Waterproof shell (weather still shifts around the massif)",
                    "Cold-rated sleeping bag for high camps",
                    "Hat, gloves, buff; sun protection for open north slopes",
                    "Headlamp and trekking poles",
                    "Daypack and soft duffel within porter limits",
                    "2–3 L hydration; snacks; personal meds",
                    "Blister kit for consecutive camping days",
                    "Dry Moshi clothes for Marangu Gate exit",
                )
            ),
        },
        "2-days-marangu-hike": {
            "prepare": (
                f"<p>This short {soft('Marangu hike')} still needs park-ready boots, a rain layer and a warm fleece for Mandara Hut — plus a Tanzania visa plan and JRO (or DAR connection) timing that lands you in Moshi rested.</p>"
                f"<p>Use it to rehearse packing before longer {soft('Kilimanjaro trek packages')}, or as a rainforest overnight without a summit attempt on this "
                f"{soft('Mount Kilimanjaro trek')} sampler.</p>"
            ),
            "challenges": (
                f"<p>Day two’s rise toward Horombo viewpoints and the return to Marangu Gate can total a long walking day. Forest humidity, muddy sections and hut dorm noise are the main frictions — not extreme altitude of Uhuru Peak.</p>"
                f"<p>Do not treat the hike as training that replaces medical advice for a later summit; it only samples lower mountain rhythm.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Mandara Hut sits near ~2,700 m — mild AMS can still appear as headache, nausea, unusual tiredness or poor sleep even on this short "
                f"{soft('Marangu hike')}. Extreme HACE/HAPE is uncommon at this height on a two-day sampler, but any severe confusion or resting breathlessness still warrants immediate descent and medical care.</p>"
                f"<p><strong>Prevention.</strong> Walk slowly from Marangu Gate, drink regularly, and avoid racing fit friends on day two’s viewpoint rise. This overnight is not a substitute for "
                f"{soft('acclimatization on Kilimanjaro')} on a full summit itinerary.</p>"
                f"<p><strong>When to descend.</strong> If headache or nausea worsens at Mandara, turn around toward Marangu Gate with your guide rather than pushing higher viewpoints. "
                f"Short treks should end early when bodies protest.</p>"
                f"<p><strong>On this two-day plan.</strong> You will not sleep at Kibo or attempt {soft('Uhuru Peak')}. Use the hike to learn your own early altitude signals before booking longer "
                f"{soft('Kilimanjaro trek packages')}.</p>"
            ),
            "journey": (
                f"<p>Fly into JRO from Europe or other hubs (DAR as alternate), transfer to Moshi, brief with your crew, then drive to Marangu Gate for registration.</p>"
                f"<p>Walk to Mandara Hut for the overnight, rise into heath/moorland viewpoints toward Horombo the next day, descend through forest to Marangu Gate for certificates, and return to Moshi — a compact "
                f"{soft('Kilimanjaro day hike')} gateway experience without the midnight summit push.</p>"
            ),
            "family": (
                f"<p>Better suited than summit routes for active families and friends who want shared rainforest time, provided children meet park and operator age guidance for Mandara overnight walks.</p>"
                f"<p>Keep expectations clear: this is not Uhuru Peak. Families chasing the summit should book a longer hut or camping itinerary instead.</p>"
            ),
            "lodging": (
                f"<p>One night in Mandara Hut (dorm-style park hut with mattresses). No tents. Moshi hotel nights typically frame the out-and-back.</p>"
                f"<p>Facilities are simple — bring a sleeping bag or hire in Moshi, plus earplugs if you are a light sleeper.</p>"
            ),
            "gear": (
                f"<p>Light overnight checklist — not a full summit down-suit list:</p>"
                + _checklist(
                    "Broken-in shoes or light trekking boots",
                    "Rain jacket; warm fleece for the hut night",
                    "Base layer and comfortable trekking trousers",
                    "Sleeping bag suitable for Mandara temperatures",
                    "Headlamp, water bottles, snacks",
                    "Daypack; sun hat and sunscreen",
                    "Blister kit and personal medications",
                    "Dry shirt and sandals for Moshi return",
                    "Optional poles for the longer day-two walk",
                    "Camera or phone with spare power bank",
                )
            ),
        },
        "9-days-northern-circuit": {
            "prepare": (
                f"<p>Clear a wide calendar: fly JRO, buffer in Moshi, then commit to Londorossi access and nine mountain days. Train consecutive hiking weekends and foot-care habits before this "
                f"{soft('Northern Circuit')} — the fullest common {soft('Kilimanjaro itinerary')} when time allows.</p>"
                f"<p>Confirm camping logistics, tip budgets for a long crew rotation, and "
                f"{soft('acclimatization on Kilimanjaro')} routines you will actually keep.</p>"
            ),
            "challenges": (
                f"<p>Duration itself is the test: nine days of packing discipline, remote northern camps and a very long summit-plus-descent day from School Hut toward "
                f"{soft('Uhuru Peak')}. Extra acclimatisation improves odds; it does not shrink cold or distance.</p>"
                f"<p>Forest moisture, plateau wind and alpine exposure all appear across the loop — waterproof discipline and sleep routine matter daily.</p>"
            ),
            "altitude": (
                f"<p><strong>Symptoms.</strong> Across nine nights, AMS may appear gradually: headache, nausea, dizziness, fatigue, insomnia or appetite loss at Shira, Moir or Third Cave. "
                f"Late-circuit climbers sometimes ignore early signs — do not. Confusion, ataxia, resting breathlessness or frothy cough can mean HACE/HAPE and need immediate descent.</p>"
                f"<p><strong>Prevention.</strong> The {soft('Northern Circuit')} exists largely for gradual height gain — keep days easy, hydrate in dry alpine air, and protect sleep before School Hut. "
                f"Extra nights improve odds for {soft('acclimatization on Kilimanjaro')}; they never remove summit-night risk. Discuss prevention medication with your own doctor before departure.</p>"
                f"<p><strong>When to descend.</strong> Remote northern camps make honesty critical: report symptoms early so guides can reverse or cut toward lower exits rather than push School Hut. "
                f"A long circuit still ends the right way when you abandon {soft('Uhuru Peak')} for safety.</p>"
                f"<p><strong>On this nine-day plan.</strong> This is among the strongest AMS profiles of common {soft('Kilimanjaro itinerary')} choices. Use the buffer — do not invent extra mileage that undoes the staging.</p>"
            ),
            "journey": (
                f"<p>Arrive internationally at JRO (DAR secondary), transfer to Moshi for rest and briefing, then drive to Londorossi Gate and the Lemosho/western start.</p>"
                f"<p>Camp through Shira, turn onto the northern flanks (Moir, Buffalo/Pofu, Third Cave) to School Hut, summit via the crater rim to "
                f"{soft('Uhuru Peak')}, descend to Mweka Camp, exit Mweka Gate with certificates, and return to Moshi before your JRO flight home.</p>"
            ),
            "family": (
                f"<p>Best for committed adult groups and private parties who value summit probability and scenery equally and can holiday for the full loop. Mixed-ability families usually need honest opt-outs and private pacing.</p>"
                f"<p>If the calendar cannot hold nine days, eight-day Lemosho is the usual shorter cousin rather than compressing this circuit’s spirit into a rushed week.</p>"
            ),
            "lodging": (
                f"<p>Camping across western, northern and southern camps — including quieter northern sites before School Hut. Expect mess tents, mattresses supplied, and cold pre-summit nights.</p>"
                f"<p>Moshi hotels before and after. No hut lodging on the circuit; quality personal sleep kit is essential for the long rotation.</p>"
            ),
            "gear": (
                f"<p>Long-circuit camping checklist:</p>"
                + _checklist(
                    "Durable waterproof boots and abundant spare socks",
                    "Complete layering system with reliable summit insulation",
                    "Rain shell set; wind-aware mid-layers for northern camps",
                    "Cold-rated sleeping bag for many tent nights",
                    "Hat, dual glove system, buff; spare warm layer",
                    "Headlamp with extra batteries for the long summit day",
                    "Trekking poles; sun protection for open northern slopes",
                    "Daypack and soft duffels within porter weight limits",
                    "2–3 L hydration, electrolytes, snacks for nine days",
                    "Blister care, tape, personal meds; Moshi recovery clothes",
                )
            ),
        },
    }
