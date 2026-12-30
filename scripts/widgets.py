"""Draws the profile widgets from this account's public commits.

Runs daily from .github/workflows/widgets.yml, standard library only.
If GitHub's API fails, it stops before writing, so the last good images stay.
"""
import collections, datetime as dt, json, os, pathlib, random, sys, urllib.request

USER = 'Shiro-yaksha20'
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
NAMES = {'Billing-Management-System': 'Billing', 'system-cleaner': 'SystemCleaner', 'It-Asset-Tracking-System': 'Asset tracking',
         'Asset-Label-Generator': 'Label generator', f'{USER}.github.io': 'Portfolio'}
HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / 'assets'
L = json.loads((HERE / 'lettering.json').read_text(encoding='utf-8'))
DARK, PALE = '#2B2438', '#E4DDF0'


def api(path):
    head = {'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-widgets'}
    if os.environ.get('GITHUB_TOKEN'):
        head['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    out, page = [], 1
    while True:
        url = f'https://api.github.com/{path}{"&" if "?" in path else "?"}per_page=100&page={page}'
        with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30) as r:
            got = json.load(r)
        out += got
        if len(got) < 100:
            return out
        page += 1


def commits():
    if len(sys.argv) > 1:
        raw = json.loads(pathlib.Path(sys.argv[1]).read_text())
    else:
        repos = [r['name'] for r in api(f'users/{USER}/repos?type=owner')
                 if not r['fork'] and not r['private'] and r['size'] and r['name'].lower() != USER.lower()]
        raw = {r: api(f'repos/{USER}/{r}/commits') for r in repos}
    names = {k.lower(): v for k, v in NAMES.items()}
    out = {}
    for repo, items in raw.items():
        mine = sorted(dt.datetime.fromisoformat(c['commit']['author']['date'].replace('Z', '+00:00')).astimezone(IST)
                      for c in items if ((c['author'] or {}).get('login') or '').lower() == USER.lower())
        if mine:
            out[names.get(repo.lower(), repo)] = mine
    return out


def text(s, x, y, size, fill, font='zen', anchor=0, extra=''):
    k, w, d = size / 1000, 0, []
    for ch in s:
        adv, path = L[font].get(ch, L[font]['?'])
        if path:
            d.append(f'<path transform="translate({w})" d="{path}"/>')
        w += adv
    return f'<g fill="{fill}" transform="translate({x - w * k * anchor:.1f} {y:.1f}) scale({k:g})"{extra}>{"".join(d)}</g>'


def width(s, size, font='zen'):
    return sum(L[font].get(c, L[font]['?'])[0] for c in s) * size / 1000


def wrap(s, w, size, font='zen'):
    lines = ['']
    for word in s.split():
        t = (lines[-1] + ' ' + word).strip()
        if width(t, size, font) <= w:
            lines[-1] = t
        else:
            lines.append(word)
    return lines


def para(s, x, y, w, size, fill, font='zen', lead=1.4):
    return ''.join(text(l, x, y + i * size * lead, size, fill, font) for i, l in enumerate(wrap(s, w, size, font)))


def kanji(c, x, y, size, fill):
    return f'<path fill="{fill}" transform="translate({x} {y}) scale({size / 1000:g})" d="{L["kanji"][c][1]}"/>'


def save(name, w, h, title, body, css=''):
    style = f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>' if css else ''
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>{style}{body}</svg>\n', encoding='utf-8')


def is_night(t):
    return t.hour >= 22 or t.hour < 5


def night(data):
    """Every commit by hour, noon to noon, so the night sits in the middle."""
    every = [t for ts in data.values() for t in ts]
    late = sum(map(is_night, every))
    count = collections.Counter(t.hour for t in every)
    W, H, x0, base = 417, 500, 28, 440
    bg, bright, dim, soft = '#3A3150', '#E4DDF0', '#7C69A3', '#CBC0DC'
    step = (W - 2 * x0) / 24
    unit = min(13, 168 / max(count.values()))
    b = f'<rect width="{W}" height="{H}" fill="{bg}"/>' + kanji('夜', 18, 172, 170, bright)
    b += text('night', 206, 164, 44, bright, 'mincho')
    b += para(f'{late} of my {len(every)} public commits landed between 10pm and 5am, Chennai time.', x0, 220, W - 2 * x0, 19, bright)
    for i in range(24):
        h = (i + 12) % 24
        lit = h >= 22 or h < 5
        x = x0 + i * step
        b += f'<rect x="{x + 1.5:.1f}" y="{base}" width="{step - 3:.1f}" height="1.5" fill="{bright if lit else dim}"/>'
        for k in range(count[h]):
            b += f'<rect class="c" style="animation-delay:{i * .05 + k * .03:.2f}s" x="{x + 1.5:.1f}" y="{base - (k + 1) * unit:.1f}" width="{step - 3:.1f}" height="{unit * .68:.1f}" fill="{bright if lit else dim}"/>'
    for i, s, a in ((0, 'noon', 0), (6, '6pm', .5), (12, 'midnight', .5), (18, '6am', .5), (24, 'noon', 1)):
        b += text(s, x0 + i * step, base + 26, 15, soft, anchor=a)
    save('night.svg', W, H, f'Night: {late} of {len(every)} public commits landed between 10pm and 5am, Chennai time', b,
         '.c{animation:in .5s both ease-out}@keyframes in{from{opacity:0;transform:translateY(-14px)}}')


def fork(data):
    """Each public project leaves the main line on the day of its first commit."""
    W, H, x0, base = 417, 500, 28, 440
    ink, line, soft = DARK, '#6B5594', '#574D69'
    lanes = sorted(data.items(), key=lambda kv: kv[1][0])[-6:]
    start, now = lanes[0][1][0], dt.datetime.now(IST)
    t0 = start - (now - start) * .04
    x = lambda t: x0 + (t - t0) / (now - t0) * (W - 2 * x0 - 6)
    n, gap = len(lanes), 156 / max(1, len(lanes))
    b = f'<rect width="{W}" height="{H}" fill="{PALE}"/>' + kanji('叉', 18, 172, 170, ink)
    b += text('fork', 206, 164, 44, ink, 'mincho')
    b += para(f'{len(data)} projects, each branching off the day I started it.', x0, 220, W - 2 * x0, 19, ink)
    b += f'<path class="l" pathLength="1" d="M{x0} {base}H{W - x0}" stroke="{ink}" stroke-width="2.5" fill="none"/>'
    for i, (name, ts) in enumerate(lanes):
        y = base - (n - i) * gap
        a, z = x(ts[0]), x(ts[-1])
        lead = min(26, a - x0)
        b += f'<path class="l" style="animation-delay:{.3 + i * .25:.2f}s" pathLength="1" d="M{a - lead:.1f} {base}C{a - lead * .3:.1f} {base} {a - lead:.1f} {y:.1f} {a:.1f} {y:.1f}H{max(z, a + 1):.1f}" stroke="{line}" stroke-width="2" fill="none"/>'
        for t in {round(x(t) / 3): t for t in ts}.values():
            b += f'<circle class="d" style="animation-delay:{.9 + i * .25:.2f}s" cx="{x(t):.1f}" cy="{y:.1f}" r="4" fill="{line}" stroke="{PALE}" stroke-width="1.5"/>'
        w = width(name, 15)
        if z + 12 + w <= W - x0:
            b += text(name, z + 12, y + 5, 15, ink)
        elif a - lead - 8 - w >= x0:
            b += text(name, a - lead - 8, y + 5, 15, ink, anchor=1)
        else:
            b += text(name, a + 4, y - 10, 15, ink)
    b += text(start.strftime('%b %Y'), x0, base + 26, 15, soft) + text('now', W - x0, base + 26, 15, soft, anchor=1)
    save('fork.svg', W, H, f'Fork: {len(data)} projects, ' + ', '.join(k for k, _ in lanes), b,
         '.l{stroke-dasharray:1;animation:draw 1s both ease-out}.d{animation:show .4s both}@keyframes draw{from{stroke-dashoffset:1}}@keyframes show{from{opacity:0}}')


# Project cards. Each picture is what that project actually makes.
def card(slug, title, what, stack, picture, css=''):
    for mode, bg, ink, soft, a, c in (('light', '#F1EDF8', DARK, '#574D69', '#6B5594', '#C9BDDD'), ('dark', '#2F2740', '#F4F0FA', '#CBC0DC', '#BBA8DB', '#594B75')):
        b = f'<rect width="417" height="320" fill="{bg}"/>' + picture(a, c, ink, bg)
        b += text(title, 28, 216, 23, ink, 'zenb') + para(what, 28, 245, 361, 16.5, ink) + text(stack, 28, 296, 15, soft)
        save(f'{slug}-{mode}.svg', 417, 320, f'{title}. {what}', b, css)


def pic_billing(a, c, ink, bg):
    return ''.join(f'<rect class="t" style="animation-delay:{i % 72 * .01:.2f}s" x="{28 + i % 72 * 5.03:.1f}" y="{40 + i // 72 * 17}" width="3.3" height="12" fill="{a}"/>' for i in range(432)) + text('432 tests, one mark each', 28, 166, 15, ink)


def pic_tracking(a, c, ink, bg):
    b = ''
    for i in range(7):
        y = 34 + i * 19
        b += f'<rect x="28" y="{y}" width="58" height="13" fill="{a}"/><path class="l" style="animation-delay:{i * .1:.1f}s" pathLength="1" d="M86 {y + 6.5}C170 {y + 6.5} 160 {58 + i * 11} 250 {58 + i * 11}" stroke="{a}" stroke-width="1.6" fill="none"/>'
    b += ''.join(f'<rect x="{250 + q * 35}" y="{52.5 + r * 11}" width="33" height="9" fill="{a if q == 0 else c}"/>' for r in range(7) for q in range(4))
    return b


def pic_label(a, c, ink, bg):
    m, s = L['qr'], 104 / len(L['qr'])
    q = ''.join(f'<rect x="{267 + x * s:.2f}" y="{40 + y * s:.2f}" width="{s + .05:.2f}" height="{s + .05:.2f}"/>' for y, r in enumerate(m) for x, v in enumerate(r) if v == '1')
    return (f'<rect x="28" y="26" width="361" height="132" fill="#FFFFFF" stroke="{c}"/>' + text('LT001', 46, 86, 50, DARK, 'zenb') + text('Scan for the code', 46, 118, 16.5, DARK)
            + text('Example label', 46, 141, 15, '#574D69') + f'<g fill="{DARK}" shape-rendering="crispEdges">{q}</g>')


def pic_cleaner(a, c, ink, bg):
    b, r = '', random.Random(20)
    for i in range(24 * 8):
        x, y = 28 + i % 24 * 15.1, 30 + i // 24 * 15.6
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="12.6" height="12.6" fill="none" stroke="{c}"/>'
        v = r.random()
        if v < .34:
            b += f'<rect x="{x:.1f}" y="{y:.1f}" width="12.6" height="12.6" fill="{a}"/>'
        elif v < .68:
            b += f'<rect class="j" style="animation-delay:{i % 24 * .09:.2f}s" x="{x:.1f}" y="{y:.1f}" width="12.6" height="12.6" fill="{a}" opacity="0"/>'
    return b


def main():
    data = commits()
    if not data:
        sys.exit('No commits returned, keeping the current images')
    OUT.mkdir(exist_ok=True)
    night(data)
    fork({k: v for k, v in data.items() if k in NAMES.values()})
    cards()


def cards():
    fade = '@keyframes show{from{opacity:0}}'
    card('billing', 'Billing Management System', 'GST bills, PDF receipts and WhatsApp delivery, in use at a salon.', 'Python, PyQt6, SQLAlchemy', pic_billing, '.t{animation:show .4s both}' + fade)
    card('labels', 'Asset Label Generator', 'A spreadsheet in, printable QR labels out. Nothing leaves the browser.', 'JavaScript', pic_label)
    card('tracking', 'IT Asset Tracking System', 'Seven Google Forms feed one sheet, with full change history.', 'Google Apps Script', pic_tracking, '.l{stroke-dasharray:1;animation:draw 1s both ease-out}@keyframes draw{from{stroke-dashoffset:1}}')
    card('cleaner', 'SystemCleaner', 'Clears disk space on Windows and finds what uninstallers leave.', 'C#, .NET 10, WPF', pic_cleaner, '.j{animation:gone 1.2s .8s both ease-in}@keyframes gone{from{opacity:.55}to{opacity:0}}')


if __name__ == '__main__':
    main()
