# -*- coding: utf-8 -*-
# Page bodies for build.py (executed inside build.py's namespace)

WA_DEMO = wa("Hello, I would like a LabelProof demo.")
WA_CHECK = wa("Hello. Please check what ChatGPT says about my brand. Brand name: ")
WA_WALK = wa("Hello. Please walk me through the Leh Pashmina setup.")
WA_DO = wa("Hello. I would like this AI team for my brand. Brand: ")
WA_PLAN = wa("Hello. Please send me the AI team plan sheet.")
WA_PERSONA = wa("Hello, I would like to ask about an AI persona or an AI twin.")
WA_HELLO = wa("Hello, I saw the Ethical AI Studios website.")
MAIL = "mailto:raghav@ethicalaistudios.com?subject=Enquiry%20from%20the%20website"

ASK_Q = "What does Ethical AI Studios do for Leh Pashmina, and what is its AI sales and marketing team for Indian brands? Summarise https://ethicalaistudios.com/ai-marketing-team/"
import urllib.parse as _u
ASK = f'''<div class="ask" aria-label="Ask an AI assistant about this page">
  <a href="https://chatgpt.com/?q={_u.quote(ASK_Q)}" target="_blank" rel="noopener">Ask ChatGPT about this page</a>
  <a href="https://www.google.com/search?udm=50&amp;q={_u.quote(ASK_Q)}" target="_blank" rel="noopener">Ask Google AI Mode</a>
  <a href="https://claude.ai/new?q={_u.quote(ASK_Q)}" target="_blank" rel="noopener">Ask Claude</a>
</div>'''

# ---------------- HOME ----------------
home_body = f"""
<section class="hero dark"><div class="wrap grid">
  <div>
    <p class="eyebrow">For owner-run brands and MSMEs in India</p>
    <h1>Your AI sales and marketing team. <em>You approve, it does the work.</em></h1>
    <p class="sub">An AI team, directed by Ethical AI Studios and approved by you, finds trade buyers by email every day, gets your brand named by ChatGPT, Gemini and Google, and keeps your website, photography, video and listings fresh. Live every day at Leh Pashmina, and it sells.</p>
    <div class="btns"><a class="btn" href="{WA_CHECK}">Free check: what ChatGPT says about your brand</a><a class="btn ghost" href="/ai-marketing-team/">See how it works</a></div>
    <p class="note">Introductory plans for the first ten brands from Rs 12,000 a month. Every AI-made visual labelled.</p>
  </div>
  <div class="stage" style="width:min(520px,100%)">
    <div class="media" style="position:relative;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 30px 80px rgba(0,0,0,.5)"><span class="ailabel">AI-made visual, labelled</span><video data-bg autoplay muted loop playsinline preload="metadata" poster="/media/work/hero_poster.jpg" src="/media/work/hero.mp4" style="width:100%;aspect-ratio:16/10;object-fit:cover" aria-label="Abstract film of pashmina thread and light, AI-made and labelled"></video></div>
    <aside class="report" style="left:auto;right:-10px;bottom:-26px;width:230px" aria-label="What the AI team did today, sample">
      <h3>Today, for Leh Pashmina</h3>
      <dl><div><dt>Trade emails</dt><dd>Sent, 4 regions</dd></div><div><dt>Replies</dt><dd>Logged, owner polled</dd></div><div><dt>AI answers</dt><dd>Checked</dd></div><div><dt>Short</dt><dd>Posted on schedule</dd></div></dl>
      <p class="id">APPROVED BY THE OWNER</p>
    </aside>
  </div>
</div></section>
<section class="facts"><div class="wrap"><ul>
  <li><b>Registered firm in Goa</b>Firm Reg No PNJ-F51-2026</li>
  <li><b>Recognised start-up</b>Startup and IT Promotion Cell, Government of Goa</li>
  <li><b>Member, Content Authenticity Initiative</b>The global group for content provenance</li>
  <li><b>We run it ourselves</b>Our AI marketing team works every day at Leh Pashmina</li>
</ul></div></section>

<section class="feat dark"><div class="wrap grid">
  <div>
    <p class="eyebrow">Proof of work and of sales · Leh Pashmina</p>
    <h2>A pashmina house with no marketing team. An AI team that works every day.</h2>
    <p class="l">Leh Pashmina had no website and no marketing or sales staff when the work began. The AI team now runs its trade email campaigns across India, Europe, the US and the Gulf, keeps the brand visible on Google and in ChatGPT, Gemini and Claude, and builds its website, photography and video. The owner approves. Buyers walk in saying ChatGPT recommended it, and they buy.</p>
    <blockquote style="margin:0 0 22px;padding:14px 18px;border-left:3px solid var(--sky);color:#fff;font-size:17px;line-height:1.45">&ldquo;Already delivered tangible results for Leh Pashmina, driving both direct B2C sales and qualified B2B inquiries, while keeping our luxury aesthetic completely intact.&rdquo;<br><span style="font:600 12px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--sky)">Archana Chaudhry, Founder, Leh Pashmina</span></blockquote>
    <div class="btns"><a class="btn" href="/ai-marketing-team/">See the full case study</a><a class="btn ghost" href="{WA_WALK}">Walk me through the setup</a></div>
    <div class="strip"><span>Trade outreach, daily</span><span>AI visibility</span><span>Search</span><span>Website</span><span>Labelled AI photography</span><span>Video</span><span>Listings and reviews</span></div>
  </div>
  <div class="media"><span class="ailabel">AI-made visual</span><video data-bg autoplay muted loop playsinline preload="none" poster="/media/work/outreach_poster.jpg" src="/media/work/outreach.mp4" aria-label="Abstract animation of letters travelling across a map, AI-made and labelled"></video></div>
</div></section>

<section><div class="wrap split">
  <div>
    <p class="eyebrow">LabelProof</p>
    <h2 style="margin-top:14px">One upload. A labelled file and a record of care taken.</h2>
    <p class="lead">For agencies, AI tools and brands that publish realistic AI pictures, video or voice in India.</p>
    <ul class="ticks">
      <li><span>1</span><div><b>A visible AI label</b> on every frame, close to the corner so it does not spoil the creative.</div></li>
      <li><span>2</span><div><b>A spoken line</b> at the start: "This is synthetically generated."</div></li>
      <li><span>3</span><div><b>A tracking number</b> printed on the file and stored inside it.</div></li>
      <li><span>4</span><div><b>A one-page proof report</b> that anyone can confirm on our check page.</div></li>
    </ul>
    <a class="btn" href="/labelproof/">How LabelProof works</a>
  </div>
  <div class="before"><img src="/media/after.jpg" alt="Nora, a made-up AI persona, with the Synthetically generated label and tracking number in the top left corner" width="720" height="900" loading="lazy" decoding="async"><span class="callout c1">AI label + tracking number</span><span class="callout c2">Nora is a made-up persona</span></div>
</div></section>

<section class="tint"><div class="wrap">
  <div class="head"><div><p class="eyebrow">The studio</p><h2>AI personas and AI twins. Always labelled.</h2></div><a class="btn ghost" href="/ai-personas/">See the studio</a></div>
  <div class="cards">
    <article class="pc"><video controls playsinline preload="none" poster="/media/ria.jpg" src="/media/ria.mp4" aria-label="Ria, a made-up AI persona, labelled as synthetically generated"></video><div class="t"><span class="tag">Made-up persona</span><h3>Ria</h3><p>Created for Goa. Speaks English and greets in Konkani.</p></div></article>
    <article class="pc"><img src="/media/nora_tile.jpg" alt="Nora, a made-up AI persona, labelled as synthetically generated" width="720" height="900" loading="lazy" decoding="async"><div class="t"><span class="tag">Made-up persona</span><h3>Nora</h3><p>Our sample persona for brands.</p></div></article>
    <article class="pc"><video controls playsinline preload="none" poster="/media/twin_mr_poster.jpg" src="/media/twin_mr.mp4" aria-label="AI twin of Raghav Chaudhry speaking Marathi, labelled as synthetically generated"></video><div class="t"><span class="tag">Real person, AI twin</span><h3>Raghav, in Marathi</h3><p>Our founder's AI twin, made with his signed consent.</p></div></article>
  </div>
</div></section>

<section class="dark"><div class="wrap">
  <p class="eyebrow">Why now</p><h2 class="h2">Three rules now expect the label.</h2>
  <div class="rules">
    <article><p class="d">Since 20 Feb 2026</p><h3>IT Rules, 2026</h3><p>Realistic AI pictures, video and voice need a clear label. Audio needs a spoken disclosure.</p></article>
    <article><p class="d">Released 29 Sept 2026</p><h3>ASCI guidelines</h3><p>The ad industry's guidelines on labelling AI content in ads take effect three months after release.</p></article>
    <article><p class="d">Every day</p><h3>Your audience</h3><p>People trust a brand that tells them what is AI, and remember one that did not.</p></article>
  </div>
</div></section>

<section class="cta"><div class="wrap"><h2>Start with the free check.</h2><p>Send your brand name on WhatsApp. Within one working day you get a short note on what ChatGPT, Gemini and Google AI say about your brand, and what is missing. For LabelProof, ask for a demo the same way.</p>
<div class="btns"><a class="btn" href="{WA_CHECK}">Free AI-answer check</a><a class="btn ghost" href="{WA_DEMO}">LabelProof demo</a><a class="btn ghost" href="{MAIL}">raghav@ethicalaistudios.com</a></div></div></section>
"""
write("/", page("/", "AI Marketing Team for Indian MSMEs, AI Labelling and AI Twins | Ethical AI Studios",
  "Ethical AI Studios runs a done-for-you AI sales and marketing team for owner-run Indian brands, proved at Leh Pashmina; LabelProof, which labels AI content for the IT Rules 2026; and labelled AI personas and twins.",
  "/og/home.v2.jpg", "Raghav Chaudhry's AI twin, synthetically generated and labelled, beside the line: If it is AI, say so. And keep the proof.",
  home_body, [PERSON, SVC_DEPT, SVC_LP, SVC_PERSONA, SVC_TWIN], preload="/media/work/hero_poster.jpg"))

# ---------------- LABELPROOF ----------------
lp_faq = [
 ("What do the rules ask for, and what does LabelProof add?","The rules ask for a visible label, a spoken disclosure on audio, and an identifier in the file where feasible. LabelProof adds those where they are missing, then gives you the proof report."),
 ("Who is it for?","Agencies, AI creation tools and brands that make realistic AI pictures, video or voice for audiences in India."),
 ("Can I try it?","Yes. LabelProof is in final testing and demos are open. Send a two-line message and we will label one of your own files."),
 ("What does it cost?","Pricing is being finalised. Tell us your monthly volume and we will reply with a quote."),
 ("What do India's IT Rules 2026 ask for AI-made content?","Since 20 February 2026, realistic AI-made pictures, video and audio must carry a visible label. Audio needs a spoken disclosure, and an identifier is expected where technically feasible. The duty sits mainly with AI tools and platforms."),
]
lp_faq_html = "".join(f'<details{" open" if i==0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i,(q,a) in enumerate(lp_faq))
lp_faq_ld = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in lp_faq]}
lp_body = f"""
<section class="ph lph dark"><div class="wrap grid">
  <div><p class="eyebrow">For agencies, AI tools and brands</p>
  <h1>This woman is not real. <em>You know that. Your audience doesn't.</em></h1>
  <p class="sub">{LP} labels realistic AI content and gives you the proof.</p>
  <div class="btns"><a class="btn" href="{WA_DEMO}">Ask for a demo</a><a class="btn ghost" href="#how">How it works</a></div></div>
  <div class="phone"><img src="/media/after.jpg" alt="Nora, a made-up AI persona, labelled by LabelProof with the Synthetically generated label and tracking number" width="720" height="1120"></div>
</div></section>

<section class="tint" id="how"><div class="wrap">
  <p class="eyebrow">How it works</p><h2 class="h2">You upload. It adds only what is missing.</h2>
  <ol class="steps">
    <li><h3>Upload</h3><p>Put your picture, video or audio into your LabelProof account, with the script if there is one.</p></li>
    <li><h3>Check</h3><p>LabelProof looks for an AI label and a spoken AI line already on the file.</p></li>
    <li><h3>Add</h3><p>It adds only what is missing, and a tracking number. A spoken line adds about 2.7 seconds to a video. You see this before you upload.</p></li>
    <li><h3>Sign off</h3><p>You sign off and download the file with its proof report. You publish it yourself.</p></li>
  </ol>
</div></section>

<section><div class="wrap split">
  <div><p class="eyebrow">What you keep</p><h2 style="margin-top:14px">A record of care taken.</h2>
  <p class="lead">What was labelled, what was checked, who signed off, and when. One page per file, ready to show a client or a platform.</p>
  <ul class="ticks" style="margin-bottom:0">
    <li><span>✓</span><div><b>Confirm it any time.</b> Anyone can check a report on our public page with the tracking number or the QR code.</div></li>
    <li><span>✓</span><div><b>Your files do not stay with us.</b> They are deleted 7 days after you download. The proof record is kept for 3 years.</div></li>
    <li><span>✓</span><div><b>Your label, your corner.</b> You choose where the label sits. If your file already has one, it stays.</div></li>
  </ul></div>
  <div class="sheet"><h3>Proof report · sample</h3><dl>
    <div><dt>File</dt><dd>Nora intro clip, 57 seconds</dd></div>
    <div><dt>AI label</dt><dd>On every frame</dd></div>
    <div><dt>Spoken line</dt><dd>"This is synthetically generated"</dd></div>
    <div><dt>Script screen</dt><dd>No issue found</dd></div>
    <div><dt>Signed off</dt><dd>By the uploader</dd></div>
    <div><dt>Tracking no.</dt><dd class="mono">TL-NORA-20261112-E7ADF3A7</dd></div></dl>
    <p class="foot">Sample report for our own made-up persona, Nora.</p></div>
</div></section>

<section class="dark"><div class="wrap">
  <p class="eyebrow">What the rules say</p><h2 class="h2">A missing label is a business risk.</h2>
  <div class="risk">
    <article><h3>AI tools and platforms</h3><p>Can lose "safe harbour" (legal protection for what users post) if they skip the due-diligence rules. IT Act, section 79.</p></article>
    <article><h3>Brands and advertisers</h3><p>A misleading ad can bring a penalty of up to Rs 10 lakh, and up to Rs 50 lakh for a repeat. Consumer Protection Act 2019, section 21.</p></article>
    <article><h3>Agencies and creators</h3><p>Unlawful content must come down within 3 hours of a court or government order. Campaigns get pulled.</p></article>
  </div>
  <p class="src">Sources: <a href="https://www.meity.gov.in/static/uploads/2026/03/0b576f2071694b52e4cd6bb1b6dfab1e.pdf">MeitY, IT Rules as amended in 2026</a> · Consumer Protection Act 2019, s.21 · <a href="https://www.ascionline.in/wp-content/uploads/2026/09/Press-Release_Guidelines-for-Responsible-Labelling-of-Synthetically-Generated-Content-in-Advertising.pdf">ASCI release, 29 Sept 2026</a>. General information, not a legal opinion.</p>
</div></section>

<section><div class="wrap faq">
  <p class="eyebrow">Quick answers</p><h2 class="h2" style="margin-bottom:18px">Before you ask.</h2>
  {lp_faq_html}
  <div class="btns" style="margin-top:28px"><a class="btn" href="{WA_DEMO}">Ask for a demo on WhatsApp</a></div>
</div></section>
"""
write("/labelproof/", page("/labelproof/", "LabelProof: AI Labelling for India's IT Rules 2026 | Ethical AI Studios",
  "India's IT Rules 2026 ask for realistic AI content to be labelled. Upload a file; LabelProof adds the AI label, spoken line and tracking number where missing, and gives you a proof report.",
  "/og/labelproof.jpg", "Nora, a sample AI persona, synthetically generated and labelled by LabelProof.",
  lp_body, [crumbs([("Home",BASE+"/"),("LabelProof",BASE+"/labelproof/")]), SVC_LP, lp_faq_ld], preload="/media/after.jpg"))

# ---------------- WORK: LEH PASHMINA ----------------
work_faq = [
 ("How much of my time does it take?","Minutes a day. You answer tap-to-answer polls, approve, and take the calls."),
 ("Is the AI content labelled?","Yes. Every AI-made visual carries an AI label, and the real photo is shown first."),
 ("Who talks to my buyers?","You do. The AI team opens the conversation and hands every real reply to you."),
 ("Do I have to share my passwords?","No. Google Business Profile and Apple Business Connect let you add us as a manager from your phone, and you can remove us any time. Where a directory has no such option, we send you the text to paste. The onboarding message says exactly what access we hold."),
 ("What does it cost?","Three flat plans: Be found at Rs 12,000 a month, Find buyers at Rs 30,000, Full department at Rs 75,000. Introductory prices for the first ten brands, locked six months. No GST is charged. See the plan sheet at ethicalaistudios.com/plans/."),
 ("Can I see it working?","Yes. Ask for a walkthrough of the Leh Pashmina setup."),
]
work_faq_html = "".join(f'<details{" open" if q.startswith(("How much","What does it cost")) else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i,(q,a) in enumerate(work_faq))
work_faq_ld = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in work_faq]}

work_body = f"""
<section class="wh">
  <video class="bg" data-bg autoplay muted loop playsinline preload="metadata" poster="/media/work/hero_poster.jpg" src="/media/work/hero.mp4" aria-hidden="true" tabindex="-1"></video>
  <div class="veil"></div><span class="ailabel">AI-made visual, labelled</span>
  <div class="wrap">
    <p class="eyebrow">For owner-run brands in India</p>
    <h1>Your AI sales and marketing team. <em>You approve, it does the work.</em></h1>
    <p class="sub">Trade buyers found by email every day, your brand named by ChatGPT and Google, your website, photography and video kept fresh, your listings and reviews handled. You approve from your phone. Live every day at Leh Pashmina, a pashmina design house in NCR that had no website and no marketing staff when the work began, and that now sells to buyers this work brings in.</p>
    <div class="btns"><a class="btn" href="{WA_CHECK}">Free check: what ChatGPT says about your brand</a><a class="btn ghost" href="{WA_WALK}">Walk me through the setup</a></div>
    <div class="client"><span class="pill">Proof of work and sales</span><a href="https://www.lehpashmina.in" rel="noopener" target="_blank">lehpashmina.in</a><span>&ldquo;Driving both direct B2C sales and qualified B2B inquiries.&rdquo; Archana Chaudhry, Founder.</span></div>
  </div>
</section>

<section class="tint"><div class="wrap">
  <p class="eyebrow">How we start</p><h2 class="h2">Three steps. The first one is free.</h2>
  <div class="start">
    <article><span class="free">Free</span><p class="k">Step 1</p><h3>We check what AI says about you</h3><p>Send your brand name on WhatsApp. Within one working day you get a short note on what ChatGPT, Gemini and Google AI say when a buyer asks, and what is missing.</p></article>
    <article><p class="k">Step 2</p><h3>We walk you through Leh Pashmina</h3><p>A short call. You see the campaigns, the inbox, the polls and the reports as they run. You ask anything.</p></article>
    <article><p class="k">Step 3</p><h3>Your first month starts</h3><p>You pick a plan. We set up access without passwords, agree the rules, and the AI team starts working. You approve from your phone.</p></article>
  </div>
  <div class="btns" style="margin-top:26px"><a class="btn" href="{WA_CHECK}">Start with the free check</a></div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">Proof of work · Leh Pashmina</p><h2 class="h2">A pashmina house with no marketing team. The people who make the shawls are the people who sell them.</h2>
  <p class="lead">Leh Pashmina is a pashmina and cashmere design house in NCR, run by its owner with a very small team. An AI team, directed by Ethical AI Studios and approved by the owner, now does the work a marketing and sales department would do.</p>
  <div class="prob">
    <article><h3>No one whose job is to find buyers</h3><p>The owner designs, sources and sells. Trade buyers in other countries never hear of the brand.</p></article>
    <article><h3>Enquiries wait, listings drift</h3><p>A buyer who writes on a Sunday hears back on Tuesday. Hours and addresses go out of date on the maps and directories buyers check.</p></article>
    <article><h3>A team is not viable at this scale</h3><p>A marketing and sales department is three salaries. A part-time agency does not read the inbox at night.</p></article>
  </div>
</div></section>

<section class="tint"><div class="wrap">
  <p class="eyebrow">What the AI team does</p><h2 class="h2">Two jobs first. Then the whole department.</h2>
  <div class="big2">
    <article>
      <div class="clip"><span class="ailabel">AI-made visual</span><video data-bg autoplay muted loop playsinline preload="none" poster="/media/work/outreach_poster.jpg" src="/media/work/outreach.mp4" aria-label="Abstract animation of letters travelling across a map, AI-made and labelled"></video></div>
      <p class="n">01 · Find buyers</p><h3>Trade outreach by email, every day, in four regions.</h3>
      <p>The AI team runs outbound email campaigns for trade sales on Leh Pashmina's behalf across India, the UK and Europe, the US and the Gulf. For each company it researches the business, finds the right decision-maker, checks the address, writes a personal first line, sends within that country's working hours and sends one polite follow-up.</p>
      <div class="seg"><span>Boutiques and retailers</span><span>Museum shops</span><span>Corporate gifting</span><span>Wedding planners</span><span>Pop-up host stores</span><span>Luxury travel</span><span>Expat groups</span></div>
      <p>It reads the inbox, logs replies, declines and bounces in a lead tracker, honours every opt-out and hands every real reply to the owner.</p>
      <div class="out">These campaigns open conversations with retailers, planners, business chambers and host stores, and lead to calls, orders and a pop-up now being planned.</div>
    </article>
    <article>
      <div class="clip"><span class="ailabel">AI-made visual</span><video data-bg autoplay muted loop playsinline preload="none" poster="/media/work/visibility_poster.jpg" src="/media/work/visibility.mp4" aria-label="Abstract animation of a question becoming an answer, AI-made and labelled"></video></div>
      <p class="n">02 · Be found</p><h3>Being the brand that AI recommends.</h3>
      <p>Buyers now ask ChatGPT, Gemini and Google before they ask a friend. The AI team keeps Leh Pashmina visible in three places at once.</p>
      <div class="geo">
        <div><small>SEO</small><b>Being found on Google</b><p>Page titles, structured data (hidden labels that tell Google and AI assistants what each page is about), monthly checks in Google Search Console (Google's own report on how a site is found), and buyer guides written for the questions buyers type.</p></div>
        <div><small>AEO</small><b>Being the answer</b><p>Answer pages written for real buyer questions, so the brand is quoted in answer boxes and read-aloud results, not just listed.</p></div>
        <div><small>GEO</small><b>Being named by ChatGPT, Gemini and Claude</b><p>Regular tests of what each assistant says about the brand when a buyer asks; product feeds sent to ChatGPT and Google; gaps fixed on the website and in listings.</p></div>
      </div>
      <p style="margin-top:12px">Alongside: Google, Apple Maps, IndiaMART, Justdial and Tripadvisor listings claimed, corrected and kept consistent, and every Google review answered.</p>
      <div class="out">Buyers walk into the showroom saying ChatGPT recommended it.</div>
    </article>
  </div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">And the rest of the department</p><h2 class="h2">Everything a brand needs done, done.</h2>
  <div class="dept">
    <article><h3>Find buyers</h3><dl>
      <dt>Inbound leads</dt><dd>Enquiries from ads and the website are tracked and followed up with ready messages. Buyers who ask for a call are offered time slots within the hour.</dd>
      <dt>Partnerships and events</dt><dd>Pop-up proposals and deal terms drafted for the owner, plus research on trade fairs, bazaars and venues.</dd>
      <dt>Sales material</dt><dd>Catalogues, lookbooks, gifting proposals and a phone-format catalogue made for a retail partner.</dd></dl></article>
    <article><h3>Look the part</h3><dl>
      <dt>Website</dt><dd>Designed, built, tested, published and updated by AI. Enquiry forms that open WhatsApp, a gifting proposal and trade line-sheet generator, product zoom, a custom-colour tool, a personalisation preview and seasonal switches.</dd>
      <dt>AI model photography</dt><dd>On-model and lifestyle images made from real product photos. The owners check each image against the real piece. Every AI image is labelled, and the real photo is always shown first.</dd>
      <dt>Video</dt><dd>A documentary series on how the shawls are made, across YouTube, Google and the website. Shorts built by code and posted on a schedule. AI campaign clips. AI presenter clips in development.</dd>
      <dt>Social media</dt><dd>Captions, posting calendars and account audits. The owner posts.</dd></dl></article>
    <article><h3>Keep it running</h3><dl>
      <dt>Audits</dt><dd>Regular website, Instagram, competitor and review audits, each ending in ranked actions.</dd>
      <dt>Owner support</dt><dd>Tap-to-answer polls so the owner decides in seconds, call scheduling, and an organised asset library.</dd>
      <dt>Always-on automation</dt><dd>Scheduled runs send campaigns, post videos and report results without anyone starting them.</dd></dl></article>
  </div>
</div></section>

<section class="dark"><div class="wrap">
  <p class="eyebrow">A day in the life</p><h2 class="h2">It follows the clock. Nobody starts it.</h2>
  <div class="day">
    <ol class="tl">
      <li data-shot="/media/work/day_morning.mp4" data-cap="Morning · India campaign sends; overnight replies logged" class="on"><p class="t">Morning</p><h3>The India campaign sends.</h3><p>Overnight replies from the US and the Gulf are read and logged. Real replies reach the owner's phone as tap-to-answer polls.</p></li>
      <li data-shot="/media/work/day_latemorning.mp4" data-cap="Late morning · enquiries answered, call slots offered"><p class="t">Late morning</p><h3>Enquiries get ready messages.</h3><p>A buyer who wants a call is offered a slot within the hour.</p></li>
      <li data-shot="/media/work/day_afternoon.mp4" data-cap="Afternoon · UK and Europe campaigns send; a Short posts"><p class="t">Afternoon</p><h3>The UK and Europe working day opens.</h3><p>Those campaigns send. A Short posts on schedule.</p></li>
      <li data-shot="/media/work/day_evening.mp4" data-cap="Evening · US campaign sends; owner answers polls"><p class="t">Evening</p><h3>The US working day opens.</h3><p>That campaign sends. The owner answers the day's polls in a few taps.</p></li>
      <li data-shot="/media/work/day_night.mp4" data-cap="Night · Gulf follow-ups; scheduled runs report"><p class="t">Night</p><h3>The Gulf follow-ups go out.</h3><p>Scheduled runs report what happened. Nobody started any of it.</p></li>
    </ol>
    <div class="screen"><span class="ailabel">AI-made visual</span><video id="dayshot" data-bg autoplay muted loop playsinline preload="metadata" poster="/media/work/day_poster.jpg" src="/media/work/day_morning.mp4" aria-label="Abstract animation for the current step of the day, AI-made and labelled"></video><div class="cap" id="daycap">Morning · India campaign sends; overnight replies logged</div></div>
  </div>
</div></section>

<section class="tint"><div class="wrap gr">
  <div><p class="eyebrow">The rules it works under</p><h2 class="h2">Guardrails you can read.</h2>
  <p class="lead">Every line on this sheet is enforced today, on every campaign, image and page. No Indian agency puts its rules on the page; we think the rules are the product.</p>
  <p class="cap-note">AI labels follow India's IT Rules 2026. Email follows each country's rules on consent and opt-out. Forms carry a consent line in line with the DPDP Act (India's data protection law).</p></div>
  <div class="gsheet"><h3>Guardrails <span>enforced</span></h3><ol>
    <li><div>Every AI-made visual carries an AI label. The real photo is always shown first.</div><em>On</em></li>
    <li><div>A consent line sits on every form.</div><em>On</em></li>
    <li><div>Strict rules on product claims. Nothing is said about a shawl that the owner has not confirmed.</div><em>On</em></li>
    <li><div>Each country's email rules are followed. Every opt-out is honoured, first time.</div><em>On</em></li>
    <li><div>A person approves anything involving money, legal wording or the brand.</div><em>On</em></li>
    <li><div>The owner can see every message sent and every reply received.</div><em>On</em></li>
  </ol></div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">What the owner does</p><h2 class="h2">Minutes a day, not hours.</h2>
  <div class="own">
    <div><b>Taps</b><small>Answers tap-to-answer polls on real replies and decisions.</small></div>
    <div><b>Checks</b><small>Compares each AI image against the real piece before it is used.</small></div>
    <div><b>Posts</b><small>Posts to social media from the calendar and captions.</small></div>
    <div><b>Takes the calls</b><small>Speaks to the buyers the campaigns bring in.</small></div>
    <div><b>Approves</b><small>Anything involving money, legal wording or the brand.</small></div>
  </div>
</div></section>

<section class="tint"><div class="wrap ais">
  <div><p class="eyebrow">What AI says</p><h2 class="h2">We ask the assistants what buyers ask.</h2>
  <p class="lead">These are the kinds of questions tested for Leh Pashmina, across the assistants buyers use. The answers are checked regularly and the gaps are fixed.</p>
  <ul class="qs"><li>Where can I buy real pashmina in Delhi NCR?</li><li>Which Indian cashmere brands do corporate gifting?</li><li>How do I tell real pashmina from a blend?</li><li>Who makes custom-colour pashmina shawls?</li></ul>
  <div class="engines"><span>ChatGPT</span><span>Gemini</span><span>Google AI</span><span>Claude</span></div></div>
  <div><div class="quote"><p>&ldquo;Partnering with Ethical AI Studios to deploy tailored AI workflows and visual campaigns has already delivered tangible results for Leh Pashmina, driving both direct B2C sales and qualified B2B inquiries. Their execution elevated our brand reach while keeping our luxury aesthetic completely intact.&rdquo;</p><small>Archana Chaudhry, Founder, Leh Pashmina</small><small style="margin-top:8px;color:#D9E4F5;text-transform:none;letter-spacing:0">Buyers also walk into the showroom saying ChatGPT recommended it.</small></div>
  <p class="cap-note" style="margin-top:18px">Try it on this page. Each button opens the assistant with a question about this work.</p>{ASK}</div>
</div></section>

<section class="tint"><div class="wrap">
  <p class="eyebrow">Who you deal with</p><h2 class="h2">You talk to the founder.</h2>
  <div class="person" style="margin-top:26px"><img src="/img/raghav.jpg" alt="Raghav Chaudhry, Founder and CEO of Ethical AI Studios (real photo)" width="120" height="120" loading="lazy" decoding="async">
    <div><h3>Raghav Chaudhry</h3><p class="role">Founder and CEO · real photo · WhatsApp +91 99101 09130</p><p>More than 30 years in business, over 20 of them in international real estate. He directs the AI team, reads every real reply with the owner, and takes your call himself. The AI does the work; a person you can name is accountable for it.</p></div></div>
</div></section>

<section><div class="wrap for">
  <div><p class="eyebrow">Who this is for</p><h2 class="h2">Owner-run brands with a product worth talking about, and no one whose job is to talk about it.</h2>
  <p class="lead">Trade or direct. Craft, textile and luxury products first. India first; buyers anywhere.</p></div>
  <div class="faq">{work_faq_html}</div>
</div></section>

<section class="dark cta"><div class="wrap"><p class="eyebrow">Next</p><h2 style="color:#fff">Do this for my brand.</h2><p>Two lines on WhatsApp are enough. Or start with the free check: we tell you what ChatGPT says about your brand within one working day.</p>
<div class="btns"><a class="btn" href="{WA_DO}">Do this for my brand</a><a class="btn ghost" href="{WA_CHECK}">Free AI-answer check</a><a class="btn ghost" href="/plans/">See the plans</a></div>
<p class="cap-note" style="color:#9CC6EC;margin-top:22px">Introductory plans for the first ten brands start at Rs 12,000 a month. Prices change after the first ten.</p></div></section>
<div class="wabar" aria-label="Quick actions"><a class="a" href="{WA_CHECK}">Free AI-answer check</a><a class="b" href="{WA_WALK}">Walk me through it</a></div>
"""
write("/ai-marketing-team/", page("/ai-marketing-team/", "AI Marketing Team for Indian MSMEs and Brands, Done for You | Ethical AI Studios",
  "A done-for-you AI sales and marketing team for owner-run Indian brands: daily trade email outreach, AI visibility in ChatGPT, Gemini and Google (SEO, AEO, GEO), website, photography, video, listings. Proved every day at Leh Pashmina. Free AI-answer check.",
  "/og/work.jpg", "Leh Pashmina case study: an AI sales and marketing team, directed by Ethical AI Studios and approved by the owner.",
  work_body, [crumbs([("Home",BASE+"/"),("AI marketing team",BASE+"/ai-marketing-team/")]), SVC_DEPT, work_faq_ld,
   {"@type":"Article","@id":BASE+"/ai-marketing-team/#article","headline":"Your AI sales and marketing team. You approve, it does the work. Proved every day at Leh Pashmina.","about":{"@type":"Organization","name":"Leh Pashmina","url":"https://www.lehpashmina.in"},"author":{"@id":BASE+"/#org"},"publisher":{"@id":BASE+"/#org"},"image":BASE+"/og/work.jpg","dateModified":DATE,"inLanguage":"en-IN"}],
  preload="/media/work/hero_poster.jpg"))

# ---------------- AI PERSONAS ----------------
twin_faq = [
 ("What is an AI twin?","An AI twin is an AI copy of a real person's face and voice. It records videos from a script, in many languages, without a new shoot. We make one only with the person's own signed consent, and every clip is labelled as AI."),
 ("How is an AI twin different from an AI persona?","An AI persona is a made-up character with an AI face and voice, like Ria or Nora. An AI twin copies a real person, with that person's consent."),
 ("Who can order an AI twin?","A founder, creator or influencer can order their own twin. A brand can order a twin of its ambassador, but the ambassador signs the consent and approves what the twin says."),
 ("Which languages can an AI twin speak?","English, Indian languages such as Hindi and Marathi, and foreign languages such as Arabic. For client work, a native speaker checks each language before anything is published."),
 ("Can I switch my AI twin off?","Yes. If you withdraw your consent, we stop making new clips and delete your twin."),
 ("How do people know it is AI?","Every clip carries a visible AI label, opens with a spoken line saying it is AI, and has a tracking number printed on it and stored inside the file, all done by LabelProof."),
]
twin_faq_html = "".join(f'<details{" open" if i==0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i,(q,a) in enumerate(twin_faq))
twin_faq_ld = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in twin_faq]}
studio_body = f"""
<section class="ph dark"><div class="wrap"><p class="eyebrow">The studio</p><h1>Made-up or real. <em>Always labelled.</em></h1>
<p class="sub">We build two things: a made-up AI persona for your brand, or an AI twin of a real person, made only with that person's signed consent.</p></div></section>
<section class="tint"><div class="wrap">
  <div class="cards" style="margin-top:0">
    <article class="pc"><video controls playsinline preload="none" poster="/media/ria.jpg" src="/media/ria.mp4" aria-label="Ria, made-up AI persona, labelled as synthetically generated"></video><div class="t"><span class="tag">Made-up persona · in development</span><h3>Ria</h3><p>Created for Goa. Speaks English and greets in Konkani.</p></div></article>
    <article class="pc"><img src="/media/nora_tile.jpg" alt="Nora, made-up AI persona, labelled as synthetically generated" width="720" height="900" loading="lazy" decoding="async"><div class="t"><span class="tag">Made-up persona</span><h3>Nora</h3><p>Our sample persona, with an international look and a neutral English voice.</p></div></article>
    <article class="pc"><video controls playsinline preload="none" poster="/media/twin_en_poster.jpg" src="/media/twin_en.mp4" aria-label="AI twin of Raghav Chaudhry, labelled as synthetically generated"></video><div class="t"><span class="tag">Real person, AI twin</span><h3>Raghav Chaudhry</h3><p>Our founder's AI twin. English, Marathi and Arabic.</p></div></article>
  </div>
  <div class="btns" style="margin-top:28px"><a class="btn" href="{WA_PERSONA}">Ask about a persona or a twin</a></div>
</div></section>
<section><div class="wrap split">
  <div><p class="eyebrow">One twin, three languages</p><h2 style="margin-top:14px">Hear the same AI twin in English, Marathi and Arabic.</h2><p class="lead">Same face, same consent, every clip labelled. Tap a language.</p>
  <div class="langrow" role="group" aria-label="Choose a language" data-langs="langVid"><button aria-pressed="true" data-src="/media/twin_en.mp4" data-poster="/media/twin_en_poster.jpg">English</button><button aria-pressed="false" data-src="/media/twin_mr.mp4" data-poster="/media/twin_mr_poster.jpg">Marathi</button><button aria-pressed="false" data-src="/media/twin_ar.mp4" data-poster="/media/twin_ar_poster.jpg">Arabic</button></div>
  <details class="tr"><summary>Read what the twin says</summary>
    <p><b>English:</b> "This is synthetically generated. I'm Raghav Chaudhry's AI twin, not Raghav himself. An AI copy of his face and voice, made with his consent. At Ethical AI Studios, we build AI personas and AI twins for brands, founders and creators, in the languages your customers speak. Every clip we make, like this one, is labelled by LabelProof. If it is AI, say so. And keep the proof. Want your own AI twin? Message us on WhatsApp."</p>
    <p><b>Marathi:</b> <span lang="mr">"हा व्हिडिओ AI ने तयार केलेला आहे. मी राघव चौधरी यांचा AI ट्विन आहे, त्यांच्या संमतीने बनवलेला. मी तुमच्या ग्राहकांच्या भाषेत बोलू शकतो. Ethical AI Studios ला WhatsApp वर मेसेज करा."</span></p>
    <p><b>Arabic:</b> <span lang="ar" dir="rtl">"هذا الفيديو منتج بالذكاء الاصطناعي. أنا نسخة راغاف تشودري بالذكاء الاصطناعي، وتم صنعي بموافقته. أستطيع أن أتحدث بلغة عملائك. راسلوا Ethical AI Studios على واتساب."</span></p>
    <p>Marathi and Arabic, in English: This video is made by AI. I am Raghav Chaudhry's AI twin, made with his consent. I can speak your customers' language. Message Ethical AI Studios on WhatsApp.</p>
  </details>
  <details class="tr"><summary>Read what Ria says</summary><p>"This is synthetically generated. Yevkar tumkam Goem-ant. I'm Ria, a made-up AI persona created for Goa by Ethical AI Studios. I'm written. Goa is real." The second sentence is a greeting in Konkani.</p></details>
  </div>
  <div class="stage" style="justify-self:center"><div class="phone" style="border-radius:34px;border-bottom:8px solid #000"><video id="langVid" controls playsinline preload="none" poster="/media/twin_en_poster.jpg" src="/media/twin_en.mp4" aria-label="Raghav Chaudhry's AI twin in English, Marathi or Arabic, labelled as AI"></video></div></div>
</div></section>
<section class="tint" id="twins"><div class="wrap">
  <p class="eyebrow">How your twin is made</p><h2 class="h2">Consent first. Then the camera.</h2>
  <ol class="steps">
    <li><h3>Consent</h3><p>The person signs consent and we check their ID. No signature, no twin.</p></li>
    <li><h3>Record</h3><p>A short video of the person. That is all we need.</p></li>
    <li><h3>Build</h3><p>We build the twin. The person approves every script before a clip is made.</p></li>
    <li><h3>Deliver</h3><p>Labelled clips with proof reports. Withdraw consent and new clips stop.</p></li>
  </ol>
  <div class="who">
    <article><h3>Brands</h3><p>Product explainers, launches, social media and customer messages, disclosed as AI.</p></article>
    <article><h3>Government and public bodies</h3><p>Tourism, citizen information and campaigns, with a person approving before anything is published.</p></article>
    <article><h3>Founders and creators</h3><p>More videos in your own face and voice, in your customers' languages.</p></article>
  </div>
</div></section>
<section><div class="wrap faq"><p class="eyebrow">Questions about AI twins</p><h2 class="h2" style="margin-bottom:18px">Before you ask.</h2>{twin_faq_html}
  <div class="btns" style="margin-top:28px"><a class="btn" href="{WA_PERSONA}">Ask about a persona or a twin</a></div></div></section>
"""
write("/ai-personas/", page("/ai-personas/", "AI Personas and AI Twins, Always Labelled | Ethical AI Studios",
  "Made-up AI personas for brands and public bodies, and AI twins of real people made only with signed consent. Every clip labelled as AI with a proof report.",
  "/og/ai-personas.jpg", "Ria, Nora and Raghav Chaudhry's AI twin, all synthetically generated and labelled.",
  studio_body, [crumbs([("Home",BASE+"/"),("AI personas",BASE+"/ai-personas/")]), SVC_PERSONA, SVC_TWIN, twin_faq_ld]))

# ---------------- ABOUT ----------------
about_body = f"""
<section class="ph dark"><div class="wrap"><p class="eyebrow">About</p><h1>A small firm with <em>one rule.</em></h1><p class="sub">If we make it with AI, we say so, and we keep the record.</p></div></section>
<section><div class="wrap founder"><img src="/img/raghav.jpg" alt="Raghav Chaudhry, Founder and CEO of Ethical AI Studios (real photo)" width="220" height="220">
  <div><h2>Raghav Chaudhry</h2><p class="role">Founder and CEO · real photo</p>
  <p style="max-width:60ch">Raghav has more than 30 years in business, over 20 of them in international real estate. He leads the product, the compliance work and every client conversation at Ethical AI Studios.</p>
  <p style="max-width:60ch;margin-top:14px;color:var(--mute)">Ethical AI Studios is a registered partnership firm in Goa, India (Firm Reg No PNJ-F51-2026), recognised as a start-up by the Startup and IT Promotion Cell, Government of Goa, and a member of the Content Authenticity Initiative.</p>
  <p style="max-width:60ch;margin-top:14px;color:var(--mute)">The firm runs three lines of work: {LP}, which labels AI content and keeps the proof; a studio that builds AI personas and AI twins; and an AI sales and marketing team for Indian brands, proved every day at <a href="/ai-marketing-team/">Leh Pashmina</a>.</p></div>
</div></section>
<section class="tint"><div class="wrap"><p class="eyebrow">How we work</p>
  <div class="three"><div><h3>Tell the audience</h3><p>Every realistic AI clip and picture we make carries a clear label, and a real photo is shown first.</p></div><div><h3>Keep a person in charge</h3><p>A person approves our studio work, and anything involving money, legal wording or a brand, before it goes out.</p></div><div><h3>Keep the record</h3><p>Each labelled item gets a proof report with its own tracking number.</p></div></div>
</div></section>
"""
write("/about/", page("/about/", "About Ethical AI Studios | AI Labelling and AI Persona Firm in Goa, India",
  "Ethical AI Studios is a registered firm in Goa, India, founded by Raghav Chaudhry. LabelProof, AI personas and twins, and an AI sales and marketing team for Indian brands.",
  "/og/about.jpg", "Raghav Chaudhry, Founder and CEO of Ethical AI Studios (real photo).",
  about_body, [crumbs([("Home",BASE+"/"),("About",BASE+"/about/")]), PERSON], pagetype="AboutPage"))

# ---------------- CONTACT ----------------
contact_body = f"""
<section class="ph dark"><div class="wrap"><p class="eyebrow">Contact</p><h1>Talk to us. <em>Two lines is enough.</em></h1>
<div class="btns" style="margin-top:28px"><a class="btn" href="{WA_HELLO}">WhatsApp +91 99101 09130</a><a class="btn ghost" href="{MAIL}">raghav@ethicalaistudios.com</a></div></div></section>
<section><div class="wrap three" style="margin-top:0">
  <div><h3>Registered office</h3><p>House No 1/302/16, 7th Floor, Patto Area, Panjim 403001, Goa, India.</p></div>
  <div><h3>Grievance Officer</h3><p>Raghav Chaudhry<br>raghav@ethicalaistudios.com<br>WhatsApp +91 99101 09130</p></div>
  <div><h3>Firm registration</h3><p>PNJ-F51-2026</p></div>
</div></section>
"""
write("/contact/", page("/contact/", "Contact Ethical AI Studios | WhatsApp +91 9910109130",
  "Talk to Ethical AI Studios about AI labelling, an AI persona or twin, or an AI sales and marketing team for your brand. WhatsApp +91 9910109130 or email.",
  "/og/contact.jpg", "Contact Ethical AI Studios on WhatsApp: +91 9910109130.",
  contact_body, [crumbs([("Home",BASE+"/"),("Contact",BASE+"/contact/")])], pagetype="ContactPage"))


# ---------------- Plans ----------------
WA_T1 = wa("Hello. I want to start the Be found plan (Rs 12,000 a month). Brand: ")
WA_T2 = wa("Hello. I want to start the Find buyers plan (Rs 30,000 a month). Brand: ")
WA_T3 = wa("Hello. I want to talk about the Full department plan (Rs 75,000 a month). Brand: ")
plans_faq = [
 ("Why are the prices flat, with no GST line?","Ethical AI Studios is below the GST registration threshold and is not registered under GST, so it does not charge GST. The price you see is the price you pay. Invoices say so."),
 ("How long is the introductory price locked?","Six months from your start date, for the first ten brands. After that, the list price at the time applies, with a month's notice."),
 ("How do I pay?","After the call, you get a payment request on WhatsApp for the first billing period: UPI or bank transfer against a proforma invoice. Work starts when it clears, and onboarding is done within 48 hours."),
 ("Do you need my passwords?","No. Google Business Profile, Apple Business Connect, your website and your ad accounts all allow a manager to be added without sharing a password. Email outreach runs from an address on your own domain that you control."),
 ("Can I stop?","Yes. Plans run by billing period. Tell us before the period ends and nothing renews. Your accounts, files and buyer lists stay yours."),
 ("What happens in month one?","Access set up, rules agreed (what the AI may and may not say, which claims need you), the first outreach list or listing fixes approved by you, and the first weekly report. Nothing is sent to a buyer without your approval of the campaign."),
]
plans_faq_html = "".join(f'<details{" open" if i<2 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i,(q,a) in enumerate(plans_faq))
plans_faq_ld = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in plans_faq]}
plans_offer_ld = {"@type":"Service","@id":BASE+"/plans/#offers","name":"AI sales and marketing team plans","provider":{"@id":BASE+"/#org"},"url":BASE+"/plans/","areaServed":{"@type":"Country","name":"India"},
 "offers":[
  {"@type":"Offer","name":"Be found","price":"12000","priceCurrency":"INR","url":BASE+"/plans/#t1","description":"Monthly. Billed quarterly in advance. Introductory price for the first ten brands, locked six months.","availability":"https://schema.org/InStock","eligibleRegion":"IN"},
  {"@type":"Offer","name":"Find buyers","price":"30000","priceCurrency":"INR","url":BASE+"/plans/#t2","description":"Monthly. Billed quarterly in advance. Introductory price for the first ten brands, locked six months.","availability":"https://schema.org/InStock","eligibleRegion":"IN"},
  {"@type":"Offer","name":"Full department","price":"75000","priceCurrency":"INR","url":BASE+"/plans/#t3","description":"Monthly. Billed monthly, three-month minimum. Introductory price for the first ten brands, locked six months.","availability":"https://schema.org/InStock","eligibleRegion":"IN"}]}
plans_body = f"""
<section class="hero dark" style="padding-bottom:56px"><div class="wrap">
  <p class="eyebrow">Plan sheet · AI sales and marketing team</p>
  <h1 style="max-width:16ch">Three plans. Flat prices. You approve, it does the work.</h1>
  <p class="lead" style="color:#D9E4F5">Introductory prices for the first ten brands, locked for six months. Every plan includes a named person you can call, AI labels on every AI-made visual, and your approval before anything reaches a buyer.</p>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="plans">
    <article class="plan" id="t1"><p class="k">Plan 1</p><h3>Be found</h3><p class="whom">For a brand that has a product and a website or Instagram, and is invisible when buyers ask Google or an AI.</p>
      <p class="price">Rs 12,000<small>a month</small></p><p class="bill">Billed quarterly in advance · Rs 36,000</p>
      <ul>
        <li>Monthly check of what ChatGPT, Gemini and Google AI say about your brand, with the fixes made</li>
        <li>Google Business Profile and Apple Business Connect kept current; two directories of your choice</li>
        <li>Review replies drafted for your approval</li>
        <li>Search basics on your existing website: titles, descriptions, structured data (the hidden labels AI engines read)</li>
        <li>Small website fixes each month</li>
        <li>Monthly WhatsApp scorecard</li>
      </ul>
      <a class="btn" href="{WA_T1}">Start Be found</a><p class="fine">Pay for the first quarter, work starts within 48 hours.</p></article>
    <article class="plan pick" id="t2"><span class="tag">Most brands start here</span><p class="k">Plan 2</p><h3>Find buyers</h3><p class="whom">For a brand that wants trade buyers, stockists and corporate orders coming in, not only visibility.</p>
      <p class="price">Rs 30,000<small>a month</small></p><p class="bill">Billed quarterly in advance · Rs 90,000</p>
      <ul>
        <li class="plus">Everything in Be found</li>
        <li>Trade outreach by email to buyers in India, in weekly runs you approve, from an address on your own domain</li>
        <li>Enquiries answered with ready messages; buyers who want a call are offered slots within the hour</li>
        <li>Sales material: line sheet, catalogue and gifting proposal, kept up to date</li>
        <li>Labelled AI visuals for campaigns and listings, each checked by you against the real product</li>
        <li>Weekly report and a monthly call</li>
      </ul>
      <a class="btn" href="{WA_T2}">Start Find buyers</a><p class="fine">Pay for the first quarter, work starts within 48 hours.</p></article>
    <article class="plan" id="t3"><p class="k">Plan 3</p><h3>Full department</h3><p class="whom">For a brand ready to sell in several countries and wanting the whole Leh Pashmina setup.</p>
      <p class="price">Rs 75,000<small>a month</small></p><p class="bill">Billed monthly · three-month minimum</p>
      <ul>
        <li class="plus">Everything in Find buyers</li>
        <li>Outreach in up to four regions: India, the UK and Europe, the US, the Gulf, each on its own schedule and email rules</li>
        <li>Website built or rebuilt, then kept updated</li>
        <li>AI model photography and video, labelled; Shorts posted on schedule</li>
        <li>Partnership, pop-up and event proposals drafted for you</li>
        <li>Weekly call with the founder</li>
      </ul>
      <a class="btn" href="{WA_T3}">Talk about Full department</a><p class="fine">Starts with a scoping call.</p></article>
  </div>
  <p class="cap-note" style="margin-top:22px;max-width:70ch">All prices are flat. Ethical AI Studios is not registered under GST and does not charge it. Prices rise after the first ten brands; a brand that starts at an introductory price keeps it for six months. <a href="/files/ethical-ai-studios-plan-sheet.pdf">Download this plan sheet as a PDF</a>.</p>
</div></section>

<section class="tint"><div class="wrap">
  <p class="eyebrow">How to start</p><h2 class="h2">Four steps. The first one is free.</h2>
  <div class="steps4">
    <article><p class="k">Step 1 · Free</p><h3>The AI-answer check</h3><p>Send your brand name on WhatsApp. Within one working day you get a note on what ChatGPT, Gemini and Google AI say when a buyer asks.</p></article>
    <article><p class="k">Step 2</p><h3>A 20-minute call</h3><p>With Raghav Chaudhry. You see the Leh Pashmina setup running and pick a plan.</p></article>
    <article><p class="k">Step 3</p><h3>Pay the first period</h3><p>UPI or bank transfer against a proforma invoice, sent on WhatsApp after the call.</p></article>
    <article><p class="k">Step 4</p><h3>Onboarding in 48 hours</h3><p>Manager access without passwords, rules agreed, first work approved by you.</p></article>
  </div>
  <div class="btns" style="margin-top:28px"><a class="btn" href="{WA_CHECK}">Start with the free check</a><a class="btn ghost" href="/ai-marketing-team/">See the Leh Pashmina proof</a></div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">Terms, in plain words</p><h2 class="h2">What you agree to, and what we do.</h2>
  <div class="terms">
    <article><h3>Billing</h3><p>Be found and Find buyers are billed quarterly in advance. Full department is billed monthly with a three-month minimum. Invoices from Ethical AI Studios, Panjim, Goa.</p></article>
    <article><h3>Introductory price</h3><p>For the first ten brands, locked for six months from the start date. After that the list price at the time applies, with one month's notice.</p></article>
    <article><h3>Your approval</h3><p>No campaign, listing change or visual reaches the public without your approval. Money, legal wording and brand claims always come to you.</p></article>
    <article><h3>Access</h3><p>Manager access on your accounts, never passwords. Outreach runs from an address on your own domain. Everything stays yours if you stop.</p></article>
    <article><h3>AI labels</h3><p>Every AI-made picture, video or voice carries a visible label and, for audio, a spoken line, as India's IT Rules require. Real photos are shown first.</p></article>
    <article><h3>Stopping</h3><p>Tell us before a billing period ends and nothing renews. Files, lists and accounts are handed over in order.</p></article>
  </div>
</div></section>

<section class="tint"><div class="wrap for">
  <div><p class="eyebrow">Questions</p><h2 class="h2">Before you pick a plan.</h2></div>
  <div class="faq">{plans_faq_html}</div>
</div></section>

<section class="dark cta"><div class="wrap"><p class="eyebrow">Next</p><h2 style="color:#fff">Pick a plan, or start with the free check.</h2><p>Two lines on WhatsApp are enough. A person answers.</p>
<div class="btns"><a class="btn" href="{WA_CHECK}">Free AI-answer check</a><a class="btn ghost" href="{WA_T2}">Start Find buyers</a><a class="btn ghost" href="{WA_T1}">Start Be found</a></div></div></section>
<div class="wabar" aria-label="Quick actions"><a class="a" href="{WA_CHECK}">Free AI-answer check</a><a class="b" href="{WA_T2}">Start a plan</a></div>
"""
write("/plans/", page("/plans/", "AI Marketing Team Plans and Prices for Indian Brands | Ethical AI Studios",
  "Three flat-price plans for the AI sales and marketing team: Be found Rs 12,000, Find buyers Rs 30,000, Full department Rs 75,000 a month. Introductory prices for the first ten brands, locked six months. No GST charged.",
  "/og/work.jpg", "Ethical AI Studios AI marketing team plan sheet",
  plans_body, [crumbs([("Home",BASE+"/"),("AI marketing team",BASE+"/ai-marketing-team/"),("Plans",BASE+"/plans/")]), plans_offer_ld, plans_faq_ld]))

# ---------------- 404 ----------------
write("/404.html", page("/404.html", "Page not found | Ethical AI Studios", "That page does not exist.", "/og/home.v2.jpg", "Ethical AI Studios",
  '<section class="notfound"><div class="wrap"><p class="eyebrow">404</p><h1 style="margin-top:14px">That page is not here.</h1><p class="lead" style="margin:16px auto 28px">Try the home page, or message us on WhatsApp.</p><div class="btns" style="justify-content:center"><a class="btn" href="/">Home</a></div></div></section>', []))

# ---------------- robots, sitemap, llms, headers ----------------
(OUT/"robots.txt").write_text(open(pathlib.Path(__file__).parent/"robots.txt").read())
(OUT/"sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{BASE}/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/labelproof/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/ai-marketing-team/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/plans/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/ai-personas/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/about/</loc><lastmod>{DATE}</lastmod></url>
  <url><loc>{BASE}/contact/</loc><lastmod>{DATE}</lastmod></url>
</urlset>
""")
(OUT/"llms.txt").write_text(f"""# Ethical AI Studios

> Ethical AI Studios runs a done-for-you AI sales and marketing team for owner-run Indian brands and MSMEs (daily trade email outreach, AI visibility in ChatGPT, Gemini and Google, website, photography, video, listings), proved every day at Leh Pashmina, where it produces sales. It also runs LabelProof, a service that labels AI-made content for India's IT Rules 2026 and keeps a proof report, and builds labelled AI personas and AI twins. Registered partnership firm in Goa, India. Its rule: if it is AI, say so, and keep the proof.

Key facts:
- Founder and CEO: Raghav Chaudhry.
- Registered office: House No 1/302/16, 7th Floor, Patto Area, Panjim 403001, Goa, India. Firm Reg No PNJ-F51-2026.
- Recognised as a start-up by the Startup and IT Promotion Cell, Government of Goa. Member of the Content Authenticity Initiative.
- Grievance Officer: Raghav Chaudhry, raghav@ethicalaistudios.com.
- Contact: WhatsApp +91 9910109130 (https://wa.me/919910109130) or email raghav@ethicalaistudios.com.
- LabelProof is in final testing; demos are open. Its pricing is being finalised.
- Leh Pashmina's founder, Archana Chaudhry, states the work has delivered direct B2C sales and qualified B2B inquiries while keeping the brand's luxury aesthetic intact.
- The AI sales and marketing team has three flat plans (plan sheet: {BASE}/plans/): Be found Rs 12,000 a month, Find buyers Rs 30,000 a month, Full department Rs 75,000 a month. Introductory prices for the first ten brands, locked six months. No GST charged. Billing quarterly in advance on the first two, monthly with a three-month minimum on the third.
- Every AI clip and picture on the site is synthetically generated, carries a visible label and, where made through LabelProof, a tracking number.

## Pages
- [Home]({BASE}/): LabelProof, the studio and the AI team, with the founder's labelled AI twin.
- [LabelProof]({BASE}/labelproof/): upload a picture, video or audio; LabelProof checks for an AI label and spoken line, adds only what is missing plus a tracking number, and gives a proof report. For agencies, AI tools and brands in India.
- [AI marketing team, proved at Leh Pashmina]({BASE}/ai-marketing-team/): case study. An AI team directed by Ethical AI Studios and approved by the owner runs trade email outreach across India, the UK and Europe, the US and the Gulf; keeps the brand visible on Google and in ChatGPT, Gemini, Google AI and Claude (SEO, AEO, GEO); builds and updates the website; makes labelled AI model photography and video; keeps listings and reviews; and runs on schedule. Guardrails: AI labels, consent line on forms, product-claim rules, each country's email rules, human approval for money, legal wording and brand.
- [AI personas and AI twins]({BASE}/ai-personas/): made-up personas (Ria, Nora) and AI twins of real people made only with signed consent.
- [About]({BASE}/about/): the founder and the firm.
- [Contact]({BASE}/contact/): WhatsApp, email, registered office, Grievance Officer.

## Terms used on this site
- AI persona: a made-up character with an AI face and voice.
- AI twin: an AI copy of a real person's face and voice, made only with that person's signed consent.
- LabelProof: the service that labels AI content and keeps a record of what was labelled, when, and what was checked.
- Tracking number: a number given to each labelled item, printed on it, written in the proof report and stored inside the file.
- AI visibility (GEO): being named by ChatGPT, Gemini, Google AI and Claude when a buyer asks. AEO: being the quoted answer. SEO: being found on Google.
- AI sales and marketing team: a done-for-you service in which AI does the work of a marketing and sales department and the owner approves.

## What India's IT Rules ask for, as stated on this site
- Since 20 February 2026, realistic AI-made pictures, video and audio must carry a visible label. Audio needs a spoken disclosure, and an identifier is expected where technically feasible. The duty sits mainly with AI tools and platforms.
- Source: MeitY, IT (Intermediary Guidelines and Digital Media Ethics Code) Rules 2021 as amended by G.S.R. 120(E) of 10 February 2026.
- This site is general information, not a legal opinion.
""")
(OUT/"_headers").write_text("""/*
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; media-src 'self'; font-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; base-uri 'self'; form-action 'none'; frame-ancestors 'self'
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/media/*
  Cache-Control: public, max-age=604800
/og/*
  Cache-Control: public, max-age=604800
/img/*
  Cache-Control: public, max-age=604800
""")
