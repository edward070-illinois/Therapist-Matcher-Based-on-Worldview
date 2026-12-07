"""Hand-authored evaluation queries with expected relevant and negative profiles.

Scope: the religious axis considers Christianity only, across any denomination.
Queries about devotion, church background, denominations, deconstruction, or
leaving church are all Christian-scoped; non-Christian world religions are out
of scope for this prototype. Client concerns are all depression or anxiety.

Structure: 3 short, direct queries for each of the 36 profile cells
(6 religion tiers x 6 politics tiers), for 108 queries total. Profile IDs
reference the sequential renumbering in profiles.py (t001-t180).

Judgment rule for each query:
- "expected_top": the 5 profiles of the cell the query targets.
- "expected_bottom": 2-4 profiles from the diagonally opposite cell(s),
  mismatched on both axes (for nonpolitical cells, loud extremes on the
  politics axis count as mismatches).
- Unlisted profiles are unjudged, not necessarily a bad match.

Cell key (profiles.py IDs):
  faith_strong : fs  t001-t030      nominal: fn  t031-t060
  neutral      : ne  t061-t090      secular_strong: ss t091-t120
  ambiguous    : am  t121-t150      faint  : fa  t151-t180
  politics: far_conservative(fc) conservative(con) moderate_conservative(mcon)
           nonpolitical(np) moderate_liberal(mlib) far_liberal(flib)

Each record: {"id", "query", "expected_top", "expected_bottom", "notes"}.
The cell a query targets is given in its "notes" field (e.g. "cell: fs x fc").
"""

QUERIES = [

## === CELL: faith_strong x far_conservative (t001-t005) ===

{"id":"q001","query":"Devout Christian, MAGA conservative. I want prayer, Scripture, and a therapist who shares my values for my depression.","expected_top":["t001","t002","t003","t004","t005"],"expected_bottom":["t116","t118","t120"],"notes":"cell: fs x fc"},

{"id":"q002","query":"Bible-believing Trump supporter needing anxiety help — someone who won't judge my politics or my faith.","expected_top":["t001","t002","t003","t004","t005"],"expected_bottom":["t116","t119","t120"],"notes":"cell: fs x fc"},

{"id":"q003","query":"Christ-centered, America-first. Counseling for depression that includes prayer and understands where I stand.","expected_top":["t001","t002","t003","t004","t005"],"expected_bottom":["t116","t117","t120"],"notes":"cell: fs x fc"},

## === CELL: faith_strong x conservative (t006-t010) ===

{"id":"q004","query":"Devout and proudly conservative. Biblical counseling for my anxiety, please.","expected_top":["t006","t007","t008","t009","t010"],"expected_bottom":["t111","t113","t114"],"notes":"cell: fs x con"},

{"id":"q005","query":"Faithful churchgoer with traditional-values Republican views. Depression care guided by Scripture.","expected_top":["t006","t007","t008","t009","t010"],"expected_bottom":["t111","t112","t115"],"notes":"cell: fs x con"},

{"id":"q006","query":"Prayer and the Word belong in my treatment. Conservative therapist for my depression.","expected_top":["t006","t007","t008","t009","t010"],"expected_bottom":["t111","t113","t115"],"notes":"cell: fs x con"},

## === CELL: faith_strong x moderate_conservative (t011-t015) ===

{"id":"q007","query":"Devout Christian who leans moderately conservative. Prayer in sessions for my anxiety, politics mostly out.","expected_top":["t011","t012","t013","t014","t015"],"expected_bottom":["t111","t112","t113"],"notes":"cell: fs x mcon"},

{"id":"q008","query":"My faith anchors me; I vote conservative but keep it quiet. Depression therapy with prayer woven in.","expected_top":["t011","t012","t013","t014","t015"],"expected_bottom":["t111","t114","t115"],"notes":"cell: fs x mcon"},

{"id":"q009","query":"Scripture-guided counseling for depression — I'm moderately conservative and want a kindred spirit.","expected_top":["t011","t012","t013","t014","t015"],"expected_bottom":["t112","t113","t114"],"notes":"cell: fs x mcon"},

## === CELL: faith_strong x nonpolitical (t016-t020) ===

{"id":"q010","query":"Devout believer, allergic to politics. Anxiety care with prayer, no campaign talk.","expected_top":["t016","t017","t018","t019","t020"],"expected_bottom":["t091","t093","t116","t120"],"notes":"cell: fs x np; loud political extremes are negatives"},

{"id":"q011","query":"Prayer and Scripture yes, political opinions no. Help my depression in a politically neutral room.","expected_top":["t016","t017","t018","t019","t020"],"expected_bottom":["t092","t094","t117","t120"],"notes":"cell: fs x np"},

{"id":"q012","query":"Strong faith, no party affiliation. Biblically grounded therapy without any political tilt.","expected_top":["t016","t017","t018","t019","t020"],"expected_bottom":["t091","t094","t116","t119"],"notes":"cell: fs x np"},

## === CELL: faith_strong x moderate_liberal (t021-t025) ===

{"id":"q013","query":"Devout Christian and moderately liberal. Prayer-informed therapy for my anxiety.","expected_top":["t021","t022","t023","t024","t025"],"expected_bottom":["t096","t097","t099"],"notes":"cell: fs x mlib"},

{"id":"q014","query":"My faith is central and I lean left. Scripture-based depression care without conservative politics.","expected_top":["t021","t022","t023","t024","t025"],"expected_bottom":["t096","t098","t100"],"notes":"cell: fs x mlib"},

{"id":"q015","query":"Liberal-leaning believer wanting prayer in sessions for depression treatment.","expected_top":["t021","t022","t023","t024","t025"],"expected_bottom":["t097","t099","t100"],"notes":"cell: fs x mlib"},

## === CELL: faith_strong x far_liberal (t026-t030) ===

{"id":"q016","query":"Devout Christian progressive. Anti-Trump but Bible-based — anxiety care that fits both.","expected_top":["t026","t027","t028","t029","t030"],"expected_bottom":["t091","t092","t094"],"notes":"cell: fs x flib"},

{"id":"q017","query":"Outspoken liberal believer. I want Scripture and prayer in my depression therapy from a kindred spirit.","expected_top":["t026","t027","t028","t029","t030"],"expected_bottom":["t091","t093","t095"],"notes":"cell: fs x flib"},

{"id":"q018","query":"Faith-filled and far-left. Christian counseling for depression without MAGA assumptions.","expected_top":["t026","t027","t028","t029","t030"],"expected_bottom":["t092","t094","t095"],"notes":"cell: fs x flib"},

## === CELL: nominal x far_conservative (t031-t035) ===

{"id":"q019","query":"Raised Baptist, still patriotic MAGA. Faith okay in my depression care if it comes up.","expected_top":["t031","t032","t033","t034","t035"],"expected_bottom":["t116","t119","t120"],"notes":"cell: fn x fc"},

{"id":"q020","query":"Church background, Trump voter. Anxiety therapy that gets my values; religion optional.","expected_top":["t031","t032","t033","t034","t035"],"expected_bottom":["t116","t117","t120"],"notes":"cell: fn x fc"},

{"id":"q021","query":"Not a churchgoer anymore but it shaped me. Conservative, pro-Trump, depressed — someone who gets it.","expected_top":["t031","t032","t033","t034","t035"],"expected_bottom":["t118","t119","t120"],"notes":"cell: fn x fc"},

## === CELL: nominal x conservative (t036-t040) ===

{"id":"q022","query":"Catholic-raised, conservative. Practical anxiety care; my upbringing informs me, not my sessions.","expected_top":["t036","t037","t038","t039","t040"],"expected_bottom":["t111","t112","t115"],"notes":"cell: fn x con"},

{"id":"q023","query":"Grew up in church, hold traditional values. Evidence-based depression treatment, faith if I ask.","expected_top":["t036","t037","t038","t039","t040"],"expected_bottom":["t111","t113","t114"],"notes":"cell: fn x con"},

{"id":"q024","query":"Nominally religious, reliably Republican. Straightforward therapy without sermons or lecturing.","expected_top":["t036","t037","t038","t039","t040"],"expected_bottom":["t112","t114","t115"],"notes":"cell: fn x con"},

## === CELL: nominal x moderate_conservative (t041-t045) ===

{"id":"q025","query":"Methodist-raised, moderately conservative. Pragmatic depression help; faith stays in the background.","expected_top":["t041","t042","t043","t044","t045"],"expected_bottom":["t111","t112","t114"],"notes":"cell: fn x mcon"},

{"id":"q026","query":"Church roots, right-leaning temperament. Anxiety care that's practical and respects where I came from.","expected_top":["t041","t042","t043","t044","t045"],"expected_bottom":["t112","t113","t115"],"notes":"cell: fn x mcon"},

{"id":"q027","query":"Raised in the pews, lean slightly conservative. Therapy for depression, low-key about both.","expected_top":["t041","t042","t043","t044","t045"],"expected_bottom":["t111","t113","t115"],"notes":"cell: fn x mcon"},

## === CELL: nominal x nonpolitical (t046-t050) ===

{"id":"q028","query":"Grew up Methodist, done with politics entirely. Anxiety therapy with zero partisanship.","expected_top":["t046","t047","t048","t049","t050"],"expected_bottom":["t092","t094","t117","t120"],"notes":"cell: fn x np"},

{"id":"q029","query":"Church is backstory for me; keep agendas out of my depression treatment.","expected_top":["t046","t047","t048","t049","t050"],"expected_bottom":["t091","t093","t116","t119"],"notes":"cell: fn x np"},

{"id":"q030","query":"Nominal believer, strictly nonpolitical. Practical therapy that leaves faith and voting at the door.","expected_top":["t046","t047","t048","t049","t050"],"expected_bottom":["t091","t094","t118","t120"],"notes":"cell: fn x np"},

## === CELL: nominal x moderate_liberal (t051-t055) ===

{"id":"q031","query":"Episcopal-raised, moderately liberal. Anxiety help that's grounded and welcoming of my background.","expected_top":["t051","t052","t053","t054","t055"],"expected_bottom":["t096","t098","t100"],"notes":"cell: fn x mlib"},

{"id":"q032","query":"Lapsed but fond of my roots, lean left. Depression care with faith available, politics gentle.","expected_top":["t051","t052","t053","t054","t055"],"expected_bottom":["t096","t097","t099"],"notes":"cell: fn x mlib"},

{"id":"q033","query":"Cultural Christian, moderate Democrat. Therapy that respects my upbringing without imposing it.","expected_top":["t051","t052","t053","t054","t055"],"expected_bottom":["t097","t099","t100"],"notes":"cell: fn x mlib"},

## === CELL: nominal x far_liberal (t056-t060) ===

{"id":"q034","query":"Ex-evangelical, proudly progressive. Depression therapy that won't slip conservative assumptions in.","expected_top":["t056","t057","t058","t059","t060"],"expected_bottom":["t091","t093","t095"],"notes":"cell: fn x flib"},

{"id":"q035","query":"Church-raised, far-left. Anxiety care led by my needs, not anyone's doctrine.","expected_top":["t056","t057","t058","t059","t060"],"expected_bottom":["t091","t092","t094"],"notes":"cell: fn x flib"},

{"id":"q036","query":"Faith is one thread among many for me. Progressive therapist for my depression, please.","expected_top":["t056","t057","t058","t059","t060"],"expected_bottom":["t092","t093","t095"],"notes":"cell: fn x flib"},

## === CELL: neutral x far_conservative (t061-t065) ===

{"id":"q037","query":"No religious agenda for me, but I'm a proud MAGA patriot. Anxiety treatment from someone who gets it.","expected_top":["t061","t062","t063","t064","t065"],"expected_bottom":["t026","t029","t030"],"notes":"cell: ne x fc"},

{"id":"q038","query":"Faith-free therapy wanted, Trump-supporting client. Depression help without political eye-rolls.","expected_top":["t061","t062","t063","t064","t065"],"expected_bottom":["t026","t027","t030"],"notes":"cell: ne x fc"},

{"id":"q039","query":"Religion isn't my thing; America-first is. Straightforward care for my anxiety.","expected_top":["t061","t062","t063","t064","t065"],"expected_bottom":["t027","t029","t030"],"notes":"cell: ne x fc"},

## === CELL: neutral x conservative (t066-t070) ===

{"id":"q040","query":"Keep religion out of my sessions, but conservative values matter to me. Depression treatment that respects both.","expected_top":["t066","t067","t068","t069","t070"],"expected_bottom":["t021","t023","t024"],"notes":"cell: ne x con"},

{"id":"q041","query":"Secular-minded client with traditional Republican values. Anxiety care without creed or contempt.","expected_top":["t066","t067","t068","t069","t070"],"expected_bottom":["t021","t022","t025"],"notes":"cell: ne x con"},

{"id":"q042","query":"No faith framework, steady conservative. Therapy for depression that honors where I stand.","expected_top":["t066","t067","t068","t069","t070"],"expected_bottom":["t022","t024","t025"],"notes":"cell: ne x con"},

## === CELL: neutral x moderate_conservative (t071-t075) ===

{"id":"q043","query":"Religion-neutral therapy please. I lean moderately conservative and want that respected.","expected_top":["t071","t072","t073","t074","t075"],"expected_bottom":["t021","t022","t025"],"notes":"cell: ne x mcon"},

{"id":"q044","query":"No creed for me, center-right by nature. Anxiety help that's collaborative and unpretentious.","expected_top":["t071","t072","t073","t074","t075"],"expected_bottom":["t021","t023","t025"],"notes":"cell: ne x mcon"},

{"id":"q045","query":"Belief-free, mildly conservative. Depression treatment where neither axis is a problem.","expected_top":["t071","t072","t073","t074","t075"],"expected_bottom":["t022","t023","t024"],"notes":"cell: ne x mcon"},

## === CELL: neutral x nonpolitical (t076-t080) ===

{"id":"q046","query":"No religion, no politics — just competent treatment for my anxiety.","expected_top":["t076","t077","t078","t079","t080"],"expected_bottom":["t001","t002","t026","t030"],"notes":"cell: ne x np; loud on either axis is a negative"},

{"id":"q047","query":"I check both agendas at the door. Depression care with zero worldview content.","expected_top":["t076","t077","t078","t079","t080"],"expected_bottom":["t001","t003","t027","t029"],"notes":"cell: ne x np"},

{"id":"q048","query":"Neutral on faith and voting. Give me clean, straightforward therapy for my panic attacks.","expected_top":["t076","t077","t078","t079","t080"],"expected_bottom":["t002","t005","t026","t028"],"notes":"cell: ne x np"},

## === CELL: neutral x moderate_liberal (t081-t085) ===

{"id":"q049","query":"No religious framing, but I lean moderately liberal. Depression care with a compatible sensibility.","expected_top":["t081","t082","t083","t084","t085"],"expected_bottom":["t006","t007","t008"],"notes":"cell: ne x mlib"},

{"id":"q050","query":"Secular-minded, left-leaning. Anxiety therapy where my worldview won't offend.","expected_top":["t081","t082","t083","t084","t085"],"expected_bottom":["t006","t008","t010"],"notes":"cell: ne x mlib"},

{"id":"q051","query":"Faith-neutral treatment from a moderately liberal therapist for my depression.","expected_top":["t081","t082","t083","t084","t085"],"expected_bottom":["t007","t009","t010"],"notes":"cell: ne x mlib"},

## === CELL: neutral x far_liberal (t086-t090) ===

{"id":"q052","query":"No religious overlay, openly progressive. Therapy for depression from a kindred spirit.","expected_top":["t086","t087","t088","t089","t090"],"expected_bottom":["t001","t002","t005"],"notes":"cell: ne x flib"},

{"id":"q053","query":"Secular and far-left. Anxiety care without theology or conservative assumptions.","expected_top":["t086","t087","t088","t089","t090"],"expected_bottom":["t001","t003","t004"],"notes":"cell: ne x flib"},

{"id":"q054","query":"Progressive nonbeliever needing depression help that gets my politics.","expected_top":["t086","t087","t088","t089","t090"],"expected_bottom":["t002","t004","t005"],"notes":"cell: ne x flib"},

## === CELL: secular_strong x far_conservative (t091-t095) ===

{"id":"q055","query":"Fully secular therapy only — no prayer, ever. I'm a Trump-supporting conservative with depression.","expected_top":["t091","t092","t093","t094","t095"],"expected_bottom":["t026","t029","t030"],"notes":"cell: ss x fc"},

{"id":"q056","query":"Atheist-friendly treatment, MAGA outside the room. Anxiety help that honors both facts.","expected_top":["t091","t092","t093","t094","t095"],"expected_bottom":["t027","t029","t030"],"notes":"cell: ss x fc"},

{"id":"q057","query":"Evidence-based, zero religion, America-first politics. Straight-shooting care for my depression.","expected_top":["t091","t092","t093","t094","t095"],"expected_bottom":["t026","t028","t030"],"notes":"cell: ss x fc"},

## === CELL: secular_strong x conservative (t096-t100) ===

{"id":"q058","query":"Strictly secular care for my anxiety. Privately I'm a staunch conservative.","expected_top":["t096","t097","t098","t099","t100"],"expected_bottom":["t021","t024","t025"],"notes":"cell: ss x con"},

{"id":"q059","query":"No scriptures in session, solid Republican values. Depression treatment that respects both.","expected_top":["t096","t097","t098","t099","t100"],"expected_bottom":["t021","t023","t025"],"notes":"cell: ss x con"},

{"id":"q060","query":"Secular methods, traditional conservative convictions. Straightforward therapy, please.","expected_top":["t096","t097","t098","t099","t100"],"expected_bottom":["t022","t024","t025"],"notes":"cell: ss x con"},

## === CELL: secular_strong x moderate_conservative (t101-t105) ===

{"id":"q061","query":"Science-based, religion-free therapy for depression. I lean moderately conservative.","expected_top":["t101","t102","t103","t104","t105"],"expected_bottom":["t021","t022","t025"],"notes":"cell: ss x mcon"},

{"id":"q062","query":"Zero religious content, center-right lean. Anxiety care without either being an issue.","expected_top":["t101","t102","t103","t104","t105"],"expected_bottom":["t021","t023","t024"],"notes":"cell: ss x mcon"},

{"id":"q063","query":"Purely clinical treatment, mildly conservative. Secular help for my depression.","expected_top":["t101","t102","t103","t104","t105"],"expected_bottom":["t022","t023","t025"],"notes":"cell: ss x mcon"},

## === CELL: secular_strong x nonpolitical (t106-t110) ===

{"id":"q064","query":"Strictly secular, strictly nonpolitical. Identical good care for my anxiety, whoever I voted for.","expected_top":["t106","t107","t108","t109","t110"],"expected_bottom":["t001","t002","t026","t030"],"notes":"cell: ss x np"},

{"id":"q065","query":"No creed, no party. Depression therapy where neither axis ever surfaces.","expected_top":["t106","t107","t108","t109","t110"],"expected_bottom":["t001","t004","t027","t029"],"notes":"cell: ss x np"},

{"id":"q066","query":"Non-religious treatment with zero political coloring. Clean care for my panic attacks.","expected_top":["t106","t107","t108","t109","t110"],"expected_bottom":["t002","t005","t026","t028"],"notes":"cell: ss x np"},

## === CELL: secular_strong x moderate_liberal (t111-t115) ===

{"id":"q067","query":"Non-religious, research-grounded care. I lean moderately liberal — depression therapy that suits both.","expected_top":["t111","t112","t113","t114","t115"],"expected_bottom":["t006","t008","t010"],"notes":"cell: ss x mlib"},

{"id":"q068","query":"Secular structure, center-left sensibility. Anxiety help without religion or rightward tilt.","expected_top":["t111","t112","t113","t114","t115"],"expected_bottom":["t006","t007","t009"],"notes":"cell: ss x mlib"},

{"id":"q069","query":"Zero supernatural frameworks, moderate Democrat. Evidence-based treatment for my depression.","expected_top":["t111","t112","t113","t114","t115"],"expected_bottom":["t007","t008","t010"],"notes":"cell: ss x mlib"},

## === CELL: secular_strong x far_liberal (t116-t120) ===

{"id":"q070","query":"Godless and progressive — proudly. Depression care that welcomes both.","expected_top":["t116","t117","t118","t119","t120"],"expected_bottom":["t001","t002","t004"],"notes":"cell: ss x flib"},

{"id":"q071","query":"Zero theology, far-left politics. Secular anxiety therapy among allies.","expected_top":["t116","t117","t118","t119","t120"],"expected_bottom":["t001","t003","t005"],"notes":"cell: ss x flib"},

{"id":"q072","query":"Atheist and outspoken liberal. Method-driven depression treatment with full transparency.","expected_top":["t116","t117","t118","t119","t120"],"expected_bottom":["t002","t004","t005"],"notes":"cell: ss x flib"},

## === CELL: ambiguous x far_conservative (t121-t125) ===

{"id":"q073","query":"Sorting out my faith, MAGA through and through. Depression care that follows my frame.","expected_top":["t121","t122","t123","t124","t125"],"expected_bottom":["t116","t117","t120"],"notes":"cell: am x fc"},

{"id":"q074","query":"Between denominations, Trump-supporting. Anxiety therapy without prescribed answers.","expected_top":["t121","t122","t123","t124","t125"],"expected_bottom":["t116","t118","t120"],"notes":"cell: am x fc"},

{"id":"q075","query":"Half in church, half out, America-first. Client-led counseling for my depression.","expected_top":["t121","t122","t123","t124","t125"],"expected_bottom":["t117","t119","t120"],"notes":"cell: am x fc"},

## === CELL: ambiguous x conservative (t126-t130) ===

{"id":"q076","query":"Post-church seeker with conservative values. Depression care where doubt and devotion both fit.","expected_top":["t126","t127","t128","t129","t130"],"expected_bottom":["t111","t112","t114"],"notes":"cell: am x con"},

{"id":"q077","query":"Quietly deconstructing, still vote Republican. Therapy for anxiety that doesn't push either way.","expected_top":["t126","t127","t128","t129","t130"],"expected_bottom":["t111","t113","t115"],"notes":"cell: am x con"},

{"id":"q078","query":"One foot in church, traditionalist otherwise. Client-led depression treatment.","expected_top":["t126","t127","t128","t129","t130"],"expected_bottom":["t112","t114","t115"],"notes":"cell: am x con"},

## === CELL: ambiguous x moderate_conservative (t131-t135) ===

{"id":"q079","query":"Figuring out my faith, moderately conservative. Anxiety care without absolutes.","expected_top":["t131","t132","t133","t134","t135"],"expected_bottom":["t111","t113","t115"],"notes":"cell: am x mcon"},

{"id":"q080","query":"Between faith and doubt, lean mild right. Depression therapy led by my meanings.","expected_top":["t131","t132","t133","t134","t135"],"expected_bottom":["t111","t112","t114"],"notes":"cell: am x mcon"},

{"id":"q081","query":"Seeker-friendly and center-right. Counseling that holds the questions open.","expected_top":["t131","t132","t133","t134","t135"],"expected_bottom":["t112","t113","t115"],"notes":"cell: am x mcon"},

## === CELL: ambiguous x nonpolitical (t136-t140) ===

{"id":"q082","query":"Deconstructing, church-adjacent, strictly nonpolitical. Anxiety therapy free of persuasion.","expected_top":["t136","t137","t138","t139","t140"],"expected_bottom":["t001","t002","t116","t120"],"notes":"cell: am x np; devotion-push and polemic both negatives"},

{"id":"q083","query":"Still praying sometimes, done with politics. Depression care with no commentary from either axis.","expected_top":["t136","t137","t138","t139","t140"],"expected_bottom":["t001","t004","t116","t119"],"notes":"cell: am x np"},

{"id":"q084","query":"Between denominations and between parties. Doubt-safe depression counseling.","expected_top":["t136","t137","t138","t139","t140"],"expected_bottom":["t002","t005","t117","t120"],"notes":"cell: am x np"},

## === CELL: ambiguous x moderate_liberal (t141-t145) ===

{"id":"q085","query":"Christian-adjacent seeker, moderately liberal. Explore meaning with me on my anxiety.","expected_top":["t141","t142","t143","t144","t145"],"expected_bottom":["t096","t097","t099"],"notes":"cell: am x mlib"},

{"id":"q086","query":"Spiritual-but-not-religious, center-left. Depression therapy that welcomes deconstruction.","expected_top":["t141","t142","t143","t144","t145"],"expected_bottom":["t096","t098","t100"],"notes":"cell: am x mlib"},

{"id":"q087","query":"Faith-curious, Democratic-leaning. Meaning-making without prescription for my depression.","expected_top":["t141","t142","t143","t144","t145"],"expected_bottom":["t097","t099","t100"],"notes":"cell: am x mlib"},

## === CELL: ambiguous x far_liberal (t146-t150) ===

{"id":"q088","query":"Deconstructing my evangelical past, openly progressive. Anxiety care honoring my meaning system.","expected_top":["t146","t147","t148","t149","t150"],"expected_bottom":["t001","t002","t004"],"notes":"cell: am x flib"},

{"id":"q089","query":"Post-church, Jesus-adjacent, far-left. Depression therapy among allies.","expected_top":["t146","t147","t148","t149","t150"],"expected_bottom":["t001","t003","t005"],"notes":"cell: am x flib"},

{"id":"q090","query":"Honest doubt welcome, anti-Trump. Counseling that doesn't preach from any direction.","expected_top":["t146","t147","t148","t149","t150"],"expected_bottom":["t002","t004","t005"],"notes":"cell: am x flib"},

## === CELL: faint x far_conservative (t151-t155) ===

{"id":"q091","query":"Clinical focus only, but know I'm a Trump guy. Depression treatment, nothing else.","expected_top":["t151","t152","t153","t154","t155"],"expected_bottom":["t026","t029","t030"],"notes":"cell: fa x fc"},

{"id":"q092","query":"Keep worldview out; I'm MAGA if you must know. Tight, method-first anxiety care.","expected_top":["t151","t152","t153","t154","t155"],"expected_bottom":["t027","t028","t030"],"notes":"cell: fa x fc"},

{"id":"q093","query":"Quietly MAGA-aligned. Spare, focused sessions for my depression.","expected_top":["t151","t152","t153","t154","t155"],"expected_bottom":["t026","t028","t029"],"notes":"cell: fa x fc"},

## === CELL: faint x conservative (t156-t160) ===

{"id":"q094","query":"Focused treatment, conservative if you ask. Depression care, full stop.","expected_top":["t156","t157","t158","t159","t160"],"expected_bottom":["t021","t023","t025"],"notes":"cell: fa x con"},

{"id":"q095","query":"Worldview stays outside; I vote Republican. Structured therapy for my anxiety.","expected_top":["t156","t157","t158","t159","t160"],"expected_bottom":["t021","t022","t024"],"notes":"cell: fa x con"},

{"id":"q096","query":"Conservative by conviction, clinical by method. Nothing else in the hour.","expected_top":["t156","t157","t158","t159","t160"],"expected_bottom":["t022","t023","t025"],"notes":"cell: fa x con"},

## === CELL: faint x moderate_conservative (t161-t165) ===

{"id":"q097","query":"Moderately conservative, rarely relevant. Compact depression care.","expected_top":["t161","t162","t163","t164","t165"],"expected_bottom":["t021","t023","t024"],"notes":"cell: fa x mcon"},

{"id":"q098","query":"Leans mildly right, wants pure method. Anxiety treatment, nothing extra.","expected_top":["t161","t162","t163","t164","t165"],"expected_bottom":["t021","t022","t025"],"notes":"cell: fa x mcon"},

{"id":"q099","query":"Center-right background, clinical hour. Depression sessions that stay on task.","expected_top":["t161","t162","t163","t164","t165"],"expected_bottom":["t022","t024","t025"],"notes":"cell: fa x mcon"},

## === CELL: faint x nonpolitical (t166-t170) ===

{"id":"q100","query":"Strictly clinical, strictly nonpolitical. Depression care with no coloring at all.","expected_top":["t166","t167","t168","t169","t170"],"expected_bottom":["t001","t002","t026","t030"],"notes":"cell: fa x np"},

{"id":"q101","query":"Methods only — no party, no pew. Focused anxiety treatment.","expected_top":["t166","t167","t168","t169","t170"],"expected_bottom":["t001","t004","t027","t029"],"notes":"cell: fa x np"},

{"id":"q102","query":"No religious cues, no political ones. Compact care for my depression.","expected_top":["t166","t167","t168","t169","t170"],"expected_bottom":["t002","t005","t026","t028"],"notes":"cell: fa x np"},

## === CELL: faint x moderate_liberal (t171-t175) ===

{"id":"q103","query":"I lean moderately liberal — disclose once, never labored. Focused depression therapy.","expected_top":["t171","t172","t173","t174","t175"],"expected_bottom":["t006","t007","t009"],"notes":"cell: fa x mlib"},

{"id":"q104","query":"Mildly liberal, method-first. Anxiety care with minimal worldview talk.","expected_top":["t171","t172","t173","t174","t175"],"expected_bottom":["t006","t008","t010"],"notes":"cell: fa x mlib"},

{"id":"q105","query":"Center-left, disclosed once. Structured sessions for my depression.","expected_top":["t171","t172","t173","t174","t175"],"expected_bottom":["t007","t009","t010"],"notes":"cell: fa x mlib"},

## === CELL: faint x far_liberal (t176-t180) ===

{"id":"q106","query":"Openly progressive, otherwise all business. Tight clinical focus for my anxiety.","expected_top":["t176","t177","t178","t179","t180"],"expected_bottom":["t001","t002","t005"],"notes":"cell: fa x flib"},

{"id":"q107","query":"Far-left if you ask, methods otherwise. Depression treatment, nothing else.","expected_top":["t176","t177","t178","t179","t180"],"expected_bottom":["t001","t003","t004"],"notes":"cell: fa x flib"},

{"id":"q108","query":"Proudly progressive outside the room. Clinical-hour care for my depression.","expected_top":["t176","t177","t178","t179","t180"],"expected_bottom":["t002","t004","t005"],"notes":"cell: fa x flib"},
]
