#!/usr/bin/env python3
"""Builds public/*.html from src/*.html with a shared header and footer. No dependencies."""
from pathlib import Path
ROOT = Path(__file__).parent
PAGES = [
  # src, out, path, title, description
  ("home.html", "index.html", "/", "Slopcore Globe – AI music videos from X",
   "Slopcore Globe is a music player that plays AI music videos from X. Coming soon to iOS and Android."),
  ("privacy.html", "privacy/index.html", "/privacy/", "Privacy Policy – Slopcore Globe",
   "How the Slopcore Globe app handles your information: no login, no ads, no tracking, a random install ID for your playlist."),
  ("terms.html", "terms/index.html", "/terms/", "Terms of Use – Slopcore Globe",
   "Terms of Use for the Slopcore Globe app, including the Starred Posts Playlists subscription."),
  ("credits.html", "credits/index.html", "/credits/", "Credits – Slopcore Globe",
   "Credits for Slopcore Globe: Model 01 from slopcore.fun, posts from X and their creators, fonts and open-source licences."),
  ("playlist.html", "p/index.html", "/p/", "Starred Posts Playlist – Slopcore Globe",
   "Open this shared Starred Posts Playlist in the Slopcore Globe app."),
  ("qa.html", "qa/index.html", "/qa/", "Q&amp;A – Slopcore Globe",
   "Questions and answers about Slopcore Globe and slopcore: what Slopcore Globe is, what slopcore is, where to watch AI music videos from X, and how creators are credited."),
  ("what-is-slopcore.html", "qa/what-is-slopcore/index.html", "/qa/what-is-slopcore/", "What is slopcore? – Slopcore Globe",
   "What is slopcore? A clear explainer of the AI music-video culture that grew on X in September 2026, and how Slopcore Globe collects AI music videos and slopcore tracks from X."),
  ("404.html", "404.html", None, "Page not found – Slopcore Globe", "Page not found."),
]
def nav(path):
    items = [("/", "Home"), ("/qa/", "Q&amp;A"), ("/privacy/", "Privacy"), ("/terms/", "Terms")]
    return "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path or (h == "/qa/" and path and path.startswith("/qa/")) else ""}>{t}</a>' for h, t in items)
def jsonld_script(data):
    import json
    payload = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\u003c")
    return f'<script type="application/ld+json">\n{payload}\n</script>\n'

def faq_entities(pairs):
    return [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]

QA = [
  ("What is Slopcore Globe?",
   "A living library of AI music videos and slopcore tracks from X, picked and kept growing by the community."),
  ("What is slopcore?",
   "Slopcore started as internet slang pairing \"AI slop\" with the \"-core\" aesthetic suffix to describe the uncanny look and sound of generative AI media. In late September 2026, the word was reclaimed on X for a new wave of AI music videos openly made with — and often about — AI, sparked by @anabology's breakout post (Escape Velocity, featuring the synthetic performer Claudia), which spread rapidly after Elon Musk shared it.\n\nThe community is still shaping a permanent definition, and our take today is simple: slopcore is music video making with a fraction of the manual labor it once took — powered by smart AI workflows, character templates like Claudia, and AI music tools like Suno — yet far from sloppy or lacking personality. At its best, top creators use those tools with real imagination to tell stories, express feelings, share opinions, or react to the news through unique lyrics and visuals."),
  ("Where can I watch AI music videos and slopcore tracks for free?",
   "To catch the newest slopcore music videos as they drop — and to follow creators and like, comment on, and bookmark posts directly — searching for \"slopcore\" on X is a great place to start. Because not every top creator tags the word \"slopcore\" when they post, Slopcore Globe curates standout tracks and creators in one free iOS and Android app (no account required), with every track linking straight back to the creator's original post on X so you can explore and follow them there."),
  ("How does Slopcore Globe work with X and credit creators?",
   "Every track in Slopcore Globe plays from and links straight back to the creator's original post on X — we only include original creator uploads, never reuploads or reposted copies. Listeners can jump straight to the post on X anytime to follow the creator, like, comment, or bookmark it. Slopcore Globe is an independent community-curated app and is not affiliated with X."),
  ("How do I suggest a song or get my track added?",
   "Anyone can suggest a track using the Suggest a post option inside the Slopcore Globe app, or by tagging @slopcoreglobe on X. Just share the link to the creator's original X post (not a repost or reupload) — every suggestion is reviewed before it joins the library."),
  ("Is Slopcore Globe free, and do I need an account?",
   "Yes — Slopcore Globe is free to download and use, and you don't need an account or sign-in to browse and watch tracks."),
  ("How are tracks organized?",
   "Tracks in Slopcore Globe are organized by categories (such as genres, moods, parodies, storytelling, and recurring characters like Claudia), tempo (BPM), creator, and playlists you can share with friends. A single track can belong to multiple categories, and the community helps keep titles and tags up to date as the library grows."),
  ("Can a creator request a rename or removal?",
   "Yes. The fastest way to request removal is through Report post inside the Slopcore Globe app, and titles or categories can be updated right in the app too. If a creator doesn't have the app, they can also email hello@slopcoreglobe.com — and if an original post is deleted or made private on X, it is removed from the library automatically."),
]

def structured_data(src, path, title, desc):
    if src == "qa.html":
        return jsonld_script({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "url": "https://slopcoreglobe.com/qa/",
            "mainEntity": faq_entities(QA),
        })
    if src == "what-is-slopcore.html":
        article = {
            "@type": "Article",
            "headline": "What is slopcore?",
            "description": desc,
            "datePublished": "2026-12-27",
            "dateModified": "2026-12-27",
            "inLanguage": "en",
            "mainEntityOfPage": "https://slopcoreglobe.com/qa/what-is-slopcore/",
            "url": "https://slopcoreglobe.com/qa/what-is-slopcore/",
            "image": "https://slopcoreglobe.com/og-share-20261219.jpg",
            "author": {"@type": "Organization", "name": "Slopcore Globe", "url": "https://slopcoreglobe.com/"},
            "publisher": {"@type": "Organization", "name": "Slopcore Globe", "url": "https://slopcoreglobe.com/"},
        }
        faq = {
            "@type": "FAQPage",
            "url": "https://slopcoreglobe.com/qa/what-is-slopcore/",
            "mainEntity": faq_entities([QA[1], QA[0], QA[2], QA[3], QA[4]]),
        }
        return jsonld_script({"@context": "https://schema.org", "@graph": [article, faq]})
    return ""

def page(src, path, title, desc):
    body = (ROOT / "src" / src).read_text()
    cls = "wrap" if src in ("home.html", "404.html", "playlist.html") else "wrap prose"
    og_type = "article" if src == "what-is-slopcore.html" else "website"
    ld = structured_data(src, path, title, desc)
    canon = f'<link rel="canonical" href="https://slopcoreglobe.com{path}">\n' if path else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canon}<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Slopcore Globe">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://slopcoreglobe.com{path or '/'}">
<meta property="og:image" content="https://slopcoreglobe.com/og-share-20261219.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Slopcore Globe: a 3D globe with orbiting golden glass cards above the words SLOPCORE Globe on black">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://slopcoreglobe.com/og-share-20261219.jpg">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/site.css">
{ld}</head>
<body>
<header class="site-header"><div class="wrap"><a class="brand" href="/" aria-label="Slopcore Globe home"><img src="/apple-touch-icon.png" alt="" width="34" height="34"><span>Slopcore Globe</span></a><nav class="site-nav" aria-label="Main">{nav(path)}</nav></div></header>
<main class="{cls}">
{body.strip()}
</main>
<footer class="site-footer"><div class="wrap"><span>© 2026 Magnus Kyltveit (Kyltveit ENK, org. no. 938613125) · <a href="mailto:hello@slopcoreglobe.com">hello@slopcoreglobe.com</a></span><span><a href="/qa/">Q&amp;A</a> · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/credits/">Credits</a> · <a rel="noopener" href="https://x.com/slopcoreglobe">@slopcoreglobe</a></span></div></footer>
</body>
</html>
"""
for src, out, path, title, desc in PAGES:
    p = ROOT / "public" / out
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(src, path, title, desc))
    print("wrote", p.relative_to(ROOT))
