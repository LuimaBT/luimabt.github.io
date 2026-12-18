#!/usr/bin/env python3
"""Builds index.html for the run-sheet portfolio. Run from the repo root: python3 ../build.py"""
import html
from PIL import Image

IMG = 'assets/img/'
_sz = {}
def size(n):
    if not n.endswith(('.webp','.jpg')): n=n+'.webp'
    if n not in _sz:
        _sz[n] = Image.open(IMG + n).size
    return _sz[n]

def fig(n, alt, cap=None, lazy=True):
    if not n.endswith(('.webp','.jpg')): n=n+'.webp'
    w, h = size(n)
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    ld = ' loading="lazy" decoding="async"' if lazy else ''
    return f'<figure style="flex:{w/h:.3f} 1 0"><img src="{IMG}{n}" width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}"{ld}>{c}</figure>'

def strip(*items):
    return '<div class="strip">' + ''.join(fig(*i) for i in items) + '</div>'

def facts(pairs):
    return '<dl class="facts">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in pairs) + '</dl>'

def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

STAT = {'live': 'st-live', 'build': 'st-build', 'demo': 'st-demo', 'design': 'st-design', 'done': 'st-done', 'concept': 'st-concept'}

def row(rid, slug, title, sub, role, stat, statlabel, left, right, open_=False, below=''):
    o = ' open' if open_ else ''
    ex = 'true' if open_ else 'false'
    return f'''
<article class="row{o}" id="{slug}">
  <h3 class="row-h"><button class="row-btn" type="button" aria-expanded="{ex}" aria-controls="p-{slug}">
    <span class="id">{rid}</span>
    <span class="what"><b>{title}</b><small>{sub}</small></span>
    <span class="role">{role}</span>
    <span class="stamp {STAT[stat]}">{statlabel}</span>
    <span class="chev" aria-hidden="true"></span>
  </button></h3>
  <div class="panel" id="p-{slug}" role="region" aria-label="{html.escape(title, quote=True)}"><div class="panel-in"><div class="panel-body">
    <div class="stack">{left}</div>
    <div class="stack">{right}</div>
  </div>{('<div class="below">'+below+'</div>') if below else ''}</div></div>
</article>'''

def mock(n):
    return open('i18n/mockups/'+n+'.html',encoding='utf-8').read()

def runhead(colour, topic, page):
    return f'<div class="runhead"><span>{colour} revision · {topic}</span><span>Page {page} of 6</span></div>'

def sheet(cls, sid, colour, topic, page, title, intro, rows, extra=''):
    return f'''
<section class="sheet {cls}" id="{sid}" aria-labelledby="h-{sid}">
  <div class="wrap">
    {runhead(colour, topic, page)}
    <div class="sheet-title"><h2 id="h-{sid}">{title}</h2><p>{intro}</p></div>
    <div class="run">{rows}</div>
    {extra}
  </div>
</section>'''

# ------------------------------------------------------------------ rows
V_MARK = '<svg viewBox="0 0 100 100" role="img" aria-label="La Vidalencia mark: an orange disc with a navy V" width="72" height="72"><circle cx="50" cy="50" r="48" fill="#FF5F1F"/><polyline points="24,32 50,72 76,32" fill="none" stroke="#101B3A" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>'

gen = row('A1', 'generator', 'Brand asset generator',
  'Type a headline, pick a colour, get an on-brand cover. Built for La Vidalencia first, with a version for my own brand next.',
  'Product owner and designer', 'build', 'In build',
  facts([('Status', 'In build. It lives on its own site and is shown here.'),
         ('Built for', 'La Vidalencia first, then my own brand.'),
         ('The idea', 'A brand system turned into a tool, so every cover, carousel and story starts on-brand instead of from a blank canvas.'),
         ('My part', 'Product definition, the brand rules it enforces, and the interface.')])
  + '<p class="fine">The preview on the right is a concept built on the La Vidalencia palette. It shows the idea, not the finished tool.</p>',
  '''<div class="gen" data-gen>
    <div class="gen-ctl">
      <div><label for="g-text">Headline</label><input id="g-text" type="text" value="Valencia, on a Tuesday" maxlength="44" autocomplete="off"></div>
      <fieldset><legend>Colour</legend><div class="chips" role="radiogroup">
        <input type="radio" name="g-col" id="c1" value="naranja" checked><label for="c1" style="--c:#FF5F1F"><i></i>Naranja</label>
        <input type="radio" name="g-col" id="c2" value="tinta"><label for="c2" style="--c:#101B3A"><i></i>Tinta</label>
        <input type="radio" name="g-col" id="c3" value="sol"><label for="c3" style="--c:#FFC21A"><i></i>Sol</label>
        <input type="radio" name="g-col" id="c4" value="mar"><label for="c4" style="--c:#2447FF"><i></i>Mar</label>
        <input type="radio" name="g-col" id="c5" value="cal"><label for="c5" style="--c:#F4F5F0"><i></i>Cal</label>
      </div></fieldset>
      <fieldset><legend>Format</legend><div class="chips" role="radiogroup">
        <input type="radio" name="g-fmt" id="f1" value="post" checked><label for="f1">Feed 4:5</label>
        <input type="radio" name="g-fmt" id="f2" value="story"><label for="f2">Story 9:16</label>
      </div></fieldset>
    </div>
    <div class="gen-out"><div class="card" data-card data-fmt="post" role="img" aria-label="Preview of a generated La Vidalencia cover">
      <svg class="mk" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48"/><polyline points="24,32 50,72 76,32"/></svg>
      <span class="pl">Concept</span>
      <div class="hd" data-hd>Valencia, on a Tuesday</div>
      <div class="ft">@lavidalencia</div>
    </div></div>
  </div>''', open_=True)

xe = row('B1', 'xe', 'Xé Foods',
  'A heritage food brand, designed as a system: one label, one variable, 18 SKUs.',
  'Creative director and designer', 'live', 'On shelf',
  facts([('Role', 'Creative director and designer. I direct and design the brand end to end, from the logo to the label, the shelf display and the feed.'),
         ('The idea', 'A system, not a logo. Everything that signals the brand is fixed; one variable changes per product.'),
         ('Live', 'Four pupusa flavours and 14 Xé Sweets, 18 SKUs on one architecture.'),
         ('On shelf', '47 stores in Houston and Dallas, with 150+ locations in talks.'),
         ('Operated via', 'LMBSL')])
  + '<h4>Beyond the pack</h4>' + checks(['Six vendor-ready POS formats for the freezer', 'Nine print-ready spinner-rack files', '12-post Spanish Instagram plan and templates', 'In-store tasting activation kit', 'Distributor deck and Shopify launch package', 'Dielines for custom cardboard', 'Brand documentary, in production']),
  '<div class="strip">' + fig('xe-logo', 'Xé wordmark in a rounded script', 'The wordmark: a rounded script for warmth.') + fig('xe-seal', 'Compass-star seal', 'The seal: craft and heritage.') + '</div>'
  + '<div class="swatches" role="img" aria-label="Xé palette: navy, sky, gold, red, rust, cream"><span style="background:#1B2668;color:#fff">Navy<small>#1B2668</small></span><span style="background:#669BBB">Sky<small>#669BBB</small></span><span style="background:#CE893B">Gold<small>#CE893B</small></span><span style="background:#912A23;color:#fff">Red<small>#912A23</small></span><span style="background:#963417;color:#fff">Rust<small>#963417</small></span><span style="background:#FEF0D5">Cream<small>#FEF0D5</small></span></div>'
  + '<p>One label, one variable. The ribbon carries the flavour. Everything else is locked.</p>'
  + strip(('xe-frijoles', 'Frijoles con queso pack', 'Frijoles con queso'), ('xe-chicharron', 'Chicharrón con queso pack', 'Chicharrón con queso'), ('xe-queso', 'Queso pack', 'Queso'), ('xe-revuelta', 'Revuelta pack', 'Revuelta'))
  + strip(('xe-flyer', 'Retail flyer with colour-coded flavour keys', 'Retail flyer, flavour keys, packs in context.'), ('xe-tray', 'Countertop display for Xé Sweets', 'Countertop display with its dieline and patterned tile exterior.'))
  + strip(('xe-sweets-wall', 'Twelve Xé Sweets bags hanging on a pegboard wall, each with the Xé header card', 'Xé Sweets on a hook wall. Concept render.'), ('xe-freezer', 'Xé pupusa packs stacked on the shelves of a store freezer', 'Xé pupusas in a store freezer. Photo.')))

vl = row('B2', 'vidalencia', 'La Vidalencia',
  'A Valencia channel, rebuilt from the mark up. Approved at the team pitch.',
  'Creative director', 'done', 'Approved',
  facts([('My role', 'Creative director, working alongside production.'),
         ('The call', 'Cut a grid that mixed seven visual styles. Keep only the name and the orange.'),
         ('The system', 'One mark, a five-colour palette, two audience tracks and four content pillars. Every asset belongs to exactly one pillar.'),
         ('Status', 'Approved at the team pitch. The Instagram relaunch and neighbourhood series are in progress.')])
  + '<h4>What I built</h4>' + checks(['Strategy, audience and platform plan', 'Identity system: 10 boards and a logo pack', 'Mark animation', '22-slide team pitch', '10-page website proposal and build guide', 'SEO strategy', 'Motion direction', 'Instagram relaunch and neighbourhood series', 'Content calendar and production book']),
  '<div style="display:flex;gap:22px;align-items:center">' + V_MARK + '<p>The mark is a V cut like a wedge from an orange. V for Valencia, V for vida.</p></div>'
  + '<div class="swatches" role="img" aria-label="La Vidalencia palette: Naranja, Tinta, Sol, Mar, Cal"><span style="background:#FF5F1F;flex:3">Naranja<small>The constant</small></span><span style="background:#101B3A;color:#F4F5F0;flex:2">Tinta<small>All type</small></span><span style="background:#FFC21A;flex:2">Sol<small>En familia</small></span><span style="background:#2447FF;color:#fff;flex:2">Mar<small>En remoto</small></span><span style="background:#F4F5F0;flex:1.4">Cal<small>The paper</small></span></div>'
  + '<p class="fine">Illustrative layouts from the relaunch. Neighbourhood copy is draft and awaits client sign-off.</p>')

eva = row('C1', 'eva', 'EVA, Early Value Assessment',
  'An AI voice interviewer for hiring. A short call, then a report in the candidate’s own words. A person decides.',
  'Product lead', 'demo', 'Working demo',
  facts([('Setup', 'The recruiter defines the role and the company context first. The agent only knows what the hiring team gives it.'),
         ('The call', '5 to 10 minutes that adapt to the candidate. Not a fixed script of questions.'),
         ('The report', 'Quotes in the candidate’s own words, what was covered, and what still needs a human conversation. No score, no ranking.'),
         ('Status', 'A working demo built around a project manager role. The recruiter setup is next.')]),
  '<p>The recruiter sees who has a report ready, plays the call, and reads the candidate’s own words next to what still needs a person.</p><span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg)">no scores. a person decides.</span>', below=mock('eva'))

va = row('C1', 'eva', 'EVA, Early Value Assessment',
  'An AI voice interviewer for hiring. A short call, then a report in the candidate’s own words. A person decides.',
  'Product lead', 'demo', 'Working demo',
  facts([('Setup', 'The recruiter defines the role and the company context first. The agent only knows what the hiring team gives it.'),
         ('The call', '5 to 10 minutes that adapt to the candidate. Not a fixed script of questions.'),
         ('The report', 'Quotes in the candidate’s own words, what was covered, and what still needs a human conversation. No score, no ranking.'),
         ('Status', 'A working demo built around a project manager role. The recruiter setup is next.')]),
  '<p>The recruiter sees who has a report ready, plays the call, and reads the candidate’s own words next to what still needs a person.</p><span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg)">no scores. a person decides.</span>', below=mock('eva'))

hb = row('C2', 'homebase', 'Home Base HQ',
  'A private family app for two: schedules, travel, play dates, documents, renewals and budgets.',
  'Product lead', 'design', 'Designed',
  facts([('What it is', 'Minimal, and built to be read.'),
         ('Today', 'One view of everyone’s day, birthdays, and summary cards that can be customised.'),
         ('How it runs', 'Hosted on an always-on Mac and synced to both iPhones from anywhere, with two-way Google Calendar sync.'),
         ('Status', 'Design first. Mockups of Today, Documents and Money come before any build.')]),
  '<p>A calm screen that answers one question: what do we need to know today? Renewals surface before they expire, bills show what is due. Private, on hardware we own.</p>', below=mock('hq'))

va = row('C3', 'video', 'Sports video analysis',
  'From a game link to a scouting report coaching staff and players can read on a phone, a tablet or a screen.',
  'Product lead', 'design', 'Designed',
  facts([('Import', 'Paste a link to a game, from a team server or a video platform. No big files to load.'),
         ('Analysis', 'Automatic mode surfaces top plays and cuts clips. Custom mode builds the specific situations a scout needs.'),
         ('Reports', 'One summary for staff and players. Each player gets a personal link, filtered by position and role, with notes and questions for the coach.'),
         ('Status', 'Basketball first. Five screens designed so far; player view and live session mode are next.')]),
  '<p>The scout’s real job is finding the same pattern across forty possessions. The tool does the finding; the staff decide what it means.</p>', below=mock('va'))

pg = row('D1', 'pg-oralb', 'P&amp;G Oral-B retail programme',
  'A €3.5M+ programme across 12 European markets, from the first concept to 5,000+ points of sale.',
  'Project and account lead', 'done', 'Delivered',
  facts([('Client', 'P&amp;G, Oral-B, through the agency Tag, 2022 to 2024.'),
         ('Scale', '€3.5M+, 12 European markets, 5,000+ points of sale.'),
         ('My part', 'I owned the client relationship and the production: concept, vendors, logistics, budget and quality.'),
         ('The challenge', 'Every market preferred its own, non-standardised system, and each had its own approval chain.'),
         ('Result', 'Eight or more systems reduced to five, 6,000+ units delivered, 4% saved against the prior year’s client budget, and the agency’s margin doubled.')])
  + '<span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg);margin-top:8px">one system. twelve markets.</span>',
  '<h4>What I ran</h4>' + checks(['Retail activation concepts that adapt to each store format and market', 'One standard system in place of a different one per market', 'A production vendor network across Europe: POS materials, displays, multi-material fabrication', 'Logistics and distribution to 5,000+ locations in 12 markets', 'Quality control, so brand standards held in every kind of store', 'The full P&amp;L: budget planning, cost control and reporting'])
  + strip(('pg-fsdu', 'Oral-B floor display unit render, front, three-quarter and side views', 'The floor display unit, in three sizes. Render.'), ('pg-brush', 'Oral-B giant toothbrush display render, front, three-quarter and side views', 'The 1.9 m giant brush: steel body, magnetic graphics. Render.'))
  + '<p class="fine">Renders from the programme deck. Sites were pharmacy and specialty retail.</p>')

adi = row('D2', 'adidas', 'adidas Football 3.0 roll-out',
  '128 sites in 18 countries, from concept to installation.',
  'Project and programme lead', 'done', 'Delivered',
  facts([('Scale', '128 sites across 18 countries. These counts come from a mid-programme status report, not final totals.'),
         ('Budgets', '€250K–€3.5M across my career, teams of 2 to 8, 10+ projects in parallel.'),
         ('Brands', '13+ years across adidas, P&amp;G, Estée Lauder, Samsung, Levi’s and FC Barcelona.')]),
  '<h4>I own every stage between the brief and the opening day</h4><ol class="steps">'
  '<li><div><b>Concept</b><span>Brief, bubble plans and floorplan options.</span></div></li>'
  '<li><div><b>Creative</b><span>Renders, elevations and graphic specs.</span></div></li>'
  '<li><div><b>Engineering</b><span>CAD, technical documents and fixture drawings.</span></div></li>'
  '<li><div><b>Production</b><span>Quotations, orders, print shop and graphics.</span></div></li>'
  '<li><div><b>Roll-out</b><span>Shipping plans, status reporting and a tracking system that kept 128 sites on one timeline.</span></div></li>'
  '<li><div><b>Installation</b><span>Site surveys, method statements and a photo record of every store.</span></div></li></ol>')

fl = row('D3', 'footlocker', 'adidas at Foot Locker Europe',
  'The men’s footwear wall, rolled out to 30+ stores in 9 markets, with the screens kept live from one remote system.',
  'Account and project lead', 'done', 'Delivered',
  facts([('Client', 'adidas Football, in Foot Locker stores across 9 European markets.'),
         ('Scale', '10 stores in 2016, 16 more in Q1 2017, and 5 Runners Point stores: 31 in all. A digital upgrade for Milan, Paris and London came next.'),
         ('Each store', 'A wall of 8 to 10 bays, 2.5 or 3 m high, with graphic shelves and a content screen. Power and wifi availability tracked per store.'),
         ('My part', 'I ran the account: roll-out plans, supplier and installer coordination, and the reporting back to adidas.')])
  + '<h4>What I ran</h4>' + checks(['A roll-out tracker per wave, store by store', 'One install report per store, in the same format every time', 'Remote content management for the screens, with an incident and support process', 'Graphics tracking for franchise stores', 'Photo shoots across the stores', 'Foot Locker checklists, so every installer worked to the same list'])
  + '<span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg);margin-top:8px">one report per store. every store.</span>',
  strip(('fl-wall-install', 'Installed adidas footwear wall at Foot Locker Milan, with a content screen', 'Milan, after the digital upgrade'), ('fl-wall-install-2', 'Installed adidas footwear wall at Foot Locker with screens', 'Content screens in the wall'))
  + strip(('fl-bluewater', 'Installer at the Bluewater Foot Locker wall', 'Bluewater, 15 March 2017'), ('fl-render', 'Render of the adidas footwear wall with a content screen', 'The 3D render before build'))
  + '<p class="fine">Installation photos are from client install reports. Wave and store counts are from the March and June 2017 roll-out overviews.</p>')

ol = row('D4', 'ol', 'OL Megastore, Lyon',
  'A stadium megastore, delivered end to end. Under ten weeks from first render to the full store.',
  'Project lead', 'done', 'Installed',
  '<p>The Olympique Lyonnais stadium store, built under adidas Football 3.0. Order #0288.</p>'
  + facts([('Challenge', 'A club-branded store with a print shop, fitting rooms and certified materials.'),
           ('What I did', 'Ran it from quotation to installation, across layout, graphics and fit-out.'),
           ('Result', 'Installed and photographed on site.')])
  + '<h4>Six scopes inside one store</h4>' + facts([('Floor layout', 'Floorplan and elevations, revisions H to P.'), ('Print shop', 'A dedicated print area, with execution drawings and a price offer.'), ('Fitting rooms', 'Several proposal rounds, from concept to execution.'), ('Graphics', 'Pegboard artwork, name-and-number and poster files, pylon graphics.'), ('Fixtures', 'Ball bin panels and glass vitrine dimensions.'), ('Compliance', 'Club brand guidelines and fire-retardant certificates.')]),
  strip(('ol-podium', 'The podium in the OL Megastore', 'The podium'), ('ol-print', 'The print shop', 'Print shop'), ('ol-boots', 'The boot wall', 'Boot wall'), ('ol-floor', 'The shop floor', 'Shop floor'))
  + '<h4>Ten weeks</h4><div class="week" aria-hidden="true">' + '<i></i>'*10 + '</div><div class="week-l" aria-hidden="true">' + ''.join(f'<span>W{i}</span>' for i in range(1, 11)) + '</div>'
  + '<ul class="checks"><li>First 3D render of the store</li><li>Client quotation, in three versions</li><li>Floorplan and elevation revisions, Rev H to Rev P</li><li>Print shop execution and pegboard artwork</li><li>Fitting room proposals</li><li>Full-store render, then installation and the photo record</li></ul>'
  + '<span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg)">a render is a promise. an installed store is proof.</span>')

def small(rid, slug, title, sub, stat, statlabel, ctx, chal, did, res, imgs):
    f = [('Context', ctx), ('Challenge', chal), ('What I did', did)]
    if res: f.append(('Result', res))
    return row(rid, slug, title, sub, 'Project lead', stat, statlabel, facts(f), imgs)

madrid = small('D4', 'madrid', 'Madrid Gran Vía', 'The flagship, end to end.', 'done', 'Delivered', 'adidas Football flagship, floor 1, Gran Vía 21, Madrid.', 'A multi-zone floor: print shop, fitting rooms, concrete FTW wall.', 'Ran floorplan revisions, orders, deliveries and the safety method statement.', None, strip(('madrid', 'Madrid Gran Vía floor plan and visuals')))
berlin = small('D5', 'berlin', 'Berlin: the Messi Wall', 'The Messi Wall became a consumer center.', 'done', 'Delivered', 'adidas Brand Core Store, Tauentzienstrasse: the football basement.', 'A basement with fixed heights and a feature wall to engineer.', 'Led floorplan revisions A to K, wall engineering files, the order breakdown and the installation plan.', None, strip(('berlin-plan', 'Berlin football basement floor plan')))
futb = small('D6', 'futbolmania', 'Futbolmanía Madrid', 'A brief that drove three render rounds.', 'done', 'Delivered', 'An existing Futbolmanía store in Madrid, rebuilt for a new product season.', 'Fit three new concepts into a live, already refitted store.', 'Managed the designer brief, focus wall and launch zones through three render rounds.', None, strip(('futbolmania', 'Futbolmanía Madrid render')))
italy = small('D7', 'italy', 'Italy: nine store orders', 'Nine store orders from one repeatable process.', 'done', 'Delivered', 'Calcio Shop Milan, Sportuno Roma, Intersport Reggio Emilia and partners.', 'Different partner floors, one fixture system, one order format.', 'Took each store from floorplan to order to technical documents, then consolidated the orders.', None, strip(('italy', 'Italian partner store plans')))
cph = small('D8', 'copenhagen', 'Copenhagen showroom', 'A showroom installed in four days. Order #0027.', 'done', 'Installed', 'adidas Football showroom, second floor, Copenhagen.', 'Floor plan options, an added FTW bay, and strict noise windows for drilling.', 'Brief to floor plan to quotation, then a written installation plan: two trucks, three fitters, one supervisor.', 'Installed and photographed on site.', strip(('copenhagen', 'Copenhagen showroom'), ('copenhagen-2', 'Copenhagen showroom detail')))
sp = small('D9', 'shoepalace', 'Shoe Palace, Los Angeles', 'A bespoke store in a new market.', 'done', 'Installed', 'adidas shop-in-shops for Shoe Palace, Melrose and Hollywood. A bespoke concept, not the Football system.', 'Bespoke fixtures, US production and a lit facade, all signed off by layout round.', 'Concept rounds, bespoke fixture details, drawings, a quotation of 30+ items, then the on-site completion record.', 'Installed and documented.', strip(('melrose', 'Shoe Palace Melrose'), ('melrose-2', 'Shoe Palace detail'), ('melrose-3', 'Shoe Palace detail')))

van = row('D11', 'van', 'adidas Snowboarding “Man in the Van”',
  'A showroom on four wheels.', 'Project lead', 'done', 'Built',
  '<p>A vehicle that turns into a living room, a showroom and a wax station. A one-off build, from concept to a working truck, under a 3.5 tonne limit.</p>'
  + facts([('Scope', 'Concept, renders, site survey, branding options, flooring, seating, rails and steps, back door and vitrine drawings, invoicing.')]),
  strip(('van-render', 'Van concept render'), ('van-site', 'Van on site')) + strip(('van-interior', 'Van interior'), ('van-vitrine', 'Van vitrine drawing')))

fd = row('D12', 'foundation', 'Foundation, Apple TV+',
  'Two hero vehicles: Flitter and Jet Down. Built in Czechia, for screen.', 'Project lead', 'done', 'Delivered',
  '<p>Full-scale practical vehicles built for <i>Foundation</i> through FLUŌ, the studio I co-founded in Prague. Steel chassis, aluminium and composite bodywork, rolling rigs for live-action plates, delivered stage- and location-ready.</p>'
  + '<p>I led the project: the production team, the timeline and the client relationship, with Pavel Polok as senior production manager.</p>'
  + facts([('Scope', 'Production design and creative build support'), ('Built', 'Designed and built in Czechia'), ('On screen', 'Apple TV+, <i>Foundation</i> Season 3')])
  + '<p class="fine">FLUŌ was contracted for production design and creative build support. Foundation, its characters and vehicles, and all related rights belong to Apple. Images are behind-the-scenes photos from the build. No ownership, licensing or endorsement is implied.</p>',
  strip(('fd-flitter-stage', 'Flitter on the soundstage', 'Flitter on the soundstage'), ('fd-flitter-hangar', 'Flitter, raw metal finish', 'Raw metal finish')) + strip(('fd-jetdown-location', 'Jet Down on location', 'Jet Down on location'), ('fd-jetdown-plug', 'Jet Down body plug', 'Body plug')))

mk = row('D13', 'markets', 'The same method, in every market',
  'Ten regions, one way of running a roll-out.', 'Project lead', 'done', 'Delivered',
  facts([('UK', 'Fulham stadium store, Fulham Putney club shop'), ('France', 'OL Downtown boutique, Toulon, Lille, Orgeval, seven Intersport orders'), ('Spain', 'Valencia FC Megastore, Soloporteros, Benitosport, Base Bacete'), ('DACH, NL, TR', 'Karstadt Bremen, Jelmoli Zurich, Sport 2000 Rotterdam, Beyoğlu'), ('China', 'Guangzhou Tianhe City, the first China football store')]),
  facts([('JD FTW', '17 stores in 8 Western European countries'), ('USA', 'Shoe Palace Melrose and Hollywood, Modell’s floor planning, Queens, NYC'), ('Nordics', 'Copenhagen showroom, Torshov Sport Oslo'), ('Germany, Austria', 'Runners Point: Cologne, Munich, Nuremberg, Berlin, Vienna'), ('Programmes', 'Boost storytelling, Reebok FitHub, Harrods Kids, Liverpool Mexico City')]))

def sk(rid, slug, title, sub, stat, lab, left, imgs):
    return row(rid, slug, title, sub, 'Senior account and project lead', stat, lab, left, imgs)

rk = row('E1', 'rakuten', 'Rakuten x FC Barcelona: the farewell',
  'A fan-engaged farewell for Rakuten as shirt sponsor of FC Barcelona, with a player creative asset.',
  'Project lead, via The Connect', 'done', 'Delivered',
  facts([('Client', 'Rakuten, shirt sponsor of FC Barcelona.'),
         ('What shipped', 'A digital farewell that brought fans into the moment, and a creative asset built around the players.'),
         ('My part', 'I ran it end to end, from defining the creative to production and delivery.'),
         ('Result', 'Delivered and launched, with engagement 15% above comparable projects.')])
  + '<span class="hand" style="font-size:28px;display:inline-block;transform:rotate(-2deg);margin-top:8px">end to end. brief to launch.</span>',
  '<h4>What I ran</h4>' + checks(['The creative, defined with the client and the club', 'Production of the fan-facing farewell and the player asset', 'Delivery and launch', 'The comparison against similar projects that showed the 15% lift'])
  + strip(('rk-players', 'Barcelona players in Rakuten shirts, still from the farewell film'), ('rk-dani', 'Player checking Rakuten on his phone between takes, still from the farewell film'), ('rk-set', 'Player on set talking to the crew, still from the farewell film'))
  + '<p class="fine">Stills from the 36-second farewell film.</p>')
tdf = sk('E2', 'tdf', 'ŠKODA: Tour de France', '“To the greatest family of all: cyclists.”', 'done', 'Delivered',
  facts([('Context', 'ŠKODA as supporting promoter of cycling, promoting the new Kamiq.'), ('Challenge', 'Reach home viewers and core cyclists, and lead both to one website.'), ('What I did', 'Ran the weekly status meetings and kept every asset on one delivery plan.'), ('Result', 'A 113-page masterdeck covering film, key visual, web and social.'), ('Output', 'Hero film in 45/30/20/15s, A3 and A4 key visuals, Facebook and Instagram carousels, in EN, FR and DE.')]),
  strip(('tdf-cover', 'Tour de France masterdeck cover'), ('tdf-film', 'Tour de France film frames'), ('tdf-keyvisual', 'Tour de France key visual')))
iaa = sk('E3', 'iaa', 'ŠKODA: IAA Frankfurt', 'A teaser that arrived with its plan.', 'done', 'Pitched',
  facts([('What I did', 'Five concept ideas, then the production timeline, budget and campaign architecture the client asked for.'), ('Result', 'The client liked the idea: háček stickers on every “S” in Frankfurt.')]),
  strip(('iaa-plan', 'IAA Frankfurt teaser plan')))
emo = sk('E4', 'emobility', 'ŠKODA: eMobility', 'Quick wins now, a platform decision next.', 'done', 'Delivered',
  facts([('What I did', 'Quick wins, a competitor analysis, a content structure and a two-route plan: K2NG platform or another CMS.'), ('Result', 'A higher banner, a gallery link and new intro copy.')]),
  strip(('emobility', 'eMobility content structure')))
iihf = sk('E5', 'iihf', 'ŠKODA: IIHF World Championship', 'A weekly rhythm that held.', 'done', 'Delivered',
  facts([('Challenge', 'One set of films, key visuals and stories, reused by many markets, with a lead agency, a media agency and markets involved.'), ('What I did', 'Weekly minutes with owners and dates, a content plan for Facebook, Instagram and YouTube, and an asset list.'), ('Result', 'Assets delivered as open files, so markets changed copy themselves.')]),
  '<p>Sport partnership, ŠKODA Auto. The work was the rhythm: every meeting ended in writing, every asset had an owner.</p>')
el = row('E6', 'euroleague', 'EuroLeague: urban culture with a basketball soul',
  'A strategy to grow EuroLeague basketball as a lifestyle brand. Proposed by Optimist.',
  'Strategy', 'concept', 'Concept only',
  '<p class="fine" style="color:var(--pencil);font-weight:700">Concept only. This is the thinking and the proposal, not a delivered programme.</p>'
  + facts([('Objective', 'Expand EuroLeague’s appeal as a cultural lifestyle brand among 16 to 30 year olds, without losing core fans.'), ('Evidence', 'Audience sample of 70,000 active fans in Germany and Spain: 98% are mobile only.'), ('Insight', 'Social drives clicks and likes, and personalities carry weight. So the events are built to be shared.'), ('The event', 'Key-city events where streetball meets music, fashion and art. About 150 guests per event, amplified by influencers and media.'), ('Roll-out', 'Year one: Berlin, Munich, Madrid or Barcelona, Istanbul. Year two adds Milan and Paris. Year three adds London.'), ('On site', '3v3 and dunk contests, local artists and DJs, food trucks, a barber shop, shoe customization.')]),
  strip(('el-hero', 'EuroLeague concept key visual')) + strip(('el-mood1', 'Mood board 1'), ('el-mood2', 'Mood board 2')) + strip(('el-concept', 'Concept board'), ('el-strat', 'Strategy board'), ('el-roll', 'Roll-out board'))
  + '<span class="hand" style="font-size:26px;display:inline-block;transform:rotate(-1.5deg)">concept only. never delivered. not hiding it.</span>')

# ------------------------------------------------------------------ page
HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Luis Báez — Project and product lead, building with AI</title>
<meta name="claude:search" content="Portfolio of a project and product lead, laid out like a film call sheet. Colour-coded pages hold expandable project rows: a brand asset generator, food and content brands, AI product mockups, retail roll-outs and campaigns. Looks like a call sheet with handwritten margin notes.">
<meta name="description" content="Luis Báez is a project and product lead with 13+ years of client leadership and multi-market delivery (adidas, ŠKODA, IIHF) who now builds AI-enabled products and runs his own food and content brands. Based in Valencia, Spain.">
<meta property="og:type" content="website">
<meta property="og:title" content="Luis Báez — Project and product lead">
<meta property="og:description" content="Every project is a row you can open: retail roll-outs across 12 markets, AI products in build, and brands I run myself.">
<meta property="og:image" content="https://luimabt.github.io/assets/img/og.jpg?v=2">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FDFCF7">
<link rel="canonical" href="https://luimabt.github.io/">
<link rel="alternate" hreflang="en" href="https://luimabt.github.io/">
<link rel="alternate" hreflang="es" href="https://luimabt.github.io/es/">
<link rel="alternate" hreflang="x-default" href="https://luimabt.github.io/">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/run.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#now">Skip to the work</a>
<header class="bar"><div class="wrap">
  <a class="brand" href="#top" aria-label="Luis Báez, back to top"><svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="10" fill="#16182C"/><text x="9" y="45" font-family="Bricolage,Arial,sans-serif" font-weight="800" font-size="34" fill="#FDFCF7">LB</text></svg><span>Luis Báez</span></a>
  <nav aria-label="Pages"><ul class="tabs">
    <li><a class="t-w" href="#now">Now</a></li>
    <li><a class="t-b" href="#brands">Brands</a></li>
    <li><a class="t-p" href="#products">AI products</a></li>
    <li><a class="t-y" href="#delivery">Delivery</a></li>
    <li><a class="t-g" href="#campaigns">Campaigns</a></li>
    <li><a class="t-o" href="#contact">Contact</a></li>
  </ul></nav>
  <a class="lang" href="es/" hreflang="es" lang="es" aria-label="Ver en español">ES</a>
  <div class="clock" aria-label="Local time in Valencia"><i aria-hidden="true"></i><span>Valencia <b data-clock>--:--</b></span></div>
</div></header>
<main id="top">
'''

HERO = '''
<section class="sheet s-w hero" id="hero">
  <div class="wrap">
    <div class="runhead"><span>White revision · Original</span><span>Page 1 of 6</span></div>
    <div class="hero-grid">
      <div>
        <h1>Every project is a row.<br><span class="circ">Open one.<svg viewBox="0 0 400 100" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M356 18 C 300 -4, 120 -6, 44 20 C -8 38, -4 82, 70 90 C 160 100, 330 96, 380 66 C 410 44, 392 14, 330 8"/></svg></span></h1>
        <p class="lede">I’m Luis Báez, a project and product lead in Valencia. I spent 13+ years owning client relationships and running multi-market delivery for brands like adidas. Now I run the same discipline on AI products and on brands of my own. Every line below shipped, is shipping, or is designed and waiting for its build.</p>
        <span class="hand note-1">yes, every row opens <svg viewBox="0 0 54 34" aria-hidden="true"><path d="M2 28 C 14 30, 30 20, 40 8 M40 8 L 30 9 M40 8 L 41 19"/></svg></span>
        <div class="cta"><a class="btn" href="#generator">See what I’m building</a><a class="btn ghost" href="mailto:lmbaezt@gmail.com">lmbaezt@gmail.com</a></div>
      </div>
      <div class="callsheet">
        <figure class="polaroid"><img src="assets/img/luis.webp" width="600" height="750" alt="Luis Báez in a blue cap, looking off to the side"><figcaption class="hand">Valencia, thinking</figcaption></figure>
        <dl>
          <dt class="rise" style="animation-delay:.15s">Lead</dt><dd class="rise" style="animation-delay:.15s">Luis Báez</dd>
          <dt class="rise" style="animation-delay:.25s">Role</dt><dd class="rise" style="animation-delay:.25s">Project and product lead</dd>
          <dt class="rise" style="animation-delay:.35s">Base</dt><dd class="rise" style="animation-delay:.35s">Valencia, Spain · <span class="live-time" data-clock>--:--</span></dd>
          <dt class="rise" style="animation-delay:.45s">Biggest run</dt><dd class="rise" style="animation-delay:.45s">€3.5M+, 12-market programme</dd>
          <dt class="rise" style="animation-delay:.55s">Reach</dt><dd class="rise" style="animation-delay:.55s">128 sites, 18 countries</dd>
          <dt class="rise" style="animation-delay:.65s">Budgets</dt><dd class="rise" style="animation-delay:.65s">€250K–€3.5M</dd>
          <dt class="rise" style="animation-delay:.75s">Team</dt><dd class="rise" style="animation-delay:.75s">2 to 8 people, 10+ projects in parallel</dd>
          <dt class="rise" style="animation-delay:.85s">Experience</dt><dd class="rise" style="animation-delay:.85s">13+ years across adidas, P&amp;G, Estée Lauder, Samsung, Levi’s and FC Barcelona</dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''

NOW = sheet('s-w', 'now', 'White', 'Now', 1, 'In the shop right now.', 'Rows open into the case. Start with the first one.', gen)
BRANDS = sheet('s-b', 'brands', 'Blue', 'Creative direction', 2, 'Brands I direct.', 'Creative director and designer, end to end: from the mark to the label to the shelf and the feed.', xe + vl)
PRODUCTS = sheet('s-p', 'products', 'Pink', 'AI products', 3, 'Products, with AI doing the heavy lifting.', 'Three products at different stages. I bring scope, a plan, a team and a date: the part that gets AI work from demo to something people use.', eva + hb + va)
DELIVERY = sheet('s-y', 'delivery', 'Yellow', 'Programme delivery', 4, 'Where the method was proved.', 'Retail programmes and one-off builds across ten regions. One tracker, one revision log, one site record.', pg + adi + fl + ol + madrid + berlin + futb + italy + cph + sp + van + fd + mk)
CAMPAIGNS = sheet('s-g', 'campaigns', 'Green', 'Campaigns', 5, 'Campaigns that ship, in every market.', 'Senior Account and Project Lead at Optimist on automotive, sport and lifestyle campaigns: films, key visuals, social and web.', rk + tdf + iaa + emo + iihf + el)

LAST = '''
<section class="sheet s-o" id="contact" aria-labelledby="h-method">
  <div class="wrap">
    <div class="runhead"><span>Goldenrod revision · Notes</span><span>Page 6 of 6</span></div>
    <div class="sheet-title"><h2 id="h-method">How I run it.</h2><p>The same few habits on every job, in retail and in campaigns.</p></div>
    <div class="two">
      <div><h3>On retail programmes</h3><ul class="rules">
        <li><b>One tracker.</b>Every site on one status sheet, reviewed on a fixed rhythm.</li>
        <li><b>One revision log.</b>Every drawing carries a revision letter, so nobody builds from an old plan.</li>
        <li><b>One site record.</b>Survey photos before the work and installation photos after it.</li></ul></div>
      <div><h3>On campaigns</h3><ul class="rules">
        <li><b>Weekly minutes.</b>Every meeting ends with owners, deadlines and next steps in writing.</li>
        <li><b>One content plan.</b>Every post, with date and platform, and an asset list behind it.</li>
        <li><b>Open files.</b>Final assets reach markets editable, with naming conventions that hold.</li></ul></div>
    </div>
    <dl class="toolsets">
      <dt>AI</dt><dd>Claude, Claude Code, custom Claude skills and agents, voice AI agents, prompt design, AI-assisted content and design</dd>
      <dt>Delivery</dt><dd>Microsoft Office and Excel for trackers, budgets and status reports, Google Workspace, Notion, Slack, HubSpot, roll-out tracking and reporting</dd>
      <dt>Business systems</dt><dd>SAP, Workday, Infor</dd>
      <dt>Build and publish</dt><dd>GitHub and GitHub Pages, HTML and CSS, local-first apps</dd>
    </dl>
    <div class="sheet-title" style="padding-bottom:0"><h2>What people say.</h2><p>Recommendations from clients and colleagues, as written on LinkedIn. <span class="hand" style="font-size:1.5em;display:inline-block;transform:rotate(-2deg)">their words, not mine.</span></p></div>
    <div class="quotes">
      <blockquote><p>It was a pleasure to work with Luis. He understands needs of the customer quickly and proactively achieves the goals.</p><p>Very good project manager making even impossible projects possible.</p><footer>Jolanta Dziersan<span>Team Head Marketing Key Accounts Europe, adidas · Client, 2018</span></footer></blockquote>
      <blockquote><p>I really appreciated his ability to understand the requirements and co-think with his customer to come up with the best solution.</p><p>Great working with Luis over the past years. Apart from him being an excellent planner, I’ve experienced Luis as a service-focused person and good communicator, always a pleasure to work with him.</p><footer>Axel Havers<span>Then Senior Director, adidas Omnichannel Marketing Europe, now CEO, Caring Fieldmarketing · Client, 2018</span></footer></blockquote>
      <blockquote><p>In challenging situations and complex or different understanding in digital strategy as well as ecosystem, he released the tension and inspired with new approaches but also by inspiring colleagues and stakeholders.</p><p>He thrives in high-pressure and fast-paced situations, striving for positive results by applying his strategy and methodology abilities.</p><footer>Fathi Ben Sassi<span>Strategy Consultant, Digital Transformation · Colleague, 2020</span></footer></blockquote>
      <blockquote><p>I had the chance to work closely with Luis over the course of six months on multiple projects.</p><p>He is loyal, only happy if the client is and very reactive. His character is a win for every office. He will make friends in no time, tie the loose ends of your project together and warn you about road blocks way ahead.</p><footer>Peter Stephen Blass<span>Worked with Luis on the same team · Colleague, 2020</span></footer></blockquote>
    </div>
    <div class="contact">
      <figure class="polaroid c-pol"><img src="assets/img/luis-portrait.webp" width="600" height="750" alt="Luis Báez, arms crossed, in a navy sweater" loading="lazy"><figcaption class="hand">hi.</figcaption></figure>
      <h2>Let’s ship your next one.</h2>
      <a class="mail" href="mailto:lmbaezt@gmail.com">lmbaezt@gmail.com</a>
      <div class="links"><a href="https://linkedin.com/in/luismbt">linkedin.com/in/luismbt</a><span>Valencia, Spain</span></div>
      <p class="scope soft">Project and programme leadership, AI-enabled products, brand and product launch, film and picture-vehicle builds, multi-market roll-out, account leadership, content delivery.</p>
    </div>
    <div class="foot"><span>© <span data-year>2026</span> Luis Báez</span><span>Brands, campaigns, retail, film builds and products, run end to end.</span></div>
  </div>
</section>
</main>
<script src="assets/js/run.js"></script>
<script data-goatcounter="https://luimabt.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''

out = HEAD + HERO + NOW + BRANDS + PRODUCTS + DELIVERY + CAMPAIGNS + LAST
open('index.html', 'w', encoding='utf-8').write(out)
print('index.html', len(out))
