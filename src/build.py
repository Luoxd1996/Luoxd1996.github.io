"""Build the homepage: edit content.py, then run `python3 src/build.py` from the repo root.

Writes index.html at the repository root. Optionally pass a path to also write a copy
without the <html>/<head> wrapper (used for the Claude artifact preview link).
"""
import html
from pathlib import Path
from content import *  # noqa: F401,F403

ROOT = Path(__file__).resolve().parent.parent  # repository root
esc = html.escape
FONTS = "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap"


def authors(names, limit=10, head=5, tail=2):
    """Names may end in * (co-first) and/or ✉ (corresponding). Long lists keep the first `head`
    and last `tail` names plus anyone marked or ME, with … for the skipped stretches."""
    def parse(n):
        marks = ""
        while n and n[-1] in "*✉":
            marks, n = n[-1] + marks, n[:-1]
        return n, marks
    parsed = [parse(n) for n in names]
    keep = set(range(len(parsed)))
    if len(parsed) > limit:
        keep = set(range(head)) | set(range(len(parsed) - tail, len(parsed)))
        keep |= {i for i, (n, m) in enumerate(parsed) if m or n == ME}
    out, prev = [], -1
    for i, (n, marks) in enumerate(parsed):
        if i not in keep:
            continue
        if i != prev + 1:
            out.append("…")
        prev = i
        sup = "<sup>*</sup>" if "*" in marks else ""
        if "✉" in marks:
            sup += '<sup class="cm" title="Corresponding author">✉&#xFE0E;</sup>'
        txt = esc(n)
        out.append((f"<b>{txt}</b>" if n == ME else txt) + sup)
    return ", ".join(out)


def stars(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def thumb(p):
    if p["thumb"]:
        return f'<img class="thumb" src="assets/thumbs/{p["thumb"]}.jpg" alt="Main figure of the {esc(p["venue_short"])} {p["year"]} paper" loading="lazy">'
    return (f'<div class="thumb thumb-ph" role="img" aria-label="Figure placeholder">'
            f'<strong>{esc(p["venue_short"])}</strong><span>{p["year"]} · figure to add</span></div>')


CSS = """
/* Layout: sticky identity sidebar + content column; papers grouped under three research lines,
   each paired with its main figure. Palette from H&E stain: hematoxylin indigo is the accent,
   eosin pink marks highlights only. */
:root{
 --bg:#FAF9FC; --fg:#1D1A2B; --muted:#5F5974; --line:#E2DEEC;
 --hema:#3B3790; --hema-soft:#E8E6F6; --eosin:#B23A6B; --eosin-soft:#F9E5EE; --figure-bg:#FFFFFF;
 --font-body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
 --font-mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
 --bg:#13111A; --fg:#ECE9F4; --muted:#A49EB9; --line:#2C2839;
 --hema:#B1ABF6; --hema-soft:#26233F; --eosin:#F390B8; --eosin-soft:#3A1F2C; --figure-bg:#F3F2F6; color-scheme:dark}}
:root[data-theme="dark"]{
 --bg:#13111A; --fg:#ECE9F4; --muted:#A49EB9; --line:#2C2839;
 --hema:#B1ABF6; --hema-soft:#26233F; --eosin:#F390B8; --eosin-soft:#3A1F2C; --figure-bg:#F3F2F6; color-scheme:dark}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 var(--font-body);-webkit-font-smoothing:antialiased}
a{color:var(--hema);text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--hema) 30%,transparent)}
a:hover{border-bottom-color:currentColor}
:focus-visible{outline:2px solid var(--hema);outline-offset:2px;border-radius:2px}
sup{font-size:.7em;line-height:0}
.shell{display:grid;grid-template-columns:272px minmax(0,1fr);gap:56px;max-width:1160px;margin:0 auto;
 padding-left:max(24px,env(safe-area-inset-left,0px));padding-right:max(24px,env(safe-area-inset-right,0px))}
aside{position:sticky;top:env(safe-area-inset-top,0px);align-self:start;padding-block:40px 24px;display:flex;flex-direction:column;gap:16px}
.photo{width:116px;aspect-ratio:3/4;object-fit:cover;border-radius:12px;display:block}
aside h1{font-size:1.7rem;font-weight:600;line-height:1.15;letter-spacing:-.01em;margin:0}
.who{margin:6px 0 0;color:var(--muted);font-size:.92rem;line-height:1.5}
.kw{display:flex;flex-wrap:wrap;gap:6px}
.kw span{font:500 .72rem/1.5 var(--font-mono);color:var(--hema);background:var(--hema-soft);border-radius:4px;padding:2px 8px}
.side-links{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:4px;font-size:.92rem}
.side-links a{border:0}
.metrics{margin:0;display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:2px 22px}
.metrics dt{grid-row:2;font:400 .68rem/1.4 var(--font-mono);color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.metrics dd{grid-row:1;margin:0;font-weight:600;font-size:1.02rem;font-variant-numeric:tabular-nums}
.metrics-note{font:400 .68rem/1.4 var(--font-mono);color:var(--muted);margin:-10px 0 0}
.toc{list-style:none;margin:0;padding:16px 0 0;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:2px}
.toc a{display:block;border:0;color:var(--muted);font:500 .78rem/1.9 var(--font-mono);text-transform:uppercase;letter-spacing:.08em}
.toc a:hover,.toc a[aria-current]{color:var(--hema)}
main{padding-block:40px 40px;max-width:760px;min-width:0}
section{margin-bottom:48px}
h2{display:flex;align-items:center;gap:14px;font:500 .78rem/1 var(--font-mono);text-transform:uppercase;letter-spacing:.14em;color:var(--hema);margin:0 0 18px}
h2::after{content:"";flex:1;border-top:1px solid var(--line)}
.lede{font-size:1.1rem;line-height:1.55;margin:0 0 10px;max-width:64ch}
.about p:not(.lede){color:var(--muted);max-width:64ch;margin:0 0 10px}
.news{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.news li{display:grid;grid-template-columns:84px minmax(0,1fr);gap:16px;font-size:.95rem}
.news time{font:500 .78rem/1.9 var(--font-mono);color:var(--muted);white-space:nowrap}
details summary{cursor:pointer;font:500 .78rem/1 var(--font-mono);color:var(--hema);margin-top:12px;width:max-content;text-transform:uppercase;letter-spacing:.08em}
details[open] summary{margin-bottom:10px}
.theme{margin-bottom:36px}
.theme:last-of-type{margin-bottom:20px}
.theme-head{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin-bottom:4px}
.theme h3{font-size:1.22rem;font-weight:600;margin:0;letter-spacing:-.005em;text-wrap:balance}
.theme .span{font:500 .78rem/1 var(--font-mono);color:var(--muted)}
.theme-desc{color:var(--muted);margin:0 0 16px;font-size:.95rem;max-width:64ch}
.pubs{display:flex;flex-direction:column;gap:20px}
.pub{display:grid;grid-template-columns:min(232px,30%) minmax(0,1fr);gap:20px;align-items:start}
.thumb{width:100%;max-width:100%;height:auto;display:block;background:var(--figure-bg);border-radius:8px;border:1px solid var(--line);padding:8px}
.thumb-ph{aspect-ratio:16/10;background:var(--hema-soft);border-color:transparent;color:var(--hema);display:flex;flex-direction:column;justify-content:flex-end;padding:14px 16px;gap:2px}
.thumb-ph strong{font-size:1rem;font-weight:600;line-height:1.2}
.thumb-ph span{font:400 .7rem/1.3 var(--font-mono);opacity:.85}
.pub h4{font-size:1.02rem;font-weight:600;line-height:1.42;margin:0 0 4px;text-wrap:balance}
.authors{color:var(--muted);font-size:.88rem;margin:0}
.authors b{color:var(--fg);font-weight:600}
.cm{font-size:.62em}
.venue{margin:6px 0 0;font-size:.9rem}
.venue em{font-style:italic}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;margin-top:6px;font:400 .8rem/1.5 var(--font-mono);color:var(--muted)}
.badge{color:var(--eosin);background:var(--eosin-soft);border-radius:4px;padding:1px 8px;font-weight:500}
.meta a.badge{color:var(--eosin)}
.meta a.badge:hover{text-decoration:underline;text-underline-offset:2px}
.cites{color:var(--fg)}
.meta a{border:0;color:var(--hema)}
h2{flex-wrap:wrap;row-gap:8px}
.h2-note{text-transform:none;letter-spacing:0;font-weight:400;color:var(--muted)}
.repos{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.repos li{display:grid;grid-template-columns:110px minmax(0,1fr) 64px;gap:16px;padding:9px 0;border-bottom:1px solid var(--line);align-items:baseline}
.repos a{font:500 .9rem/1.4 var(--font-mono);border:0}
.repos p{margin:0;color:var(--muted);font-size:.9rem}
.repos .st{font:500 .82rem/1.4 var(--font-mono);text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.rows{display:flex;flex-direction:column;gap:10px}
.row{display:grid;grid-template-columns:128px minmax(0,1fr);gap:16px}
.row .yr{font:500 .78rem/1.9 var(--font-mono);color:var(--muted)}
.row .sub{display:block;color:var(--muted);font-size:.9rem}
h3.minor{font:500 .74rem/1 var(--font-mono);color:var(--muted);text-transform:uppercase;letter-spacing:.1em;margin:22px 0 10px}
h3.minor:first-of-type{margin-top:0}
.repos li:last-child{border-bottom:0}
main section:last-of-type{margin-bottom:20px}
footer{color:var(--muted);font:400 .78rem/1.6 var(--font-mono);padding-top:16px;border-top:1px solid var(--line)}
@media (max-width:980px){
 .shell{grid-template-columns:1fr;gap:0}
 aside{position:static;padding-block:28px 0}
 .toc{display:none}
 main{padding-top:24px}
}
@media (max-width:640px){
 .shell{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
 .pub{grid-template-columns:1fr;gap:12px}
 .meta{font-size:.7rem;gap:4px 8px}
 h2::after{order:1}
 .h2-note{order:2;flex-basis:100%}
 .badge{padding:1px 6px}
 .news li,.row{grid-template-columns:1fr;gap:0}
 .repos li{grid-template-columns:minmax(0,1fr) auto;gap:2px 12px}
 .repos p{grid-column:1/-1;grid-row:2}
 section{margin-bottom:40px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = """
<script>
(() => {
  const links = [...document.querySelectorAll('.toc a')];
  const map = new Map(links.map(a => [a.getAttribute('href').slice(1), a]));
  if (!('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(es => {
    es.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(a => a.removeAttribute('aria-current'));
      const a = map.get(e.target.id); if (a) a.setAttribute('aria-current', 'true');
    });
  }, { rootMargin: '-20% 0px -70% 0px' });
  document.querySelectorAll('main section[id]').forEach(s => io.observe(s));
})();
</script>
"""


def row(y, main, sub=""):
    sub_html = f'<span class="sub">{sub}</span>' if sub else ""
    return f'<div class="row"><span class="yr">{y}</span><div>{main}{sub_html}</div></div>'


def body():
    o = ['<div class="shell"><aside>']
    o.append(f'<img class="photo" src="{PROFILE["photo"]}" alt="Portrait of Xiangde Luo">')
    o.append(f'<div><h1>{PROFILE["name"]}</h1><p class="who">{PROFILE["role"]}<br>{PROFILE["org"]}</p></div>')
    # both sidebar lists run shortest to longest
    kws = PROFILE["keywords"]  # shown in the order listed in content.py
    o.append('<div class="kw">' + "".join(f"<span>{k}</span>" for k in kws) + "</div>")
    o.append('<ul class="side-links">' + "".join(f'<li><a href="{u}">{l}</a></li>'
                                                 for l, u in sorted(LINKS, key=lambda x: len(x[0]))) + "</ul>")
    o.append('<dl class="metrics">' + "".join(f"<dd>{v}</dd><dt>{k}</dt>" for v, k in METRICS) + "</dl>")
    o.append(f'<p class="metrics-note">{METRICS_NOTE}</p>')
    toc = [("about", "About"), ("news", "News"), ("research", "Research"), ("cv", "Experience"),
           ("service", "Service"), ("code", "Open source")]
    o.append('<ul class="toc">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ul>")
    o.append("</aside><main>")

    o.append(f'<section id="about" class="about"><h2>About</h2><p class="lede">{BIO[0]}</p>'
             + "".join(f"<p>{b}</p>" for b in BIO[1:]) + "</section>")

    o.append('<section id="news"><h2>News</h2><ul class="news">')
    o += [f'<li><time datetime="{d}">{t}</time><span>{h}</span></li>' for d, t, h in NEWS[:NEWS_RECENT]]
    o.append('</ul><details><summary>Earlier news</summary><ul class="news">')
    o += [f'<li><time datetime="{d}">{t}</time><span>{h}</span></li>' for d, t, h in NEWS[NEWS_RECENT:]]
    o.append("</ul></details></section>")

    o.append('<section id="research"><h2>Research &amp; selected papers'
             '<span class="h2-note">(* co-first · ✉&#xFE0E; corresponding · full list on '
             f'<a href="{LINK_URL["Google Scholar"]}">Google Scholar</a>)</span></h2>')
    for key, (name, span, desc) in THEMES.items():
        o.append(f'<div class="theme"><div class="theme-head"><h3>{name}</h3><span class="span">{span}</span></div>'
                 f'<p class="theme-desc">{desc}</p><div class="pubs">')
        for p in [p for p in PUBS if p["theme"] == key]:
            extra = ""
            if p["badge"] and p["badge_url"]:
                extra += f'<a class="badge" href="{p["badge_url"]}">{esc(p["badge"])}</a>'
            elif p["badge"]:
                extra += f'<span class="badge">{esc(p["badge"])}</span>'
            cites = f' · <span class="cites">{p["cites"]} citations</span>' if p["cites"] else ""
            plinks = "".join(f'<a href="{u}">{esc(l)}</a>' for l, u in p["links"])
            o.append(f'<article class="pub">{thumb(p)}<div><h4>{esc(p["title"])}</h4>'
                     f'<p class="authors">{authors(p["authors"])}</p>'
                     f'<p class="venue"><em>{esc(p["venue"])}</em>, {p["year"]}{cites}</p>'
                     f'<div class="meta">{extra}{plinks}</div></div></article>')
        o.append("</div></div>")
    o.append("</section>")


    o.append('<section id="cv"><h2>Experience &amp; education</h2><h3 class="minor">Research appointments</h3><div class="rows">')
    o += [row(y, f"{r}, {org}", x) for y, r, org, x in EXPERIENCE]
    o.append('</div><h3 class="minor">Education</h3><div class="rows">')
    o += [row(y, f"{r}, {org}", x) for y, r, org, x in EDUCATION]
    o.append('</div><h3 class="minor">Honors</h3><div class="rows">')
    o += [row(k, v) for k, v in HONORS]
    o.append("</div></section>")

    o.append('<section id="service"><h2>Service</h2><div class="rows">')
    o += [row(k, v) for k, v in SERVICE]
    o.append("</div></section>")

    o.append('<section id="code"><h2>Open source</h2><ul class="repos">')
    o += [f'<li><a href="{u}">{n}</a><p>{d}</p><span class="st">★ {stars(s)}</span></li>' for n, u, s, d in REPOS]
    o.append("</ul></section>")

    o.append(f'<footer>{PROFILE["email"]} · {PROFILE["email2"]} · Palo Alto, CA · updated {UPDATED}</footer>')
    o.append("</main></div>" + JS)
    return "\n".join(o)


def full_doc():
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Xiangde Luo</title>
<meta name="description" content="Xiangde Luo, postdoctoral scholar at Stanford working on computational pathology, spatial omics and AI for precision oncology.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<style>{CSS}</style>
</head>
<body>
{body()}
</body>
</html>
"""


def artifact_page():
    return ('<title>Xiangde Luo Homepage Drafts</title>\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<link rel="stylesheet" href="{FONTS}">\n<style>{CSS}</style>\n{body()}\n')


if __name__ == "__main__":
    import sys
    (ROOT / "index.html").write_text(full_doc(), encoding="utf-8")
    print("wrote", ROOT / "index.html")
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(artifact_page(), encoding="utf-8")
        print("wrote", sys.argv[1])
