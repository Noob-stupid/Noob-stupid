# -*- coding: utf-8 -*-
"""融合版素材：anuraghazra 的骨架 + jonathangin 的徽章，卡片全部自绘（buefy 配色）"""
import json, os, sys, urllib.request, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = '-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
MONO = 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace'

T = {
 "light": dict(bg="#ffffff", fg="#24292f", sub="#57606a", line="#e1e4e8", title="#2f80ed",
               icon="#4c71f2", cardbg="#ffffff", chip="#f6f8fa", bgb="#f0f6ff", bgb2="#e6f0ff"),
 "dark":  dict(bg="#0d1117", fg="#e6edf3", sub="#8b949e", line="#30363d", title="#58a6ff",
               icon="#58a6ff", cardbg="#0d1117", chip="#161b22", bgb="#0f1a2b", bgb2="#132032"),
}

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def fmt(n): return "{:,}".format(int(n))

# ---------- banner ----------
def banner(theme=None):
    # 透明底：文字用中调色，深浅两种 GitHub 主题都不违和
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="172" viewBox="0 0 880 172" role="img" aria-label="Hello, I'm Noob-stupid">
<defs><linearGradient id="tx" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0%" stop-color="#2b5f6b"/><stop offset="55%" stop-color="#4c948c"/><stop offset="100%" stop-color="#7cc7b4"/></linearGradient></defs>
<style>.t{{font-family:{FONT}}}.m{{font-family:{MONO}}}</style>
<rect x="2" y="46" width="4" height="92" rx="2" fill="#4c948c"/>
<text class="t" x="26" y="88" font-size="40" font-weight="800" fill="url(#tx)" letter-spacing="-0.8">Hello, I'm Noob-stupid</text>
<text class="t" x="26" y="120" font-size="15" fill="#7d8590">I build plugins for DeepSeek Harness.</text>
<text class="m" x="26" y="145" font-size="11.5" fill="#8b949e">$ dsh plugin add @noob-stupid/dsh-plugin-console</text>
</svg>'''

# ---------- badge ----------
def badge(theme, label, color, w=None):
    w = w or round(20 + len(label) * 6.6)
    c = T[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 0 {w} 22" role="img" aria-label="{esc(label)}">
<style>.t{{font-family:{FONT}}}</style>
<rect width="{w}" height="22" rx="4" fill="{color}"/>
<text class="t" x="{w/2:.1f}" y="15" font-size="11" fill="#ffffff" text-anchor="middle" font-weight="600">{esc(label)}</text>
</svg>'''

# ---------- github-readme-stats 风格卡片 ----------
def stats_card(theme, d):
    c = T[theme]
    rows = [("star", "Total Stars", fmt(d["stars"])),
            ("commit", "Total Commits", fmt(d["commits"])),
            ("pr", "Total PRs", fmt(d["prs"])),
            ("issue", "Total Issues", fmt(d["issues"])),
            ("repo", "Contributed to", fmt(d["contributed"]))]
    def icon(kind, x, y):
        if kind == "star":
            return (f'<path transform="translate({x+7} {y+7})" fill="{c["icon"]}" '
                    f'd="M0,-6 L1.76,-1.9 L6.2,-1.85 L2.6,0.9 L3.8,5.2 L0,2.6 L-3.8,5.2 L-2.6,0.9 L-6.2,-1.85 L-1.76,-1.9 Z"/>')
        if kind == "commit":
            return f'<circle cx="{x+7}" cy="{y+7}" r="3.4" fill="none" stroke="{c["icon"]}" stroke-width="1.6"/><path d="M{x} {y+7}h3.6M{x+10.4} {y+7}H{x+14}" stroke="{c["icon"]}" stroke-width="1.6"/>'
        if kind == "pr":
            return f'<circle cx="{x+3.5}" cy="{y+4}" r="2.6" fill="none" stroke="{c["icon"]}" stroke-width="1.5"/><circle cx="{x+3.5}" cy="{y+12}" r="2.6" fill="none" stroke="{c["icon"]}" stroke-width="1.5"/><circle cx="{x+11}" cy="{y+4}" r="2.6" fill="none" stroke="{c["icon"]}" stroke-width="1.5"/><path d="M{x+3.5} {y+6.6}v2.8M{x+11} {y+6.6}v1.4a3 3 0 0 1-3 3H{x+8}" fill="none" stroke="{c["icon"]}" stroke-width="1.5"/>'
        if kind == "issue":
            return f'<circle cx="{x+7}" cy="{y+7}" r="5.4" fill="none" stroke="{c["icon"]}" stroke-width="1.6"/><circle cx="{x+7}" cy="{y+7}" r="1.8" fill="{c["icon"]}"/>'
        return (f'<rect x="{x+1}" y="{y+1.5}" width="12" height="11" rx="2" fill="none" stroke="{c["icon"]}" stroke-width="1.5"/>'
                f'<path d="M{x+4} {y+5}h6M{x+4} {y+8.5}h6" stroke="{c["icon"]}" stroke-width="1.3"/>')
    body = ""
    y = 66
    for kind, label, val in rows:
        body += icon(kind, 26, y - 12)
        body += f'<text class="t" x="50" y="{y}" font-size="13.5" fill="{c["sub"]}">{label}</text>'
        body += f'<text class="t" x="404" y="{y}" font-size="13.5" font-weight="700" fill="{c["fg"]}" text-anchor="end">{val}</text>'
        y += 25
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="190" viewBox="0 0 430 190" role="img" aria-label="GitHub stats">
<style>.t{{font-family:{FONT}}}</style>
<rect x=".5" y=".5" width="429" height="189" rx="6" fill="{c['cardbg']}" stroke="{c['line']}"/>
<text class="t" x="26" y="36" font-size="16.5" font-weight="700" fill="{c['title']}">Noob-stupid's GitHub Stats</text>
{body}
</svg>'''

def langs_card(theme, langs):
    c = T[theme]
    x, y, w = 26, 72, 378
    bar = ""
    cx = x
    for l in langs:
        bw = w * l["pct"] / 100.0
        bar += f'<rect x="{cx:.2f}" y="{y}" width="{bw:.2f}" height="12" fill="{l["color"]}"/>'
        cx += bw
    legend = ""
    for i, l in enumerate(langs[:6]):
        col = i % 2
        row = i // 2
        lx = 26 + col * 196
        ly = 128 + row * 22
        name = l["name"] if len(l["name"]) <= 14 else l["name"][:13] + "…"
        legend += f'<circle cx="{lx}" cy="{ly-4}" r="4.2" fill="{l["color"]}"/>'
        legend += f'<text class="t" x="{lx+10}" y="{ly}" font-size="11.5" fill="{c["fg"]}">{esc(name)}</text>'
        legend += f'<text class="t" x="{lx+180}" y="{ly}" font-size="11.5" fill="{c["sub"]}" text-anchor="end">{l["pct"]}%</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="190" viewBox="0 0 430 190" role="img" aria-label="Most used languages">
<style>.t{{font-family:{FONT}}}</style>
<rect x=".5" y=".5" width="429" height="189" rx="6" fill="{c['cardbg']}" stroke="{c['line']}"/>
<text class="t" x="26" y="36" font-size="16.5" font-weight="700" fill="{c['title']}">Most Used Languages</text>
<rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="{c['chip']}"/>
<clipPath id="lc"><rect x="{x}" y="{y}" width="{w}" height="12" rx="6"/></clipPath>
<g clip-path="url(#lc)">{bar}</g>
{legend}
</svg>'''

def pin_card(theme, r):
    # 固定白卡：和 github-readme-stats 的 buefy pin 卡一致，深色页面下会"浮"出来
    c = dict(bg="#ffffff", fg="#24292f", sub="#57606a", line="#e1e4e8",
             title="#2f80ed", icon="#4c71f2", cardbg="#ffffff", chip="#f6f8fa")
    desc = {"dsh-plugin-gating-hub": "框架升级安全 + 插件门控，带多源插件市场",
            "dsh-breadboard": "嵌入式硬件的 3D 沙盒：装配、接线、仿真"}.get(r["name"], "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="112" viewBox="0 0 430 112" role="img" aria-label="{esc(r['name'])}">
<style>.t{{font-family:{FONT}}}</style>
<rect x=".5" y=".5" width="429" height="111" rx="6" fill="{c['cardbg']}" stroke="{c['line']}"/>
<g transform="translate(26 24) scale(0.9)"><path fill="{c['sub']}" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/></g>
<text class="t" x="46" y="34" font-size="14" font-weight="700" fill="{c['title']}">{esc(r['name'])}</text>
<text class="t" x="26" y="58" font-size="11.5" fill="{c['sub']}">{esc(desc)}</text>
<circle cx="30" cy="82" r="4.2" fill="{r['color'] or c['sub']}"/>
<text class="t" x="40" y="86" font-size="11" fill="{c['sub']}">{esc(r['lang'] or '')}</text>
<text class="t" x="150" y="86" font-size="11" fill="{c['sub']}">&#9733; {r['stars']}</text>
<text class="t" x="205" y="86" font-size="11" fill="{c['sub']}">&#8916; {r['forks']}</text>
</svg>'''

def _post(url, payload, token):
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json",
                 "User-Agent": "profile-assets-bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def _get(url, token):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-assets-bot", "Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_all(user="Noob-stupid"):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    prof = _get("https://api.github.com/users/" + user, token)
    q = ('query{user(login:"%s"){contributionsCollection{totalCommitContributions totalPullRequestContributions '
         'totalIssueContributions totalRepositoryContributions} repositories(first:100,ownerAffiliations:OWNER,'
         'isFork:false,orderBy:{field:STARGAZERS,direction:DESC}){nodes{name stargazerCount forkCount '
         'primaryLanguage{name color} languages(first:8){edges{size node{name color}}}}}}}') % user
    u = _post("https://api.github.com/graphql", {"query": q}, token)["data"]["user"]
    cc = u["contributionsCollection"]
    nodes = u["repositories"]["nodes"]
    by_size, by_count, color = collections.Counter(), collections.Counter(), {}
    for r in nodes:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            by_size[n] += e["size"]; by_count[n] += 1; color[n] = e["node"]["color"]
    ts, tc = sum(by_size.values()) or 1, sum(by_count.values()) or 1
    score = {k: 0.5 * by_size[k] / ts + 0.5 * by_count[k] / tc for k in by_size}
    tsc = sum(score.values()) or 1
    langs = [{"name": k, "color": color[k], "pct": round(100 * v / tsc, 1)}
             for k, v in sorted(score.items(), key=lambda x: -x[1])][:6]
    try:
        npm = _get("https://api.npmjs.org/downloads/point/last-month/@noob-stupid%2Fdsh-plugin-console", "")["downloads"]
    except Exception:
        npm = 0
    data = {"stars_total": sum(r["stargazerCount"] for r in nodes), "npm_downloads": npm,
            "contributions": cc["totalCommitContributions"], "repo_count": prof["public_repos"]}
    lg = {"commits": cc["totalCommitContributions"], "prs": cc["totalPullRequestContributions"],
          "issues": cc["totalIssueContributions"], "contributed_repos": cc["totalRepositoryContributions"],
          "langs": langs,
          "top": [{"name": r["name"], "stars": r["stargazerCount"], "forks": r["forkCount"],
                   "lang": (r["primaryLanguage"] or {}).get("name"),
                   "color": (r["primaryLanguage"] or {}).get("color")} for r in nodes[:4]]}
    open(os.path.join(ROOT, "data.json"), "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2))
    open(os.path.join(ROOT, "langs.json"), "w", encoding="utf-8").write(json.dumps(lg, ensure_ascii=False, indent=1))
    print("fetched: %s stars / %s npm / %s commits" % (data["stars_total"], npm, lg["commits"]))


def main():
    if "--fetch" in sys.argv:
        fetch_all()
    data = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
    lg = json.load(open(os.path.join(ROOT, "langs.json"), encoding="utf-8"))
    d = dict(stars=data["stars_total"], commits=lg["commits"], prs=lg["prs"],
             issues=lg["issues"], contributed=lg["contributed_repos"])
    out = os.path.join(ROOT, "assets")
    os.makedirs(out, exist_ok=True)
    pins = [r for r in lg["top"] if r["name"] in ("dsh-plugin-gating-hub", "dsh-breadboard")][:2]
    open(os.path.join(out, "banner.svg"), "w", encoding="utf-8").write(banner())
    for th in ("light", "dark"):
        open(os.path.join(out, f"badge-github-{th}.svg"), "w", encoding="utf-8").write(badge(th, "GitHub", "#24292f" if th == "light" else "#30363d"))
        open(os.path.join(out, f"badge-email-{th}.svg"), "w", encoding="utf-8").write(badge(th, "Email", "#2f80ed"))
        open(os.path.join(out, f"badge-open-{th}.svg"), "w", encoding="utf-8").write(badge(th, "Open to internship", "#2ea043"))
        open(os.path.join(out, f"stats-{th}.svg"), "w", encoding="utf-8").write(stats_card(th, d))
        open(os.path.join(out, f"langs-{th}.svg"), "w", encoding="utf-8").write(langs_card(th, lg["langs"]))
    for r in pins:
        open(os.path.join(out, f"pin-{r['name']}.svg"), "w", encoding="utf-8").write(pin_card("light", r))
    print("files:", len(os.listdir(out)), sorted(os.listdir(out))[:4])

if __name__ == "__main__":
    main()
