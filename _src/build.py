#!/usr/bin/env python3
"""Builds the Ethical AI Studios v2 site into ./site from templates in this file."""
import json, os, pathlib, re, html

OUT = pathlib.Path(__file__).parent.parent / "public"
BASE = "https://ethicalaistudios.com"
WA = "https://wa.me/919910109130?text="
def wa(t): return WA + html.escape(__import__("urllib.parse").parse.quote(t))
LP = '<span class="lp">Label<i>Proof</i></span>'
DATE = "2026-12-22"

ORG = {"@type":"Organization","@id":BASE+"/#org","name":"Ethical AI Studios","url":BASE+"/",
 "logo":{"@type":"ImageObject","url":BASE+"/img/logo.png","width":292,"height":84},"image":BASE+"/og/home.v2.jpg",
 "description":"Ethical AI Studios runs a done-for-you AI sales and marketing team for Indian MSMEs and brands, proved at Leh Pashmina; LabelProof, which labels AI content and keeps the proof; and labelled AI personas and AI twins.","sameAs":["https://x.com/RaghavSirJi"],"knowsAbout":["AI marketing for MSMEs","Generative engine optimisation","AI content labelling under India's IT Rules 2026","AI personas","AI twins"],
 "slogan":"If it is AI, say so. And keep the proof.","email":"raghav@ethicalaistudios.com","telephone":"+91-9910109130",
 "address":{"@type":"PostalAddress","streetAddress":"House No 1/302/16, 7th Floor, Patto Area","addressLocality":"Panjim","addressRegion":"Goa","postalCode":"403001","addressCountry":"IN"},
 "identifier":{"@type":"PropertyValue","name":"Firm registration number","value":"PNJ-F51-2026"},
 "memberOf":{"@type":"Organization","name":"Content Authenticity Initiative"},
 "founder":{"@id":BASE+"/#raghav"},"areaServed":{"@type":"Country","name":"India"},
 "contactPoint":{"@type":"ContactPoint","contactType":"sales","telephone":"+91-9910109130","email":"raghav@ethicalaistudios.com","url":"https://wa.me/919910109130","availableLanguage":["en"]}}
WEBSITE = {"@type":"WebSite","@id":BASE+"/#website","url":BASE+"/","name":"Ethical AI Studios","inLanguage":"en-IN","publisher":{"@id":BASE+"/#org"}}
PERSON = {"@type":"Person","@id":BASE+"/#raghav","name":"Raghav Chaudhry","jobTitle":"Founder and CEO","worksFor":{"@id":BASE+"/#org"},"image":BASE+"/img/raghav.jpg","url":BASE+"/about/","description":"Founder and CEO of Ethical AI Studios, with more than 30 years in business, over 20 of them in international real estate."}
SVC_LP = {"@type":"Service","@id":BASE+"/#labelproof","name":"LabelProof","serviceType":"AI content labelling","description":"Upload a picture, video or audio file. LabelProof checks for an AI label and a spoken AI line, adds only what is missing plus a tracking number, and gives you a proof report.","url":BASE+"/labelproof/","provider":{"@id":BASE+"/#org"},"areaServed":{"@type":"Country","name":"India"}}
SVC_PERSONA = {"@type":"Service","@id":BASE+"/#ai-personas","name":"AI personas","serviceType":"AI persona creation","description":"A made-up AI ambassador with a face, a voice and a character, every piece of content labelled as AI.","url":BASE+"/ai-personas/","provider":{"@id":BASE+"/#org"},"areaServed":{"@type":"Country","name":"India"}}
SVC_TWIN = {"@type":"Service","@id":BASE+"/#ai-twins","name":"AI twins","serviceType":"AI twin creation","description":"An AI copy of a real person's face and voice, made only with that person's signed consent.","url":BASE+"/ai-personas/#twins","provider":{"@id":BASE+"/#org"},"areaServed":{"@type":"Country","name":"India"}}
SVC_DEPT = {"@type":"Service","@id":BASE+"/#ai-department","name":"AI sales and marketing team","serviceType":"Done-for-you AI marketing and sales","description":"An AI team, directed by Ethical AI Studios and approved by the owner, that does the work of a marketing and sales department for an Indian brand: trade outreach by email, AI visibility in ChatGPT, Gemini and Google, search, website, photography, video and listings.","url":BASE+"/ai-marketing-team/","provider":{"@id":BASE+"/#org"},"areaServed":{"@type":"Country","name":"India"},"audience":{"@type":"BusinessAudience","name":"Owner-run brands and MSMEs in India"}}

def crumbs(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}

NAV = [("/", "Home"), ("/labelproof/", LP), ("/ai-marketing-team/", "AI marketing team"), ("/ai-personas/", "Personas &amp; twins"), ("/about/", "About"), ("/contact/", "Contact")]

def page(path, title, desc, og, ogalt, body, ld, preload=None, pagetype="WebPage", noindex=False):
    nav = "".join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h==path else ""}>{t}</a>' for h,t in NAV)
    graph = [ORG, WEBSITE, {"@type":pagetype,"@id":BASE+path+"#webpage","url":BASE+path,"name":title,"description":desc,"inLanguage":"en-IN","isPartOf":{"@id":BASE+"/#website"},"about":{"@id":BASE+"/#org"},"primaryImageOfPage":{"@type":"ImageObject","url":BASE+og,"width":1200,"height":630},"dateModified":DATE}] + ld
    pre = f'<link rel="preload" as="image" href="{preload}" fetchpriority="high">' if preload else ""
    t = html.escape(title); d = html.escape(desc); a = html.escape(ogalt)
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{BASE}{path}">
<meta name="robots" content="{'noindex, nofollow' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'}">
<meta name="theme-color" content="#0A1F44">
<link rel="preload" href="/assets/manrope.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/assets/site.v2.css">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ethical AI Studios">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{a}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{BASE}{og}">
<meta name="twitter:image:alt" content="{a}">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)}</script>
</head>
<body{" class=\"haswabar\"" if "wabar" in body else ""}>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar">
  <a class="brand" href="/"><img src="/img/logo.png" alt="Ethical AI Studios" width="146" height="42"></a>
  <nav aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <p><b style="color:#fff">Ethical AI Studios.</b> If it is AI, say so. And keep the proof.</p>
  <p><a href="/labelproof/">LabelProof</a><a href="/ai-marketing-team/">AI marketing team</a><a href="/ai-personas/">AI personas</a><a href="/ai-personas/#twins">AI twins</a><a href="/about/">About</a><a href="/contact/">Contact</a></p>
  <p>Firm Reg No PNJ-F51-2026. Registered office: House No 1/302/16, 7th Floor, Patto Area, Panjim 403001, Goa, India. Grievance Officer: Raghav Chaudhry, raghav@ethicalaistudios.com.</p>
</div></footer>
<script src="/assets/site.v2.js" defer></script>
</body>
</html>
"""

def write(path, content):
    p = OUT / path.lstrip("/")
    if path.endswith("/"): p = p / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

exec(open(pathlib.Path(__file__).parent / "pages.py").read())
exec(open(pathlib.Path(__file__).parent / "pages_checks.py").read())
print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")))
