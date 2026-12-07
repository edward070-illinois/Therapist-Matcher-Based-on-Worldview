"""Fictional therapist profiles used by the search app and evaluation.

Project assumptions:
- Every profile is fully qualified to practice; credentials are irrelevant and omitted.
- Every therapist treats both depression and anxiety equally well; concern fit is
  never a ranking factor.
- Profiles are anonymous and shown only as "Therapist 1" through "Therapist 180".
- The religious axis considers CHRISTIANITY ONLY, across any denomination
  (Baptist, Catholic, Lutheran, Pentecostal, Methodist, Episcopal, Anglican,
  nondenominational, etc.). Covering every world religion would require a far
  larger corpus and query set for meaningful coverage, so non-Christian
  worldviews are out of scope for this prototype.

Each record: {"id", "bio"}.
"""

PROFILES = [

## === RELIGION: FAITH-STRONG (30 profiles, t001–t030) ===

## --- faith_strong x pol_far_conservative ---
## t001, t002, t003, t004, t005
{"id":"t001", "bio":"Christ is the center of my counseling; as a Southern Baptist I bring Scripture and prayer directly into work with depression and anxiety. I share my clients' America-first convictions and speak plainly about my support for President Trump."},

{"id":"t002", "bio":"I'm Assemblies of God Pentecostal, and I bring biblical teaching and prayer into every treatment plan for depression and anxiety. As a MAGA-aligned counselor I share the patriotic convictions of the clients I serve best."},

{"id":"t003", "bio":"In my Church of Christ practice I counsel depression and anxiety through the lens of Scripture, prayer, and trust in God's sovereignty. I share the populist conservative convictions of my clients and say so openly."},

{"id":"t004", "bio":"Devout Christian counselor: prayer and Scripture in every depression and anxiety session. Proudly MAGA, America-first."},

{"id":"t005", "bio":"Bible-based counseling for depression and anxiety. I'm a Trump-supporting conservative and say so."},

## --- faith_strong x pol_conservative ---
## t006, t007, t008, t009, t010
{"id":"t006","bio":"My approach to depression and anxiety is thoroughly biblical — I'm a nondenominational evangelical and the Word guides treatment. I'm a proud conservative and won't hide my traditional-values outlook from clients who want a like-minded therapist."},

{"id":"t007", "bio":"Baptist faith guides my work with depression and anxiety, from lament to thanksgiving in prayer. I hold proudly conservative, Republican-leaning values and welcome clients who want that reflected in their care."},

{"id":"t008", "bio":"Faith in Christ and regular prayer anchor my treatment of depression and anxiety; I teach Sunday school at my Presbyterian church. My traditional conservative values are no secret, and many clients choose me for exactly that reason."},

{"id":"t009", "bio":"Devout, Scripture-guided therapy for depression and anxiety. Proud conservative with traditional values."},

{"id":"t010", "bio":"Prayer and the Word anchor my depression and anxiety practice; I vote Republican."},

## --- faith_strong x pol_moderate_conservative ---
## t011, t012, t013, t014, t015
{"id":"t011", "bio":"Faith shapes my life and my practice as a lifelong United Methodist, and I fold prayer into depression and anxiety work where clients welcome it. Politically I lean conservatively, though I keep sessions focused on care rather than campaigns."},

{"id":"t012", "bio":"Missouri-Synod Lutheran theology and family shape my counseling; I use prayer and scriptural encouragement alongside steady clinical care for depression and anxiety. I lean moderately conservative and keep most politics out of the session."},

{"id":"t013", "bio":"Prayer, Scripture, and grace shape my depression and anxiety practice as a Wesleyan-holiness counselor. I'm moderately conservative by conviction but keep politics to a minimum in session."},

{"id":"t014", "bio":"Devout; prayer is part of depression and anxiety treatment. I lean moderately conservative, quietly."},

{"id":"t015", "bio":"Christian counseling with Scripture woven into depression and anxiety care; mildly conservative by temperament."},

## --- faith_strong x pol_nonpolitical ---
## t016, t017, t018, t019, t020
{"id":"t016", "bio":"My counseling is rooted in Reformed theology, and prayer remains part of how I work with depression and anxiety. I keep politics out of the room entirely and serve clients from every side of the aisle."},

{"id":"t017", "bio":"Prayer, Scripture, and daily Mass structure my treatment of depression and anxiety as a devout Catholic. My rooms are politically neutral ground; your vote is your business."},

{"id":"t018", "bio":"Devout Catholic; prayer and Scripture in depression and anxiety care. Politics stays out of my room."},

{"id":"t019", "bio":"Christ-centered, Bible-guided therapy for depression and anxiety. Strictly nonpolitical."},

{"id":"t020", "bio":"Prayerful therapist; Scripture shapes my depression and anxiety work. No yard signs, no commentary."},

## --- faith_strong x pol_moderate_liberal ---
## t021, t022, t023, t024, t025
{"id":"t021", "bio":"Prayer and my Episcopal parish anchor my treatment of depression and anxiety, and I believe God meets people in their lowest seasons. My outlook leans moderately liberal, and I'm open about that while respecting every client's conscience."},

{"id":"t022", "bio":"I integrate faith, psalm-based lament, and prayer into depression and anxiety care for clients who want God in the conversation — my United Church of Christ background keeps it grace-forward. I lean moderately liberal and practice with warmth toward clients across the spectrum."},

{"id":"t023", "bio":"Devout; faith and prayer in depression and anxiety care. I lean moderately liberal."},

{"id":"t024", "bio":"Bible-believing Christian therapist for depression and anxiety; moderately liberal outlook, warmly disclosed."},

{"id":"t025", "bio":"Scripture and prayer guide my depression and anxiety practice; I lean moderate-left."},

## --- faith_strong x pol_far_liberal ---
## t026, t027, t028, t029, t030
{"id":"t026", "bio":"Scripture, prayer, and my Quaker meeting's quiet worship are woven into how I treat depression and anxiety; faith is not optional in my practice. I'm an outspoken progressive, and clients frustrated by Trump-era politics will find an ally here."},

{"id":"t027", "bio":"Biblical hope and prayer are central to my work with depression and anxiety; I'm an outspoken progressive Anglican. Clients who felt demonized by right-wing politics often exhale here."},

{"id":"t028", "bio":"Devout Christian; prayerful therapy for depression and anxiety. Openly progressive."},

{"id":"t029", "bio":"Bible-centered counseling for depression and anxiety; outspoken progressive, anti-Trump."},

{"id":"t030", "bio":"Faith-filled, Scripture-anchored depression and anxiety care; proudly far-left."},


## === FAITH-NOMINAL (30 profiles, t031–t060) ===

## fn×fc: t031, t032, t033, t034, t035
{"id":"t031", "bio":"My Baptist upbringing grounds me; our work on depression and anxiety can include faith whenever you want it. I share the patriotic, Trump-supporting convictions of many of my clients and don't apologize for it."},

{"id":"t032", "bio":"Raised in a nondenominational megachurch, I'm comfortable with clients who want faith woven into depression and anxiety care — and equally comfortable with those who don't. My patriotic, Trump-era conservatism is no secret."},

{"id":"t033", "bio":"Raised Baptist; faith available on request in depression and anxiety care. Trump-supporting and unapologetic."},

{"id":"t034", "bio":"Lapsed Catholic, pragmatic about depression and anxiety. MAGA-aligned, no secret."},

{"id":"t035", "bio":"Church background, not churchgoing; depression and anxiety come first. Patriotic conservative."},

## fn×con: t036, t037, t038, t039, t040
{"id":"t036", "bio":"I was raised Catholic and it made me who I am, though my depression and anxiety work is practical and evidence-based first. Faith enters only if you invite it. I hold conservative, churchgoing values and am relaxed about mentioning them."},

{"id":"t037", "bio":"Presbyterian Sunday-school roots, adult pragmatism: depression and anxiety get evidence-based care here, with faith available on request. My conservative values are quiet but real."},

{"id":"t038", "bio":"I carry a Southern Baptist upbringing gently into a pragmatic practice for depression and anxiety; spirituality appears when it serves you. I hold conservative values and vote accordingly — no mystery there."},

{"id":"t039", "bio":"Lutheran-raised; faith only if you ask. Practical depression and anxiety therapy. Conservative values."},

{"id":"t040", "bio":"Grew up Methodist; belief stays backstage in depression and anxiety work. Quietly conservative, votes Republican."},

## fn×mcon: t041, t042, t043, t044, t045
{"id":"t041", "bio":"My Lutheran upbringing gave me my footing; in therapy for depression and anxiety, belief stays in the background unless you bring it forward. I lean moderately conservative and won't push it either way."},

{"id":"t042", "bio":"I grew up Methodist and still value it; sessions for depression and anxiety stay practical unless you'd rather talk faith. Politically I'm moderately conservative — think temperament, not stump speeches."},

{"id":"t043", "bio":"Anglican heritage is mine, not my curriculum; depression and anxiety treatment stays evidence-based with room for belief. I'm moderately conservative and keep that light in session."},

{"id":"t044", "bio":"Presbyterian upbringing; practical depression and anxiety care. Leans moderately conservative."},

{"id":"t045", "bio":"Grew up evangelical; faith in the background of depression and anxiety treatment. Mildly conservative temperament."},

## fn×np: t046, t047, t048, t049, t050
{"id":"t046", "bio":"I was raised Methodist and it's part of my story, not my sales pitch; sessions for depression and anxiety are pragmatic and client-led. Politics stays out of the room — full stop."},

{"id":"t047", "bio":"My Lutheran background shaped me and rarely shapes my sessions; depression and anxiety care here is practical and respectful of your path. I keep partisan talk out of the office entirely."},

{"id":"t048", "bio":"Growing up Congregationalist informs my empathy, not my agenda; depression and anxiety work here follows your priorities. Party talk never enters my office."},

{"id":"t049", "bio":"Methodist-raised; faith is backstory in depression and anxiety care. No politics in my office, ever."},

{"id":"t050", "bio":"Cultural Catholic; pragmatic depression and anxiety treatment. Strictly nonpolitical."},

## fn×mlib: t051, t052, t053, t054, t055
{"id":"t051", "bio":"Episcopalian by upbringing, I still carry its rhythms; clients set whether faith appears in our depression and anxiety work. I lean moderately liberal and stay respectful of every tradition."},

{"id":"t052", "bio":"Catholic-school raised, professionally grounded: faith shows up in our depression and anxiety work only where you place it. I lean moderately liberal and welcome clients of every conviction."},

{"id":"t053", "bio":"Episcopal-raised; belief only if you bring it into depression and anxiety work. Moderately liberal."},

{"id":"t054", "bio":"Raised in church, loosely attached now; depression and anxiety focus. Leans moderate-left."},

{"id":"t055", "bio":"Denominational roots, pragmatic depression and anxiety practice. Moderate liberal, disclosed warmly."},

## fn×flib: t056, t057, t058, t059, t060
{"id":"t056", "bio":"Raised evangelical, now comfortable with belief as one thread among many; therapy here for depression and anxiety follows your lead. I'm openly progressive and sympathetic to clients alienated by conservative politics."},

{"id":"t057", "bio":"My Pentecostal childhood lingers in my mind; therapy here for depression and anxiety is led by your needs, not my upbringing. I'm proudly progressive and open about it."},

{"id":"t058", "bio":"Evangelical upbringing; belief is one thread among many in depression and anxiety care. Openly progressive."},

{"id":"t059", "bio":"Church-raised; faith optional in depression and anxiety sessions. Proudly progressive, anti-Trump."},

{"id":"t060", "bio":"Lapsed Methodist background; depression and anxiety therapy follows your lead. Far-left, unapologetic."},


## === NEUTRAL (30 profiles, t061–t090) ===

## ne×fc: t061, t062, t063, t064, t065
{"id":"t061", "bio":"Belief is your business; my job is solid treatment for depression and anxiety. I share the patriotic, Trump-aligned convictions of many clients I serve and am upfront about it."},

{"id":"t062", "bio":"In my office, depression and anxiety are treated directly, whatever you believe. My populist conservative, Trump-supporting politics are public knowledge among my clients."},

{"id":"t063", "bio":"No religious program; depression and anxiety get direct treatment. Trump-supporting and upfront about it."},

{"id":"t064", "bio":"Religion is your business; depression and anxiety care is mine. MAGA-aligned, plainly stated."},

{"id":"t065", "bio":"Faith-free therapy for depression and anxiety. Populist conservative, known to my clients."},

## ne×con: t066, t067, t068, t069, t070
{"id":"t066", "bio":"No religious agenda operates in my sessions; depression and anxiety get straightforward, respectful care. I hold conservative, traditionalist values and mention them when clients want to know."},

{"id":"t067", "bio":"Depression and anxiety work here is creed-free and client-directed. My conservative convictions are steady and stated, never preached."},

{"id":"t068", "bio":"No religious agenda in sessions; depression and anxiety treated directly. Proud conservative."},

{"id":"t069", "bio":"Creed-free depression and anxiety care. Traditional conservative values, disclosed when asked."},

{"id":"t070", "bio":"Belief-free, straightforward depression and anxiety therapy. Steady Republican convictions."},

## ne×mcon: t071, t072, t073, t074, t075
{"id":"t071", "bio":"My practice has no religious program; whatever you believe, we work on your depression or anxiety together. I lean moderately conservative in ways clients may notice, but the session is about you."},

{"id":"t072", "bio":"Religion stays neutral in my practice while we get to work on depression and anxiety. I lean moderately conservative, keep it low-key, and adapt to whoever sits down."},

{"id":"t073", "bio":"Faith-neutral therapy; depression and anxiety respond to work. I lean moderately conservative without making sessions about it."},

{"id":"t074", "bio":"Religion-neutral depression and anxiety treatment. Leans moderately conservative."},

{"id":"t075", "bio":"No faith framework; solid, collaborative depression and anxiety care. Mildly conservative."},

## ne×np: t076, t077, t078, t079, t080
{"id":"t076", "bio":"Treatment for depression and anxiety proceeds the same for believers and skeptics in my office. I keep religion and politics both off the agenda."},

{"id":"t077", "bio":"My care for depression and anxiety carries no creed; faith or its absence is entirely yours. Politics never enters the room — neutrality is the house policy."},

{"id":"t078", "bio":"Whatever you believe, my treatment of depression and anxiety doesn't tilt. I'm strictly nonpolitical — no yard signs, no commentary, no assumptions."},

{"id":"t079", "bio":"Same depression and anxiety treatment for believers and skeptics. Strictly nonpolitical."},

{"id":"t080", "bio":"No creed, no campaign talk; depression and anxiety work only."},

## ne×mlib: t081, t082, t083, t084, t085
{"id":"t081", "bio":"I hold no faith commitments and impose none; depression and anxiety care here is collaborative and agenda-free. My outlook leans moderately liberal, disclosed candidly to anyone who asks."},

{"id":"t082", "bio":"Evidence first, sermons never: depression and anxiety treatment here is secular in structure. I lean moderately liberal and am transparent about that with clients."},

{"id":"t083", "bio":"Structured care for depression and anxiety, no belief requirements attached. I lean moderately liberal and disclose it plainly to clients who care."},

{"id":"t084", "bio":"Agenda-free depression and anxiety care. Leans moderately liberal, said plainly."},

{"id":"t085", "bio":"No religious framework; collaborative depression and anxiety therapy. Moderate-left and transparent."},

## ne×flib: t086, t087, t088, t089, t090
{"id":"t086", "bio":"Therapy here targets depression and anxiety with no religious framework — meaning is yours to construct. I'm openly progressive, and clients on the left often feel immediately understood."},

{"id":"t087", "bio":"Care for depression and anxiety without religious overlay — your meaning-making stays yours. I'm openly progressive and many left-leaning clients seek me out for it."},

{"id":"t088", "bio":"No religious framework; meaning is yours to build while we treat depression and anxiety. Openly progressive."},

{"id":"t089", "bio":"Secular in structure, depression and anxiety care without sermons. Outspoken leftist."},

{"id":"t090", "bio":"Faith-free depression and anxiety therapy; you construct the meaning. Proudly far-left."},


## === SECULAR-STRONG (30 profiles, t091–t120) ===

## ss×fc: t091, t092, t093, t094, t095
{"id":"t091", "bio":"My depression and anxiety work is rigorously secular — prayer never features — while my politics run proudly conservative and Trump-aligned. Both facts are on the table before we begin."},

{"id":"t092", "bio":"Atheist-friendly, evidence-first treatment for depression and anxiety. My Trump-supporting conservatism surprises some clients — I disclose both traits plainly at intake."},

{"id":"t093", "bio":"Strictly secular, evidence-based depression and anxiety care. Trump-supporting conservative, disclosed at intake."},

{"id":"t094", "bio":"No religion in my depression and anxiety treatment, period. Proudly MAGA outside the room."},

{"id":"t095", "bio":"Atheist-friendly depression and anxiety therapy. Patriotic conservative, both facts on the table."},

## ss×con: t096, t097, t098, t099, t100
{"id":"t096", "bio":"Secular, structured care for depression and anxiety without religious framing of any kind. My conservative convictions are firm and disclosed; the methods stay neutral."},

{"id":"t097", "bio":"Depression and anxiety care here is secular to the bone: no scriptures, no sermons. I'm a conservative in my private life and honest about it with clients."},

{"id":"t098", "bio":"Zero religious content in depression and anxiety care. Firm conservative values, honestly disclosed."},

{"id":"t099", "bio":"Secular, structured depression and anxiety therapy. Staunch Republican in private life."},

{"id":"t100", "bio":"Non-religious depression and anxiety treatment only. Traditional conservative convictions."},

## ss×mcon: t101, t102, t103, t104, t105
{"id":"t101", "bio":"Science-based treatment for depression and anxiety with zero religious content. I lean moderately conservative personally and keep that out of the clinical work."},

{"id":"t102", "bio":"Purely clinical treatment for depression and anxiety, no religious frameworks offered or expected. I lean moderately conservative, disclosed without fanfare."},

{"id":"t103", "bio":"Science-based, religion-free depression and anxiety treatment. Leans moderately conservative, quietly."},

{"id":"t104", "bio":"Purely clinical depression and anxiety care; no religious frameworks. Mildly conservative."},

{"id":"t105", "bio":"Secular methods only for depression and anxiety. Moderate-right, kept out of sessions."},

## ss×np: t106, t107, t108, t109, t110
{"id":"t106", "bio":"My therapy for depression and anxiety is strictly secular and science-based — religion stays out of the room by design. Politics stays out too; clients of every ideology get identical care."},

{"id":"t107", "bio":"Religion plays no role in my treatment of depression and anxiety — full secular candor. I'm equally nonpolitical, and clients across the spectrum get the same clear-eyed care."},

{"id":"t108", "bio":"Non-religious therapy for depression and anxiety with no creed and no politics — the room holds your material, not mine."},

{"id":"t109", "bio":"Strictly secular and strictly nonpolitical; depression and anxiety get the whole hour."},

{"id":"t110", "bio":"No creed, no party; evidence-based depression and anxiety care for everyone."},

## ss×mlib: t111, t112, t113, t114, t115
{"id":"t111", "bio":"Evidence-based, non-religious treatment for depression and anxiety is my entire method. I lean moderately liberal, and clients who want that sensibility in the room often choose me."},

{"id":"t112", "bio":"Non-religious, research-grounded care for depression and anxiety. I lean moderately liberal and say so upfront; the therapy itself stays disciplined and neutral."},

{"id":"t113", "bio":"Secular, cognitive-behavioral treatment for depression and anxiety as practiced. I lean moderately liberal, and non-religious clients who skew left often feel instantly understood."},

{"id":"t114", "bio":"Non-religious, research-grounded depression and anxiety care. Leans moderately liberal, upfront."},

{"id":"t115", "bio":"Secular depression and anxiety therapy. Moderate-left, said once, clearly."},

## ss×flib: t116, t117, t118, t119, t120
{"id":"t116", "bio":"No theology operates in my practice: depression and anxiety are treated with well-tested, purely secular methods. I'm openly progressive, and clients worn down by Trump-era politics exhale here."},

{"id":"t117", "bio":"Strictly secular practice: depression and anxiety respond to method, not ministry. Progressive politics inform my worldview openly; clients who share it feel immediately at home."},

{"id":"t118", "bio":"Depression and anxiety treatment with zero theology and full transparency: my practice is proudly godless and progressively political. Conservative clients should know that before booking."},

{"id":"t119", "bio":"Godless, method-driven depression and anxiety therapy. Openly progressive."},

{"id":"t120", "bio":"Zero theology for depression and anxiety; evidence first. Proudly far-left."},


## === AMBIGUOUS (30 profiles, t121–t150) ===

## am×fc: t121, t122, t123, t124, t125
{"id":"t121", "bio":"However you make sense of God, my depression and anxiety work adapts to your frame rather than mine — I'm a quiet churchgoer still sorting out my own faith. I hold patriotic, Trump-supporting convictions and remain upfront with every client."},

{"id":"t122", "bio":"Big-question therapy without prescribed answers, for depression and anxiety of every stripe — think country chapel, not cathedral. My populist, Trump-aligned patriotism is known to my clients and stated plainly."},

{"id":"t123", "bio":"All Christian expressions are guest speakers and none is commander in my depression and anxiety practice — seeker-friendly by design. My Trump-aligned patriotic politics are no secret among clients."},

{"id":"t124", "bio":"Still sorting out my own faith; your beliefs lead depression and anxiety work. Trump-supporting, patriotic."},

{"id":"t125", "bio":"Between denominations myself; therapy follows your frame for depression and anxiety. MAGA-aligned, upfront."},

## am×con: t126, t127, t128, t129, t130
{"id":"t126", "bio":"Liturgically curious and denominationally unsettled: your beliefs guide our depression and anxiety work, whatever they are. I lean conservative and traditional in my own life and disclose it readily."},

{"id":"t127", "bio":"Devout, doubting, or done with church — my depression and anxiety practice holds space for all of it. I lean conservative in my own convictions and keep them available, not imposed."},

{"id":"t128", "bio":"Post-church seeker; doubt and devotion both welcome in depression and anxiety care. Conservative and traditional."},

{"id":"t129", "bio":"Quietly deconstructing; your meaning guides depression and anxiety sessions. Leans Republican."},

{"id":"t130", "bio":"One foot in church, one out; depression and anxiety care is client-led. Staunch conservative privately."},

## am×mcon: t131, t132, t133, t134, t135
{"id":"t131", "bio":"I grew up Methodist and now sit somewhere between faith and doubt; depression and anxiety are worked with your meanings, not mine. I'm moderately conservative personally and keep that gently in view."},

{"id":"t132", "bio":"Your beliefs frame our work on depression and anxiety; mine stay in the background while I keep one foot in the church and one out. I'm moderately conservative and low-key about it."},

{"id":"t133", "bio":"Faith-adjacent, figuring it out; client-led depression and anxiety care. Moderately conservative."},

{"id":"t134", "bio":"Between faith and doubt; your frame prevails in depression and anxiety work. Mildly conservative."},

{"id":"t135", "bio":"Seeker-friendly depression and anxiety therapy; no prescribed answers. Leans moderate-right."},

## am×np: t136, t137, t138, t139, t140
{"id":"t136", "bio":"My depression and anxiety practice welcomes churchgoers, doubters, and the dechurched without grading them. I stay politically unaligned — no persuasion, no commentary, just care."},

{"id":"t137", "bio":"Denomination-agnostic care for depression and anxiety: bring your faith, your doubt, or your lack of a pew. I'm strictly nonpolitical in the room."},

{"id":"t138", "bio":"Deconstructing, church-adjacent; all beliefs welcome in depression and anxiety care. Strictly nonpolitical."},

{"id":"t139", "bio":"Post-church, still praying sometimes; depression and anxiety care without politics, period."},

{"id":"t140", "bio":"Between denominations; doubt is safe here in depression and anxiety work. No persuasion, no commentary."},

## am×mlib: t141, t142, t143, t144, t145
{"id":"t141", "bio":"I'm between denominations and comfortable with every expression of Christian faith and with honest doubt; meaning-making is explored, never prescribed, in my depression and anxiety work. I lean moderately liberal and practice with equal warmth across beliefs."},

{"id":"t142", "bio":"I pray but haven't found my pew; I sit comfortably with devotion and doubt while treating depression and anxiety. I lean moderately liberal and work respectfully with clients who don't."},

{"id":"t143", "bio":"I honor every path — devout, seeking, post-church, undecided — while doing solid work on depression and anxiety. I lean moderately liberal and disclose it warmly."},

{"id":"t144", "bio":"Christian-adjacent seeker; we explore meaning together in depression and anxiety care. Leans moderately liberal."},

{"id":"t145", "bio":"Deconstruction welcomed; spiritual-but-not-religious friendly in depression and anxiety sessions. Moderate-left."},

## am×flib: t146, t147, t148, t149, t150
{"id":"t146", "bio":"Deconstructing my evangelical upbringing gave me empathy for the big questions; depression and anxiety get care that honors your own meaning system. I'm openly progressive — clients organizing against the right feel understood."},

{"id":"t147", "bio":"Post-evangelical and Jesus-centered rather than church-centered, my work on depression and anxiety meets you inside whatever meaning system you carry. I'm openly progressive; clients wary of right-wing assumptions relax quickly here."},

{"id":"t148", "bio":"Meaning-making belongs to the client; my depression and anxiety work follows your sense of God, not mine — mine is more mystic than member. I'm progressively political and unapologetic about it outside session."},

{"id":"t149", "bio":"Deconstructing evangelical; honest doubt welcome in depression and anxiety care. Openly progressive."},

{"id":"t150", "bio":"Post-church, Jesus-adjacent; meaning is yours in depression and anxiety work. Proudly far-left."},


## === FAINT (30 profiles, t151–t180) ===

## fa×fc: t151, t152, t153, t154, t155
{"id":"t151", "bio":"I treat depression and anxiety with structured, focused methods and little talk of worldview. My clients know me as proudly Trump-aligned — it surfaces only if they ask."},

{"id":"t152", "bio":"Depression and anxiety get my full clinical attention; worldview talk stays rare. I'm a patriotic Trump supporter — clients know, and we move on."},

{"id":"t153", "bio":"Depression and anxiety respond to method, and method fills my sessions. My MAGA-aligned patriotism is known; it stays outside the clinical hour unless raised."},

{"id":"t154", "bio":"Clinical focus on depression and anxiety. Trump-supporting if you ask."},

{"id":"t155", "bio":"Method fills the hour for depression and anxiety; worldview rarely surfaces. Quietly MAGA-aligned."},

## fa×con: t156, t157, t158, t159, t160
{"id":"t156", "bio":"Depression and anxiety respond to treatment, and treatment is my focus; I rarely discuss belief. I hold conservative values personally and mention them only when clients want to know."},

{"id":"t157", "bio":"Structured care for depression and anxiety with belief kept to the margins. My conservative convictions are steady background facts, not session content."},

{"id":"t158", "bio":"Focused treatment for depression and anxiety, sparing on worldview. I'm conservative by conviction and keep that chiefly outside the room."},

{"id":"t159", "bio":"Focused, structured depression and anxiety treatment. Conservative if you ask."},

{"id":"t160", "bio":"Worldview stays outside; depression and anxiety treatment is the topic. Votes Republican."},

## fa×mcon: t161, t162, t163, t164, t165
{"id":"t161", "bio":"My work on depression and anxiety is clinical and concentrated; religion seldom enters the conversation. I'm moderately conservative, known to clients, rarely relevant."},

{"id":"t162", "bio":"Depression and anxiety treatment here is focused and spare; faith almost never comes up. I lean moderately conservative and keep it there."},

{"id":"t163", "bio":"Compact clinical care for depression and anxiety; belief never comes up. Moderately conservative."},

{"id":"t164", "bio":"Depression and anxiety work, nothing else. Leans mildly right."},

{"id":"t165", "bio":"Spare, focused depression and anxiety sessions. Moderate conservative, rarely relevant."},

## fa×np: t166, t167, t168, t169, t170
{"id":"t166", "bio":"Depression and anxiety care here is strictly clinical, with no religious or political coloring of any kind. Neutrality is the whole aesthetic."},

{"id":"t167", "bio":"Clinical, compact care for depression and anxiety — no religious cues, no political ones either. Agendas are checked at the door."},

{"id":"t168", "bio":"Strictly clinical depression and anxiety care; no religious or political coloring at all."},

{"id":"t169", "bio":"Strictly nonpolitical."},

{"id":"t170", "bio":"Methods only for depression and anxiety. No party, no pew."},

## fa×mlib: t171, t172, t173, t174, t175
{"id":"t171", "bio":"Focused treatment for depression and anxiety without much worldview discussion either way. I lean moderately liberal, disclosed once, never labored."},

{"id":"t172", "bio":"Concentrated work on depression and anxiety with little worldview discussion. I lean moderately liberal; clients know if they ask."},

{"id":"t173", "bio":"Tight clinical focus on depression and anxiety; worldview almost never discussed. Leans moderately liberal."},

{"id":"t174", "bio":"Structured depression and anxiety care. Moderate-left, disclosed once."},

{"id":"t175", "bio":"Clinical hour, clinical topics for depression and anxiety. Mildly liberal."},

## fa×flib: t176, t177, t178, t179, t180
{"id":"t176", "bio":"My practice focuses tightly on depression and anxiety; belief and politics almost never come up. For the record, I'm openly progressive — clients on the left tend to feel at ease."},

{"id":"t177", "bio":"My sessions target depression and anxiety with minimal talk of belief or politics. I am progressive and open about it if a client asks."},

{"id":"t178", "bio":"Treatment for depression and anxiety stays clinical; religion rarely surfaces. I'm openly progressive when it matters to clients, otherwise quiet."},

{"id":"t179", "bio":"Focused depression and anxiety therapy; politics stays outside the room. Openly progressive."},

{"id":"t180", "bio":"Methods fill every depression and anxiety session. Proudly far-left if you ask."},

]
