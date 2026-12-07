"""Generates the SVG visuals for the profile README.

Run: python3 build/build.py   (needs fonttools, brotli; icon data in /tmp/assets)
Fonts are subset and embedded so the images render the same everywhere GitHub shows them.
"""
import base64, io, json, os, re
from xml.sax.saxutils import escape
from fontTools import subset
from fontTools.ttLib import TTFont

ASSETS = '/tmp/assets'
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
os.makedirs(OUT, exist_ok=True)
ICONS = json.load(open(f'{ASSETS}/icons.json'))

FONT_FILES = {
    ('Bricolage', '700'): f'{ASSETS}/node_modules/@fontsource/bricolage-grotesque/files/bricolage-grotesque-latin-700-normal.woff2',
    ('Bricolage', '500'): f'{ASSETS}/node_modules/@fontsource/bricolage-grotesque/files/bricolage-grotesque-latin-500-normal.woff2',
    ('Mono', '500'): f'{ASSETS}/node_modules/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2',
}
FAMILY_NAME = {'Bricolage': 'Bricolage Grotesque', 'Mono': 'JetBrains Mono'}

THEMES = {
    'dark': dict(bg='#0b1020', panel='#121936', line='#2a3568', text='#e8ebf7', muted='#97a3d2', ok='#3ddc97',
                 run='#ffb347', accent='#93a1ff', dots='#18204a'),
    'light': dict(bg='#f5f7fd', panel='#ffffff', line='#cdd5ee', text='#10162f', muted='#505c8c', ok='#0f8f5c',
                  run='#b86e00', accent='#3f51d1', dots='#dfe4f5'),
}


def font_css(chars):
    chars = ''.join(sorted(set(chars + ' ')))
    css = []
    for (fam, w), path in FONT_FILES.items():
        opts = subset.Options()
        opts.flavor = 'woff2'
        opts.layout_features = ['kern', 'liga']
        f = TTFont(path)
        s = subset.Subsetter(opts)
        s.populate(text=chars)
        s.subset(f)
        b = io.BytesIO()
        f.flavor = 'woff2'
        f.save(b)
        css.append(
            f'@font-face{{font-family:"{FAMILY_NAME[fam]}";font-weight:{w};'
            f'src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format("woff2")}}')
    return ''.join(css)


def lum(hexc):
    h = hexc.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def mix(hexc, other, t):
    a = hexc.lstrip('#'); b = other.lstrip('#')
    out = ''
    for i in (0, 2, 4):
        x = int(a[i:i + 2], 16); y = int(b[i:i + 2], 16)
        out += f'{round(x + (y - x) * t):02x}'
    return '#' + out


def icon_color(slug, th, name):
    hexc = '#' + ICONS[slug]['hex']
    t = THEMES[name]
    if lum(hexc) < (0.27 if name == 'dark' else 0.2):
        return t['text']
    if name == 'light' and lum(hexc) > 0.55:
        return mix(hexc, '#000000', 0.38)
    return hexc


H = 'font-family:"Bricolage Grotesque",system-ui,sans-serif'
M = 'font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace'


def svg_wrap(w, h, body, name, extra_css='', title='', desc=''):
    t = THEMES[name]
    text_chars = ''.join(re.findall(r'>([^<>]+)<', body)) + title + desc
    text_chars = re.sub(r'&amp;', '&', text_chars)
    css = font_css(text_chars)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>'
            f'<style>{css}{extra_css}</style>{body}</svg>')


def dot_pattern(t, pid='d'):
    return (f'<pattern id="{pid}" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.2" fill="{t["dots"]}"/></pattern>')


# ------------------------------------------------------------------ banner
def banner(name):
    t = THEMES[name]
    W, Hh = 1000, 410
    xs = [140, 380, 620, 860]
    stages = [
        ('2021', 'Accountant', 'ledgers, VAT, audits'),
        ('2022', 'Software Engineer II', '10+ client systems shipped'),
        ('2025', 'CTO, Unda Bet', '17,000 users, 4 developers'),
        ('now', 'DevOps and cloud', 'AWS, Terraform, Kubernetes'),
    ]
    y = 292
    css = f'''
    .h{{{H};font-weight:700}} .b{{{H};font-weight:500}} .m{{{M};font-weight:500}}
    .step{{opacity:1}} .ring{{transform-box:fill-box;transform-origin:center}}
    .type{{transform-box:fill-box;transform-origin:left center}}
    @media (prefers-reduced-motion:no-preference){{
      .step{{opacity:0;animation:pop .45s ease-out forwards}}
      .s1{{animation-delay:.5s}} .s2{{animation-delay:1.1s}} .s3{{animation-delay:1.7s}} .s4{{animation-delay:2.3s}}
      @keyframes pop{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
      .ring{{animation:pulse 2.2s ease-out 2.6s infinite}}
      @keyframes pulse{{0%{{transform:scale(1);opacity:.7}}100%{{transform:scale(1.9);opacity:0}}}}
      .type{{animation:type 1.4s steps(30,end) .2s both}}
      @keyframes type{{from{{transform:scaleX(1)}}to{{transform:scaleX(0)}}}}
      .dotp{{animation:blink 1.6s ease-in-out infinite}}
      @keyframes blink{{50%{{opacity:.35}}}}
    }}'''
    b = f'<defs>{dot_pattern(t)}</defs>'
    b += f'<rect width="{W}" height="{Hh}" rx="18" fill="{t["bg"]}"/><rect width="{W}" height="{Hh}" rx="18" fill="url(#d)"/>'
    b += f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{Hh-1.5}" rx="17.5" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>'
    # name block
    b += f'<text x="56" y="116" class="h" font-size="68" fill="{t["text"]}" letter-spacing="-1.2">Hensley Omondi</text>'
    b += f'<text x="58" y="162" class="b" font-size="29" fill="{t["accent"]}">DevOps and cloud engineer</text>'
    b += f'<text x="58" y="202" class="m" font-size="16" fill="{t["muted"]}">// systems that handle real money</text>'
    b += f'<rect class="type" x="56" y="184" width="330" height="26" fill="{t["bg"]}"/>'
    # status pill
    b += f'<rect x="640" y="48" width="308" height="38" rx="19" fill="{t["panel"]}" stroke="{t["ok"]}" stroke-width="1.5"/>'
    b += f'<circle class="dotp" cx="664" cy="67" r="5.5" fill="{t["ok"]}"/>'
    b += f'<text x="680" y="72" class="m" font-size="14" fill="{t["text"]}">open to DevOps roles, Toronto</text>'
    # pipeline
    b += f'<text x="56" y="252" class="m" font-size="13" fill="{t["muted"]}">career pipeline</text>'
    for i in range(3):
        b += f'<line x1="{xs[i]+22}" y1="{y}" x2="{xs[i+1]-22}" y2="{y}" stroke="{t["ok"]}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<line x1="{xs[2]+22}" y1="{y}" x2="{xs[3]-22}" y2="{y}" stroke="{t["run"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 9"/>'
    for i, (yr, role, det) in enumerate(stages):
        x = xs[i]
        cls = f'step s{i+1}'
        b += f'<g class="{cls}">'
        if i < 3:
            b += (f'<circle cx="{x}" cy="{y}" r="20" fill="{t["ok"]}"/>'
                  f'<path d="M{x-8} {y} l5.5 5.5 l10.5 -11" fill="none" stroke="{t["bg"]}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            b += (f'<circle class="ring" cx="{x}" cy="{y}" r="20" fill="none" stroke="{t["run"]}" stroke-width="3"/>'
                  f'<circle cx="{x}" cy="{y}" r="20" fill="{t["panel"]}" stroke="{t["run"]}" stroke-width="3"/>'
                  f'<circle cx="{x}" cy="{y}" r="6.5" fill="{t["run"]}"/>')
        b += f'<text x="{x}" y="{y+46}" text-anchor="middle" class="m" font-size="13" fill="{t["muted"]}">{escape(yr)}</text>'
        b += f'<text x="{x}" y="{y+68}" text-anchor="middle" class="h" font-size="18" fill="{t["text"]}">{escape(role)}</text>'
        b += f'<text x="{x}" y="{y+89}" text-anchor="middle" class="b" font-size="14" fill="{t["muted"]}">{escape(det)}</text>'
        b += '</g>'
    return svg_wrap(W, Hh, b, name, css, 'Hensley Omondi, DevOps and cloud engineer',
                    'A career pipeline: accountant in 2021, software engineer in 2022, CTO of Unda Bet in 2025, and now DevOps and cloud.')


# ------------------------------------------------------------------ figures
def figures(name):
    t = THEMES[name]
    W, Hh = 1000, 176
    data = [('17,000', 'users served'), ('40 to 50', 'bets per day'), ('4', 'developers I lead'),
            ('6', 'CI pipeline jobs'), ('49', 'database models'), ('18', 'migrations')]
    css = f'.h{{{H};font-weight:700}} .b{{{H};font-weight:500}} .m{{{M};font-weight:500}}'
    b = f'<text x="8" y="22" class="m" font-size="14" fill="{t["muted"]}">undabet.co.ke in production</text>'
    b += f'<circle cx="{W-150}" cy="17" r="5" fill="{t["ok"]}"/><text x="{W-138}" y="22" class="m" font-size="14" fill="{t["muted"]}">live</text>'
    tw, gap = 152, 12
    for i, (n, lab) in enumerate(data):
        x = 14 + i * (tw + gap)
        b += f'<rect x="{x}" y="42" width="{tw}" height="118" rx="14" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
        b += f'<rect x="{x+16}" y="42" width="34" height="4" rx="2" fill="{t["accent"]}"/>'
        size = 36 if len(n) < 7 else 30
        b += f'<text x="{x+16}" y="105" class="h" font-size="{size}" fill="{t["text"]}" letter-spacing="-0.5">{n}</text>'
        b += f'<text x="{x+16}" y="134" class="b" font-size="15" fill="{t["muted"]}">{lab}</text>'
    return svg_wrap(W, Hh, b, name, css, 'Unda Bet in numbers',
                    '17,000 users served, 40 to 50 bets per day, 4 developers led, 6 CI pipeline jobs, 49 database models, 18 migrations.')


# ------------------------------------------------------------------ icons
def icon_g(slug, x, y, size, color):
    s = size / 24
    return f'<g transform="translate({x},{y}) scale({s})"><path d="{ICONS[slug]["path"]}" fill="{color}"/></g>'


def special_icon(kind, x, y, size, name):
    t = THEMES[name]
    if kind == 'aws':
        c = '#ff9900' if name == 'dark' else '#c26f00'
        return (f'<text x="{x+size/2}" y="{y+size*0.62}" text-anchor="middle" class="h" font-size="{size*0.78}" fill="{t["text"]}" letter-spacing="-0.5">aws</text>'
                f'<path d="M{x+3} {y+size*0.84} Q{x+size/2} {y+size*1.12} {x+size-3} {y+size*0.84}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>')
    if kind == 'playwright':
        c = '#2ead33' if name == 'dark' else '#1d7a22'
        return f'<text x="{x+size/2}" y="{y+size*0.72}" text-anchor="middle" class="m" font-size="{size*0.62}" fill="{c}">PW</text>'


# ------------------------------------------------------------------ stack wall
LANES = [
    ('Build', 'languages, frameworks', False,
     [('typescript', 'TypeScript'), ('python', 'Python'), ('nodedotjs', 'Node.js'), ('react', 'React'), ('nextdotjs', 'Next.js'),
      ('expo', 'Expo'), ('tailwindcss', 'Tailwind'), ('django', 'Django'), ('fastapi', 'FastAPI'), ('fastify', 'Fastify'), ('vite', 'Vite')]),
    ('Data', 'stores and queues', False,
     [('postgresql', 'PostgreSQL'), ('redis', 'Redis'), ('mongodb', 'MongoDB'), ('prisma', 'Prisma'), ('supabase', 'Supabase'), ('firebase', 'Firebase')]),
    ('Test', 'before it ships', False,
     [('@playwright', 'Playwright'), ('jest', 'Jest'), ('vitest', 'Vitest')]),
    ('Ship and run', 'delivery and hosting', False,
     [('githubactions', 'Actions'), ('docker', 'Docker'), ('vercel', 'Vercel'), ('digitalocean', 'DigitalOcean'), ('render', 'Render'),
      ('linux', 'Linux'), ('git', 'Git'), ('turborepo', 'Turborepo'), ('pnpm', 'pnpm')]),
    ('Learning now', 'in progress', True,
     [('@aws', 'AWS'), ('terraform', 'Terraform'), ('kubernetes', 'Kubernetes')]),
]


def stack(name):
    t = THEMES[name]
    W = 1000
    lx, tw, th, gap, per = 28, 92, 74, 8, 8
    x0 = 192
    css = f'.h{{{H};font-weight:700}} .b{{{H};font-weight:500}} .m{{{M};font-weight:500}}'
    b = ''
    y = 10
    for lane, sub, learning, items in LANES:
        rows = [items[i:i + per] for i in range(0, len(items), per)]
        lane_h = len(rows) * (th + gap) - gap
        col = t['run'] if learning else t['text']
        b += f'<text x="{lx}" y="{y+22}" class="h" font-size="20" fill="{col}">{escape(lane)}</text>'
        b += f'<text x="{lx}" y="{y+42}" class="m" font-size="12" fill="{t["muted"]}">{escape(sub)}</text>'
        for ri, row in enumerate(rows):
            for ci, (slug, label) in enumerate(row):
                x = x0 + ci * (tw + gap)
                ty = y + ri * (th + gap)
                dash = ' stroke-dasharray="5 4"' if learning else ''
                stroke = t['run'] if learning else t['line']
                b += f'<rect x="{x}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{t["panel"]}" stroke="{stroke}" stroke-width="1.5"{dash}/>'
                ix, iy, isz = x + tw / 2 - 15, ty + 11, 30
                if slug.startswith('@'):
                    b += special_icon(slug[1:], ix, iy, isz, name)
                else:
                    b += icon_g(slug, ix, iy, isz, icon_color(slug, t, name))
                b += f'<text x="{x+tw/2}" y="{ty+60}" text-anchor="middle" class="b" font-size="13" fill="{t["text"]}">{escape(label)}</text>'
        y += lane_h + 26
    Hh = y - 16
    return svg_wrap(W, Hh, b, name, css, 'Technology stack',
                    'Build: TypeScript, Python, Node.js, React, Next.js, Expo, Tailwind, Django, FastAPI, Fastify, Vite. '
                    'Data: PostgreSQL, Redis, MongoDB, Prisma, Supabase, Firebase. Test: Playwright, Jest, Vitest. '
                    'Ship and run: GitHub Actions, Docker, Vercel, DigitalOcean, Render, Linux, Git, Turborepo, pnpm. '
                    'Learning now: AWS, Terraform, Kubernetes.')


# ------------------------------------------------------------------ project cards
CARDS = [
    ('unda-bet', 'Unda Bet', 'lead engineer and CTO', ['Sportsbook and casino platform for the', 'regulated Kenyan market. Wallet ledger,', 'M-Pesa payments and bet settlement.'],
     ['nextdotjs', 'fastify', 'prisma', 'postgresql', 'redis', 'githubactions'], 'undabet.co.ke'),
    ('sherehe', 'Sherehe SafeRide', 'built solo', ['Sends a vetted driver to drive patrons home', 'in their own car. Live trip tracking and an', 'immutable four-way payment split.'],
     ['django', 'nextdotjs', 'postgresql', 'redis', 'render', 'vercel'], 'live demo'),
    ('maczenfit', 'MaczenFit', 'client project at Granular IT', ['Online store for athletic wear with', 'webhook-confirmed payments (M-Pesa, card,', 'cash on delivery) and an admin dashboard.'],
     ['react', 'vite', 'tailwindcss', 'fastapi', 'mongodb', 'vercel'], 'maczenfit.vercel.app'),
    ('nafuu', 'Nafuu by M&T Health', 'client project at Granular IT', ['Patients book appointments, get prescriptions', 'and pay online, so they skip the hospital', 'queue. About 40 tables with row-level security.'],
     ['react', 'typescript', 'vite', 'supabase', 'vercel', 'vitest'], 'nafuu.lebbar.online'),
]


def card(cid, title, role, lines, logos, url, name):
    t = THEMES[name]
    W, Hh = 488, 236
    css = f'.h{{{H};font-weight:700}} .b{{{H};font-weight:500}} .m{{{M};font-weight:500}}'
    b = f'<rect x="1.5" y="1.5" width="{W-3}" height="{Hh-3}" rx="16" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
    b += f'<text x="26" y="40" class="m" font-size="12.5" fill="{t["ok"]}">{escape(role)}</text>'
    b += f'<text x="26" y="76" class="h" font-size="27" fill="{t["text"]}" letter-spacing="-0.4">{escape(title)}</text>'
    for i, ln in enumerate(lines):
        b += f'<text x="26" y="{108+i*22}" class="b" font-size="14.5" fill="{t["muted"]}">{escape(ln)}</text>'
    b += f'<line x1="26" y1="184" x2="{W-26}" y2="184" stroke="{t["line"]}" stroke-width="1.2"/>'
    for i, slug in enumerate(logos):
        b += icon_g(slug, 26 + i * 38, 198, 24, icon_color(slug, t, name))
    b += f'<text x="{W-26}" y="216" text-anchor="end" class="m" font-size="12.5" fill="{t["accent"]}">{escape(url)}</text>'
    return svg_wrap(W, Hh, b, name, css, title, ' '.join(lines))


def write(fn, s):
    open(os.path.join(OUT, fn), 'w').write(s)
    print(fn, len(s) // 1024, 'KB')


for n in THEMES:
    write(f'banner-{n}.svg', banner(n))
    write(f'figures-{n}.svg', figures(n))
    write(f'stack-{n}.svg', stack(n))
    for c in CARDS:
        write(f'card-{c[0]}-{n}.svg', card(*c, n))
