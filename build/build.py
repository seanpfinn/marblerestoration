#!/usr/bin/env python3
"""Build index.html from template.html + data (projects, fixes, FAQ, reviews, JSON-LD)."""
import json, html, sys, os, re
B = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/marble-restoration')
SITE = os.environ.get('SITE', 'https://marblerestoration.vercel.app')
LIVE = 'https://www.marblerestoration.us'
IMG = LIVE + '/images/'
e = html.escape

HERO = dict(t="Crack through a Mangiarotti coffee table", img="2026/11/mangiarotti-black-marble-coffee-table-crack-repaired-before-after.jpg", alt="Black Nero Marquina marble Mangiarotti coffee table with two round cutouts")
PROJECTS = [
  dict(t="Scratches out of an onyx base", where="Midtown", cat="Scratches", img="2026/10/onyx-furniture-base-scratches-removed-before-after.jpg",
       slug="onyx-furniture-base-scratches-removed-midtown-manhattan.htm",
       d="Scratches on a honed onyx furniture base, sanded out and polished on site in a couple of hours.",
       note="Deep sanding can leave a shallow dip. Not this time.", alt="Honed onyx furniture base"),
  dict(t="Dull black marble vanity, refinished", where="Midtown", cat="Vanity", img="2026/10/black-marble-vanity-dull-gray-spots-refinished-before-after.jpg",
       slug="black-marble-vanity-top-refinished-midtown-manhattan.htm",
       d="Gray spots and a dull haze had taken over a Nero Marquina vanity top. Polished back to close to new, cracks patched.",
       note="Close to new. A fresh shine won't hide everything.", alt="Black marble bathroom vanity top with an oval sink"),
  dict(t="Failed crack repair, redone and re-coated", where="Coney Island", cat="Table coating", img="2026/11/octagonal-marble-dining-table-failed-crack-repair-recoated-before-after.jpg",
       slug="octagonal-marble-dining-table-failed-crack-repair-recoated.htm",
       d="A 20-year-old repair failed and a big piece broke off an octagonal table. Yellowed coat stripped, piece set back level, new clear coat.",
       note="The line still shows.", alt="Octagonal dark marble dining table under a clear coat"),
  dict(t="Undermount sink dropped, refastened", where="Upper East Side", cat="Sink", img="2026/11/undermount-kitchen-sink-detached-marble-countertop-refastened-before-after.jpg",
       slug="undermount-kitchen-sink-detached-marble-countertop-refastened.htm",
       d="A stainless sink pulled away from the marble, and water got in at the rim. Re-set on clear silicone with four brackets screwed to the cabinet.",
       note="Fixed from below. No drilling into the stone.", alt="Stainless undermount sink below a marble kitchen countertop"),
  dict(t="Gold-flower coffee table, polished", where="Bed-Stuy", cat="Table top", img="2026/10/marble-coffee-table-gold-painted-flowers-polished-before-after.jpg",
       slug="marble-coffee-table-gold-painted-flowers-polished-new-base.htm",
       d="A dull, etched Carrara top with painted gold flowers that could strip in polishing. Test spot first, then the shine, and a new base.",
       note="Test spot first. The gold could have come off.", alt="White Carrara marble coffee table top with painted gold flowers"),
  dict(t="Chip in a leathered quartzite edge", where="Neponsit, Queens", cat="Chip", img="2026/10/leathered-quartzite-countertop-edge-chip-filled-before-after.jpg",
       slug="leathered-quartzite-countertop-edge-chip-filled.htm",
       d="A chip flaked off the edge and the saved piece didn't fit back. Filled with epoxy mixed in two colors.",
       note="The patch can still show.", alt="Edge of a leathered quartzite countertop with a small chip"),
  dict(t="Rusted rod crack behind the sink", where="Bath Beach, Brooklyn", cat="Crack", img="2026/10/granite-kitchen-countertop-rusted-rod-crack-repaired-before-after.jpg",
       slug="granite-countertop-rusted-rod-crack-behind-kitchen-sink.htm",
       d="A rusted rod inside the granite was pushing the back strip apart. Filled and polished with the rod left in.",
       note="The line can show, and the crack can reopen.", alt="Granite kitchen countertop strip behind an undermount sink"),
  dict(t="Granite cut to fit a new 30″ stove", where="Sutton Place", cat="Cut & drill", img="2026/10/granite-countertop-30-inch-stove-gap-cut-before-after.jpg",
       slug="granite-countertop-cut-to-fit-30-inch-stove.htm",
       d="A 30-inch stove didn't fit a 29¾-inch gap. Both sides cut in place, a whole day of dusty work.",
       note="Edges ground smooth, not polished.", alt="Granite countertop sides at a stove opening"),
]

FIXES = [
  dict(id="crack", chip="Cracked", t="Cracked or broken", q="It cracked, split, or came apart in pieces.",
       how="Deep cracks are filled with a flowing epoxy mixed with stone pigments, so it runs into the break and bonds through it. Hairlines get a penetrating epoxy. Long slabs and tables can be strengthened with rods or mesh on the back.",
       note="A repaired crack usually still shows as a line. You'll hear that before the work starts.",
       links=[("Cracks repair","cracks-joints-repair.htm"),("Slab reinforcement","reinforcement.htm"),("Rusted rod cracks","rusted-rod-cracks-repair.htm")]),
  dict(id="dull", chip="Dull or etched", t="Dull, etched or scratched", q="Lemon, vinegar or the wrong cleaner left marks; the shine is gone.",
       how="Grind out the deep marks with coarse diamond pads, hone with finer pads, polish with resin-bonded diamonds, then buff to the finish you want: matte, semi-gloss, gloss or high-gloss. Scratches deeper than 1/32″ are patched with colored epoxy first.",
       note="Etches and dull spots almost always come out. Deep burns need more grinding, so expect a longer visit.",
       links=[("Etches removal","marble-etch-removal.htm"),("Scratches removal","surface-scratch-removal.htm"),("Polishing","stone-polishing.htm")]),
  dict(id="stain", chip="Stained", t="Stained", q="Wine, oil or coffee soaked in and won't wipe off.",
       how="Newer stains often lift in a few hours without a poultice. Older or deeper ones, up to about ¼″ into the stone, get a poultice chosen for that stain, left to dry and draw the color out. A sealer afterward helps keep the next spill on the surface.",
       note="Most household stains come out or fade a lot. Some only get lighter.",
       links=[("Stains removal","stains-removal.htm"),("Sealing","sealing.htm")]),
  dict(id="chip", chip="Chipped", t="Chipped", q="A chip at the sink cutout, an edge or a corner.",
       how="Knife-grade epoxy is color-matched to your stone with pigments, pressed in with a razor blade so there are no voids, cured, then sanded from 100 grit up past 1000 to bring back the edge's shape and finish.",
       note="A good match is close. On some stones the patch can still show.",
       links=[("Chips repair","chips-repair.htm"),("Countertops","counter-tops-restoration.htm")]),
  dict(id="coat", chip="Table coating", t="Table coating peeling or yellowed", q="The glassy coat on a Knoll, Saarinen or custom table is cracking or lifting.",
       how="The old coat comes off mechanically, then a new transparent resin goes on: high-gloss, UV-resistant, and it keeps its volume as it cures. A Saarinen oval can be done on site in one day.",
       note="A coated top should stay indoors. Sun and weather lift it.",
       links=[("Table top coating","marble-laminating-epoxy.htm"),("Table top restoration","table-top-repair.htm")]),
  dict(id="cut", chip="Cut or drill", t="Needs a cut, a hole or a new edge", q="A new stove, faucet, filter or sink that the stone wasn't cut for.",
       how="Cutting, core drilling, faucet holes, square mortises, trimming an overhang and re-edging, done in place on the stone you already have, from your sketch, template or measurements.",
       note="It's not a stone yard, so there's no new slab for sale. Cutting in place is dusty, and a wall patch may follow.",
       links=[("Cut & fabrication","custom-piece-fabrication.htm")]),
  dict(id="sink", chip="Loose sink", t="Sink came loose", q="The undermount sink is sagging, leaking at the rim or fell in.",
       how="Water off, plumbing disconnected, sink out. Old caulk cleaned off, the sink re-mounted with under-counter clips or brackets and fresh silicone, then tested.",
       note="Brackets can go into the cabinet so nothing is drilled into the stone.",
       links=[("Sink works","sink-installation-repair.htm")]),
  dict(id="floor", chip="Floor or shower", t="Floors, showers & lobbies", q="Worn floors, uneven tiles, moldy grout, a tired lobby.",
       how="Floors get the four steps: grind out ledges and deep scratches, hone flat, polish, then buff or crystallize. Showers get hard-water and mold removal, re-grouting, re-caulking and a sealer. Terrazzo cracks are filled with colored epoxy and matching chips.",
       note="99% of the work is done on the premises, dust-free.",
       links=[("Floor restoration","marble-floor-restoration.htm"),("Shower restoration","shower-works.htm"),("Lobby restoration","lobbies-corridors-restoration.htm"),("Terrazzo","terrazzo-restoration.htm")]),
]

REVIEWS = [
  ("Melanie R.", "Aug 2025", "He was very transparent about the longevity of the repair to set our expectations… He was very careful with our home – putting plastic on the floors and cabinets."),
  ("Michael A.", "Jun 2025", "Rather than promise to fix the issue, he explained that he couldn’t guarantee a fix… This sort of customer service and honesty is so rare to find."),
  ("Lee G.", "Jun 2025", "The stone was over 100 years old and he got it looking like it was brand new and repaired a huge crack. There was no rush to finish, no cutting corners."),
  ("Juan H.", "Oct 2025", "In transporting from Michigan to New Jersey, one crack became thousands… Eugene fixed it beautifully, and he did it for the price that he initially quoted!"),
  ("Sarah F.", "Jul 2024", "Eugene came on time, spent 1 1/2 hours putting plastic around surrounding areas… He stayed beyond time he was supposed to in order to redo a missed area."),
  ("Ryan G.", "Sep 2024", "The repair took about 2 hours but Tec let me know in advance that that would be the case… I can’t notice the cracks anymore."),
]

FAQ = [
  ("Is the estimate free?", "Yes. Email a photo or two, your zip code and what you’d like done, and you’ll get a price or a proposal back, usually within 24 hours."),
  ("Will someone come out to look at it?", "For bigger or unusual jobs, yes, after the details and photos arrive by email. Small or typical jobs are priced remotely. An on-site estimate takes about 5–10 minutes."),
  ("Will I get it in writing?", "Complex work gets an itemized proposal as a PDF with a description of each step and its price, sometimes with several options at different prices."),
  ("How soon can you start?", "It depends on the schedule, usually within a few days of approving the proposal. Working hours are 24/7."),
  ("Why no price per square foot?", "Every job is different: the stone, its condition, the finish you want, access to water and power, furniture in the way, and travel. Prices are quoted per project."),
  ("I’m outside your area. Can I ship it?", "If it isn’t too heavy, yes, you can ship or drop it off. There’s no pickup or delivery service, and shipping damage can’t be covered."),
  ("Can you write a damage appraisal for insurance?", "Yes: an estimated cost of repair with work details, options and payment terms."),
  ("How do I pay?", "Cash, check, Zelle, Venmo or PayPal. Debit and credit cards go through PayPal with a 3% processing fee. Card numbers are never taken over the phone."),
]

TOWNS = ["Tribeca","Midtown","Upper East Side","Hudson Square","Sutton Place","Washington Heights","Bed-Stuy","Bath Beach","Coney Island","Neponsit","Sagaponack","Monmouth Junction, NJ"]
AREAS = [("Manhattan","marble-restoration-in-manhattan-ny.htm"),("Brooklyn","marble-restoration-services-in-brooklyn.htm"),("Queens","marble-restoration-in-queens-ny.htm"),("Bronx","marble-restoration-across-the-bronx-ny.htm"),("Staten Island","stone-restoration-in-staten-island-neighborhoods.htm"),("Long Island","marble-and-stone-restoration-in-long-island-ny.htm"),("New Jersey","marble-and-stone-restoration-in-new-jersey.htm"),("Other areas","serving-areas.htm")]
NATURAL = ["Marble","Granite","Limestone","Sandstone","Travertine","Onyx","Slate","Serpentine","Quartzite","Exotic"]
MANMADE = ["Quartz","Corian®","Caesarstone®","Silestone®","Engineered","Epoxy resins","Terrazzo","Concrete","Ceramic","Porcelain"]

def ba(p, i, eager=False):
    src = IMG + p['img']
    ld = 'eager" fetchpriority="high' if eager else 'lazy'
    return (f'<div class="ba" style="--x:50%">'
            f'<img class="ba-b" src="{src}" alt="Before: {e(p["alt"])}" width="1200" height="446" loading="{ld}" decoding="async">'
            f'<img class="ba-a" src="{src}" alt="After: {e(p["alt"])}, restored" width="1200" height="446" loading="{ld}" decoding="async">'
            f'<span class="ba-line" aria-hidden="true"><span class="pad"></span></span>'
            f'<input class="ba-r" type="range" min="0" max="100" value="50" aria-label="Slide to compare before and after: {e(p["t"])}" aria-valuetext="50% after, 50% before">'
            f'</div>')

def project_cards():
    out = []
    for i, p in enumerate(PROJECTS):
        out.append(f'''<article class="proj"><div class="proj-media">{ba(p,i)}</div><div class="proj-body"><p class="proj-meta"><span>{e(p["cat"])}</span> · {e(p["where"])}</p><h3><a href="{LIVE}/{p["slug"]}">{e(p["t"])}</a></h3><p>{e(p["d"])}</p><p class="honest"><span class="honest-k">Honest note</span> {e(p["note"])}</p></div></article>''')
    return '\n'.join(out)

def fixes():
    tabs, panels = [], []
    for i, f in enumerate(FIXES):
        sel = 'true' if i == 0 else 'false'
        tabs.append(f'<button role="tab" id="tab-{f["id"]}" aria-controls="p-{f["id"]}" aria-selected="{sel}" tabindex="{0 if i==0 else -1}"><span class="tn">{i+1:02d}</span>{e(f["t"])}</button>')
        links = ''.join(f'<li><a href="{LIVE}/{h}">{e(l)}</a></li>' for l, h in f['links'])
        panels.append(f'''<div class="fix-panel" role="tabpanel" id="p-{f["id"]}" aria-labelledby="tab-{f["id"]}" tabindex="0"{'' if i==0 else ' hidden'}><p class="fix-q">{e(f["q"])}</p><h3>{e(f["t"])}</h3><h4 class="lbl">What Eugene does</h4><p>{e(f["how"])}</p><p class="honest"><span class="honest-k">Honest note</span> {e(f["note"])}</p><h4 class="lbl">Read more</h4><ul class="fix-links">{links}</ul><a class="btn btn-ink" href="#estimate" data-fix="{f["id"]}">Get a price for this <span aria-hidden="true">→</span></a></div>''')
    return '\n'.join(tabs), '\n'.join(panels)

def chips():
    return ''.join(f'<li><a class="chip" href="#fixes" data-tab="{f["id"]}">{e(f["chip"])}</a></li>' for f in FIXES)

def reviews():
    s = []
    for i, (n, d, q) in enumerate(REVIEWS):
        s.append(f'<figure class="rv-slide{" on" if i==0 else ""}" {"" if i==0 else "aria-hidden=\"true\""} data-i="{i}"><blockquote>“{e(q)}”</blockquote><figcaption><span class="stars" aria-label="5 out of 5 stars">★★★★★</span> {e(n)} · Google · {e(d)}</figcaption></figure>')
    return '\n'.join(s)

def faq():
    return '\n'.join(f'<details><summary><h3>{e(q)}</h3><span class="plus" aria-hidden="true"></span></summary><p>{e(a)}</p></details>' for q, a in FAQ)

def fix_options():
    return ''.join(f'<option value="{f["id"]}">{e(f["t"])}</option>' for f in FIXES)

def jsonld():
    biz = {
      "@type": ["LocalBusiness", "HomeAndConstructionBusiness"], "@id": SITE + "/#business",
      "name": "ABC Stone Inc.", "alternateName": "ABC Stone", "url": SITE + "/",
      "logo": SITE + "/icon-512.png", "image": SITE + "/og/og-image.jpg",
      "description": "Owner-operated marble and natural stone restoration in New York City: crack, chip and etch repair, polishing, table re-coating, sealing and on-site stone cutting.",
      "telephone": "+1-800-347-3182", "email": "info@marblerestoration.us",
      "founder": {"@type": "Person", "name": "Eugene A."},
      "address": {"@type": "PostalAddress", "streetAddress": "2165 Brigham Street", "addressLocality": "Brooklyn", "addressRegion": "NY", "postalCode": "11229", "addressCountry": "US"},
      "geo": {"@type": "GeoCoordinates", "latitude": 40.6001372, "longitude": -73.934834},
      "hasMap": "https://www.google.com/maps/search/?api=1&query=ABC+Stone+Inc+Brooklyn",
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"}],
      "areaServed": [{"@type": "City", "name": n} for n in ["Manhattan","Brooklyn","Queens","Bronx","Staten Island"]] + [{"@type": "Place", "name": "Long Island, NY"}, {"@type": "State", "name": "New Jersey"}],
      "paymentAccepted": "Cash, Check, Zelle, Venmo, PayPal, Credit Card",
      "sameAs": ["https://www.facebook.com/abcstoneinc", "https://www.youtube.com/channel/UCMyobABe24PrvM4_ik2UXxw", "https://www.yelp.com/biz/abc-stone-brooklyn-2", "https://www.houzz.com/pro/marbleman73"],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Stone restoration services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f["t"], "url": LIVE + "/" + f["links"][0][1]}} for f in FIXES]},
    }
    g = {"@context": "https://schema.org", "@graph": [
      {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "ABC Stone Inc.", "publisher": {"@id": SITE + "/#business"}, "inLanguage": "en-US"},
      {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "Marble Restoration & Stone Repair in NYC | ABC Stone Inc.", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#business"}, "primaryImageOfPage": {"@id": SITE + "/#ogimage"}, "video": {"@id": SITE + "/#ogvideo"}},
      {"@type": "ImageObject", "@id": SITE + "/#ogimage", "url": SITE + "/og/og-image.jpg", "contentUrl": SITE + "/og/og-image.jpg", "width": 1200, "height": 630, "caption": "ABC Stone: a polishing pad sweeps a scratched black marble table back to a mirror shine"},
      {"@type": "VideoObject", "@id": SITE + "/#ogvideo", "name": "ABC Stone: from complex restoration to simple polishing", "description": "A scratched Nero Marquina table polished back to a shine, step by step: grind, hone, polish, buff.", "thumbnailUrl": SITE + "/og/og-image.jpg", "contentUrl": SITE + "/og/og-video.mp4", "uploadDate": "2026-12-01", "duration": "PT8S", "width": 1200, "height": 630},
      dict(biz, **{"@id": SITE + "/#business"}),
      {"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]}
    s = json.dumps(g, ensure_ascii=False, indent=1)
    json.loads(s)
    return s.replace('</', '<\\/')

t = open(os.path.join(B, 'template.html')).read()
tabs, panels = fixes()
rep = {
  '{{LOGO}}': open(os.path.join(B, 'logo-symbol.svg')).read(),
  '{{MARK}}': open(os.path.join(B, 'mark-symbol.svg')).read(),
  '{{HERO_BA}}': ba(HERO, 0, eager=True),
  '{{CHIPS}}': chips(), '{{FIX_TABS}}': tabs, '{{FIX_PANELS}}': panels,
  '{{PROJECTS}}': project_cards(), '{{REVIEWS}}': reviews(), '{{FAQ}}': faq(),
  '{{FIX_OPTIONS}}': fix_options(),
  '{{TOWNS}}': ''.join(f'<li>{e(x)}</li>' for x in TOWNS),
  '{{AREAS}}': ''.join(f'<li><a href="{LIVE}/{h}">{e(n)}</a></li>' for n, h in AREAS),
  '{{NATURAL}}': ''.join(f'<li>{e(x)}</li>' for x in NATURAL),
  '{{MANMADE}}': ''.join(f'<li>{e(x)}</li>' for x in MANMADE),
  '{{JSONLD}}': jsonld(), '{{SITE}}': SITE, '{{LIVE}}': LIVE, '{{HERO_IMG}}': IMG + HERO['img'],
  '{{NREV}}': '18',
}
for k, v in rep.items():
    t = t.replace(k, v)
left = re.findall(r'\{\{[A-Z_]+\}\}', t)
assert not left, left
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(t)
print('built', len(t), 'bytes ->', OUT)
