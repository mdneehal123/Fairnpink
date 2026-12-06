#!/usr/bin/env python3
"""Builds the Fair N Pink static site into the repository root.

Run from the repository root:  python3 _build/build.py
Edit the copy in this file, re-run, commit. Product facts live in the block
below so the site can be kept identical to what is printed on the pack.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, '_build')
SITE = 'https://www.fairnpink.in'
TODAY = '2026-10-05'

# ---- Product facts: keep these identical to the printed pack ----
WA = '919980881230'
WA_SHOW = '+91 99808 81230'
IG = 'https://www.instagram.com/fairnpinkprofessional/'
NET = '10 g'
OWNER = 'Beauty Mart Pvt Ltd'
ADDR = 'Bhatkal, Karnataka, India'
ACTIVES = [
    ('L-Glutathione', 'An antioxidant used in creams made for brighter-looking skin.'),
    ('Niacinamide', 'Vitamin B3. Helps skin look smoother and more even.'),
    ('Alpha arbutin', 'Used to help reduce the look of dark spots and uneven tone.'),
]

# The official WhatsApp glyph, used unaltered from the WhatsApp Brand Resource Center pack supplied by the owner.
WA_GLYPH = '<img class="wa-glyph" src="/assets/whatsapp-glyph-green.svg" alt="" width="%d" height="%d">'
CHAT_SVG = WA_GLYPH % (52, 52)

NAV = [('/', 'Shop'), ('/ingredients/', 'Ingredients'), ('/how-to-use/', 'How to use'),
       ('/about/', 'Our story'), ('/journal/', 'Journal'), ('/track/', 'Track order'), ('/faq/', 'Questions'), ('/contact/', 'Contact')]
FOOT = [('/', 'Shop the cream'), ('/ingredients/', 'Ingredients'), ('/how-to-use/', 'How to use'),
        ('/about/', 'Our story'), ('/journal/', 'Journal'), ('/original/', 'Check your jar'), ('/faq/', 'Questions'),
        ('/track/', 'Track order'), ('/contact/', 'Contact'), ('/shipping-policy/', 'Shipping'), ('/refund-policy/', 'Returns and refunds'),
        ('/privacy-policy/', 'Privacy'), ('/terms/', 'Terms')]


def wa_link(text):
    from urllib.parse import quote
    return 'https://wa.me/%s?text=%s' % (WA, quote(text))


def page(path, title, desc, body, schema=None, home=False, crumbs=None, index=True, js='', og=None, preimg='pack-1.webp'):
    url = SITE + path
    nav = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == path else '', t) for h, t in NAV)
    foot = ''.join('<a href="%s">%s</a>' % (h, t) for h, t in FOOT)
    graph = [{
        '@type': 'Organization', '@id': SITE + '/#org', 'name': 'Fair N Pink', 'url': SITE + '/',
        'logo': SITE + '/assets/icon.svg', 'sameAs': [IG], 'legalName': OWNER,
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Bhatkal', 'addressRegion': 'Karnataka', 'addressCountry': 'IN'},
        'contactPoint': {'@type': 'ContactPoint', 'telephone': '+' + WA, 'contactType': 'customer service', 'areaServed': 'IN'}
    }, {
        '@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'Fair N Pink', 'publisher': {'@id': SITE + '/#org'}
    }]
    if crumbs:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': crumbs, 'item': url}]})
    if schema:
        graph += schema
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)
    if home:
        bar = '<div class="bar"><div><b id="bar-total">₹999</b><span id="bar-qty">Pack of 1 · Fair N Pink</span></div><button type="button" class="btn" id="buy-bar">Buy now</button></div>'
        script = '<script src="/assets/store.js" defer></script>'
    else:
        bar = '<div class="bar"><div><b>From ₹999</b><span>Advance Radiance Cream · %s</span></div><a class="btn" href="/#buy">Shop now</a></div>' % NET
        script = '<script src="/assets/%s" defer></script>' % js if js else ''
    html = '''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="TFbjFZw5dygwLLIfSzMkKCKl0iaAG4a8xLqHDha4gwM">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(url)s">
<meta name="theme-color" content="#FAF7F5">
<meta property="og:type" content="%(ogtype)s">
<meta property="og:site_name" content="Fair N Pink">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(site)s/assets/%(ogimg)s">
%(ogextra)s<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
%(preload)s<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Jost:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18495856180"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18495856180');</script>
%(pixel)s<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(pixelimg)s<a class="skip" href="#main">Skip to content</a>
<div class="strip">Free shipping on every order · Dispatched within 24 hours</div>
<div class="wrap">
  <header class="head">
    <a class="brand" href="/">Fair N Pink</a>
    <nav class="nav" aria-label="Main">%(nav)s</nav>
  </header>
  <main id="main">
%(body)s
  </main>
  <footer>
    <nav class="foot-nav" aria-label="Footer">%(foot)s</nav>
    <p>WhatsApp: <a href="https://wa.me/%(wa)s">%(wa_show)s</a> · Instagram: <a href="%(ig)s" target="_blank" rel="noopener">@fairnpinkprofessional</a></p>
    <div class="accept" aria-label="Payment methods we accept"><span class="accept-h">We accept</span><span>UPI</span><span>Debit cards</span><span>Credit cards</span><span>Netbanking</span><span>Cash on Delivery</span></div>
    <p>Online payments are processed securely by Razorpay.</p>
    <p>Fair N Pink is a brand owned by %(owner)s, %(addr)s.</p>
    <p>Also from the same team: <a href="https://mircglow.com/" target="_blank" rel="noopener">Mirc Glow avocado night creams</a>.</p>
    <p>© Fair N Pink. Results vary from person to person. This cream is a cosmetic and is not meant to treat any medical condition.</p>
  </footer>
</div>
<a class="chat" id="wa-chat" href="%(chat)s" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">%(svg)s<span>WhatsApp us</span></a>
%(bar)s
%(script)s
</body>
</html>
''' % dict(title=title, desc=desc, url=url, site=SITE, ld=ld, nav=nav, foot=foot, body=body, wa=WA, wa_show=WA_SHOW,
           ig=IG, svg=CHAT_SVG, owner=OWNER, addr=ADDR, bar=bar, script=script, ogtype='product' if home else 'website',
           robots='' if index else '<meta name="robots" content="noindex">\n',
           pixel=(PIXEL_HEAD if index else ''), pixelimg=(PIXEL_IMG if index else ''),
           ogextra=(og[0] if og else OG_PRODUCT if home else ''), ogimg=(og[1] if og else 'product-1080.jpg' if home else 'og.jpg'),
           preload='<link rel="preload" as="image" href="/assets/%s" fetchpriority="high">\n' % preimg if home else '',
           chat=wa_link('Hello, I have a question about Fair N Pink Advance Radiance Cream.'))
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/404' else os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(html)


PIXEL_IDS = ['904249834967161', '1959679618035331']  # Meta Pixels; every event goes to both. Left off the owner-only and not-found pages.
PIXEL_HEAD = """<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');%sfbq('track','PageView');</script>
""" % ''.join("fbq('init','%s');" % i for i in PIXEL_IDS)
PIXEL_IMG = ''.join('<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id=%s&amp;ev=PageView&amp;noscript=1"></noscript>\n' % i for i in PIXEL_IDS)


# Product tags read by Instagram / Facebook shopping links and other link previews.
OG_PRODUCT = '''<meta property="product:brand" content="Fair N Pink">
<meta property="product:availability" content="in stock">
<meta property="product:condition" content="new">
<meta property="product:price:amount" content="999">
<meta property="product:price:currency" content="INR">
<meta property="product:retailer_item_id" content="FNP-ARC-P1">
<meta property="og:image:width" content="1080">
<meta property="og:image:height" content="1080">
<meta property="og:price:amount" content="999">
<meta property="og:price:currency" content="INR">
'''
PRODUCT_PATH = '/product/fair-n-pink-advance-radiance-cream/'


def sec(eyebrow, h, lead='', inner='', tag='h2', id=''):
    return '''    <section%s>
      <div class="sec-h"><span class="eyebrow">%s</span><%s>%s</%s>%s</div>
%s
    </section>
''' % (' id="%s"' % id if id else '', eyebrow, tag, h, tag, '<p>%s</p>' % lead if lead else '', inner)


def top(eyebrow, h1, lead):
    return '''    <div class="page-top">
      <span class="eyebrow">%s</span>
      <h1>%s</h1>
      <p class="sub">%s</p>
    </div>
''' % (eyebrow, h1, lead)


def faq_html(items, first_open=True):
    out = []
    for i, (q, a) in enumerate(items):
        out.append('      <details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 and first_open else '', q, a))
    return '\n'.join(out)


def strip_tags(t):
    return re.sub(r'<[^>]+>', '', t)


CTA = '''    <section>
      <div class="cta">
        <div><h2>Advance Radiance Cream</h2><p>From ₹999 for a %s jar. Free shipping on every order. Cash on Delivery is available, with nothing to pay upfront.</p></div>
        <a class="btn" href="/#buy">Shop the cream</a>
      </div>
    </section>
''' % NET

ACT_GRID = '      <div class="ing">' + ''.join('<div class="hero-ing"><h3>%s</h3><p>%s</p></div>' % a for a in ACTIVES) + '</div>'

RITUAL = '''      <div class="use">
        <div><h3>Morning</h3><ol><li>Wash your face and pat it dry.</li><li>Take a pea-sized amount of cream.</li><li>Spread a thin layer over face and neck.</li><li>Finish with sunscreen before you go out.</li></ol></div>
        <div><h3>Night</h3><ol><li>Wash off the day's dirt, sweat and sunscreen.</li><li>Take a pea-sized amount of cream.</li><li>Massage gently until it is absorbed.</li><li>Leave it on overnight.</li></ol></div>
      </div>'''

NOTE = '''      <div class="note">
        <div><h3>Patch test first</h3><p>Try a small amount on your inner arm for 24 hours before using it on your face.</p></div>
        <div><h3>Use sunscreen daily</h3><p>Sun exposure is the main cause of dullness and dark patches. No cream can keep up without it.</p></div>
        <div><h3>Give it time</h3><p>Skin changes slowly and results differ from person to person. Use it consistently for a few weeks.</p></div>
      </div>'''

WEEKS = '''      <ol class="weeks">
        <li><span class="wk">Week 1</span><h3>Settling in</h3><p>Use it morning and night after a patch test. Skin usually feels softer and better moisturised.</p></li>
        <li><span class="wk">Week 2</span><h3>Building the habit</h3><p>Keep to twice a day with sunscreen every morning. Skin may start to look fresher.</p></li>
        <li><span class="wk">Week 4</span><h3>First real check</h3><p>Compare your skin with a photo from day one, in the same light.</p></li>
        <li><span class="wk">Week 8</span><h3>Dark spots take longest</h3><p>Marks fade slowly and some may not change. No cream changes your natural skin tone.</p></li>
      </ol>'''

PRICE_TBL = '''      <div class="tbl"><table>
        <thead><tr><th>Pack</th><th>MRP (printed)</th><th>Price</th><th>Per jar</th><th>Paid online</th></tr></thead>
        <tbody>
          <tr><td>Pack of 1</td><td>₹1,200</td><td>₹999</td><td>₹999</td><td>₹899</td></tr>
          <tr><td>Pack of 2</td><td>₹2,400</td><td>₹1,899</td><td>₹950</td><td>₹1,749</td></tr>
          <tr><td>Pack of 3</td><td>₹3,600</td><td>₹2,699</td><td>₹900</td><td>₹2,449</td></tr>
        </tbody>
      </table></div>'''

exec(open(os.path.join(B, 'journal_data.py')).read())
exec(open(os.path.join(B, 'short_answers.py')).read())
exec(open(os.path.join(B, 'journal_more.py')).read())

# Reels from the brand's own Instagram account, shown on the home page.
SHOW_REELS = False  # Instagram answers 'link may be broken' for these reels when embedded, so the section stays off
REELS = ['DPD4bkqks99', 'DQ9ZhewEtNJ', 'DLmVkaRxTiT', 'DHeKHHyMqgn', 'DNdB7wniENX', 'DQ_wpetjXKN']
REELS_HTML = '''    <section id="videos">
      <div class="film" id="reels" data-reels="%s">
        <div class="film-copy">
          <span class="eyebrow">On Instagram</span>
          <h2>See the cream in use</h2>
          <p>Short films from our Instagram, @fairnpinkprofessional. Tap a film to play it.</p>
          <div class="film-nav">
            <button type="button" id="reel-prev" aria-label="Previous film">&#8592;</button>
            <span id="reel-count" aria-live="polite">1 / %d</span>
            <button type="button" id="reel-next" aria-label="Next film">&#8594;</button>
          </div>
          <a class="film-follow" href="%s" target="_blank" rel="noopener">Follow us on Instagram</a>
        </div>
        <div class="film-stage"><div class="film-slot" id="reel-slot"><a class="film-fallback" href="https://www.instagram.com/reel/%s/" target="_blank" rel="noopener">Watch on Instagram</a></div></div>
      </div>
    </section>
''' % (','.join(REELS), len(REELS), IG, REELS[0])

# Picture cards on the home page: a real product photo, a headline label and one small fact card each.
LOOKS = [
    ('jar-and-box-m.webp', 'Fair N Pink jar beside its box on satin', ['Your daily', 'radiance essential'], 'What is inside', 'Glutathione, niacinamide and alpha arbutin in one cream.'),
    ('pack-1.webp', 'Fair N Pink jar in front of a swatch of pink cream', ['A soft', 'pink cream'], 'How to use', 'A pea-sized amount, morning and night. Sunscreen in the morning.'),
    ('pack-2.webp', 'Two jars of Fair N Pink Advance Radiance Cream', ['Better', 'in pairs'], 'Pack of 2', '₹1,749 when you pay online. ₹875 a jar, with free shipping.'),
    ('pack-3.webp', 'Three jars of Fair N Pink Advance Radiance Cream', ['Stock up', 'and save'], 'Pack of 3', '₹2,449 when you pay online. ₹816 a jar, our best value.'),
]
FILMS = [('film-1', 'The cream on film', 'A short film of the jar, the cream and how it sits on skin.'),
         ('film-2', 'From jar to skin', 'Open the jar, take a little, and smooth it over the face.'),
         ('film-3', 'A pea-sized amount', 'The jar, the cream inside, and a small amount applied to the cheek.'),
         ('film-4', 'The texture', 'A close look at the soft pink cream in the jar.')]
FILMS_WITH_SOUND = ('film-1',)  # film-2 is a silent cut
FILM_CARD = '''        <figure class="filmcard">
          <div class="filmwrap"><video class="filmv" src="/assets/%s.mp4" poster="/assets/%s.webp" muted loop playsinline preload="none" width="720" height="1280" aria-label="%s"></video>%s</div>
          <figcaption><b>%s</b><span>Illustrative film made for the brand</span></figcaption>
        </figure>'''
FILMS_HTML = sec('On film', 'See it in motion', 'Four short films. They start without sound as you scroll.',
    '      <div class="films">\n' + '\n'.join(FILM_CARD % (f, f, d, '<button type="button" class="filmsound" aria-pressed="false">Tap for sound</button>' if f in FILMS_WITH_SOUND else '', t) for f, t, d in FILMS) + '\n      </div>', id='films')

LOOKS_HTML = '''    <section id="looks">
      <div class="sec-h"><span class="eyebrow">A closer look</span><h2>The cream, up close</h2></div>
      <div class="looks" tabindex="0" aria-label="Product pictures">''' + ''.join(
    '<article class="look"><div class="look-pic"><img src="/assets/%s" alt="%s" width="720" height="720" loading="lazy">'
    '<h3 class="look-h">%s</h3></div><div class="look-card"><b>%s</b><p>%s</p></div></article>'
    % (img, alt, ''.join('<span>%s</span>' % t for t in head), k, v) for img, alt, head, k, v in LOOKS) + '''</div>
    </section>
'''

# Ingredient spotlight cards for the home page. The small drawings are simple original line motifs.
SPOTS = [
    ('01', 'The antioxidant', 'L-Glutathione', 'Made of three amino acids. Used in creams made for brighter-looking skin.', 'blush',
     '<circle cx="34" cy="62" r="15"/><circle cx="86" cy="62" r="15"/><circle cx="60" cy="26" r="15"/><path d="M45 52l8-14M75 52l-8-14M49 62h22"/>'),
    ('02', 'Vitamin B3', 'Niacinamide', 'One of the most widely used skincare ingredients. Helps skin look smoother and more even.', 'sand',
     '<path d="M60 14c17 21 26 35 26 47a26 26 0 0 1-52 0c0-12 9-26 26-47Z"/><path d="M47 62a13 13 0 0 0 10 12"/>'),
    ('03', 'For uneven tone', 'Alpha arbutin', 'Used to help reduce the look of dark spots and uneven tone, gradually.', 'mist',
     '<circle cx="22" cy="46" r="12" fill="currentColor" fill-opacity=".55"/><circle cx="54" cy="46" r="12" fill="currentColor" fill-opacity=".3"/><circle cx="86" cy="46" r="12" fill="currentColor" fill-opacity=".12"/><path d="M14 76h80M86 70l8 6-8 6"/>'),
]
SPOTS_HTML = '      <div class="spots" tabindex="0" aria-label="Key ingredients">' + ''.join(
    '<article class="spot spot-%s"><span class="spot-n">%s</span>'
    '<svg viewBox="0 0 120 92" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
    '<div><span class="spot-k">%s</span><h3>%s</h3><p>%s</p></div></article>' % (tone, n, art, k, name, text)
    for n, k, name, text, tone, art in SPOTS) + '</div>'

# Moving ribbon of short phrases, and a row of four assurance tiles, both on the home page.
RIBBON_WORDS = ['Glutathione', 'Niacinamide', 'Alpha arbutin', NET + ' jar', 'Morning and night', 'Free shipping', 'Cash on Delivery', 'Dispatched in 24 hours']
_run = ''.join('<span>%s</span>' % w for w in RIBBON_WORDS)
RIBBON_HTML = '    <div class="ribbon" aria-hidden="true"><div class="ribbon-track">%s%s</div></div>\n' % (_run, _run)
_ico = '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
BADGES = [
    ('<circle cx="24" cy="24" r="17"/><path d="M24 14v10l7 4"/>', 'Ships in 24 hours', 'Except Sundays and national holidays.'),
    ('<rect x="6" y="13" width="36" height="22" rx="3"/><circle cx="24" cy="24" r="5"/><path d="M12 19v10M36 19v10"/>', 'Cash on Delivery', 'Nothing to pay now. Pay in cash when it arrives.'),
    ('<rect x="10" y="21" width="28" height="19" rx="3"/><path d="M16 21v-5a8 8 0 0 1 16 0v5M24 28v5"/>', 'Secure payment', 'UPI, cards and netbanking through Razorpay.'),
    ('<path d="M24 6l15 6v10c0 10-6 17-15 20-9-3-15-10-15-20V12l15-6Z"/><path d="M17 24l5 5 9-10"/>', 'Sealed, from the brand', 'Packed and sent by Fair N Pink.'),
]
BADGES_HTML = '    <section>\n      <ul class="badges">' + ''.join(
    '<li>%s<b>%s</b><span>%s</span></li>' % (_ico % art, t, d) for art, t, d in BADGES) + '</ul>\n    </section>\n'

# "Why Fair N Pink": four promises, each one a fact already stated elsewhere on the site.
WHY = [
    ('<path d="M9 3h6M10 3v5l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 14h9"/>', 'Ingredients you can read',
     'Glutathione, niacinamide and alpha arbutin. The full ingredient list is printed on every box.'),
    ('<path d="M12 3 4 6v6c0 5 3.4 8.4 8 9.5 4.6-1.1 8-4.5 8-9.5V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>', 'Sealed and sent by the brand',
     'Every order from this site is packed and sent sealed by our own team in Bhatkal.'),
    ('<path d="M7 4h10M7 8h10M10 4c3 0 5 2 5 4s-2 4-5 4H7l7 8"/>', 'One honest price',
     'Free shipping and no hidden charges. No extra fee for Cash on Delivery.'),
    ('<path d="M4 5h16v11H9l-5 4V5Z"/><path d="M8 9h8M8 12h5"/>', 'A real person on WhatsApp',
     'Questions before or after you order are answered by our team on WhatsApp.'),
]
WHY_HTML = sec('Why Fair N Pink', 'What you can count on', '', '      <ul class="why">' + ''.join(
    '<li><span class="why-ico"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span><b>%s</b><span>%s</span></li>' % (art, t, d) for art, t, d in WHY) + '</ul>')

# Customer reviews: copied word for word from verified Flipkart purchases (confirmed genuine by the brand owner).
# No aggregateRating schema for these: Google does not allow marking up reviews collected on another site.
REVIEWS = [
    ("Absolutely love this Glutathione Night Cream! I've been using it for a few weeks now and already notice a difference in the texture and brightness of my skin. The cream is light, absorbs quickly, and doesn't leave any greasy residue. Waking up with soft, glowing skin has become a daily pleasure. Highly recommend!", 'Flipkart customer', 'Indore'),
    ('Nice product, using it a week getting good result.', 'Kushagra C.', 'Indore'),
    ('Very nice cream. Gives good glow.', 'Flipkart customer', 'Indore'),
    ('Leaves my skin feeling incredibly soft, highly recommended!', 'Flipkart customer', 'Indore'),
    ('Highly recommend for anyone looking to enhance their skin glow.', 'Vinay B.', 'Indore'),
]
REVIEWS_HTML = sec('Reviews', 'Loved by our customers',
    '<span class="rv-stars" aria-hidden="true">★★★★★</span> <b>4.6 out of 5</b> on Flipkart, from 21 ratings',
    '      <ul class="rv">' + ''.join(
        '<li><span class="rv-stars" aria-label="5 out of 5 stars">★★★★★</span><p>&ldquo;%s&rdquo;</p><span class="rv-who"><b>%s</b> · %s · Verified Flipkart purchase</span></li>' % (t, n, c)
        for t, n, c in REVIEWS) + '</ul>\n      <p class="rv-note">Reviews shown word for word from verified Flipkart purchases. Results vary from person to person.</p>', id='reviews')

BRIGHT_INTRO = sec('Glow cream for face', 'A glutathione face cream for glowing, even-looking skin', '', '''      <div class="prose">
        <p>Fair N Pink Advance Radiance Cream is a brightening glutathione face cream for dull skin, uneven skin tone, dark spots and marks. It combines three well-known ingredients in one light, moisturising glow cream:</p>
        <ul>
          <li><b>L-Glutathione</b>, an antioxidant used in brightening creams for a radiant-looking, glowing complexion</li>
          <li><b>Niacinamide</b> (vitamin B3), which helps skin look smoother and more even</li>
          <li><b>Alpha arbutin</b>, used to help reduce the look of dark spots, dark patches and uneven tone</li>
        </ul>
        <p>Use it as a day and night cream: in the morning under sunscreen, and at night as your night cream, while skin rests.</p>
        <p>It suits women and men, and every skin type. At ₹999 for a 10 g jar it is a face cream under ₹1,000, with free shipping and Cash on Delivery.</p>
        <p>Most people judge a brightening cream after a few weeks of daily use, and results differ from person to person. It contains no steroids, mercury, hydroquinone or parabens.</p>
      </div>''')
# ---------------- Home ----------------
hero = open(os.path.join(B, 'hero.html')).read()


def swap(text, old, new, count=1):
    assert text.count(old) == count, (old, text.count(old))
    return text.replace(old, new)


# The intro line under the title is left out: the benefit tiles below the title now say it.
hero = swap(hero, '        <p class="sub">A face cream with glutathione, niacinamide, alpha arbutin and kojic acid, in a silver jar with a soft pink texture. Use a small amount morning and night for brighter-looking skin.</p>\n', '')
hero = swap(hero, '<span>Alpha arbutin</span><span>Kojic acid</span>', '<span>Alpha arbutin</span><span>%s jar</span>' % NET)
hero = swap(hero, '<div class="buy">', '<div class="buy" id="buy">')
hero = swap(hero, '<span class="h1-sub">With glutathione</span>', '<span class="h1-sub">Brightening face cream with glutathione</span>')

# Benefit tiles under the product title. Cosmetic wording only ("looking"), matching the ingredients above.
_bico = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
BENEFITS = [
    ('<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/><circle cx="12" cy="12" r="3.2"/>', 'Brighter-looking skin'),
    ('<circle cx="12" cy="12" r="8"/><circle cx="9" cy="10" r="1.2"/><circle cx="14.5" cy="13.5" r="1.6"/><path d="M4 20 20 4"/>', 'Fades look of dark spots'),
    ('<path d="M4 12h16M4 7h16M4 17h16"/>', 'More even-looking tone'),
    ('<path d="M3 15c3-3 6 3 9 0s6 3 9 0"/><path d="M3 10c3-3 6 3 9 0s6 3 9 0"/>', 'Smoother, softer feel'),
    ('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>', 'Deep, lasting moisture'),
    ('<circle cx="7.5" cy="12" r="3"/><path d="M7.5 5.5v1.5M7.5 17v1.5M2 12h1.5"/><path d="M18 7.5a4.8 4.8 0 1 0 3 8.4 5.6 5.6 0 0 1-3-8.4Z"/>', 'Morning and night use'),
]
BENEFITS_HTML = '        <ul class="benefits" aria-label="What it does">' + ''.join(
    '<li><span class="bf-ico">%s</span>%s</li>' % (_bico % art, text) for art, text in BENEFITS) + '</ul>\n'
# "Free from" badges, as confirmed by the brand owner for the current formula.
FREE_FROM = ['Steroids', 'Mercury', 'Hydroquinone', 'Parabens']
_ban = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/></svg>'
FREE_HTML = '        <ul class="freefrom" aria-label="Free from">' + ''.join('<li>%sNo %s</li>' % (_ban, w.lower()) for w in FREE_FROM) + '</ul>\n'
# Flipkart-style rating chip under the title; links down to the reviews section.
RATING_CHIP = '        <a class="rv-chip" href="#reviews" aria-label="Rated 4.6 out of 5 on Flipkart from 21 ratings. See reviews"><b>4.6</b><span class="rv-chip-star" aria-hidden="true">★</span><span class="rv-chip-sep" aria-hidden="true"></span><span>21 ratings on Flipkart</span></a>\n'
hero = swap(hero, '</h1>\n', '</h1>\n' + BENEFITS_HTML + FREE_HTML)
# Rating chip sits directly below the price line.
hero = swap(hero, '<span id="price-note">inclusive of all taxes</span></div>\n', '<span id="price-note">inclusive of all taxes</span></div>\n' + RATING_CHIP)
hero = swap(hero, 'href="#policies"', 'href="/privacy-policy/"')
hero = swap(hero, '<img id="media-photo" src="/assets/pack-1.webp"', '<img id="media-photo" src="/assets/pack-1.webp" fetchpriority="high"')

HOME_FAQ = [
    ('What is Fair N Pink cream?', 'Fair N Pink Advance Radiance Cream is a %s face cream with L-glutathione, niacinamide (vitamin B3) and alpha arbutin, used morning and night for brighter, more even-looking skin. It is made by Beauty Mart Pvt Ltd in Bhatkal, Karnataka. See <a href="/ingredients/">what is inside</a>.' % NET),
    ('What is the price of Fair N Pink Advance Radiance Cream?', 'The MRP printed on the box is ₹1,200 for one %s jar. On this store one jar is ₹999, a pack of 2 is ₹1,899 and a pack of 3 is ₹2,699. You save a further ₹100, ₹150 or ₹250 when you pay online.' % NET),
    ('What size is the Fair N Pink cream jar?', 'Each jar holds %s of cream. The net weight is printed on the box.' % NET),
    ('How do I use it?', 'Apply a pea-sized amount to clean skin, morning and night, with sunscreen in the morning.'),
    ('How long does it take to show results?', 'It differs from person to person. Use it for a few weeks before you judge it.'),
    ('Can I buy Fair N Pink cream online with Cash on Delivery?', 'Yes. Choose Cash on Delivery, pay nothing now, and pay in cash when the parcel arrives. Or pay in full online and save up to ₹250.'),
    ('Can I use Fair N Pink as a night cream?', 'Yes. It is a day and night cream. Use it in the morning under sunscreen, and at night as your night cream on clean skin.'),
    ('Can men use Fair N Pink cream?', 'Yes. It suits women and men, and every skin type. Use a pea-sized amount on the face and neck.'),
    ('Does it help with dark spots and uneven skin tone?', 'It contains alpha arbutin and niacinamide, which are used in creams to help reduce the look of dark spots, marks and uneven skin tone. Results differ from person to person. For deep or spreading patches, see a dermatologist.'),
    ('Does Fair N Pink cream contain steroids or mercury?', 'No. It contains no steroids, mercury, hydroquinone or parabens. It does contain fragrance, so patch test on your inner arm for 24 hours before the first use.'),
    ('Does Fair N Pink cream make skin fair?', 'No. Despite the name, it is a cosmetic cream that helps skin look brighter and more even, and helps tan and dark spots look lighter over weeks with daily sunscreen. It does not change your natural skin colour.'),
    ('Is Fair N Pink the same as the Fair &amp; Pink cream sold in Pakistan?', 'No. Creams with similar names sold outside India are different products, with other sizes, formulas and prices. Fair N Pink Advance Radiance Cream is the %s jar sold on this website. See <a href="/journal/fair-and-pink-cream/">Fair and Pink cream: the name explained</a>.' % NET),
    ('When will my order arrive?', 'Orders are dispatched within 24 hours, except on Sundays and national holidays, and delivered in 3 to 7 working days.'),
]

home = hero + RIBBON_HTML + BADGES_HTML + REVIEWS_HTML + '''
    <section>
      <p class="creed">A quiet daily ritual for skin that looks luminous, morning and night.</p>
      <span class="creed-by">Fair N Pink</span>
    </section>

''' + BRIGHT_INTRO + WHY_HTML + sec('The cream', 'Fair N Pink Advance Radiance Cream', '', '''      <div class="about">
        <div>
          <p>Fair N Pink Advance Radiance Cream, often called Fair N Pink glutathione cream, is a face cream with glutathione, niacinamide and alpha arbutin in a moisturising base. It comes in a %s silver jar with a clear faceted lid, and the cream itself is a soft pink.</p>
          <p>It is meant for daily use. Apply a small amount after washing your face in the morning, under sunscreen, and again before bed. A pea-sized amount covers the face and neck.</p>
          <p>One %s jar costs ₹999, and each jar costs less when you buy a pack of 2 or 3. Your order is packed and sent sealed by our team at Beauty Mart in Bhatkal. <a href="/about/">Read our story</a>.</p>
        </div>
        <ul aria-label="What it is used for">
          <li>Helps skin look brighter and fresher</li>
          <li>Helps skin look more even</li>
          <li>Moisturises and leaves skin feeling soft</li>
          <li>One cream for morning and night</li>
        </ul>
      </div>''' % (NET, NET), id='about') + LOOKS_HTML + FILMS_HTML + (REELS_HTML if SHOW_REELS else '') + sec('What is inside', 'Three ingredients it is built around', 'Each one has a clear job. The full list is printed on every box.',
    SPOTS_HTML + '\n      <p class="more"><a href="/ingredients/">More about the ingredients</a></p>') + sec('The ritual', 'How to use it', 'Morning and night, in under a minute.',
    RITUAL + '\n      <p class="more"><a href="/how-to-use/">The full routine and what to expect</a></p>') + '''    <section>
''' + NOTE + '''
    </section>
''' + sec('Price', 'Fair N Pink cream price', 'One 10 g jar is ₹999, inclusive of all taxes. Each jar costs less in a pack of 2 or 3, and paying online takes a little more off.', PRICE_TBL, id='price') + sec('Packed by us', 'Sealed, and shipped from Bhatkal', '', '''      <div class="split">
        <img src="/assets/jar-and-box-m.webp" alt="Fair N Pink Advance Radiance Cream jar beside its white box" width="800" height="800" loading="lazy">
        <div>
          <p>Every order placed on fairnpink.in is packed and sent by our team at Beauty Mart in Bhatkal. The jar arrives sealed, in its white box with the red leaf logo.</p>
          <p>Our guide shows what the box, the jar and the seal look like, so you know what to expect when your parcel arrives.</p>
          <p class="more"><a href="/original/">What your jar should look like</a></p>
        </div>
      </div>''') + '%%JOURNAL%%' + sec('Questions', 'Before you order', '', faq_html(HOME_FAQ) + '\n      <p class="more"><a href="/faq/">All questions and answers</a></p>')

HOME_BODY = home.replace('%%JOURNAL%%', sec('Journal', 'Read before you buy', '', jlist(ARTICLES[:3]) + '\n      <p class="more"><a href="/journal/">All articles</a></p>'))
PACK_PRICE = {1: 999, 2: 1899, 3: 2699}   # keep identical to PACKS in store.js and to the server price table
PACK_PATH = {1: PRODUCT_PATH, 2: '/product/fair-n-pink-advance-radiance-cream-pack-of-2/', 3: '/product/fair-n-pink-advance-radiance-cream-pack-of-3/'}
PACK_IMG = {1: ['jar-and-box.jpg', 'merchant-pack-1.jpg'], 2: ['merchant-pack-2.jpg', 'jar-and-box.jpg'], 3: ['merchant-pack-3.jpg', 'jar-and-box.jpg']}


def product_schema(url, n=1):
    return [{
         '@type': 'Product', '@id': url + '#product', 'name': 'Fair N Pink Advance Radiance Cream' + ('' if n == 1 else ', Pack of %d' % n), 'sku': 'FNP-ARC-P%d' % n,
         'description': ('A face cream with glutathione, niacinamide and alpha arbutin, in a %s jar.' % NET) if n == 1 else ('%d jars of Fair N Pink Advance Radiance Cream (%d x %s), a face cream with glutathione, niacinamide and alpha arbutin.' % (n, n, NET)),
         'image': [SITE + '/assets/' + i for i in PACK_IMG[n]], 'category': 'Face cream',
         'brand': {'@type': 'Brand', 'name': 'Fair N Pink'},
         'offers': {'@type': 'Offer', 'url': url, 'price': str(PACK_PRICE[n]), 'priceCurrency': 'INR',
                    'availability': 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/NewCondition',
                    'shippingDetails': {'@type': 'OfferShippingDetails',
                        'shippingRate': {'@type': 'MonetaryAmount', 'value': '0', 'currency': 'INR'},
                        'shippingDestination': {'@type': 'DefinedRegion', 'addressCountry': 'IN'},
                        'deliveryTime': {'@type': 'ShippingDeliveryTime',
                            'handlingTime': {'@type': 'QuantitativeValue', 'minValue': 0, 'maxValue': 1, 'unitCode': 'DAY'},
                            'transitTime': {'@type': 'QuantitativeValue', 'minValue': 3, 'maxValue': 7, 'unitCode': 'DAY'}}},
                    # Same terms as /refund-policy/: unopened, sealed jars within 7 days, by post, change-of-mind return shipping paid by the buyer.
                    'hasMerchantReturnPolicy': {'@type': 'MerchantReturnPolicy', 'applicableCountry': 'IN',
                        'returnPolicyCategory': 'https://schema.org/MerchantReturnFiniteReturnWindow', 'merchantReturnDays': 7,
                        'returnMethod': 'https://schema.org/ReturnByMail', 'returnFees': 'https://schema.org/ReturnFeesCustomerResponsibility',
                        'itemCondition': 'https://schema.org/NewCondition', 'merchantReturnLink': SITE + '/refund-policy/'},
                    'seller': {'@id': SITE + '/#org'}}}]
page('/', 'Fair N Pink Cream | Glutathione Face Cream, 10 g, ₹999',
     'Fair N Pink cream (Advance Radiance Cream): glutathione, niacinamide and alpha arbutin for brighter-looking skin. 10 g jar, ₹999, free shipping and COD.',
     HOME_BODY, home=True, schema=product_schema(SITE + '/') + [{'@type': 'FAQPage', 'mainEntity': [
         {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in HOME_FAQ]}])
# The same store on a product address, for Instagram product tags and other places that need a product page link.
page(PRODUCT_PATH, 'Fair N Pink Advance Radiance Cream, 10 g | ₹999',
     'Fair N Pink Advance Radiance Cream, 10 g jar with glutathione, niacinamide and alpha arbutin. ₹999, MRP ₹1,200. Cash on Delivery available.',
     HOME_BODY, home=True, schema=product_schema(SITE + PRODUCT_PATH))

# One page per pack, so Google Merchant Center can check each pack's price on its own page.
def og_for(n):
    return (OG_PRODUCT.replace('content="999"', 'content="%d"' % PACK_PRICE[n]).replace('content="FNP-ARC-P1"', 'content="FNP-ARC-P%d"' % n), PACK_IMG[n][0])


for n in (2, 3):
    body = HOME_BODY.replace('class="pack on" role="radio" aria-checked="true" data-pack="1"', 'class="pack" role="radio" aria-checked="false" data-pack="1"')
    body = body.replace('class="pack" role="radio" aria-checked="false" data-pack="%d"' % n, 'class="pack on" role="radio" aria-checked="true" data-pack="%d"' % n)
    body = '<span id="start-pack" data-pack="%d" hidden></span>\n' % n + body
    # The price text is right before any script runs, so Google reads this pack's price straight from the page.
    was_n = 1200 * n
    for a, b2 in [('id="price-now">₹999<', 'id="price-now">₹%s<' % '{:,}'.format(PACK_PRICE[n])),
                  ('id="price-was" class="mrp-plain">MRP ₹1,200<', 'id="price-was" class="mrp-plain">MRP ₹%s<' % '{:,}'.format(was_n)),
                  ('id="price-note">inclusive of all taxes<', 'id="price-note">₹%d per jar, inclusive of all taxes<' % round(PACK_PRICE[n] / n)),
                  ('id="media-photo" src="/assets/pack-1.webp"', 'id="media-photo" src="/assets/pack-%d.webp"' % n)]:
        assert a in body, a
        body = body.replace(a, b2)
    each = round(PACK_PRICE[n] / n)
    page(PACK_PATH[n], 'Fair N Pink Advance Radiance Cream, Pack of %d (%d x 10 g) | ₹%s' % (n, n, '{:,}'.format(PACK_PRICE[n])),
         'Fair N Pink Advance Radiance Cream, pack of %d jars (%d x 10 g) with glutathione, niacinamide and alpha arbutin. ₹%s (₹%d a jar), free shipping and COD.' % (n, n, '{:,}'.format(PACK_PRICE[n]), each),
         body, home=True, schema=product_schema(SITE + PACK_PATH[n], n), og=og_for(n), preimg='pack-%d.webp' % n)
    _f = os.path.join(ROOT, PACK_PATH[n].strip('/'), 'index.html')   # the floating bar lives in the page frame, outside the body
    _html = open(_f).read().replace('id="bar-total">₹999<', 'id="bar-total">₹%s<' % '{:,}'.format(PACK_PRICE[n]))
    open(_f, 'w').write(_html)

# Landing page for Google Ads searches like "brightening cream for face": the same store, with the
# headline and text matching that search, so the ad, the keyword and the page all say the same thing.
BRIGHT_PATH = '/brightening-cream-for-face/'
_h1 = '<h1>Advance Radiance Cream <span class="h1-sub">Brightening face cream with glutathione</span></h1>'
assert _h1 in HOME_BODY
BRIGHT_BODY = HOME_BODY.replace(_h1, '<h1>Brightening Cream for Face <span class="h1-sub">Fair N Pink Advance Radiance Cream with glutathione</span></h1>')
assert BRIGHT_INTRO in BRIGHT_BODY


def faq_schema(items):
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in items]}


# Landing-page copy (weekly SEO booster, 2026-11-08): a direct answer first, then the questions
# people search around each keyword. Cosmetic wording only; product facts as in the block at the top.
BRIGHT_FAQ = [
    ('Which brightening cream is good for the face?', 'One with ingredients you can read on the box, such as niacinamide and alpha arbutin, a texture that suits your skin, and modest claims. A cream you use twice a day with sunscreen will do more than a stronger one you use now and then.'),
    ('Is a brightening cream the same as a fairness cream?', 'No. A brightening cream is meant to help dullness, tan and dark spots look lighter and more even. It does not change the skin colour you were born with, so be wary of any cream that promises that.'),
    ('Can I use a brightening cream every day?', 'Yes, a gentle brightening face cream like this one is made for daily use, morning and night. Patch test first, and if skin feels warm or tight, use it once a day at night for a week.'),
    ('Can men use a brightening cream for face?', 'Yes. Fair N Pink Advance Radiance Cream suits men and women. Apply it a few minutes after shaving, not on freshly shaved, stinging skin. See <a href="/journal/glutathione-cream-for-men/">a simple routine for men</a>.'),
]
BRIGHT_LANDING = sec('Brightening cream for face', 'A brightening cream for face, with glutathione', '', '''      <div class="prose">
        <p>A brightening cream for face is a daily moisturiser with ingredients that help dull skin, tan and dark spots look lighter and more even over a few weeks, used with sunscreen every morning. It does not change your natural skin colour. Fair N Pink Advance Radiance Cream is a brightening glutathione face cream for dull skin, uneven skin tone, dark spots and marks, with three well-known ingredients in one light, moisturising cream:</p>
        <ul>
          <li><b>L-Glutathione</b>, an antioxidant used in brightening creams for a radiant-looking, glowing complexion</li>
          <li><b>Niacinamide</b> (vitamin B3), which helps skin look smoother and more even</li>
          <li><b>Alpha arbutin</b>, used to help reduce the look of dark spots, dark patches and uneven tone</li>
        </ul>
        <p>Use it as a day and night cream: in the morning under sunscreen, and at night as your night cream, while skin rests.</p>
        <p>It suits women and men, and every skin type. At ₹999 for a 10 g jar it is a face cream under ₹1,000, with free shipping and Cash on Delivery.</p>
        <p>Most people judge a brightening cream after a few weeks of daily use, and results differ from person to person. It contains no steroids, mercury, hydroquinone or parabens.</p>
      </div>''') + sec('How to choose', 'How to choose a brightening cream for your face', '', '''      <div class="prose">
        <ol>
          <li><b>Read the ingredients.</b> Look for named ingredients such as niacinamide, alpha arbutin or glutathione, and a full list printed on the box.</li>
          <li><b>Check what it is free from.</b> Avoid creams that hide steroids, mercury or hydroquinone. This one contains none of them, and no parabens.</li>
          <li><b>Match the texture to your skin.</b> Oily skin needs a thin layer; dry skin does better when the cream goes on slightly damp skin.</li>
          <li><b>Compare by grams.</b> Divide the price by the net weight, and check who sells it and how to contact them.</li>
          <li><b>Be wary of big promises.</b> Day counts, "permanent" results or a new skin tone are marketing, not skincare.</li>
        </ol>
        <p>For a longer checklist, read <a href="/journal/face-cream-for-uneven-skin-tone/">face cream for uneven skin tone</a> and <a href="/journal/how-to-reduce-dark-spots-on-face/">how to reduce dark spots on face</a>.</p>
      </div>''') + sec('Skin type', 'Using it on your skin type', '', '''      <div class="tbl"><table>
        <thead><tr><th>Skin type</th><th>How to use the cream</th></tr></thead>
        <tbody>
          <tr><td>Oily</td><td>A very thin layer. If it feels heavy by midday, use it at night and only sunscreen in the morning.</td></tr>
          <tr><td>Dry</td><td>Apply on slightly damp skin after washing; add a plain moisturiser on top at night in winter.</td></tr>
          <tr><td>Combination</td><td>A normal amount on the cheeks, a lighter touch on the forehead and nose.</td></tr>
          <tr><td>Sensitive</td><td>The cream contains fragrance. Patch test on your inner arm for 24 hours and start once a day at night.</td></tr>
        </tbody>
      </table></div>
      <p class="more"><a href="/journal/who-can-use-fair-n-pink-cream/">Who can use Fair N Pink cream</a></p>''') + sec('Questions', 'Brightening cream for face: common questions', '', faq_html(BRIGHT_FAQ))
BRIGHT_BODY = BRIGHT_BODY.replace(BRIGHT_INTRO, BRIGHT_LANDING)
assert BRIGHT_LANDING in BRIGHT_BODY
page(BRIGHT_PATH, 'Brightening Cream for Face | Glutathione, Fair N Pink ₹999',
     'Brightening cream for face with glutathione, niacinamide and alpha arbutin. How to choose one and use it for your skin type. ₹999, free shipping, COD.',
     BRIGHT_BODY, home=True, schema=product_schema(SITE + BRIGHT_PATH) + [faq_schema(BRIGHT_FAQ)])

# More Google Ads landing pages, one per ad group, built the same way: the store page with the
# title, headline and intro matching the searches that ad group buys. Cosmetic wording only.
NIGHT_FAQ = [
    ('Can I use glutathione cream at night only?', 'Yes. Night-only use is a sensible start for oily, sensitive or new users. If skin is comfortable after a week, you can add a morning layer under sunscreen.'),
    ('Should I wash the night cream off in the morning?', 'Wash your face as usual in the morning with a mild cleanser, then apply sunscreen, with or without another layer of cream under it.'),
    ('Can I use a glutathione night cream every night?', 'Yes, it is made for nightly use. If skin feels warm, tight or looks red, skip a night or two and let it settle; if it does not, stop and see a doctor.'),
    ('Can I apply it under the eyes?', 'Keep it away from the eyes and the thin skin of the lids. The cream contains fragrance. Read <a href="/journal/glutathione-cream-for-dark-circles/">glutathione cream for dark circles</a> before using it near the under-eye area.'),
]
FACE_FAQ = [
    ('Is glutathione cream good for the face?', 'It can help dull skin look brighter and more even as part of a simple routine with daily sunscreen. It is a cosmetic, so results are gradual and differ from person to person.'),
    ('How long does glutathione cream take to work on the face?', 'Give it 4 to 8 weeks of twice-daily use with sunscreen before you judge it. Skin usually feels softer first; dark spots take the longest. See <a href="/journal/how-long-does-glutathione-cream-take-to-work/">week by week</a>.'),
    ('Does glutathione cream make skin fair?', 'No. A face cream cannot change your natural skin tone, so be wary of creams that promise that. It can help tan, dullness and dark spots look lighter over time.'),
    ('Can I apply glutathione cream on my neck too?', 'Yes, the same pea-sized amount covers the face and neck. For darker skin on the neck, read <a href="/journal/glutathione-cream-for-dark-neck/">glutathione cream for dark neck</a>.'),
]
NIA_FAQ = [
    ('Can niacinamide and alpha arbutin be used together?', 'Yes. They work in different ways and are often combined in one cream, as in Fair N Pink Advance Radiance Cream, so there is no layering to work out.'),
    ('What percentage of niacinamide and alpha arbutin is in the cream?', 'This site does not list percentages. The full ingredient list is printed on every box, and we can send you a photo of it on WhatsApp before you order.'),
    ('Is a niacinamide and alpha arbutin cream safe for sensitive skin?', 'Many people with sensitive skin use these ingredients, but the cream contains fragrance. Patch test for 24 hours and start once a day at night. See <a href="/journal/glutathione-cream-for-sensitive-skin/">glutathione cream for sensitive skin</a>.'),
    ('Does it remove dark spots?', 'No cream can promise that. Alpha arbutin and niacinamide help dark spots look lighter over weeks, with daily sunscreen, and some marks may not change. See a dermatologist for patches that spread.'),
]
LANDING_FAQ = {'/glutathione-night-cream/': NIGHT_FAQ, '/glutathione-cream-for-face/': FACE_FAQ, '/niacinamide-alpha-arbutin-cream/': NIA_FAQ}
AD_LANDINGS = [
    ('/glutathione-night-cream/',
     'Glutathione Night Cream with Niacinamide | Fair N Pink ₹999',
     'Glutathione night cream with niacinamide and alpha arbutin: how to apply it at night, what to pair it with and what to expect. ₹999, free shipping and COD.',
     'Glutathione Night Cream', 'Fair N Pink Advance Radiance Cream for glowing-looking skin',
     sec('Night cream', 'A glutathione night cream for glowing-looking skin by morning', '', '''      <div class="prose">
        <p>A glutathione night cream is applied to clean skin before bed and left on overnight, so it can moisturise and help skin look fresher and more even by morning. Fair N Pink Advance Radiance Cream works as one: a pea-sized amount at night, and sunscreen the next morning. Smooth it over clean skin before bed, and wake up to skin that feels softer and looks fresher. It combines three well-known ingredients in one light, moisturising cream:</p>
        <ul>
          <li><b>L-Glutathione</b>, an antioxidant used in creams for a radiant-looking, glowing complexion</li>
          <li><b>Niacinamide</b> (vitamin B3), which helps skin look smoother and more even</li>
          <li><b>Alpha arbutin</b>, used to help reduce the look of dark spots and uneven tone, gradually</li>
        </ul>
        <p>Use it every night as your night cream. You can also use it in the morning under sunscreen.</p>
        <p>A night cream under ₹1,000: ₹999 for a 10 g jar, or ₹899 when you pay online, with free shipping and Cash on Delivery.</p>
        <p>Give it a few weeks of nightly use; results differ from person to person. It contains no steroids, mercury, hydroquinone or parabens.</p>
      </div>''') + sec('At night', 'How to use a glutathione night cream', '', '''      <div class="prose">
        <ol>
          <li>Wash off the day's dirt, sweat, makeup and sunscreen with a mild cleanser.</li>
          <li>Pat your face dry. Dry skin can apply the cream while the face is still slightly damp.</li>
          <li>Take a pea-sized amount, dot it on the forehead, cheeks, chin and neck, and spread a thin layer.</li>
          <li>Keep it away from the eyes and the inner corners of the lids.</li>
          <li>Leave it on overnight, and wear sunscreen every morning.</li>
        </ol>
        <p>Night cream or day cream? This cream is both. If you use it only once a day, night is the better time: your skin is clean and there is no sun, sweat or makeup on top. More in <a href="/journal/fair-n-pink-night-cream/">Fair N Pink night cream</a> and <a href="/journal/best-night-cream-for-glowing-skin/">how to choose a night cream for glowing skin</a>.</p>
      </div>''') + sec('With other products', 'Using it with other night products', '', '''      <div class="tbl"><table>
        <thead><tr><th>If you also use</th><th>What to do</th></tr></thead>
        <tbody>
          <tr><td>Retinol</td><td>Use them on different nights at first. See <a href="/journal/glutathione-cream-with-retinol/">glutathione cream with retinol</a>.</td></tr>
          <tr><td>Exfoliating acids (glycolic, salicylic)</td><td>Separate nights to begin with, and never with a scrub. See <a href="/journal/glutathione-cream-with-glycolic-acid/">glycolic acid with glutathione cream</a>.</td></tr>
          <tr><td>A face oil</td><td>Cream first, then one or two drops of oil on top, and only on dry skin.</td></tr>
          <tr><td>A prescription cream</td><td>Ask your doctor how to combine them before you add anything.</td></tr>
        </tbody>
      </table></div>''') + sec('Questions', 'Glutathione night cream: common questions', '', faq_html(NIGHT_FAQ))),
    ('/glutathione-cream-for-face/',
     'Glutathione Cream for Face, 10 g | Fair N Pink ₹999',
     'Glutathione cream for face with niacinamide and alpha arbutin: how to apply it, what it can and cannot do, and who it suits. ₹999, free shipping and COD.',
     'Glutathione Cream for Face', 'Fair N Pink Advance Radiance Cream with niacinamide &amp; alpha arbutin',
     sec('Glutathione face cream', 'A glutathione cream for face, for glowing, even-looking skin', '', '''      <div class="prose">
        <p>A glutathione cream for face is a daily cream used to help dull, tired-looking skin look brighter and more even over a few weeks, with sunscreen every morning. It works on the surface of the skin and does not change your natural skin tone. Fair N Pink Advance Radiance Cream is a glutathione cream for face, made for daily use on dull-looking skin and uneven tone. It combines three well-known ingredients in one light, moisturising cream:</p>
        <ul>
          <li><b>L-Glutathione</b>, an antioxidant made of three amino acids, used in creams for a radiant-looking complexion</li>
          <li><b>Niacinamide</b> (vitamin B3), which helps skin look smoother and more even</li>
          <li><b>Alpha arbutin</b>, used to help reduce the look of dark spots and marks, gradually</li>
        </ul>
        <p>Use a pea-sized amount morning and night: under sunscreen in the day, and as your night cream before bed.</p>
        <p>Glutathione cream price: ₹999 for a 10 g jar, or ₹899 when you pay online, with free shipping and Cash on Delivery. Packs of 2 and 3 cost less per jar.</p>
        <p>Results differ from person to person, so give it a few weeks of daily use. It contains no steroids, mercury, hydroquinone or parabens.</p>
      </div>''') + sec('How to apply', 'How to use glutathione cream on face', '', '''      <div class="prose">
        <ol>
          <li>Patch test first: a little on your inner arm for 24 hours.</li>
          <li>Wash your face with a mild cleanser and pat it dry.</li>
          <li>Take a pea-sized amount, dot it on the forehead, cheeks and chin, and spread a thin layer over the face and neck.</li>
          <li>In the morning, wait a minute or two, then apply sunscreen on top. See <a href="/journal/glutathione-cream-with-sunscreen/">which goes first</a>.</li>
          <li>At night, apply it after washing and leave it on.</li>
        </ol>
        <p>Using it once a day? Choose night. Read <a href="/journal/can-we-use-glutathione-cream-daily/">can we use glutathione cream daily</a>.</p>
      </div>''') + sec('Honest answer', 'What a glutathione face cream can and cannot do', '', '''      <div class="tbl"><table>
        <thead><tr><th>It can</th><th>It cannot</th></tr></thead>
        <tbody>
          <tr><td>Help dull skin look brighter and fresher</td><td>Change the skin colour you were born with</td></tr>
          <tr><td>Help dark spots and tan look lighter over weeks, with daily sunscreen</td><td>Remove spots for good, or keep working if you skip sunscreen</td></tr>
          <tr><td>Moisturise and leave skin feeling soft</td><td>Treat acne, melasma or any skin condition</td></tr>
        </tbody>
      </table></div>
      <div class="prose">
        <p><b>Cream, tablets or injections?</b> A cream is a cosmetic that works on the surface of the skin. Glutathione tablets and injections are not cosmetics; speak to a doctor before you consider them. For the full picture, read <a href="/journal/glutathione-cream-for-face/">glutathione cream for face: uses and results</a>.</p>
      </div>''') + sec('Questions', 'Glutathione cream for face: common questions', '', faq_html(FACE_FAQ))),
    ('/niacinamide-alpha-arbutin-cream/',
     'Niacinamide &amp; Alpha Arbutin Face Cream | Fair N Pink ₹999',
     'Niacinamide and alpha arbutin cream for face, with glutathione: cream vs serum, how to use it and what to pair it with. ₹999, free shipping, Cash on Delivery.',
     'Niacinamide &amp; Alpha Arbutin Cream', 'Fair N Pink Advance Radiance Cream, with glutathione',
     sec('Ingredients', 'Niacinamide and alpha arbutin cream, with glutathione', '', '''      <div class="prose">
        <p>A niacinamide and alpha arbutin cream combines vitamin B3, which helps skin look smoother and more even, with alpha arbutin, which helps the look of dark spots fade gradually. Yes, the two can be used together, and Fair N Pink Advance Radiance Cream has both, plus L-glutathione, in one light, moisturising face cream:</p>
        <ul>
          <li><b>Niacinamide</b> (vitamin B3), one of the most widely used skincare ingredients, helps skin look smoother and more even</li>
          <li><b>Alpha arbutin</b>, used to help reduce the look of dark spots, marks and uneven tone, gradually</li>
          <li><b>L-Glutathione</b>, an antioxidant used in creams for a radiant-looking complexion</li>
        </ul>
        <p>Use a pea-sized amount morning and night on clean skin, with sunscreen in the morning. The full ingredient list is printed on every box.</p>
        <p>₹999 for a 10 g jar, or ₹899 when you pay online, with free shipping and Cash on Delivery.</p>
        <p>Results differ from person to person. It contains no steroids, mercury, hydroquinone or parabens.</p>
      </div>''') + sec('Cream or serum', 'Niacinamide and alpha arbutin: cream or serum?', '', '''      <div class="tbl"><table>
        <thead><tr><th></th><th>Cream</th><th>Serum</th></tr></thead>
        <tbody>
          <tr><td>Texture</td><td>Moisturising; can be the only step after washing</td><td>Thin and watery; needs a moisturiser on top</td></tr>
          <tr><td>Routine</td><td>One step, morning and night</td><td>An extra step and an extra product</td></tr>
          <tr><td>Suits</td><td>People who want a simple routine</td><td>People who already like layering</td></tr>
        </tbody>
      </table></div>
      <div class="prose">
        <p>Already using a niacinamide or alpha arbutin serum? You do not need both. Using the same ingredient twice adds little and can make skin feel warm or tingly, so pick one, or use the serum in the morning and the cream at night and watch how your skin feels.</p>
      </div>''') + sec('How to use', 'How to use a niacinamide and alpha arbutin cream', '', '''      <div class="prose">
        <ol>
          <li>Patch test on your inner arm for 24 hours. The cream contains fragrance.</li>
          <li>Apply a pea-sized amount to clean, dry skin, morning and night.</li>
          <li>Finish with sunscreen every morning. Sun brings dark spots back faster than any cream can fade them.</li>
          <li>Give it weeks, not days, and compare photos in the same daylight.</li>
        </ol>
        <p>Pairing it with other actives: vitamin C works well in the morning (<a href="/journal/alpha-arbutin-and-vitamin-c/">alpha arbutin and vitamin C</a>); kojic acid is best kept to separate nights at first (<a href="/journal/alpha-arbutin-and-kojic-acid-together/">alpha arbutin and kojic acid</a>). Why the two are paired is explained in <a href="/journal/niacinamide-and-alpha-arbutin/">niacinamide and alpha arbutin together</a>.</p>
      </div>''') + sec('Questions', 'Niacinamide and alpha arbutin cream: common questions', '', faq_html(NIA_FAQ))),
]
for _path, _title, _desc, _h, _sub, _intro in AD_LANDINGS:
    _body = HOME_BODY.replace(_h1, '<h1>%s <span class="h1-sub">%s</span></h1>' % (_h, _sub)).replace(BRIGHT_INTRO, _intro)
    assert _intro in _body and _h in _body
    page(_path, _title, _desc, _body, home=True, schema=product_schema(SITE + _path) + [faq_schema(LANDING_FAQ[_path])])

# ---------------- Ingredients ----------------
ING_FAQ = [
    ('Does Fair N Pink cream contain steroids?', 'No. It contains no steroids, mercury, hydroquinone or parabens. Be careful with any face cream that does not print its full ingredient list and maker\'s address.'),
    ('How much glutathione is in Fair N Pink cream?', 'We do not publish percentages for the ingredients. The full ingredient list is printed on the box, and we can send you a photo of it on WhatsApp before you order.'),
    ('Is glutathione in a cream the same as glutathione tablets or injections?', 'No. A cream is a cosmetic that works on the surface of the skin. Tablets and injections are a different matter; ask a doctor before taking any of them.'),
    ('Is Fair N Pink cream safe for sensitive skin?', 'Many people with sensitive skin can use it, but it contains fragrance and niacinamide can tingle for the first few days. Patch test for 24 hours and start once a day at night.'),
]
body = top('What is inside', 'Fair N Pink cream ingredients', 'Advance Radiance Cream is built around three ingredients: glutathione, niacinamide and alpha arbutin. Here is what each one is and why it is in the jar.') + '''    <section>
      <div class="prose">
        <p class="answer">Fair N Pink Advance Radiance Cream is built around three key ingredients: L-glutathione, niacinamide (vitamin B3) and alpha arbutin, in a moisturising cream base with fragrance. It contains no steroids, mercury, hydroquinone or parabens, and the full ingredient list is printed on every box.</p>
        <h2>L-Glutathione</h2>
        <p>Glutathione is an antioxidant made of three amino acids, and it is found naturally in the body. In skincare it is used in creams made for brighter-looking skin. It is the ingredient the cream is named for: the French line on the jar, <i>crème éclat glutathione</i>, means glutathione radiance cream.</p>
        <h2>Niacinamide (vitamin B3)</h2>
        <p>Niacinamide is a form of vitamin B3 and one of the most widely used ingredients in modern skincare. It helps skin look smoother and more even, and it suits most skin types. On some skin it causes a brief warm or tingling feeling in the first few days of use.</p>
        <h2>Alpha arbutin</h2>
        <p>Alpha arbutin is used in creams that help reduce the look of dark spots and uneven tone. It works slowly, which is why we suggest judging the cream over weeks, not days, and always with sunscreen in the morning.</p>
        <h2>How the three work together</h2>
        <p>Each ingredient has a different job, which is why they are often paired. Niacinamide helps the skin look smoother and supports its moisture barrier, alpha arbutin is used for the look of dark spots and patchy areas, and glutathione is an antioxidant used in creams for brighter-looking skin. None of them works fast, and none of them can keep up with daily sun on its own, so sunscreen every morning is part of the routine. More on the pairing: <a href="/journal/glutathione-and-niacinamide-together/">glutathione and niacinamide together</a> and <a href="/journal/niacinamide-and-alpha-arbutin/">niacinamide and alpha arbutin</a>.</p>
        <h2>What it does not contain</h2>
        <ul>
          <li><b>No steroids:</b> steroid creams should only be used on the face when a doctor prescribes them.</li>
          <li><b>No mercury</b> and <b>no hydroquinone</b>.</li>
          <li><b>No parabens.</b></li>
        </ul>
        <p>It does contain fragrance, which is the main reason we ask everyone to patch test first.</p>
        <h2>Using it with other skincare ingredients</h2>
        <table>
          <thead><tr><th>If you also use</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>Vitamin C serum</td><td>Usually fine; vitamin C in the morning, the cream on top. See <a href="/journal/alpha-arbutin-and-vitamin-c/">alpha arbutin and vitamin C</a>.</td></tr>
            <tr><td>Retinol</td><td>Use on different nights at first. See <a href="/journal/glutathione-cream-with-retinol/">glutathione cream with retinol</a>.</td></tr>
            <tr><td>Salicylic or glycolic acid</td><td>Keep to separate times and watch for stinging. See <a href="/journal/glutathione-cream-with-salicylic-acid/">with salicylic acid</a>.</td></tr>
            <tr><td>Another niacinamide or arbutin serum</td><td>You do not need both; pick one, or use them at different times of day.</td></tr>
            <tr><td>A prescription cream</td><td>Ask your doctor before adding any new product.</td></tr>
          </tbody>
        </table>
        <h2>The full ingredient list</h2>
        <p>The complete ingredient list is printed on the box of every jar, in the order required for cosmetics. If you would like to read it before you buy, <a href="%s">message us on WhatsApp</a> and we will send you a photo of the box.</p>
        <h2>Who should be careful</h2>
        <p>The cream contains fragrance, so do not use it if you are allergic to perfumed products. Do a patch test on your inner arm for 24 hours before your first use. If you are pregnant, breastfeeding or under treatment for a skin condition, ask your doctor before using any new cream.</p>
        <p>This cream is a cosmetic. It is not a medicine and is not meant to treat any skin disease. For what to expect on your skin, see <a href="/journal/fair-n-pink-cream-benefits/">Fair N Pink cream benefits</a> and <a href="/journal/fair-n-pink-cream-side-effects/">side effects and safety</a>.</p>
      </div>
    </section>
''' % wa_link('Hello, please send me the full ingredient list of Fair N Pink Advance Radiance Cream.') + sec('At a glance', 'The three ingredients', '', ACT_GRID) + sec('Questions', 'Fair N Pink cream ingredients: common questions', '', faq_html(ING_FAQ)) + CTA
page('/ingredients/', 'Fair N Pink Cream Ingredients: What Is Inside the Jar',
     'Fair N Pink cream ingredients: glutathione, niacinamide and alpha arbutin, what each does, what it is free from, and how to use it with other actives.',
     body, crumbs='Ingredients', schema=[faq_schema(ING_FAQ)])

# ---------------- How to use ----------------
HOWTO_FAQ = [
    ('How many times a day should I apply Fair N Pink cream?', 'Twice a day, morning and night, on clean skin. If you have sensitive or very oily skin, start once a day at night for the first week.'),
    ('Should I wash off Fair N Pink cream?', 'No. It is a leave-on cream. Leave the night layer on until morning, then wash your face and apply a fresh thin layer under sunscreen.'),
    ('Can I apply Fair N Pink cream under makeup?', 'Yes. Use a thin layer, let it absorb for a few minutes, apply sunscreen, then makeup. See <a href="/journal/glutathione-cream-before-makeup/">glutathione cream before makeup</a>.'),
    ('Can I use it on my neck and hands?', 'Yes, on the neck as part of the routine, and on small areas such as hands or knees after a patch test. A %s jar is sized for the face and neck.' % NET),
    ('How long does one jar last?', 'It depends on how much you use and how many areas you cover. A pea-sized amount twice a day on the face and neck is enough; a thin layer makes the jar last longer.'),
    ('Does Fair N Pink cream make skin fair?', 'No. It helps skin look brighter and more even, and tan and dark spots look lighter over weeks with daily sunscreen. It does not change your natural skin colour.'),
]
body = top('The ritual', 'How to use Fair N Pink cream', 'Twice a day, a pea-sized amount, on clean skin. The whole routine takes under a minute.') + '''    <section>
      <div class="prose">
        <p class="answer">Use Fair N Pink Advance Radiance Cream twice a day: wash your face, pat it dry, and spread a pea-sized amount over the face and neck in a thin layer. In the morning finish with sunscreen; at night leave it on. Patch test on your inner arm for 24 hours before the first use.</p>
      </div>
''' + RITUAL + '''
    </section>
''' + sec('Your skin, your routine', 'Adjusting it for your skin type', '', '''      <div class="prose">
        <ul>
          <li><b>Oily skin:</b> a very thin layer; if it feels heavy in the day, use it at night only and a gel sunscreen in the morning.</li>
          <li><b>Dry skin:</b> apply on slightly damp skin, and add a plain moisturiser on top at night in winter.</li>
          <li><b>Sensitive skin:</b> it contains fragrance, so patch test first and start once a day at night for a week.</li>
          <li><b>Men:</b> the same routine; apply a few minutes after shaving, not straight after.</li>
        </ul>
        <p>More detail in <a href="/journal/who-can-use-fair-n-pink-cream/">who can use Fair N Pink cream</a>.</p>
        <h3>Mistakes to avoid</h3>
        <ul>
          <li>Using a thick layer: more cream does not work faster.</li>
          <li>Skipping sunscreen: daily sun darkens spots faster than any cream can help them fade.</li>
          <li>Layering strong products (retinol, peels, scrubs) on the same night when you are starting.</li>
          <li>Judging after a few days: give it at least four weeks, and eight for dark spots.</li>
        </ul>
      </div>''') + sec('What to expect', 'How long does it take to work?', 'Skin renews itself slowly. This is a general guide, and results differ from person to person.', WEEKS) + '''    <section>
''' + NOTE + '''
    </section>
''' + sec('Good to know', 'Getting the most from one jar', '', '''      <div class="prose">
        <h3>How much to use</h3>
        <p>A pea-sized amount is enough for the face and neck. Using more does not make it work faster, and a %s jar lasts longer when you keep to a thin layer.</p>
        <h3>With other products</h3>
        <p>Use it after washing your face and before sunscreen in the morning. At night it goes on last. If you use a prescription cream, ask your doctor before adding a new product.</p>
        <h3>Precautions</h3>
        <p>Keep the cream away from your eyes and from broken skin. If your skin turns red, itches or burns, wash it off and stop using it. If the reaction does not settle, see a dermatologist. Store the jar closed, in a cool, dry place.</p>
      </div>''' % NET) + sec('Questions', 'How to use Fair N Pink cream: common questions', '', faq_html(HOWTO_FAQ)) + CTA
page('/how-to-use/', 'How to Use Fair N Pink Cream: Morning and Night Steps',
     'How to use Fair N Pink cream: a pea-sized amount morning and night, steps for oily, dry and sensitive skin, mistakes to avoid and what to expect week by week.',
     body, crumbs='How to use', schema=[faq_schema(HOWTO_FAQ), {
         '@type': 'HowTo', 'name': 'How to use Fair N Pink Advance Radiance Cream',
         'step': [{'@type': 'HowToStep', 'text': t} for t in [
             'Wash your face and pat it dry.', 'Take a pea-sized amount of cream.',
             'Spread a thin layer over face and neck and massage gently until absorbed.',
             'In the morning, finish with sunscreen. At night, leave it on.']]}])

# ---------------- About ----------------
body = top('Our story', 'About Fair N Pink', 'One cream, made to be used every day, sold by the people who own the brand.') + '''    <section>
      <div class="split">
        <img src="/assets/jar-and-box.webp" alt="Fair N Pink Advance Radiance Cream jar beside its white box" width="1000" height="1000">
        <div class="prose">
          <h2>One product, done properly</h2>
          <p>Fair N Pink is a skincare brand built around a single product: Advance Radiance Cream, a face cream with glutathione, niacinamide and alpha arbutin. We would rather make one cream people come back to than a shelf of products nobody finishes.</p>
          <h2>Plain claims</h2>
          <p>We describe the cream the way it is. It is a cosmetic that helps skin look brighter and more even with regular use and daily sunscreen. It does not change your natural skin tone, and no honest cream does. You will not find before-and-after promises on this site.</p>
          <h2>Direct from us</h2>
          <p>fairnpink.in is run by ''' + OWNER + ''' from Bhatkal, Karnataka. Orders are packed and dispatched by us within 24 hours, and you can reach a real person on WhatsApp before and after you buy.</p>
        </div>
      </div>
    </section>
''' + '''    <section>
      <p class="creed">A quiet daily ritual for skin that looks luminous, morning and night.</p>
      <span class="creed-by">Fair N Pink</span>
    </section>
''' + CTA
page('/about/', 'About Fair N Pink | The Brand Behind Advance Radiance Cream',
     'Fair N Pink is a skincare brand built around one product, Advance Radiance Cream. Read how we describe it, how we sell it and how to reach us.',
     body, crumbs='About')

# ---------------- Original ----------------
# Weekly SEO booster, 2026-12-06: direct answer, five checks, warning signs and questions.
ORIGINAL_FAQ = [
    ('How do I know my Fair N Pink cream is original?', 'Buy it from fairnpink.in or our WhatsApp number, check that the seal is unbroken, and compare the box and silver jar with the photo on this page. If something looks different, do not use it and send us photos.'),
    ('Where can I buy original Fair N Pink cream?', 'On this website or on WhatsApp at +91 99808 81230. Every order we send is packed and sealed by our team in Bhatkal.'),
    ('What is the MRP of Fair N Pink cream?', 'The MRP printed on the box is ₹1,200 a jar. On fairnpink.in one jar is ₹999, inclusive of taxes.'),
    ('What should I do if the seal is broken?', 'Do not use the jar. Message us on WhatsApp with clear photos of the box, jar and seal, and we will help.'),
]
body = top('Your jar', 'What your Fair N Pink jar should look like', 'To check an original Fair N Pink cream, buy it from fairnpink.in or our WhatsApp number, then match the box, the silver jar and the unbroken seal with this page. If anything looks different, do not use the jar: send us photos.') + '''    <section>
      <div class="split">
        <img src="/assets/jar-and-box.webp" alt="Fair N Pink Advance Radiance Cream: silver jar with clear faceted lid beside its white box with the red leaf logo" width="1000" height="1000">
        <div class="prose">
          <h2>The box</h2>
          <p>The cream comes in a white box. The Fair N Pink name sits at the top with a red three-leaf mark beside it, above a picture of the jar. Below it are the words Advance Radiance Cream and a red band. The net weight, %s, and a barcode are printed on the box.</p>
          <h2>The jar</h2>
          <p>The jar is silver with a mirror-finish band and a clear faceted lid. The Fair N Pink name and leaf mark are printed on the front, with the same wording as the box. The cream inside is a soft pink.</p>
          <h2>The seal</h2>
          <p>A new jar arrives sealed. If the seal is broken or the jar looks as if it has been opened, do not use it.</p>
        </div>
      </div>
    </section>
''' % NET + sec('Not sure about a jar?', 'Send us photos', '', '''      <div class="prose">
        <p>Every order placed on fairnpink.in is packed and sent sealed by our team in Bhatkal. If a jar looks different from this page or the seal is broken, do not use it: send us clear photos of the box and jar on WhatsApp and we will help.</p>
        <p><a class="btn inline" href="%s" target="_blank" rel="noopener">Send photos on WhatsApp</a></p>
      </div>''' % wa_link('Hello, I want to check my Fair N Pink jar. Photos attached.')) + sec('Quick check', 'Five checks before you open a jar', '', '''      <div class="prose">
        <ol>
          <li><b>Where you bought it.</b> Orders on fairnpink.in and our WhatsApp number are packed and sent sealed by our own team in Bhatkal.</li>
          <li><b>The box.</b> White, with the Fair N Pink name and red three-leaf mark at the top, the words Advance Radiance Cream, a red band, the net weight (''' + NET + ''') and a barcode.</li>
          <li><b>The MRP.</b> The MRP printed on the box is ₹1,200 a jar. A price far below what the brand charges is a reason to ask questions before you buy.</li>
          <li><b>The jar and seal.</b> A silver jar with a mirror-finish band and a clear faceted lid, and a seal that is not broken or lifted.</li>
          <li><b>The cream.</b> A soft pink cream. If the colour or smell seems odd, or the jar looks used, do not apply it.</li>
        </ol>
      </div>''') + sec('Be careful', 'Warning signs on a listing or a jar', '', '''      <div class="prose">
        <ul>
          <li>An unsealed or opened jar, or a box with labels pasted over it.</li>
          <li>A seller with no name, address or phone number you can reach.</li>
          <li>Claims of fairness, whitening or results in a set number of days. We never make those promises: the cream is a cosmetic that helps skin look brighter and more even with regular use and daily sunscreen.</li>
          <li>A different jar size, colour or ingredient list. Creams with similar names are sold in other countries in different sizes and formulas; ours is Advance Radiance Cream with glutathione, niacinamide and alpha arbutin.</li>
        </ul>
        <p>For the full list of what is inside, see the <a href="/ingredients/">ingredients</a>. Ordering for the first time? Read <a href="/journal/buy-fair-n-pink-cream-online/">how to buy Fair N Pink cream online</a> and the <a href="/journal/fair-n-pink-cream-price/">price for every pack</a>.</p>
      </div>''') + sec('Questions', 'Checking your jar: common questions', '', faq_html(ORIGINAL_FAQ)) + CTA
page('/original/', 'Original Fair N Pink Cream: Check the Box, Jar and Seal',
     'How to check an original Fair N Pink cream: what the box, jar, seal and MRP look like, warning signs on a listing, and what to do if a jar looks different.',
     body, crumbs='Check your jar', schema=[faq_schema(ORIGINAL_FAQ)])

# ---------------- FAQ ----------------
FAQ = [
    ('What is Fair N Pink Advance Radiance Cream?', 'It is a face cream with glutathione, niacinamide and alpha arbutin, made for daily use, morning and night. It comes in a %s silver jar.' % NET),
    ('What is the price of Fair N Pink cream?', 'The MRP printed on the box is ₹1,200 a jar. On this store one jar is ₹999, a pack of 2 is ₹1,899 and a pack of 3 is ₹2,699. Prices include all taxes.'),
    ('Is there a discount for paying online?', 'Yes. You save ₹100 on one jar, ₹150 on a pack of 2 and ₹250 on a pack of 3 when you pay online by UPI, card or netbanking. Payments are processed securely by Razorpay.'),
    ('Which payment methods do you accept?', 'UPI, debit cards, credit cards and netbanking, all processed securely by Razorpay, and Cash on Delivery. Prices are in Indian rupees.'),
    ('Can I order on WhatsApp?', 'Yes. Fill in the order form, choose Order on WhatsApp and send the message. We reply on chat to confirm the order and how you would like to pay.'),
    ('Is Cash on Delivery available?', 'Yes, at most pincodes. Choose Cash on Delivery in the order form and place the order. Nothing is paid now: you pay the pack price in cash when the parcel arrives, with no extra fee. If Cash on Delivery is not available at your pincode, the form tells you, and you can pay online instead.'),
    ('How do I use it?', 'Apply a pea-sized amount to clean skin, morning and night. In the morning, finish with sunscreen. <a href="/how-to-use/">See the full routine</a>.'),
    ('How long does it take to show results?', 'It differs from person to person. Skin usually feels softer in the first week. Give it at least four weeks of regular use before you judge it.'),
    ('Does Fair N Pink cream whiten skin?', 'No cream changes your natural skin tone. Advance Radiance Cream is a cosmetic made to help skin look brighter and more even with regular use and daily sunscreen.'),
    ('Does it have side effects?', 'Most people use face creams without any problem, but every skin is different. Patch test first, and stop using it if you notice redness, itching or burning.'),
    ('Which skin types is it for?', 'It is made for all skin types. If your skin is sensitive, do the 24-hour patch test before you use it on your face.'),
    ('Can men use it?', 'Yes. The cream is for anyone who wants a daily face cream.'),
    ('Can I use it during pregnancy?', 'If you are pregnant or breastfeeding, ask your doctor before using any new cream.'),
    ('How long does one jar last?', 'It depends on how much you apply. A pea-sized amount twice a day is enough for the face and neck.'),
    ('When will my order arrive?', 'Orders are dispatched within 24 hours, except on Sundays and national holidays, and delivered in 3 to 7 working days.'),
    ('How do I track my order?', 'Open the <a href="/track/">Track order</a> page and enter your Payment ID, which starts with pay_ and is in your payment SMS, or the courier tracking number we send you.'),
    ('Can I cancel my order?', 'Yes, at any time before it is shipped. Message us on WhatsApp with your name and mobile number.'),
    ('What if my jar arrives damaged?', 'Contact us within 48 hours of delivery with photos or a short video of the package and the damage. We replace it or refund you in full. Refunds reach your bank account or UPI within 7 working days.'),
    ('Can I return a jar?', 'Yes. Unopened, sealed jars can be returned within 7 days of delivery. Message us on WhatsApp first; once we receive the jar back, we refund the price within 7 working days. Opened jars cannot be returned for hygiene reasons, unless they arrived damaged or wrong.'),
    ('How can I check my jar?', 'Orders placed on fairnpink.in are packed and sent sealed by our team in Bhatkal. See <a href="/original/">what the box, jar and seal look like</a>. If the seal is broken, do not use the jar and message us.'),
]
body = top('Questions', 'Fair N Pink cream: questions and answers', 'Price, use, results, delivery and returns. If yours is not here, message us on WhatsApp.') + '''    <section>
''' + faq_html(FAQ) + '''
    </section>
''' + CTA
page('/faq/', 'Fair N Pink Cream FAQ | Price, Use, Results, Delivery',
     'Answers about Fair N Pink Advance Radiance Cream: price, how to use it, how long it takes, side effects, Cash on Delivery, delivery time and returns.',
     body, crumbs='Questions', schema=[{'@type': 'FAQPage', 'mainEntity': [
         {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in FAQ]}])

# ---------------- Contact ----------------
body = top('Contact', 'Contact Fair N Pink', 'The fastest way to reach us is WhatsApp. We reply to order questions, delivery updates and product queries there.') + '''    <section>
      <div class="use">
        <div><h3>WhatsApp</h3><p>%s</p><p style="margin-top:14px"><a class="btn inline" href="%s" target="_blank" rel="noopener">Message us</a></p></div>
        <div><h3>Instagram</h3><p>@fairnpinkprofessional</p><p style="margin-top:14px"><a class="btn wa inline" href="%s" target="_blank" rel="noopener">Open Instagram</a></p></div>
      </div>
    </section>
''' % (WA_SHOW, wa_link('Hello, I have a question about Fair N Pink Advance Radiance Cream.'), IG) + sec('Business details', 'Who we are', '', '''      <div class="prose">
        <p>fairnpink.in is run by %s.</p>
        <p>Address: %s.</p>
        <p>Phone and WhatsApp: %s</p>
      </div>''' % (OWNER, ADDR, WA_SHOW)) + sec('Orders', 'About an order you placed', '', '''      <div class="prose">
        <p>Send us the name and mobile number you ordered with, and we will check the status for you. For a damaged or wrong item, send photos or a short video within 48 hours of delivery. See the <a href="/refund-policy/">returns and refund policy</a>.</p>
      </div>''')
page('/contact/', 'Contact Fair N Pink | WhatsApp and Instagram',
     'Contact Fair N Pink on WhatsApp at +91 99808 81230 or on Instagram @fairnpinkprofessional for orders, delivery updates and product questions.',
     body, crumbs='Contact')

# ---------------- Track order ----------------
body = top('Your order', 'Track your Fair N Pink order', 'Use the mobile number and pincode from your order, or your Payment ID, to see where your parcel is.') + '''    <section>
      <form id="track-form" class="oform track" novalidate>
        <div class="track-by" role="tablist" aria-label="Track with">
          <button type="button" role="tab" id="by-phone" aria-selected="true" class="on">Mobile number</button>
          <button type="button" role="tab" id="by-id" aria-selected="false">Payment ID or tracking no.</button>
        </div>
        <div id="by-phone-box">
          <label for="track-phone">Mobile number used on the order</label>
          <input id="track-phone" type="tel" inputmode="numeric" maxlength="16" autocomplete="tel" placeholder="10-digit mobile number">
          <label for="track-pin">Delivery pincode</label>
          <input id="track-pin" type="text" inputmode="numeric" maxlength="6" autocomplete="postal-code" placeholder="6-digit pincode">
        </div>
        <div id="by-id-box" hidden>
          <label for="track-id">Payment ID or tracking number</label>
          <input id="track-id" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="pay_XXXXXXXXXXXXXX">
        </div>
        <button type="submit" class="btn" id="track-go">Track order</button>
      </form>
      <div id="track-out" class="track-out" role="status" aria-live="polite" hidden></div>
    </section>
''' + sec('Help', 'Where to find your ID', '', '''      <div class="use">
        <div><h3>Paid online</h3><p>Your Payment ID starts with <b>pay_</b>. It is shown on the confirmation screen after you pay, and in the payment SMS you receive.</p></div>
        <div><h3>Cash on Delivery</h3><p>Use the Delhivery tracking number shown on the confirmation screen after you place the order. We also send it to you on WhatsApp.</p></div>
      </div>
      <p class="more"><a href="/shipping-policy/">Delivery times and shipping policy</a></p>''')
page('/track/', 'Track Your Order | Fair N Pink',
     'Track your Fair N Pink order with your mobile number and pincode, your Payment ID or courier tracking number, and see if it is packed, shipped or delivered.',
     body, crumbs='Track order', js='track.js')

# ---------------- Policies ----------------
POL = [
    ('/shipping-policy/', 'Shipping policy', 'Shipping', 'Where we deliver, how fast we dispatch and what it costs.', '''
        <h2>Where we deliver</h2><p>We deliver across India.</p>
        <h2>Dispatch</h2><p>Orders are dispatched within 24 hours, except on Sundays and national holidays.</p>
        <h2>Delivery time</h2><p>Parcels are delivered in 3 to 7 working days from dispatch, depending on your pincode.</p>
        <h2>Shipping charges</h2><p>Shipping is <b>free on every order</b>, whether you pay online or by Cash on Delivery. There is no extra delivery, handling or Cash on Delivery fee. The total you see before you confirm is the total you pay.</p>
        <h2>Tracking</h2><p>Use the <a href="/track/">Track order</a> page with the mobile number and pincode from your order, your Payment ID or the courier tracking number. You can also message us on WhatsApp with the name and mobile number on your order.</p>'''),
    ('/refund-policy/', 'Returns, cancellation and refund policy', 'Returns and refunds', 'When you can return or cancel, how refunds work, and what happens if a parcel arrives damaged.', '''
        <div class="pol-sum"><div><b>7 days</b><span>to return an unopened, sealed jar</span></div><div><b>48 hours</b><span>to report a damaged or wrong item, replaced or refunded in full</span></div><div><b>7 working days</b><span>for an approved refund to reach you</span></div></div>
        <h2>Returns</h2><p>You can return <b>unopened, sealed jars within 7 days of delivery</b>. Message us on WhatsApp first with the name and mobile number on the order, and we will tell you where to send it. Return shipping for a change of mind is paid by you. Once we receive the jar and check that it is sealed, we refund the price you paid.</p>
        <h2>Opened products</h2><p>For hygiene reasons we cannot take back a jar that has been opened or used, unless it arrived damaged, defective or wrong.</p>
        <h2>Damaged or wrong items</h2><p>If your jar arrives damaged, leaking or is not what you ordered, message us within 48 hours of delivery with photos or a short video of the package and the problem. We send a replacement free of charge or refund you in full, including shipping.</p>
        <h2>Cancellation</h2><p>You can cancel an order at any time before it is shipped. Message us on WhatsApp with the name and mobile number on the order. Anything you paid is refunded in full.</p>
        <h2>How refunds are paid</h2><p>Online payments are refunded to the original payment method through Razorpay. Cash on Delivery amounts are refunded to the bank account or UPI ID you share with us. Approved refunds are credited within 7 working days.</p>'''),
    ('/privacy-policy/', 'Privacy policy', 'Privacy', 'What we collect when you order, and what we do with it.', '''
        <h2>What we collect</h2><p>To deliver your order we collect your name, mobile number and delivery address. For online payments they are sent to Razorpay with your order so we can deliver it. For Cash on Delivery orders they are shared with the courier, Delhivery, so the parcel can be delivered.</p>
        <h2>How we use it</h2><p>We use these details only to process and deliver your order and to reply to your messages.</p>
        <h2>If you start an order and do not finish it</h2><p>When you fill in the order form and open the payment window, your name, mobile number and address are saved with that order. If the payment is not completed, we may message you once on that number to ask whether you need help. Tell us if you would rather not be contacted and we will not message you again.</p>
        <h2>WhatsApp messages about your order</h2><p>If you tick the box at checkout, we keep your mobile number and name to message you on WhatsApp about your order and related offers, even if you do not complete the order. You can ask us to stop at any time by messaging us on WhatsApp, and we will remove you.</p>
        <h2>Who we share it with</h2><p>We share your details only with the courier and payment partners needed to complete your order. We do not sell your information.</p>
        <h2>Payments</h2><p>Online payments are processed by Razorpay, a licensed payment gateway, and we do not see or store your card or bank details. UPI payments are made in your own UPI app. We never see or ask for your UPI PIN, card number or bank password.</p>
        <h2>Details saved on your device</h2><p>When you place an order, or start a payment and do not finish it, your name, mobile number, delivery address and chosen pack are saved in your own browser on that device, so that you can finish or repeat the order without typing again. The payment ID of orders placed on that device is also kept there, so the Track order page can show them without you typing it. They are not sent anywhere by this. You can remove them at any time with the Clear button in the order form, or by clearing your browser data.</p>
        <h2>Cookies and advertising</h2><p>This site uses the Google tag to measure visits and to record when an order placed after clicking one of our Google ads is completed. Google may set cookies in your browser for this purpose. We do not send Google your name, phone number or address.</p>
        <p>This site also uses the Meta Pixel, from the company that runs Facebook and Instagram. It tells Meta that your browser visited this site, opened the order form, started a payment or completed an order, with the order value, so that we can measure our Facebook and Instagram ads and show them to people who have visited. We do not send Meta your name, phone number or address. You can manage this in your Facebook or Instagram ad preferences.</p>
        <p>We also use Google Ads remarketing. This means Google may use cookies to note that your browser visited this site, opened the order form or started a payment, and may later show you Fair N Pink ads on Google Search and on other websites. These notes are tied to your browser, not to your name or number. You can switch off personalised ads at adssettings.google.com, opt out of third-party advertising cookies at aboutads.info/choices, and block cookies in your browser settings.</p>
        <h2>Your choices</h2><p>To have your details removed from our records, message us on WhatsApp.</p>'''),
    ('/terms/', 'Terms and conditions', 'Terms', 'The terms that apply when you order from fairnpink.in.', '''
        <h2>The product</h2><p>Fair N Pink Advance Radiance Cream is a cosmetic product, not a medicine. Results vary from person to person. Please patch test before use.</p>
        <h2>Prices</h2><p>Prices are in Indian rupees and include all taxes. The online payment saving shown on the site applies when the order is paid in full online at the time of ordering.</p>
        <h2>Orders</h2><p>An online order is confirmed when your payment succeeds and you see the payment ID. A Cash on Delivery order is confirmed when you see the order number on the confirmation screen. Nothing is paid upfront.</p>
        <h2>Payment methods</h2><p>We accept UPI, debit cards, credit cards and netbanking through Razorpay, and Cash on Delivery. All prices are in Indian rupees.</p>
        <h2>Cash on Delivery</h2><p>Cash on Delivery orders need no payment upfront. The pack price is payable in cash to the courier at the time of delivery, with no extra fee. Cash on Delivery depends on the courier serving your pincode.</p>
        <h2>Seller</h2><p>Orders on fairnpink.in are sold and shipped by ''' + OWNER + ''', ''' + ADDR + '''.</p>
        <h2>Other policies</h2><p>See the <a href="/shipping-policy/">shipping policy</a>, the <a href="/refund-policy/">cancellation and refund policy</a> and the <a href="/privacy-policy/">privacy policy</a>.</p>'''),
]
for path, h1, crumb, lead, inner in POL:
    body = top('Store policies', h1, lead) + '    <section>\n      <div class="prose">%s\n        <p class="stamp">Last updated 5 October 2026. Questions: <a href="/contact/">contact us</a>.</p>\n      </div>\n    </section>\n' % inner
    _desc = '%s for orders placed on fairnpink.in, the Fair N Pink online store run by Beauty Mart, Bhatkal. %s' % (h1, lead)
    if len(_desc) > 160: _desc = '%s for orders on fairnpink.in (Beauty Mart, Bhatkal). %s' % (h1, lead)
    if len(_desc) > 160: _desc = '%s for fairnpink.in orders. %s' % (h1, lead)
    page(path, '%s | Fair N Pink' % h1, _desc, body, crumbs=crumb)

exec(open(os.path.join(B, 'journal.py')).read())

# ---------------- Reorder reminders (owner only, not linked, not indexed) ----------------
page('/reorder/', 'Reorder reminders | Fair N Pink', 'Owner page.',
     top('Owner only', 'Orders and follow-ups', 'Paid orders, people who started an order and did not pay, and customers due a reorder.') + '''    <section>
      <form id="ro-form" class="oform track" novalidate>
        <label for="ro-key">Admin key</label>
        <input id="ro-key" type="password" autocomplete="off" required>
        <label for="ro-range">Show</label>
        <select id="ro-range"><option value="today">Paid orders today</option><option value="week">Paid orders, last 7 days</option><option value="left">Started an order, did not pay (last 3 days)</option><option value="22-35">Ordered 22 to 35 days ago (reorder due)</option><option value="36-60">Ordered 36 to 60 days ago (missed)</option><option value="0-21">Ordered 0 to 21 days ago (not due yet)</option></select>
        <button type="submit" class="btn" id="ro-go">Show</button>
      </form>
      <div id="ro-out" class="track-out" hidden></div>
    </section>
''', index=False, js='reorder.js')

# ---------------- 404 ----------------
page('/404', 'Page not found | Fair N Pink', 'This page could not be found.',
     top('Not found', 'This page is not here', 'The link may be old or mistyped.') + '    <section><p><a class="btn inline" href="/">Go to the store</a></p></section>\n', index=False)

# ---------------- Assets ----------------
css = open(os.path.join(B, 'base.css')).read()
css = re.sub(r'\.todo[^{]*\{[^}]*\}\n', '', css)
css += open(os.path.join(B, 'extra.css')).read()
open(os.path.join(ROOT, 'assets', 'site.css'), 'w').write(css)
open(os.path.join(ROOT, 'assets', 'store.js'), 'w').write(open(os.path.join(B, 'store.js')).read())
open(os.path.join(ROOT, 'assets', 'track.js'), 'w').write(open(os.path.join(B, 'track.js')).read())
open(os.path.join(ROOT, 'assets', 'reorder.js'), 'w').write(open(os.path.join(B, 'reorder.js')).read())
open(os.path.join(ROOT, 'assets', 'icon.svg'), 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#231B1E"/>'
    '<text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#FAF7F5">FP</text></svg>\n')

urls = ['/', PRODUCT_PATH, PACK_PATH[2], PACK_PATH[3], BRIGHT_PATH] + [a[0] for a in AD_LANDINGS] + ['/ingredients/', '/how-to-use/', '/about/', '/original/', '/faq/', '/contact/', '/track/', '/journal/'] + ['/journal/%s/' % a[0] for a in ARTICLES] + [p[0] for p in POL]
# Product feed for Google Merchant Center. Price is the regular ₹999 every customer pays
# (the online-payment saving is payment-method specific, so it is not used here).
FEED_ITEM = '''<item>
  <g:id>FNP-ARC-P%(n)d</g:id>
  <title>%(title)s</title>
  <description>%(desc)s</description>
  <link>%(site)s%(path)s</link>
  <g:image_link>%(site)s/assets/%(img)s</g:image_link>
  <g:additional_image_link>%(site)s/assets/%(img2)s</g:additional_image_link>
  <g:availability>in_stock</g:availability>
  <g:price>%(price)d.00 INR</g:price>
  <g:brand>Fair N Pink</g:brand>
  <g:condition>new</g:condition>
  <g:identifier_exists>no</g:identifier_exists>%(multi)s
  <g:google_product_category>Health &amp; Beauty &gt; Personal Care &gt; Cosmetics &gt; Skin Care &gt; Lotion &amp; Moisturizer</g:google_product_category>
  <g:product_type>Skin Care &gt; Face Cream &gt; Glutathione Face Cream</g:product_type>%(highlights)s
  <g:custom_label_0>%(label)s</g:custom_label_0>
  <g:size>%(size)s</g:size>
  <g:shipping><g:country>IN</g:country><g:service>Standard</g:service><g:price>0.00 INR</g:price></g:shipping>
  <g:shipping_weight>%(grams)d g</g:shipping_weight>
</item>'''
_DESC = ('A premium glutathione face cream in a silver jar with a crystal lid. It combines L-glutathione, niacinamide (vitamin B3) and alpha arbutin '
         'to help skin look brighter, more even and glowing, and to reduce the look of dark spots and dull skin. Use it as a day and night cream: '
         'a pea-sized amount on clean skin, with sunscreen in the daytime. No steroids, mercury, hydroquinone or parabens. Patch test before use. '
         'Cosmetic product; results vary.')
_HIGHLIGHTS = ['Glutathione, niacinamide and alpha arbutin in one face cream',
               'For a brighter, more even-looking, glowing complexion',
               'Helps reduce the look of dark spots and dull skin',
               'A day and night cream: use morning and night',
               'No steroids, mercury, hydroquinone or parabens',
               'Silver jar with a crystal lid, 10 g of cream per jar']
_HL = ''.join('\n  <g:product_highlight>%s</g:product_highlight>' % h for h in _HIGHLIGHTS)
_items = []
for n in (1, 2, 3):
    _items.append(FEED_ITEM % dict(n=n, site=SITE, path=PACK_PATH[n], img=PACK_IMG[n][0], img2=PACK_IMG[n][1], price=PACK_PRICE[n],
        # Search words first: Shopping ads are matched mostly from the title.
        title=('Glutathione Face Cream for Glowing Skin, Day and Night Radiance Cream with Niacinamide and Alpha Arbutin - Fair N Pink, 10 g' if n == 1
               else 'Glutathione Face Cream, Pack of %d (%d x 10 g) - Day and Night Radiance Cream with Niacinamide and Alpha Arbutin - Fair N Pink' % (n, n)),
        highlights=_HL, label='Pack of %d' % n,
        desc=('Fair N Pink Advance Radiance Cream in a %s jar. ' % NET if n == 1 else 'Pack of %d jars of Fair N Pink Advance Radiance Cream (%d x %s). ' % (n, n, NET)) + _DESC,
        multi='' if n == 1 else '\n  <g:multipack>%d</g:multipack>' % n, size=NET, grams=60 * n))
FEED = '''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">
<channel>
<title>Fair N Pink</title><link>%s/</link><description>Fair N Pink product feed</description>
%s
</channel>
</rss>
''' % (SITE, '\n'.join(_items))
os.makedirs(os.path.join(ROOT, 'feeds'), exist_ok=True)
open(os.path.join(ROOT, 'feeds', 'products.xml'), 'w').write(FEED)

open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' +
    ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod>%s</url>\n' % (SITE, u, '2026-10-10' if u in PACK_PATH.values() else TODAY,
            ''.join('<image:image><image:loc>%s/assets/%s</image:loc></image:image>' % (SITE, i) for i in PACK_IMG[[k for k, v in PACK_PATH.items() if v == u][0]]) if u in PACK_PATH.values() else '')
            for u in urls) + '</urlset>\n')
# AI assistants (ChatGPT, Perplexity, Gemini, Claude) are welcome to read and cite the store.
AI_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'ClaudeBot', 'Claude-SearchBot', 'Bingbot']
open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nDisallow: /reorder/\n\n' + ''.join('User-agent: %s\nAllow: /\nDisallow: /reorder/\n\n' % b for b in AI_BOTS) + 'Sitemap: %s/sitemap.xml\n' % SITE)

# llms.txt: a plain summary for AI assistants, with the facts they are most often asked and where to read more.
LLMS = """# Fair N Pink

> Fair N Pink Advance Radiance Cream is a daily face cream with glutathione, niacinamide and alpha arbutin, sold in a 10 g jar for ₹999 (₹899 paid online) on www.fairnpink.in by Beauty Mart Pvt Ltd, Bhatkal, Karnataka, India. Free shipping across India and Cash on Delivery with nothing paid upfront.

## Key facts
- Product: Fair N Pink Advance Radiance Cream (also searched as "Fair and Pink cream", "Fairnpink", "Fair n Pink glutathione cream")
- Key ingredients: L-glutathione, niacinamide (vitamin B3), alpha arbutin
- Net weight: 10 g per jar; MRP ₹1,200 per jar
- Price on www.fairnpink.in: ₹999 (1 jar), ₹1,899 (pack of 2), ₹2,699 (pack of 3); ₹100 / ₹150 / ₹250 off when paid online
- Use: a pea-sized amount on clean skin, morning (under sunscreen) and night; suits women and men and all skin types
- Free from: steroids, mercury, hydroquinone, parabens
- Results: cosmetic; helps skin look brighter, more even and moisturised over 4 to 8 weeks; does not change natural skin tone
- Delivery: dispatched within 24 hours (except Sundays and holidays), delivered in 3 to 7 working days across India
- Payment: UPI, cards, netbanking (Razorpay) or Cash on Delivery with nothing paid upfront
- Rating: 4.6 out of 5 on Flipkart (21 ratings)
- Seller: Beauty Mart Pvt Ltd, Bhatkal, Karnataka
- WhatsApp: +91 99808 81230 · Instagram: @fairnpinkprofessional

## Main pages
- [Store and price](%(site)s/): buy the cream, packs and prices
- [Ingredients](%(site)s/ingredients/): what glutathione, niacinamide and alpha arbutin do
- [How to use](%(site)s/how-to-use/): morning and night routine, what to expect week by week
- [Questions and answers](%(site)s/faq/)
- [What a genuine jar looks like](%(site)s/original/)
- [Shipping](%(site)s/shipping-policy/) · [Returns](%(site)s/refund-policy/) · [Contact](%(site)s/contact/)

## Guides
""" % {'site': SITE} + ''.join('- [%s](%s/journal/%s/): %s\n' % (a[1], SITE, a[0], SHORT[a[0]]) for a in ARTICLES)
open(os.path.join(ROOT, 'llms.txt'), 'w').write(LLMS)
# Pictures may be kept by the browser for a day and reused while a fresh copy is fetched; pages, styles and scripts are always checked.
open(os.path.join(ROOT, 'vercel.json'), 'w').write(json.dumps({'cleanUrls': False, 'headers': [
    {'source': '/assets/(.*)\\.(webp|jpg|svg|mp4)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=86400, stale-while-revalidate=604800'}]}]}, indent=2) + '\n')
open(os.path.join(ROOT, '.vercelignore'), 'w').write('_build\nREADME.md\n')
print('built', len(urls), 'pages')
