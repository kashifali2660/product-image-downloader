"""Builds the website into docs/ (GitHub Pages serves that folder). Run: python build.py"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
BASE = "https://kashifali2660.github.io/product-image-downloader/"
NAME = "Product Image Downloader for Amazon & Temu"
STORE = "https://chromewebstore.google.com/detail/product-image-downloader/oopgfmobhenndoaklcmfbfjgjommgdpl"
SUPPORT = STORE + "/support"
UPDATED = "2026-12-25"


def install(where, text="Add to Chrome, free"):
    return f'<a class="btn" href="{STORE}?utm_source=website&amp;utm_medium={where}">{text}</a>'


GUIDES = [
    ("download-amazon-product-images.html", "Download all images from an Amazon listing",
     "One click for the whole gallery, or by hand for a single photo."),
    ("download-temu-product-images.html", "Download Temu product images",
     "Save the photos at original size, and what to do about the puzzle."),
    ("bulk-download-product-images.html", "Bulk download from a list of links",
     "Turn a spreadsheet of products into one ZIP per product."),
]


def page(file, title, desc, body, faq=None, app=False, script=False):
    url = BASE + ("" if file == "index.html" else file)
    data = []
    if app:
        data.append({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME, "url": BASE,
                     "applicationCategory": "BrowserApplication", "operatingSystem": "Chrome, Edge, Brave",
                     "description": desc, "installUrl": STORE,
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
    if faq:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>\n' for d in data)
    nav = "".join(f'<li><a href="{f}"{" aria-current=" + chr(34) + "page" + chr(34) if f == file else ""}>{t}</a></li>'
                  for f, t in [(GUIDES[0][0], "Amazon"), (GUIDES[1][0], "Temu"), (GUIDES[2][0], "Bulk")])
    (OUT / file).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/icon-128.png" type="image/png">
<link rel="preload" href="assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/share.png">
<meta name="twitter:card" content="summary_large_image">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="./"><img src="assets/icon-128.png" alt="" width="28" height="28">Product Image Downloader</a>
  <nav aria-label="Guides"><ul>{nav}</ul></nav>
</header>
<main id="main">
{body}
</main>
<footer>
  <p><a href="{SUPPORT}">Report a problem</a> <a href="privacy.html">Privacy policy</a> <a href="{STORE}?utm_source=website&amp;utm_medium=footer">Chrome Web Store</a></p>
  <p>Not affiliated with, endorsed by, or sponsored by Amazon.com, Inc., Temu, or their affiliates. Amazon and Temu are trademarks of their respective owners.</p>
</footer>
{'<script src="assets/demo.js"></script>' if script else ''}
</body>
</html>
""", encoding="utf-8", newline="\n")


def faq_html(faq):
    return '<div class="faq">' + "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq) + "</div>"


def more(current):
    items = "".join(f'<li><a href="{f}">{t}</a><span>{d}</span></li>' for f, t, d in GUIDES if f != current)
    return f'<section class="guides"><h2>More guides</h2><ul>{items}</ul></section>'


RIGHTS = """<section class="rights"><h2>Before you use the photos</h2>
<p>Product photos usually belong to the brand, seller or photographer. Downloading a photo doesn't give you the right to publish it. Use your own listings, or get permission from the owner, before putting images in a shop or an advert.</p></section>"""

# ------------------------------------------------------------------ home
home_faq = [
    ("Is it free?", "Yes. There is no account, trial or payment."),
    ("Which browsers does it work in?", "Chrome, and other Chromium browsers on a computer such as Microsoft Edge and Brave. It doesn't work on phones, Firefox or Safari."),
    ("Are the images full size?", "Yes. It saves the largest version the product gallery offers instead of the small previews. If the seller uploaded a small photo, the saved photo is that same size."),
    ("Which images does it save?", "The main gallery photos for the colour or size you picked. It doesn't save videos, customer review photos, or the pictures further down in the product description."),
    ("Which Amazon sites are supported?", "Amazon stores worldwide, including .com, .co.uk, .de, .fr, .it, .es, .ca, .com.au, .co.jp, .in and .ae. Short amzn.to and a.co links work too."),
    ("Does it collect my data?", "No. It has no tracking or analytics. Everything runs in your browser, which only contacts Amazon and Temu to load the products you ask for."),
]
page("index.html", "Amazon & Temu Image Downloader: every product photo in one ZIP",
     "Free Chrome extension that saves all full-size main product images from Amazon and Temu as a ZIP. Works on the open page or a pasted list of links.",
     f"""<section class="hero">
  <div class="pitch">
    <h1>Every product photo, in one ZIP</h1>
    <p class="lede">A free Chrome extension that saves the full-size gallery photos from any Amazon or Temu product. Open the page, or paste a whole list of links.</p>
    <p>{install("hero")}</p>
    <p class="small">No account. No tracking. Also runs in Edge and Brave.</p>
  </div>
  <div class="demo" id="demo" aria-label="Demo of the extension">
    <p class="demo-title">Enamel mug, green</p>
    <div class="sheet" id="sheet"></div>
    <button class="btn" id="save" type="button">Download ZIP (8 images)</button>
    <p class="demo-note" id="note" aria-live="polite">Try it: click a photo to skip it.</p>
  </div>
</section>

<section class="bulk">
  <div>
    <h2>Paste the list. Walk away.</h2>
    <p>Got 40 products to do? Paste the links, one per line. Each product becomes its own ZIP, named after the product. Close the popup and it keeps working.</p>
    <p><a href="{GUIDES[2][0]}">How to bulk download from a list</a></p>
  </div>
  <table>
    <caption class="hide">Pasted links and the files they become</caption>
    <thead><tr><th scope="col">You paste</th><th scope="col">You get</th></tr></thead>
    <tbody>
      <tr><td>amazon.co.uk/dp/…</td><td>Enamel mug, green.zip</td></tr>
      <tr><td>amzn.to/…</td><td>Desk lamp, brass.zip</td></tr>
      <tr><td>amazon.de/dp/…</td><td>Canvas tote, large.zip</td></tr>
      <tr><td>temu.com/…</td><td>Oak photo frame, A4.zip</td></tr>
    </tbody>
  </table>
</section>

<section class="split">
  <div><h2>What it saves</h2><ul>
    <li>All main gallery photos</li><li>The largest size on offer</li><li>The colour, size or style you selected</li><li>Files numbered in gallery order: 01, 02, 03</li></ul></div>
  <div><h2>What it doesn't</h2><ul>
    <li>Product videos</li><li>Customer review photos</li><li>Pictures inside the product description</li><li>Other colours, unless you add their links</li></ul></div>
</section>

<section class="guides"><h2>Guides</h2><ul>{"".join(f'<li><a href="{f}">{t}</a><span>{d}</span></li>' for f, t, d in GUIDES)}</ul></section>

<section><h2>Questions</h2>{faq_html(home_faq)}</section>
{RIGHTS}
<section class="end"><h2>Get the photos you came for</h2><p>{install("home-end")}</p></section>""",
     faq=home_faq, app=True, script=True)

# ------------------------------------------------------------------ amazon
faq = [
    ("Why are my saved Amazon images small?", "You probably saved a preview. Amazon shows a reduced copy and puts the size in the image address, for example ._AC_SX679_. Remove that part of the address to open the original."),
    ("Can I download every colour at once?", "Not in one click. Each colour has its own product link, so paste the link for each colour you want and you'll get one ZIP for each."),
    ("Can I download Amazon product videos or review photos?", "Not with this extension. It saves the main gallery photos only."),
    ("What do I do if Amazon asks for a CAPTCHA?", "Open Amazon in a normal tab, solve the check yourself, then press Retry failed in the extension."),
]
page(GUIDES[0][0], "How to download all images from an Amazon listing (full size)",
     "Save every main photo from an Amazon product page at full size: in one click as a ZIP, or by hand with a simple change to the image address.",
     f"""<article>
<h1>How to download all images from an Amazon listing</h1>
<p class="lede">The quickest way is a free browser extension: open the product, click the icon, and press Download ZIP. For one or two photos, you can do it by hand with no extension.</p>
<h2>Save the whole gallery in one click</h2>
<ol class="steps">
<li>Add <a href="{STORE}?utm_source=website&amp;utm_medium=amazon-guide-text">Product Image Downloader</a> to Chrome, Edge or Brave.</li>
<li>Open the Amazon product page and choose the colour or size you want.</li>
<li>Click the orange extension icon. You'll see every main photo.</li>
<li>Click any photo you don't need, and change the ZIP name if you like.</li>
<li>Press <strong>Download ZIP</strong>. The file goes to Downloads, in a folder called Amazon Images.</li>
</ol>
<p>{install("amazon-guide")}</p>
<h2>Save one photo by hand</h2>
<ol class="steps">
<li>On the product page, click the main photo to enlarge it.</li>
<li>Right-click the photo and choose <strong>Open image in new tab</strong>.</li>
<li>Look at the end of the address. Amazon adds a size code between two dots.</li>
<li>Delete the code and one of the dots, then press Enter. The original opens.</li>
<li>Right-click it and choose <strong>Save image as</strong>.</li>
</ol>
<div class="compare"><p><span>Preview</span><code>…/images/I/71example<mark>._AC_SX679_</mark>.jpg</code></p><p><span>Original</span><code>…/images/I/71example.jpg</code></p></div>
<h2>Which way should you use?</h2>
<div class="scroll"><table class="plain"><thead><tr><th scope="col"></th><th scope="col">By hand</th><th scope="col">Extension</th></tr></thead><tbody>
<tr><th scope="row">Best for</th><td>One or two photos</td><td>Whole galleries, many products</td></tr>
<tr><th scope="row">Full size</th><td>Yes, if you edit the address</td><td>Yes, automatically</td></tr>
<tr><th scope="row">File names</th><td>Amazon's codes</td><td>Numbered, in a ZIP named after the product</td></tr>
<tr><th scope="row">Install needed</th><td>No</td><td>Yes, free</td></tr></tbody></table></div>
<h2>Common questions</h2>{faq_html(faq)}
{RIGHTS}
</article>{more(GUIDES[0][0])}""", faq=faq)

# ------------------------------------------------------------------ temu
faq = [
    ("Why does Temu show a puzzle?", "Temu sometimes checks that a person is browsing. Complete the puzzle on the page yourself, then click the extension icon again."),
    ("Why does a Temu tab open when I paste links?", "Temu only loads its photos on a fully opened page. The extension opens each link briefly in a background tab, reads the gallery, and closes the tab."),
    ("Does it save the size chart?", "No. Temu's size and specification card is left out, so you get the product photos only."),
    ("Where are the photos saved?", "In your Downloads folder, inside a folder called Temu Images."),
]
page(GUIDES[1][0], "How to download Temu product images at original size",
     "Save all main photos from a Temu product as a ZIP, or save one by hand at original size. Includes what to do when Temu shows a puzzle.",
     f"""<article>
<h1>How to download Temu product images</h1>
<p class="lede">Open the product, click the extension icon, and save the whole gallery as one ZIP. If you only need one photo, you can get the original by shortening its web address.</p>
<h2>Save all the photos</h2>
<ol class="steps">
<li>Add <a href="{STORE}?utm_source=website&amp;utm_medium=temu-guide-text">Product Image Downloader</a> to Chrome, Edge or Brave.</li>
<li>Open the Temu product page and wait for the photos to appear.</li>
<li>Click the orange extension icon. It opens on the Temu tab.</li>
<li>Click any photo you want to leave out.</li>
<li>Press <strong>Download ZIP</strong>.</li>
</ol>
<p>{install("temu-guide")}</p>
<h2>Save one photo by hand</h2>
<ol class="steps">
<li>Right-click the photo and choose <strong>Open image in new tab</strong>.</li>
<li>Find the question mark in the address. Everything after it tells Temu to shrink the photo.</li>
<li>Delete the question mark and everything after it, then press Enter.</li>
<li>Right-click the larger photo and choose <strong>Save image as</strong>.</li>
</ol>
<div class="compare"><p><span>Preview</span><code>…kwcdn.com/product/example.jpg<mark>?imageView2/2/w/800</mark></code></p><p><span>Original</span><code>…kwcdn.com/product/example.jpg</code></p></div>
<h2>If it doesn't find any photos</h2>
<ul><li>Check that you're on a product page, not a search or category page.</li>
<li>Give the page a few seconds to finish loading, then click the icon again.</li>
<li>If a puzzle is showing, complete it first.</li></ul>
<h2>Common questions</h2>{faq_html(faq)}
{RIGHTS}
</article>{more(GUIDES[1][0])}""", faq=faq)

# ------------------------------------------------------------------ bulk
faq = [
    ("Can I paste ASINs instead of links?", "Not directly. Turn each ASIN into a link first by putting https://www.amazon.com/dp/ in front of it. A spreadsheet formula can do the whole column."),
    ("Is there a limit on the number of links?", "The extension doesn't set one. Start with a small batch, because Amazon or Temu may ask you to confirm you're a person after many pages."),
    ("Can I mix Amazon and Temu links?", "Paste them in separate tabs of the popup. Both lists can wait in the same queue."),
    ("Do I have to keep the popup open?", "No. Close it and the downloads continue. The icon shows how many products are left. Keep the browser itself open."),
]
page(GUIDES[2][0], "How to bulk download product images from a list of links or ASINs",
     "Turn a spreadsheet of Amazon or Temu products into one ZIP of full-size images per product. Includes a formula that turns ASINs into links.",
     f"""<article>
<h1>How to bulk download product images from a list</h1>
<p class="lede">Copy a column of product links, paste it into the extension, and press Download all. You get one ZIP per product, each named after the product.</p>
<h2>Download a whole list</h2>
<ol class="steps">
<li>Add <a href="{STORE}?utm_source=website&amp;utm_medium=bulk-guide-text">Product Image Downloader</a> to Chrome, Edge or Brave.</li>
<li>Copy your product links, one per line. A spreadsheet column works.</li>
<li>Click the orange extension icon and choose the Amazon or Temu tab.</li>
<li>Paste the links and press <strong>Download all</strong>.</li>
<li>Close the popup if you like. The icon counts down the products left.</li>
</ol>
<p>{install("bulk-guide")}</p>
<h2>Only have ASINs? Make links first</h2>
<p>With your ASINs in column A of Excel or Google Sheets, put this in B2 and drag it down:</p>
<pre><code>="https://www.amazon.com/dp/"&amp;A2</code></pre>
<p>For another country, change the ending, for example <code>amazon.co.uk</code>. Then copy column B into the extension.</p>
<h2>If some links fail</h2>
<div class="scroll"><table class="plain"><thead><tr><th scope="col">Message</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>Amazon CAPTCHA</td><td>Open Amazon in a tab, solve it, then press Retry failed.</td></tr>
<tr><td>Temu verification</td><td>Open Temu in a tab, complete the puzzle, then press Retry failed.</td></tr>
<tr><td>Not a product link</td><td>Use the product's own page, not a search or shop page.</td></tr>
<tr><td>No product images found</td><td>Open the link. The product may have been removed.</td></tr></tbody></table></div>
<h2>Good to know</h2>
<ul><li>Repeated links are only downloaded once.</li><li>You can add more links while a list is running.</li>
<li>For several colours of one product, paste the link for each colour.</li><li>Chrome may ask where to save every file. Turn that off in Chrome's download settings before a big list.</li></ul>
<h2>Common questions</h2>{faq_html(faq)}
{RIGHTS}
</article>{more(GUIDES[2][0])}""", faq=faq)

# ------------------------------------------------------------------ privacy
policy = (ROOT.parent / "store-listing" / "PRIVACY-POLICY.txt")
text = (policy if policy.exists() else ROOT / "privacy.txt").read_text(encoding="utf-8")
(ROOT / "privacy.txt").write_text(text, encoding="utf-8", newline="\n")
parts, items = [], []
for line in text.splitlines()[1:] + [""]:
    line = line.strip()
    if line.startswith("- "):
        items.append(f"<li>{html.escape(line[2:])}</li>")
        continue
    if items:
        parts.append("<ul>" + "".join(items) + "</ul>")
        items = []
    if line:
        heading = not line.endswith((".", ":")) and not line.startswith("Last updated") and len(line) < 60
        parts.append(f"<h2>{html.escape(line)}</h2>" if heading else f"<p>{html.escape(line)}</p>")
parts.append("<h2>This website</h2><p>These pages have no cookies, analytics or tracking scripts of their own. They are hosted on GitHub Pages, and GitHub may log visitors' IP addresses for security.</p>")
page("privacy.html", "Privacy policy: Product Image Downloader", "What the Product Image Downloader extension accesses and stores. It collects no personal data.",
     "<article><h1>Privacy policy</h1>" + "".join(parts) + "</article>")

page("404.html", "Page not found: Product Image Downloader", "This page doesn't exist.",
     f'<article><h1>This page doesn\'t exist</h1><p>Go to the <a href="{BASE}">home page</a> to find the guides and the extension.</p></article>')
# 404 can be served at any depth, so its links must be absolute
f = OUT / "404.html"
f.write_text(f.read_text(encoding="utf-8").replace("<meta name=\"viewport\"", f'<base href="{BASE}">\n<meta name="robots" content="noindex">\n<meta name="viewport"'), encoding="utf-8", newline="\n")

urls = [""] + [g[0] for g in GUIDES] + ["privacy.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8", newline="\n")
(OUT / ".nojekyll").write_text("")
print("built", len(urls) + 1, "pages")
