#!/usr/bin/env python3
"""Builds the agls.uk pages: one shared header and footer, page bodies below.
Run:  python3 build/build.py   (from the repo root). Writes the .html files in place."""
import os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://agls.uk"
YEAR = datetime.date.today().year
e = html.escape

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------- topics (each gets its own page under /topics/) ----------
FOUNDATIONS = ["Comprehensive Geriatric Assessment", "Healthy ageing and ageing physiology", "Frailty, resilience and functional assessment",
    "Multimorbidity and complex care", "Person-centred care and shared decision-making", "Capacity, consent and advance care planning",
    "Prevention of disability and dependency"]
SYNDROMES = ["Falls, instability and fractures", "Frailty and immobility", "Delirium and acute confusion", "Dementia and cognitive impairment",
    "Depression, anxiety and other mental health concerns", "Polypharmacy and deprescribing", "Malnutrition, sarcopenia and weight loss",
    "Incontinence and constipation", "Pressure injuries and skin integrity", "Sensory impairment and sleep disorders",
    "Chronic pain and palliative care", "Loneliness and social isolation", "Safeguarding and elder abuse"]
SPECIALIST = ["Orthogeriatrics", "Emergency Geriatric Medicine and front-door frailty", "Acute Geriatric Medicine", "Surgical Geriatrics and perioperative care",
    "Cardiogeriatrics", "Neurogeriatrics", "Psychogeriatrics", "Oncogeriatrics", "Geriatric nephrology", "Geriatric endocrinology",
    "Geriatric respiratory medicine", "Geriatric palliative medicine", "Rehabilitation and community geriatrics"]
FAMILIES = ["Understanding healthy ageing", "Maintaining independence and mobility", "Falls prevention and medication awareness",
    "Dementia and delirium information", "Nutrition, exercise and social connection", "Guidance for families and carers",
    "Dignity, autonomy and decision-making", "Ageism awareness and older-person rights", "Palliative care and compassionate support",
    "Community inclusion and accessible healthcare"]
RESEARCH = ["Frailty and resilience", "Orthogeriatrics and fracture prevention", "Emergency and acute geriatric medicine", "Delirium and dementia",
    "Deprescribing and medication safety", "Healthy ageing and prevention", "Multimorbidity and complex care", "Artificial intelligence in geriatric medicine",
    "Virtual patients and simulation", "Digital health and assistive technology", "International collaborative research"]

TOPICS = []  # (slug, title, section, section_title, section_href)
for t in FOUNDATIONS: TOPICS.append((slug(t), t, "clinical", "Clinical geriatric medicine", "/clinical.html"))
for t in SYNDROMES: TOPICS.append((slug(t), t, "clinical", "Clinical geriatric medicine", "/clinical.html"))
for t in SPECIALIST: TOPICS.append((slug(t), t, "specialist", "Specialist geriatric disciplines", "/specialist.html"))
for t in FAMILIES: TOPICS.append((slug(t), t, "families", "Older people and families", "/families.html"))

def tiles(items):
    return '<div class="tiles">' + "".join(f'<a class="tile" href="/topics/{slug(t)}.html">{e(t)}</a>' for t in items) + "</div>"

def chips(items):
    return '<div class="chips">' + "".join(f"<span>{e(t)}</span>" for t in items) + "</div>"

# ---------- shared parts ----------
NAV = [
    ("About", [("About AGLS", "/about.html"), ("Our legacy and four pillars", "/legacy.html"), ("Leadership and contributors", "/leadership.html")]),
    ("Clinical", [("Clinical geriatric medicine", "/clinical.html"), ("Specialist geriatric disciplines", "/specialist.html")]),
    ("Education", [("Education and training", "/education.html"), ("AGLS online course", "/learn/"), ("Research and innovation", "/research.html")]),
    ("Older people", [("Older people and families", "/families.html"), ("Advocacy and healthy ageing", "/advocacy.html")]),
    ("News", [("News, conferences and events", "/news.html"), ("Publications and resources", "/publications.html")]),
]
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#0b4f4a"/><path d="M20 31V18M20 23l-5-4M20 21l5-4M14 31c2-2 4-2 6 0 2-2 4-2 6 0" stroke="#e8c97f" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M8 18c1-6 6-10 12-10s11 4 12 10c-4-2-8-1-12-1s-8-1-12 1z" fill="#e8c97f"/></svg>'

def header(cur):
    groups = ""
    for i, (name, links) in enumerate(NAV):
        items = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{e(t)}</a>' for t, h in links)
        groups += f'<div><button type="button" aria-haspopup="true">{e(name)}</button><div class="menu">{items}</div></div>'
    cc = ' aria-current="page"' if cur == "/contact.html" else ""
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="bar">
  <a class="logo" href="/" aria-label="AGLS home">{LOGO}<span><b>AGLS</b><small>Advanced Geriatric Life Support</small></span></a>
  <button id="mb" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="main" id="nav" aria-label="Main">{groups}<a href="/contact.html"{cc}>Contact</a><a class="go" href="/join.html">Join AGLS</a><a href="/login.html" data-signin>Sign in</a></nav>
</div></header>'''

FOOTER = f'''<footer class="foot"><div class="cols">
  <div><p class="motto">His philosophy. Their legacy. Our responsibility. A future for generations.</p><p style="font-size:15px">Advancing Geriatric Medicine. Preserving Dignity. Empowering Ageing.</p></div>
  <div><h4>About</h4><ul><li><a href="/about.html">About AGLS</a></li><li><a href="/legacy.html">Our legacy</a></li><li><a href="/leadership.html">Leadership</a></li><li><a href="/join.html">Join AGLS</a></li><li><a href="/contact.html">Contact</a></li></ul></div>
  <div><h4>Explore</h4><ul><li><a href="/clinical.html">Clinical</a></li><li><a href="/specialist.html">Specialist disciplines</a></li><li><a href="/education.html">Education</a></li><li><a href="/research.html">Research</a></li><li><a href="/families.html">Older people and families</a></li><li><a href="/news.html">News and events</a></li></ul></div>
  <div><h4>Site</h4><ul><li><a href="/login.html">Sign in</a></li><li><a href="/verify.html">Verify a certificate</a></li><li><a href="/privacy.html">Privacy and cookies</a></li><li><a href="/terms.html">Website terms</a></li><li><a href="/accessibility.html">Accessibility</a></li><li><a href="/sitemap.html">Sitemap</a></li></ul></div>
</div>
<div class="small"><span>© {YEAR} AGLS</span><span>Website and online learning: Dr Rajkumar Elanjeran, Simulation and Technical Director</span></div>
</footer>'''

def page(path, title, desc, body, cur=None, scripts=("site",), noindex=False):
    full = "AGLS" if path == "/index.html" else f"{title} · AGLS"
    canon = SITE + ("/" if path == "/index.html" else path)
    js = "".join(f'<script type="module" src="/js/{s}.js"></script>' for s in scripts)
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{canon}">
<link rel="icon" href="/assets/art/agls-mark.svg" type="image/svg+xml">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website">
<link rel="preload" href="/assets/fonts/jost-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
</head>
<body>
{header(cur or path)}
<main id="main">
{body}
</main>
{FOOTER}
{js}
</body>
</html>
'''
    out = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    PAGES.append((path, noindex))

PAGES = []

def phead(h1, p="", crumb=None, cls=""):
    c = f'<p class="crumb">{crumb}</p>' if crumb else ""
    return f'<section class="phead band {cls}"><div class="in">{c}<h1>{h1}</h1>{f"<p>{p}</p>" if p else ""}</div></section>'

PILLARS = '''<div class="pillars">
<article><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="#e8c97f" stroke-width="2" stroke-linecap="round"><path d="M10 30c4 0 7-3 14-3h6a3 3 0 0 1 0 6h-8"/><path d="M6 26h4v14H6zM10 38l14 2 16-8a3 3 0 0 0-3-5l-9 4"/><path d="M30 8v12M24 14h12"/></svg><h3>Give generously</h3><q>Raise your hands to give or keep it aside.</q><p>We believe in giving knowledge, time, mentorship, opportunities and service generously.</p></article>
<article><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="#e8c97f" stroke-width="2" stroke-linecap="round"><path d="M24 6l14 6v10c0 10-6 17-14 20C16 39 10 32 10 22V12z"/><path d="M18 24l4 4 8-9"/></svg><h3>Respect is earned, not demanded</h3><p>We believe in humility, integrity, mutual respect and preserving the dignity and autonomy of every older person.</p></article>
<article><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="#e8c97f" stroke-width="2" stroke-linecap="round"><circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c6 6 6 28 0 34M24 7c-6 6-6 28 0 34"/></svg><h3>Humanity is the religion</h3><p>Humanity must remain at the centre of healthcare, irrespective of age, background, nationality, disability or social circumstances.</p></article>
<article><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="#e8c97f" stroke-width="2" stroke-linecap="round"><circle cx="17" cy="16" r="5"/><circle cx="31" cy="16" r="5"/><path d="M7 38c0-7 5-12 10-12s7 3 7 3 2-3 7-3 10 5 10 12"/></svg><h3>Friendship is the relationship</h3><p>We value trust, professional friendship, international partnerships and multidisciplinary collaboration.</p></article>
</div>'''

DEDICATION = '''<div class="grid g2">
<article class="card"><h3>Dr Vinayak Dhondiba Male</h3><div class="role">Former Director, Government of Maharashtra Health Services, Maharashtra</div>
<p>Dr Vinayak Dhondiba Male was a dedicated medical professional who served in Maharashtra's public health system until his passing in February 2018.</p>
<p>Registered with the Maharashtra Medical Council, he contributed to state healthcare administration and medical service. He was respected among colleagues and communities for his commitment to public welfare, clinical care and the advancement of public healthcare.</p>
<p>His legacy represents the values of service, humanity, generosity and responsibility towards society.</p></article>
<article class="card"><h3>Dr Sameer Sudhir Kadam</h3><div class="role">Cardiothoracic and Vascular Surgeon · Academic Leader, MGM Institute of Health Sciences, Navi Mumbai, India</div>
<p>Dr Sameer Sudhir Kadam was a cardiothoracic and vascular surgeon and academic leader at MGM Institute of Health Sciences (MGMIHS), Navi Mumbai, India. He passed away in March 2026.</p>
<p>His contribution to specialist surgical care and medical academia forms an important part of the dedication behind AGLS.</p>
<p>His legacy will be honoured through the continued promotion of clinical excellence, education, academic collaboration and service to patients.</p></article>
</div>'''

MISSION = '''<ul class="dash">
<li>Advance evidence-based, person-centred geriatric medicine.</li><li>Improve the quality and accessibility of healthcare for older people.</li>
<li>Educate and empower the next generation of healthcare professionals.</li><li>Encourage research and innovation in ageing and geriatric care.</li>
<li>Build international academic and clinical partnerships.</li><li>Promote dignity, independence, autonomy and inclusion throughout later life.</li></ul>'''
VALUES = chips(["Humanity", "Dignity", "Compassion", "Integrity", "Generosity", "Respect", "Friendship", "Collaboration", "Innovation", "Lifelong learning"])
EDU_NOTICE = '<p class="notice">Information on this website is for education. It is clinically reviewed, but it is not a substitute for individual advice from your own doctor or care team.</p>'

COURSE_CARD = '''<article class="card" style="padding:0;overflow:hidden">
<img src="/assets/art/banyan.svg" alt="" style="width:100%;aspect-ratio:16/7;object-fit:cover;object-position:78% 55%">
<div style="padding:24px"><span class="tag">Open now · online</span>
<h3 style="font-size:25px">AGLS online course: Advanced Geriatric Life Support</h3>
<p>Interactive emergency care of older people, built around the GEMS DIAMOND approach. Course Director: Dr Varsha Reddy Jayar.</p>
<ul><li>Seven lessons: the geriatric primary survey, basic resuscitation, delirium, falls, medicines, safety and end-of-life care</li><li>A bedside case and three practice patients</li><li>A personal care plan and a certificate anyone can verify</li></ul>
<div class="cta"><a class="btn teal" href="/learn/">About the course</a><a class="btn line" href="/learn/course.html">Start or continue</a></div>
<p class="note" style="margin-top:14px">For learners approved by AGLS faculty. <a href="/contact.html?about=course">Ask for a place</a></p></div></article>'''

def enquiry_form(kind, button, thanks, fields="basic", message_label="Message", event=False):
    extra = ""
    if fields in ("org", "join"):
        extra += '<div class="row"><label>Organisation<input id="f-org" name="organisation" autocomplete="organization"></label><label>Country<input id="f-country" name="country" autocomplete="country-name"></label></div>'
    if fields == "join":
        extra += '''<label>Profession<select id="f-role" name="role"><option value="">Choose…</option><option>Doctor</option><option>Nurse</option><option>Allied health professional</option><option>Pharmacist</option><option>Medical student</option><option>Researcher or educator</option><option>Social care professional</option><option>Other</option></select></label>'''
    if event:
        extra += '<label>Course or event<select id="f-event" name="event"><option value="">Any future event</option></select></label>'
    return f'''<form class="f formcard" data-enquiry="{kind}" data-thanks="{e(thanks)}" novalidate>
<div class="row"><label>Full name<input id="f-name" name="name" autocomplete="name" required></label><label>Email<input id="f-email" name="email" type="email" autocomplete="email" required></label></div>
{extra}
<label>{e(message_label)}<textarea id="f-msg" name="message"></textarea></label>
<div class="trap" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="note" style="margin:0">We use these details only to reply to you. See our <a href="/privacy.html">privacy notice</a>.</p>
<button class="btn teal" type="submit" style="justify-self:start">{e(button)}</button>
<p class="msg" role="status" hidden></p>
</form>'''

# ---------- pages ----------
def build():
    # Home
    page("/index.html", "Home", "AGLS is an international platform for geriatric medicine, education, research and advocacy for the dignity, independence and wellbeing of older people.", f'''
<section class="hero"><div class="in band" style="padding-block:0">
  <div>
    <h1>Advancing Geriatric Medicine. Preserving Dignity. Empowering Ageing.</h1>
    <p class="lede">An international clinical, academic, educational, research and advocacy platform for geriatric medicine, healthy ageing, and the dignity, independence and wellbeing of older people.</p>
    <p class="care">We care for those who cared for us.</p>
    <div class="cta"><a class="btn" href="/education.html">Explore education</a><a class="btn line" href="/join.html">Join AGLS</a></div>
  </div>
  <figure><img src="/assets/art/banyan.svg" alt="A banyan tree beside a river at sunrise, its aerial roots grown into new trunks" width="1600" height="900"></figure>
</div></section>

<section class="band"><div class="in split wide">
  <div><h2>In honour of those who served</h2>
  <p class="lede">AGLS is dedicated to the memory and legacy of two distinguished medical professionals whose lives and work represent service, commitment, compassion and contribution to healthcare and medical education.</p>
  <p class="quote" style="font-size:20px;line-height:1.45">Their service remains our inspiration. Their values become our responsibility. Their legacy will continue through the generations we educate and the lives we touch.</p>
  <a href="/legacy.html">Read the dedication</a></div>
  <div class="grid g2">
    <article class="card"><h3>Dr Vinayak Dhondiba Male</h3><div class="role">Former Director, Government of Maharashtra Health Services</div><p>Served in Maharashtra's public health system until his passing in February 2018. His legacy represents service, humanity, generosity and responsibility towards society.</p></article>
    <article class="card"><h3>Dr Sameer Sudhir Kadam</h3><div class="role">Cardiothoracic and Vascular Surgeon · Academic Leader, MGM Institute of Health Sciences, Navi Mumbai</div><p>Passed away in March 2026. His legacy is honoured through clinical excellence, education, academic collaboration and service to patients.</p></article>
  </div>
</div></section>

<section class="band alt" style="text-align:center"><div class="in">
  <p class="quote" style="max-width:24em;margin:0 auto .6em">Ageing is inevitable. Losing dignity and independence should not be.</p>
  <p class="lede" style="margin:0 auto">We empathise, rather than sympathise; empower, rather than create dependency; and treat the person, not just the disease.</p>
</div></section>

<section class="band forest"><div class="in">
  <h2>The four pillars of AGLS</h2>
  <p class="lede" style="margin-bottom:30px">Drawn from the philosophy shared during the Ethiopia panel discussion, these four principles are the ethical and cultural foundation of AGLS.</p>
  {PILLARS}
</div></section>

<section class="band"><div class="in split">
  <div><h2>Vision</h2><p class="quote" style="font-size:clamp(22px,2.4vw,30px);line-height:1.3">To become an internationally recognised platform advancing geriatric medicine, healthy ageing, education, research and dignified care for older people.</p>
  <p class="label">Core values</p>{VALUES}</div>
  <div><h2>Mission</h2>{MISSION}</div>
</div></section>

<section class="band alt"><div class="in">
  <h2>Leadership and contributors</h2>
  <p class="lede">Clinicians, academics and educators bringing their experience to the care of older people.</p>
  <div class="grid g2" data-people="leadership" style="margin:26px 0"></div>
  <p class="label">Contributors and collaborators</p><div class="chips" data-people="contributor" data-style="chips"></div>
  <p style="margin-top:20px"><a href="/leadership.html">Meet the team</a></p>
</div></section>

<section class="band"><div class="in">
  <h2>Clinical geriatric medicine</h2>
  <p class="lede">A comprehensive geriatric medicine platform, from the foundations of assessment to the syndromes that shape older people's lives.</p>
  <div class="grid g2" style="margin-top:26px">
    <article><h3>Foundations</h3><ul class="cols2">{"".join(f'<li><a href="/topics/{slug(t)}.html">{e(t)}</a></li>' for t in FOUNDATIONS)}</ul></article>
    <article><h3>Geriatric syndromes and conditions</h3><ul class="cols2">{"".join(f'<li><a href="/topics/{slug(t)}.html">{e(t)}</a></li>' for t in SYNDROMES)}</ul></article>
  </div>
  <h2 style="margin-top:56px">Specialist geriatric disciplines</h2>
  {tiles(SPECIALIST)}
</div></section>

<section class="band navy"><div class="in split">
  <div><h2>Education and training</h2>
  <p class="lede">Learning across career stages and professions, from medical students to consultants, nurses, allied health and care-home teams.</p>
  <h3 style="font-size:19px;margin-top:22px">How we teach</h3>
  {chips(["International webinars and grand rounds", "Clinical case discussions", "Journal clubs", "Masterclasses and workshops", "Simulation-based learning", "Mentorship and fellowships", "Conferences"])}
  <p style="margin-top:24px"><a class="btn line" href="/education.html">Education and training</a></p></div>
  {COURSE_CARD}
</div></section>

<section class="band"><div class="in split wide">
  <div><h2>Research and innovation</h2><p class="lede">An international platform for collaborative research in ageing, with research networks, shared protocols, publications and educational technology projects to come.</p><a href="/research.html">Research priorities</a></div>
  <div><p class="label" style="margin-top:0">Priority areas</p>{chips(RESEARCH)}</div>
</div></section>

<section class="band alt"><div class="in split wide">
  <div><h2>Older people, families and advocacy</h2><p class="lede">Older people are individuals with rights, preferences, identities and contributions, not simply recipients of care.</p>{EDU_NOTICE}</div>
  {tiles(FAMILIES)}
</div></section>

<section class="band teal" style="text-align:center"><div class="in narrow">
  <h2>International collaboration</h2>
  <p class="lede" style="margin:0 auto 22px">AGLS builds academic and clinical partnerships across countries and disciplines. Institutions, societies and educators interested in working together are welcome to get in touch.</p>
  <a class="btn" href="/contact.html#collaborate">Collaborate with us</a>
</div></section>

<section class="band"><div class="in">
  <h2>Upcoming events</h2><div class="grid g3" data-events data-limit="3"></div>
  <h2 style="margin-top:56px">Latest news and publications</h2><div data-posts data-kind="news,article,publication" data-limit="4"></div>
</div></section>

<section class="band forest"><div class="in split">
  <div><h2>Join AGLS</h2><p class="lede">Clinicians, academics, educators, researchers and healthcare professionals who share these values are invited to take part.</p></div>
  <div class="cta" style="align-self:center"><a class="btn" href="/join.html">Join AGLS</a><a class="btn line" href="/contact.html">Contact us</a></div>
</div></section>''', cur="/")

    # About
    page("/about.html", "About AGLS", "What AGLS is: an international platform for clinical excellence, education, research and advocacy in geriatric medicine.",
    phead("About AGLS", "An international clinical, academic, educational, research and advocacy platform dedicated to advancing geriatric medicine, healthy ageing and the dignity, independence and wellbeing of older people.") + f'''
<section class="band"><div class="in split">
  <div class="prose"><p>AGLS brings together clinicians, academics, educators, researchers, healthcare professionals and international collaborators to improve the way healthcare systems understand and care for ageing populations.</p>
  <p>AGLS aims to become a recognised international platform for:</p>
  <ul class="dash"><li>Clinical excellence in geriatric medicine.</li><li>Medical education and professional development.</li><li>Research, innovation and evidence-based practice.</li><li>Multidisciplinary and international collaboration.</li><li>Advocacy for dignity, autonomy and the rights of older people.</li><li>Promoting healthy, active and meaningful ageing.</li></ul></div>
  <div><div class="card" style="background:var(--beige)"><p class="label" style="margin-top:0">Our philosophy</p><p class="quote" style="font-size:26px">Ageing is inevitable. Losing dignity and independence should not be.</p><p style="margin:0">We empathise, rather than sympathise; empower, rather than create dependency; and treat the person, not just the disease.</p></div>
  <p class="care" style="color:var(--accent)">We care for those who cared for us.</p></div>
</div></section>
<section class="band alt" id="vision"><div class="in split">
  <div><h2>Vision</h2><p class="quote" style="font-size:clamp(22px,2.4vw,30px);line-height:1.3">To become an internationally recognised platform advancing geriatric medicine, healthy ageing, education, research and dignified care for older people.</p><p class="label">Core values</p>{VALUES}</div>
  <div><h2>Mission</h2>{MISSION}</div>
</div></section>
<section class="band"><div class="in"><h2>Governance</h2>
  <div class="grid g3">
   <article class="card"><h3>Clinical review</h3><p>Every clinical article has a named author and clinical reviewer, references, a publication date and a review date.</p></article>
   <article class="card"><h3>Education, not advice</h3><p>Educational information is kept distinct from individual medical advice. No patient-identifiable information is published without consent and approvals.</p></article>
   <article class="card"><h3>Honest claims</h3><p>AGLS makes no accreditation, registration, endorsement or institutional affiliation claims that have not been verified.</p></article>
  </div>
  <p style="margin-top:26px"><a href="/legacy.html">Our legacy and four pillars</a> · <a href="/leadership.html">Leadership and contributors</a></p>
</div></section>''')

    # Legacy + pillars
    page("/legacy.html", "Our legacy and four pillars", "AGLS is dedicated to Dr Vinayak Dhondiba Male and Dr Sameer Sudhir Kadam, and built on four pillars.",
    phead("Our legacy and four pillars", "AGLS is dedicated to the memory and legacy of two distinguished medical professionals whose lives and work represent service, commitment, compassion and contribution to healthcare and medical education.", cls="forest") + f'''
<section class="band"><div class="in"><h2>In honour of those who served</h2>{DEDICATION}</div></section>
<section class="band alt"><div class="in narrow">
  <h2>The purpose of this dedication</h2>
  <p class="lede">AGLS will carry forward the values represented by these two professionals: service to humanity, commitment to healthcare, professional integrity, education and the belief that medical knowledge should benefit society.</p>
  <p class="quote" style="font-size:24px;line-height:1.4">Their service remains our inspiration. Their values become our responsibility. Their legacy will continue through the generations we educate and the lives we touch.</p>
</div></section>
<section class="band forest" id="pillars"><div class="in"><h2>The four pillars of AGLS</h2>
  <p class="lede" style="margin-bottom:30px">These four principles, drawn from the philosophy shared during the Ethiopia panel discussion, form the ethical and cultural foundation of AGLS.</p>{PILLARS}</div></section>''')

    # Leadership
    page("/leadership.html", "Leadership and contributors", "The leadership, contributors and collaborators of AGLS.",
    phead("Leadership and contributors", "Clinicians, academics and educators bringing their experience to the care of older people.") + '''
<section class="band"><div class="in">
  <h2>Principal leadership</h2><div class="grid g2" data-people="leadership"></div>
  <h2 style="margin-top:48px">Contributors and collaborators</h2><div class="grid g2" data-people="contributor"></div>
  <h2 style="margin-top:48px">Faculty</h2><div class="grid g2" data-people="faculty" data-empty="Faculty profiles will appear here."></div>
  <h2 style="margin-top:48px">Website and online learning</h2><div class="grid g2" data-people="team"></div>
  <p class="note" style="margin-top:30px">Profiles, photographs, biographies and role descriptions are published once approved by the people concerned.</p>
</div></section>''')
    page("/person.html", "Profile", "AGLS leadership and contributor profile.", '<div id="person"><section class="phead band"><div class="in"><h1>Profile</h1></div></section><section class="band"><div class="in"><p class="empty">Loading…</p></div></section></div>', cur="/leadership.html")

    # Clinical + specialist
    page("/clinical.html", "Clinical geriatric medicine", "Foundations of geriatric medicine and the geriatric syndromes, with clinically reviewed articles.",
    phead("Clinical geriatric medicine", "A comprehensive geriatric medicine platform rather than a general elderly-care website.") + f'''
<section class="band"><div class="in">
  <h2>Foundations of geriatric medicine</h2>{tiles(FOUNDATIONS)}
  <h2 style="margin-top:56px">Geriatric syndromes and clinical conditions</h2>{tiles(SYNDROMES)}
  <p style="margin-top:30px"><a href="/specialist.html">Specialist geriatric disciplines</a></p>
</div></section>
<section class="band alt"><div class="in"><h2>Latest clinical articles</h2><div data-posts data-section="clinical" data-empty="Clinical articles are being written and reviewed. Each will show its author, clinical reviewer, references and review date."></div></div></section>
<section class="band"><div class="in narrow"><h2>Multidisciplinary collaboration</h2><p class="lede">The platform welcomes contributions from geriatricians, emergency physicians, surgeons, cardiologists, neurologists, psychiatrists, oncologists, nephrologists, endocrinologists, nurses, pharmacists, physiotherapists, occupational therapists, speech and language therapists, dietitians, social care professionals and other relevant disciplines.</p><a class="btn teal" href="/join.html">Contribute to AGLS</a></div></section>''')
    page("/specialist.html", "Specialist geriatric disciplines", "Thirteen specialist areas of geriatric medicine, from orthogeriatrics to community geriatrics.",
    phead("Specialist geriatric disciplines", "Geriatric medicine meets every specialty. Each discipline has its own page of reviewed articles and resources.") + f'''
<section class="band"><div class="in">{tiles(SPECIALIST)}</div></section>
<section class="band alt"><div class="in"><h2>Latest specialist articles</h2><div data-posts data-section="specialist" data-empty="Specialist articles are being written and reviewed."></div></div></section>''')

    for s_, t, sec, stitle, shref in TOPICS:
        page(f"/topics/{s_}.html", t, f"{t}: AGLS articles and resources.",
        phead(e(t), "", crumb=f'<a href="{shref}">{e(stitle)}</a>', cls="forest" if sec == "families" else "") + f'''
<section class="band"><div class="in">
  <div data-posts data-topic="{s_}" data-empty="Articles on this topic are being prepared and clinically reviewed. They will appear here once approved."></div>
  {EDU_NOTICE if sec == "families" else ""}
  <p style="margin-top:30px"><a href="{shref}">All {e(stitle.lower())}</a></p>
</div></section>''', cur=shref)

    # Education
    page("/education.html", "Education and training", "AGLS education across career stages: the AGLS online course, workshops, webinars, grand rounds, simulation and mentorship.",
    phead("Education and training", "Learning across career stages and professional groups.", cls="navy") + f'''
<section class="band"><div class="in split">
  <div><h2>The AGLS online course</h2><p class="lede">Our first course is live: an interactive, case-based introduction to the emergency care of older people.</p>
  <p>It is free for learners approved by AGLS faculty. Sign in with your email and a one-time code; progress is saved so you can carry on from any device.</p></div>
  {COURSE_CARD}
</div></section>
<section class="band alt"><div class="in split">
  <div><h2>Who it is for</h2>{chips(["Medical students", "Foundation and junior doctors", "Specialty trainees", "Consultants and SAS doctors", "Nurses and allied health professionals", "Care-home and community healthcare professionals", "Educators, researchers and caregivers"])}</div>
  <div><h2>How we teach</h2><ul class="dash"><li>International webinars and grand rounds</li><li>Clinical case discussions</li><li>Journal clubs and evidence-based updates</li><li>Masterclasses and practical workshops</li><li>Simulation-based learning</li><li>Mentorship and fellowship opportunities</li><li>Conferences and collaborative educational programmes</li></ul></div>
</div></section>
<section class="band"><div class="in"><h2>Upcoming courses and events</h2><div class="grid g3" data-events></div></div></section>
<section class="band navy" id="register"><div class="in split">
  <div><h2>Register your interest</h2><p class="lede">Tell us which course or event you are interested in and we will email you when places open.</p></div>
  {enquiry_form("event", "Register my interest", "Thank you. We'll email you when places open.", fields="org", message_label="Anything we should know?", event=True)}
</div></section>''')

    # Research
    page("/research.html", "Research and innovation", "AGLS research priorities in ageing: frailty, orthogeriatrics, delirium, deprescribing, AI, simulation and more.",
    phead("Research and innovation", "An international platform for collaborative research and innovation in ageing.") + f'''
<section class="band"><div class="in split wide">
  <div><h2>Priority areas</h2><p class="lede">Future opportunities include research networks, collaborative protocols, publications, innovation projects and educational technology initiatives.</p></div>
  <div>{chips(RESEARCH)}</div>
</div></section>
<section class="band alt"><div class="in"><h2>Research news and outputs</h2><div data-posts data-section="research" data-empty="Research projects and outputs will be listed here."></div></div></section>
<section class="band teal" id="collaborate"><div class="in split">
  <div><h2>Propose a collaboration</h2><p class="lede">Researchers and institutions interested in a shared project are welcome to get in touch.</p></div>
  {enquiry_form("collaborate", "Send proposal", "Thank you. The AGLS team will reply by email.", fields="org", message_label="Your idea or project")}
</div></section>''')

    # Families + advocacy
    page("/families.html", "Older people and families", "Information for older people, families and carers on healthy ageing, independence, falls, dementia, medicines and more.",
    phead("Older people and families", "Older people are individuals with rights, preferences, identities and contributions, not simply recipients of care.", cls="forest") + f'''
<section class="band"><div class="in">{EDU_NOTICE}<div style="margin-top:26px">{tiles(FAMILIES)}</div></div></section>
<section class="band alt"><div class="in"><h2>Latest for families</h2><div data-posts data-section="families" data-empty="Guides for older people and families are being written and clinically reviewed."></div></div></section>''')
    page("/advocacy.html", "Advocacy and healthy ageing", "AGLS advocacy for dignity, autonomy and the rights of older people, and for healthy, active and meaningful ageing.",
    phead("Advocacy and healthy ageing", "Advocacy for dignity, autonomy and the rights of older people, and for healthy, active and meaningful ageing.", cls="forest") + f'''
<section class="band"><div class="in split">
  <div><h2>What we stand for</h2><ul class="dash"><li>Dignity, autonomy and decision-making in later life.</li><li>Awareness of ageism and the rights of older people.</li><li>Independence, mobility and the prevention of dependency.</li><li>Community inclusion and accessible healthcare.</li><li>Palliative care and compassionate support.</li></ul></div>
  <div class="card" style="background:var(--beige)"><p class="quote" style="font-size:26px">We empathise, rather than sympathise; empower, rather than create dependency; and treat the person, not just the disease.</p></div>
</div></section>
<section class="band alt"><div class="in"><h2>Advocacy news</h2><div data-posts data-section="advocacy" data-empty="Advocacy updates will appear here."></div></div></section>''')

    # News + publications + article
    page("/news.html", "News, conferences and events", "AGLS news, conferences, webinars and events.",
    phead("News, conferences and events", "Webinars, grand rounds, workshops, conferences and news from AGLS.") + f'''
<section class="band"><div class="in"><h2>Upcoming events</h2><div class="grid g3" data-events></div></div></section>
<section class="band alt"><div class="in"><h2>News</h2><div data-posts data-kind="news" data-empty="No news yet."></div></div></section>
<section class="band" id="register"><div class="in split">
  <div><h2>Register your interest</h2><p class="lede">We will email you when places open for the event you choose.</p></div>
  {enquiry_form("event", "Register my interest", "Thank you. We'll email you when places open.", fields="org", message_label="Anything we should know?", event=True)}
</div></section>''')
    page("/publications.html", "Publications and resources", "AGLS publications, articles and downloadable educational resources, each with author, reviewer, references and review date.",
    phead("Publications and resources", "Articles, publications and downloadable educational resources.") + '''
<section class="band"><div class="in">
  <div class="toolbar"><label style="flex:1 1 260px">Search<input id="q" type="search" placeholder="Search titles and summaries"></label>
  <label style="flex:0 1 220px">Type<select id="kind"><option value="article,publication,resource">All</option><option value="article">Articles</option><option value="publication">Publications</option><option value="resource">Resources</option></select></label></div>
  <div data-posts data-kind="article,publication,resource" data-search="#q" data-kindsel="#kind" data-empty="Publications and resources will appear here once reviewed."></div>
</div></section>''')
    page("/article.html", "Article", "An AGLS article.", '<div id="article"><section class="phead band"><div class="in"><h1>Loading…</h1></div></section></div>', cur="/publications.html")

    # Join, contact, verify
    page("/join.html", "Join AGLS", "Join AGLS: clinicians, academics, educators, researchers and healthcare professionals who share our values.",
    phead("Join AGLS", "Clinicians, academics, educators, researchers and healthcare professionals who share these values are invited to take part.", cls="forest") + f'''
<section class="band"><div class="in split">
  <div><h2>Ways to take part</h2><ul class="dash"><li>Teach on AGLS courses, webinars and grand rounds.</li><li>Write or review clinical articles and resources.</li><li>Join research projects and networks.</li><li>Mentor learners and early-career professionals.</li><li>Bring your institution into an international partnership.</li></ul>
  <p class="note" style="margin-top:20px">Membership is free while AGLS is being established. The AGLS team reviews every application and replies by email.</p></div>
  {enquiry_form("join", "Send my application", "Thank you for applying. The AGLS team will reply by email.", fields="join", message_label="How would you like to be involved?")}
</div></section>''')
    page("/contact.html", "Contact", "Contact AGLS, propose a collaboration, or ask about the online course.",
    phead("Contact", "Questions, course places, collaborations and partnerships.") + f'''
<section class="band"><div class="in split">
  <div><h2>Send a message</h2><p class="lede">We reply by email, usually within a few working days.</p>
  <p class="note">Please don't send patient details or personal medical questions; AGLS cannot give individual medical advice.</p></div>
  {enquiry_form("contact", "Send message", "Thank you. We'll reply by email.", fields="org")}
</div></section>
<section class="band alt" id="collaborate"><div class="in split">
  <div><h2>Collaborate with us</h2><p class="lede">Institutions, societies and educators interested in working together, hosting a course or building a partnership.</p></div>
  {enquiry_form("institution", "Start a conversation", "Thank you. The AGLS team will reply by email.", fields="org", message_label="What would you like to do together?")}
</div></section>''')
    page("/verify.html", "Verify a certificate", "Check that an AGLS certificate is genuine by entering its certificate number.",
    phead("Verify a certificate", "Enter the certificate number printed on an AGLS certificate.") + '''
<section class="band"><div class="in narrow">
  <form id="verify" class="f formcard" novalidate><label>Certificate number<input id="code" name="code" placeholder="AGL-XXXX-XXXX" autocapitalize="characters" required></label>
  <button class="btn teal" type="submit" style="justify-self:start">Check</button><p id="verify-out" class="msg" role="status" hidden></p></form>
</div></section>''')

    # Legal
    page("/privacy.html", "Privacy and cookies", "How AGLS collects, uses and protects personal information, and how this website uses cookies and local storage.",
    phead("Privacy and cookies", "Draft for review by the AGLS leadership.") + '''
<section class="band"><div class="in prose">
<p><b>Status:</b> this notice is a draft and will be finalised by the AGLS leadership before launch.</p>
<h2>Who we are</h2><p>AGLS (Advanced Geriatric Life Support) runs this website at agls.uk. For any privacy question, use the <a href="/contact.html">contact form</a>.</p>
<h2>What we collect and why</h2>
<ul><li><b>Messages and applications</b> you send through our forms: name, email and anything you choose to tell us. We use them only to reply and to manage your request.</li>
<li><b>Course accounts:</b> your email, name, institution and role, and your course progress, answers and certificate. We use these to run the course, let your approved faculty see your progress, and issue and verify certificates.</li>
<li><b>Sign-in:</b> we email you a one-time code. We do not use passwords.</li></ul>
<p>Our lawful bases under UK GDPR are your consent (forms and course sign-up) and our legitimate interest in running and securing the website.</p>
<h2>Who can see it</h2><p>AGLS admins see form messages. AGLS faculty see the progress of learners they are responsible for. Anyone with a certificate number can check the name on that certificate. We do not sell data or use advertising trackers.</p>
<h2>Where it is stored</h2><p>The website is served by GitHub Pages. Accounts, course data and messages are stored by Supabase, our database provider. Sign-in emails are sent by an email delivery service. These providers process data on our behalf under their data processing terms, and some may store it outside the UK under appropriate safeguards.</p>
<h2>How long we keep it</h2><p>Messages are kept for up to two years. Course records and certificates are kept while the course runs, so certificates stay verifiable, unless you ask us to delete them.</p>
<h2>Your rights</h2><p>You can ask to see, correct or delete your data, or object to its use, through the <a href="/contact.html">contact form</a>. You can also complain to the UK Information Commissioner's Office (ico.org.uk).</p>
<h2>Cookies and local storage</h2><p>We set no advertising or analytics cookies. When you sign in, your browser stores a sign-in token in local storage so you stay signed in; the course also saves your progress there. Signing out removes the token. Fonts are served from agls.uk itself.</p>
</div></section>''')
    page("/terms.html", "Website terms", "Terms of use for the AGLS website and online course.",
    phead("Website terms", "Draft for review by the AGLS leadership.") + '''
<section class="band"><div class="in prose">
<p><b>Status:</b> these terms are a draft and will be finalised by the AGLS leadership before launch.</p>
<h2>Educational use</h2><p>Content on agls.uk, including the AGLS online course, is for the education of healthcare professionals and the public. It is not individual medical advice and does not replace clinical judgement, local protocols or advice from your own doctor or care team.</p>
<h2>Certificates</h2><p>The AGLS online course certificate confirms that a learner completed the course. It is not an accredited CPD award, a licence or a statement of clinical competence unless AGLS states otherwise in writing.</p>
<h2>Accounts</h2><p>Course accounts are for the named learner only. Faculty and admin access is given by AGLS and may be withdrawn.</p>
<h2>Content</h2><p>Text, illustrations and course materials belong to AGLS and their authors unless stated otherwise. You may share links and print pages for personal study. Please ask before reusing material elsewhere.</p>
<h2>Links</h2><p>We are not responsible for the content of other websites we link to.</p>
<h2>Changes</h2><p>We may update these terms. The version on this page applies.</p>
</div></section>''')
    page("/accessibility.html", "Accessibility", "How the AGLS website supports accessibility, and how to report a problem.",
    phead("Accessibility", "We want everyone, including older users, to be able to use this website.") + '''
<section class="band"><div class="in prose">
<p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. The site works with keyboards and screen readers, keeps text resizable without loss of content, supports light and dark modes, respects reduced-motion settings and uses clear colour contrast.</p>
<h2>Known limits</h2><p>Some interactive parts of the online course (drag-and-drop activities and the CPR practice pad) offer alternatives but can be harder to use with a screen reader. We are improving them.</p>
<h2>Report a problem</h2><p>If anything is hard to use, please tell us through the <a href="/contact.html">contact form</a>, saying which page and what happened. We will reply and try to fix it or provide the content another way.</p>
</div></section>''')

    # Login + areas
    page("/login.html", "Sign in", "Sign in to AGLS with your email and a one-time code.", '''
<section class="band"><div class="center-card">
  <h1 style="font-size:34px">Sign in</h1>
  <div id="step-email"><p>For AGLS learners, faculty and admins. We'll email you a 6-digit code. There is no password.</p>
    <form id="email-form" class="f" novalidate><label>Email<input id="email" type="email" autocomplete="email" required></label><button class="btn teal" type="submit">Email me a code</button></form></div>
  <div id="step-code" class="hidden"><p>We sent a code to <b id="sent-to"></b>. It can take a minute; check spam if it doesn't arrive.</p>
    <form id="code-form" class="f" novalidate><label>6-digit code<input id="code" class="codebox" inputmode="numeric" autocomplete="one-time-code" maxlength="6" required></label><button class="btn teal" type="submit">Sign in</button></form>
    <p><button class="btn small line" id="again" type="button">Use a different email</button></p></div>
  <div id="step-pending" class="hidden"><p>You're signed in as <b id="pending-email"></b>, but this email doesn't have AGLS access yet.</p><p>If you have been offered a course place, ask your faculty to approve this email. Otherwise <a href="/contact.html?about=course">ask for a place</a>.</p><p><button class="btn small line" data-signout type="button">Sign out</button></p></div>
  <p class="msg err hidden" id="err" role="alert"></p>
</div></section>''', scripts=("site", "login"), noindex=True)

    page("/dashboard/index.html", "My AGLS", "Your AGLS learning dashboard.", '''
<section class="app-head"><div class="in band" style="padding-block:30px"><div><p>My AGLS</p><h1 id="hello">Welcome</h1></div><button class="btn line small" data-signout type="button" style="color:#fff">Sign out</button></div></section>
<section class="band"><div class="in">
  <div class="grid g4" id="stats"><div class="stat"><b>…</b><span>Loading</span></div></div>
  <div class="split" style="margin-top:34px">
    <article class="card"><h2 style="font-size:28px">AGLS online course</h2><p id="course-line">Loading your progress…</p><div class="progress" aria-hidden="true"><i id="bar" style="width:0"></i></div>
    <div class="cta" style="margin-top:20px"><a class="btn teal" href="/learn/course.html" id="go">Continue the course</a></div></article>
    <article class="card"><h2 style="font-size:28px">Certificate</h2><div id="cert"><p>Finish the course and your care plan to earn your certificate.</p></div></article>
  </div>
  <p class="note" style="margin-top:26px" id="staff-link"></p>
</div></section>''', scripts=("site", "dashboard"), noindex=True)

    page("/faculty/index.html", "Faculty area", "AGLS faculty area.", '''
<section class="app-head"><div class="in band" style="padding-block:30px"><div><p>Faculty area</p><h1>Learners</h1></div><div class="cta"><a class="btn small" href="/admin/" id="to-admin" hidden>Admin editor</a><button class="btn line small" data-signout type="button" style="color:#fff">Sign out</button></div></div></section>
<section class="band"><div class="in">
  <div class="grid g4" id="fstats"></div>
  <h2 style="margin-top:34px;font-size:28px">Approve learners</h2>
  <form id="approve" class="f card" novalidate><label>Emails, one per line (optionally "Name, email")<textarea id="ap-list" placeholder="Asha Rao, asha@example.org"></textarea></label>
  <label>Note (batch, institution)<input id="ap-note"></label><button class="btn teal" type="submit" style="justify-self:start">Approve for the AGLS course</button><p class="msg" id="ap-out" hidden></p></form>
  <h2 style="margin-top:34px;font-size:28px">All learners</h2>
  <div class="toolbar"><input id="lq" type="search" placeholder="Search name, email, institution" aria-label="Search learners"><button class="btn small line" id="csv" type="button">Copy as CSV</button></div>
  <div class="tablewrap"><table class="t"><thead><tr><th>Learner</th><th>Institution</th><th>Lessons</th><th>Case</th><th>Care plan</th><th>Certificate</th><th>Last active</th><th></th></tr></thead><tbody id="rows"><tr><td colspan="8" class="empty">Loading…</td></tr></tbody></table></div>
</div></section>
<dialog id="dlg"><div class="dh"><h2 id="dlg-t">Care plan</h2><button class="x" aria-label="Close" data-close>×</button></div><div class="db" id="dlg-b"></div></dialog>''', scripts=("site", "faculty"), noindex=True)

    page("/admin/index.html", "Admin editor", "AGLS admin editor.", '''
<section class="app-head"><div class="in band" style="padding-block:30px"><div><p>Admin editor</p><h1>Manage agls.uk</h1></div><div class="cta"><a class="btn small" href="/faculty/">Faculty area</a><button class="btn line small" data-signout type="button" style="color:#fff">Sign out</button></div></div></section>
<section class="band"><div class="in">
  <div class="tabs" role="tablist">
    <button role="tab" aria-selected="true" data-tab="enquiries">Messages</button><button role="tab" aria-selected="false" data-tab="posts">Articles and news</button>
    <button role="tab" aria-selected="false" data-tab="people">People</button><button role="tab" aria-selected="false" data-tab="events">Events</button><button role="tab" aria-selected="false" data-tab="staff">Faculty and admins</button>
  </div>
  <div id="panel"><p class="empty">Loading…</p></div>
</div></section>
<dialog id="dlg"><form method="dialog" id="dlg-f" novalidate><div class="dh"><h2 id="dlg-t">Edit</h2><button class="x" aria-label="Close" value="cancel" formnovalidate>×</button></div><div class="db f" id="dlg-b"></div><div class="df"><button class="btn danger small" id="dlg-del" type="button" hidden>Delete</button><span style="flex:1"></span><button class="btn line small" value="cancel" formnovalidate>Cancel</button><button class="btn teal small" id="dlg-save" value="save">Save</button></div></form></dialog>
<datalist id="topic-list">''' + "".join(f'<option value="{s_}">{e(t)}</option>' for s_, t, *_ in TOPICS) + '''</datalist>''', scripts=("site", "admin"), noindex=True)

    # Sitemap page
    links = [("Home", "/")] + [l for _, ls in NAV for l in ls] + [("Join AGLS", "/join.html"), ("Contact", "/contact.html"), ("Verify a certificate", "/verify.html"), ("Sign in", "/login.html"), ("Privacy and cookies", "/privacy.html"), ("Website terms", "/terms.html"), ("Accessibility", "/accessibility.html")]
    topics_by = {}
    for s_, t, sec, stitle, shref in TOPICS: topics_by.setdefault(stitle, []).append((t, s_))
    tl = "".join(f'<h3>{e(k)}</h3><ul class="cols2">' + "".join(f'<li><a href="/topics/{s_}.html">{e(t)}</a></li>' for t, s_ in v) + "</ul>" for k, v in topics_by.items())
    page("/sitemap.html", "Sitemap", "Every page on the AGLS website.", phead("Sitemap") + f'''
<section class="band"><div class="in split"><div><h2>Main pages</h2><ul class="dash">{"".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in links)}</ul></div><div><h2>Topics</h2>{tl}</div></div></section>''')

    page("/404.html", "Page not found", "That page could not be found.", phead("Page not found", "The page you asked for isn't here. It may have moved.") + '''
<section class="band"><div class="in cta"><a class="btn teal" href="/">Go to the home page</a><a class="btn line" href="/sitemap.html">See every page</a></div></section>''', noindex=True)

    # sitemap.xml, robots, CNAME
    today = datetime.date.today().isoformat()
    urls = "".join(f"<url><loc>{SITE}{'/' if p == '/index.html' else p.replace('/index.html', '/')}</loc><lastmod>{today}</lastmod></url>" for p, ni in PAGES if not ni and p not in ("/person.html", "/article.html"))
    urls += f"<url><loc>{SITE}/learn/</loc><lastmod>{today}</lastmod></url>"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /admin/\nDisallow: /faculty/\nDisallow: /dashboard/\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(ROOT, "CNAME"), "w").write("agls.uk\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    print(len(PAGES), "pages")

if __name__ == "__main__":
    build()
