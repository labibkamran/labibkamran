"""
Generates the SVG panels for github.com/labibkamran (profile README) from the
same facts as labibkamran.com, in the site's dark palette (name.svg) and light
palette (name-light.svg), with the LK logo. Panels are drawn at GitHub's
README width (840px, half cards 412px) so text renders at its real size.
Usage: python3 scripts/gen_assets.py assets
"""
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
W, HALF = 840, 412

PALETTES = {
    "": dict(BG="#0f1216", CHIP="#171b21", BORDER="#2a2f37", TEXT="#ece9e3", MUTED="#9aa1ac", SUBTLE="#858b95",
             ACCENT="#e9b44c", EMBER="#f07a3a", POS="#4cc38a", RED="#e5484d", DOTS=0.09, GLOW=0.18),
    "-light": dict(BG="#f6f4ef", CHIP="#ffffff", BORDER="#e2ded5", TEXT="#16191e", MUTED="#4f5561", SUBTLE="#646a75",
                   ACCENT="#8f5806", EMBER="#f07a3a", POS="#15803d", RED="#dc2626", DOTS=0.08, GLOW=0.12),
}
globals().update(PALETTES[""])
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
LOGO = (
    "M112 224H240C322 224 368 270 368 352V1100C368 1222 426 1280 545 1280H1215V1536H476C234 1536 112 1418 112 1180Z"
    "M1672 176H2034L1237 880L2034 1584H1672L982 974C949 945 936 914 936 880C936 846 949 815 982 786Z"
)
MONO_W, SANS_W = 0.6, 0.52


def t(x, y, s, size, fill, font=SANS, weight=None, anchor=None, ls=None):
    a = f' font-weight="{weight}"' if weight else ""
    a += f' text-anchor="{anchor}"' if anchor else ""
    a += f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{escape(s, quote=False)}</text>'


def wrap(text, width, size, factor=SANS_W):
    per = int(width / (size * factor))
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + len(word) + (1 if cur else 0) > per:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}" if cur else word
    return lines + ([cur] if cur else [])


def frame(w, h, title, body, glow=None, card=True):
    g = ""
    if glow:
        gx, gy, r = glow
        g = f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="url(#glow)"/>'
    bg = (
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{BG}" stroke="{BORDER}"/>'
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#dots)"/>'
        if card
        else ""
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(title, quote=False)}</title>
<defs>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{TEXT}" opacity="{DOTS}"/></pattern>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="{EMBER}" stop-opacity="{GLOW}"/>
    <stop offset="0.55" stop-color="{ACCENT}" stop-opacity="0.05"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
</defs>
{bg}{g}{body}
</svg>
"""


def logo(x, y, h):
    s = h / 1408
    return f'<g transform="translate({x - 112 * s:.2f} {y - 176 * s:.2f}) scale({s:.5f})"><path fill="{EMBER}" d="{LOGO}"/></g>'


def pills(x, y, labels, max_x, size=12, h=26):
    out, cx = "", x
    for lab in labels:
        w = round(len(lab) * size * MONO_W + 22)
        if cx + w > max_x:
            break
        out += f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{CHIP}" stroke="{BORDER}"/>'
        out += t(cx + w / 2, y + h / 2 + size * 0.36, lab, size, TEXT, MONO, anchor="middle")
        cx += w + 8
    return out


def lamp(x, y, label, color, size=12):
    return f'<circle cx="{x}" cy="{y - size * 0.36}" r="4" fill="{color}"/>' + t(x + 11, y, label, size, MUTED, MONO)


def lamp_right(right, y, label, color, size=12):
    return lamp(right - len(label) * size * MONO_W - 11, y, label, color, size)


def header():
    body = logo(36, 36, 28)
    body += t(82, 55, "labib@islamabad:~$ ship --to production", 13, ACCENT, MONO)
    body += t(34, 122, "Labib Kamran", 50, TEXT, weight=700, ls=-1.6)
    body += t(36, 156, "DevOps & Full-Stack Engineer", 21, MUTED, ls=-0.3)
    body += t(36, 194, "I ship AI systems to production.", 17, TEXT, weight=600)
    body += t(36, 222, "Software Engineer at NCAI · Go · Kubernetes · GCP", 12.5, SUBTLE, MONO)
    body += lamp(40, 252, "Open to remote Go backend and DevOps work", POS, 12.5)
    px, py, pw, ph = 532, 42, 272, 214
    body += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{CHIP}" stroke="{BORDER}"/>'
    body += "".join(
        f'<circle cx="{px + 18 + i * 14}" cy="{py + 18}" r="4.5" fill="{c}" opacity="0.8"/>' for i, c in enumerate([RED, ACCENT, POS])
    )
    body += t(px + pw - 16, py + 22, "deploy.log", 11.5, SUBTLE, MONO, anchor="end")
    body += f'<line x1="{px}" y1="{py + 36}" x2="{px + pw}" y2="{py + 36}" stroke="{BORDER}"/>'
    rows = [("$", "git push origin main", SUBTLE), ("✓", "go build", POS), ("✓", "test", POS), ("✓", "container", POS), ("✓", "kubernetes rollout", POS)]
    for i, (mark, txt, c) in enumerate(rows):
        y = py + 64 + i * 25
        body += t(px + 18, y, mark, 13, c, MONO) + t(px + 38, y, txt, 13, TEXT if i else MUTED, MONO)
    body += lamp(px + 22, py + ph - 18, "production · healthy", POS)
    title = (
        "Labib Kamran. DevOps and Full-Stack Engineer. I ship AI systems to production. Software Engineer at NCAI, "
        "working in Go, Kubernetes and Google Cloud. Open to remote Go backend and DevOps work."
    )
    return frame(W, 296, title, body, glow=(700, 90, 300))


def proof():
    stats = [
        ("83%", "fewer MCP tool tokens", "Code Mode MCP"),
        ("50%", "lower cloud costs", "PlutoSec, Toronto"),
        ("100%", "Job Success Score", "Upwork"),
        ("24K+", "launch impressions", "Tadabbur, LinkedIn"),
    ]
    body, cw = "", (W - 64) / 4
    for i, (big, line, src) in enumerate(stats):
        x = 32 + i * cw
        if i:
            body += f'<line x1="{x - 14}" y1="30" x2="{x - 14}" y2="116" stroke="{BORDER}"/>'
        body += t(x, 74, big, 38, EMBER if i == 0 else TEXT, weight=700, ls=-1.2)
        body += t(x, 98, line, 14, MUTED)
        body += t(x, 118, src, 11.5, SUBTLE, MONO)
    title = (
        "83% fewer MCP tool tokens with the Code Mode MCP server. 50% lower cloud costs at PlutoSec, Toronto. "
        "100% Job Success Score on Upwork. 24,000+ impressions on the Tadabbur launch post on LinkedIn."
    )
    return frame(W, 146, title, body)


def section_title(kicker, title, sub):
    body = t(4, 26, kicker, 12.5, ACCENT, MONO) + t(2, 62, title, 28, TEXT, weight=700, ls=-0.8)
    body += t(W - 4, 62, sub, 12, SUBTLE, MONO, anchor="end")
    body += f'<line x1="4" y1="80" x2="{W - 4}" y2="80" stroke="{BORDER}"/>'
    return frame(W, 86, f"{title}. {sub}", body, card=False)


def featured():
    body = t(32, 46, "featured · sovereign ai · ncai", 12, ACCENT, MONO)
    body += lamp_right(W - 32, 46, "in production", POS)
    body += t(30, 90, "NAB Eye", 36, TEXT, weight=700, ls=-1)
    for i, line in enumerate(wrap("The AI investigation system Pakistan's National Accountability Bureau uses, running on local GPUs inside its own network.", 430, 15)):
        body += t(32, 122 + i * 22, line, 15, MUTED)
    body += t(32, 190, "Formally inaugurated by Chairman NAB · covered by Dawn", 12, SUBTLE, MONO)
    body += pills(32, 208, ["LLMs on local GPUs", "Async AI services", "Role-based access"], 500)
    bx, by, bw, bh = 520, 78, 288, 150
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="none" stroke="{ACCENT}" stroke-dasharray="5 4" opacity="0.7"/>'
    body += t(bx + 14, by + 22, "NAB private network", 11.5, ACCENT, MONO)
    for i, s in enumerate(["Officer", "Platform", "AI service"]):
        x = bx + 14 + i * 92
        stroke = EMBER if i == 2 else BORDER
        body += f'<rect x="{x}" y="{by + 46}" width="80" height="34" rx="9" fill="{CHIP}" stroke="{stroke}"/>'
        body += t(x + 40, by + 67, s, 11.5, TEXT, MONO, anchor="middle")
        if i < 2:
            body += f'<line x1="{x + 80}" y1="{by + 63}" x2="{x + 92}" y2="{by + 63}" stroke="{ACCENT}"/>'
    body += t(bx + bw / 2, by + 112, "Local GPUs · no outside AI service", 12, SUBTLE, anchor="middle")
    body += t(bx + bw / 2, by + 132, "Case data never leaves the network", 12, MUTED, anchor="middle")
    alt = (
        "NAB Eye, the AI investigation system Pakistan's National Accountability Bureau uses, built at NCAI. It runs on local GPUs "
        "inside the bureau's network, so case data never goes to an outside AI service. Formally inaugurated by Chairman NAB and "
        "covered by Dawn. In production."
    )
    return frame(W, 258, alt, body, glow=(660, 150, 230))


def card(kicker, name, desc, proof_line, stack, link_label, alt, status=None):
    body = t(22, 34, kicker, 11.5, ACCENT, MONO)
    if status:
        body += lamp_right(HALF - 22, 34, status[0], globals()[status[1]], 11.5)
    body += t(20, 70, name, 25, TEXT, weight=700, ls=-0.6)
    for i, line in enumerate(wrap(desc, HALF - 44, 13.5)[:3]):
        body += t(22, 98 + i * 19, line, 13.5, MUTED)
    for i, line in enumerate(wrap(proof_line, HALF - 44, 11.5, MONO_W)[:2]):
        body += t(22, 166 + i * 16, line, 11.5, SUBTLE, MONO)
    body += pills(22, 196, stack, HALF - 22, size=11, h=24)
    body += f'<line x1="22" y1="236" x2="{HALF - 22}" y2="236" stroke="{BORDER}"/>'
    body += t(HALF - 22, 258, f"{link_label} ↗", 11.5, ACCENT, MONO, anchor="end")
    return frame(HALF, 276, alt, body, glow=(HALF - 40, 40, 170))


CARDS = {
    "card-code-mode": dict(
        kicker="ai infrastructure · mcp",
        name="Code Mode MCP",
        desc="A remote MCP server for a 121-operation admin API. Code Mode replaced 121 tool definitions with two: search and execute.",
        proof_line="7,775 → 1,322 tool tokens per request, 83% fewer",
        stack=["MCP", "QuickJS + Wasm", "Cloud Run", "OAuth 2.1"],
        link_label="read the write-up",
        alt="Code Mode MCP server: a remote MCP server for a 121-operation admin API. Code Mode replaced 121 tool definitions with two, search and execute, cutting each request from 7,775 tool tokens to 1,322, 83% fewer. Sandbox in QuickJS and WebAssembly on Google Cloud Run.",
    ),
    "card-mcpwarden": dict(
        kicker="devsecops · go",
        name="mcpwarden",
        desc="An offline security scanner for MCP servers, written in Go. It will check auth conformance and flag risky STDIO configs.",
        proof_line="SARIF output that can fail a CI build · foundation merged",
        stack=["Go", "SARIF", "CI gating"],
        link_label="view repo",
        status=("building", "ACCENT"),
        alt="mcpwarden, an offline security scanner for MCP servers written in Go and built in public. It will check auth conformance and flag risky STDIO configs, with SARIF output that can fail a CI build.",
    ),
    "card-arenaos": dict(
        kicker="backend · real-time",
        name="ArenaOS",
        desc="A self-hosted platform for sports leagues: fixtures, event-sourced scoring, live streaming and a store that never oversells.",
        proof_line="20 buyers, last unit: 1 order · 500 viewers, 0% errors",
        stack=["Node.js + TS", "PostgreSQL", "Redis", "MediaMTX"],
        link_label="view repo",
        alt="ArenaOS, a self-hosted platform for sports leagues: fixtures, event-sourced scoring, live streaming and a store that never oversells. 20 concurrent buyers for the last unit produced exactly 1 order; 500 viewers under k6 with 0% errors.",
    ),
    "card-tadabbur": dict(
        kicker="mobile · open source",
        name="Tadabbur",
        desc="A Qur'an chat and reading app. Ask in plain language and get pointed to the verses themselves. Works offline.",
        proof_line="Launch post: 24,058 impressions on LinkedIn",
        stack=["Expo + RN", "TypeScript", "Next.js", "Supabase"],
        link_label="view repo",
        alt="Tadabbur, an open-source Qur'an chat and reading app: ask in plain language and get pointed to the verses themselves. Works offline except Ask. The launch post reached 24,058 impressions on LinkedIn.",
    ),
    "card-cashpilot": dict(
        kicker="mobile · fintech",
        name="CashPilot",
        desc="Personal expenses, group bill-splitting and ledger export for Android, built and shipped to Google Play end to end.",
        proof_line="Shipped by one engineer, first screen to release",
        stack=["Android", "Real-time ledger", "Google Play"],
        link_label="get it on google play",
        status=("live", "POS"),
        alt="CashPilot, an Android app for personal expenses, group bill-splitting and ledger export, built and shipped to Google Play end to end. Live on Google Play.",
    ),
    "card-epistemy": dict(
        kicker="ai · edtech",
        name="Epistemy",
        desc="An intelligent tutoring platform that turns recorded sessions into topics, quizzes, progress reports and summaries.",
        proof_line="Tutor and student dashboards · PDF export",
        stack=["LangChain", "Groq LLM", "AI pipeline"],
        link_label="view repo",
        alt="Epistemy, an intelligent tutoring platform that turns recorded tutoring sessions into topics, quizzes, progress reports and summaries, with tutor and student dashboards and PDF export.",
    ),
}

POSTS = {
    "post-code-mode": dict(
        tag="ai infrastructure",
        title="Code Mode MCP on Cloud Run: 83% Fewer Tool Tokens",
        desc="I cut MCP tool-definition tokens 83% on a 121-operation API with Code Mode, and ran the sandbox on Google Cloud Run instead of Cloudflare Workers.",
    ),
    "post-agent-skills": dict(
        tag="ai security",
        title="Convex Agent Skills: What a curl | bash Grep Misses",
        desc="I tested curl | bash checks on Convex's agent skills before and after the fix. A common grep missed a reported line; none see a split download-then-run.",
    ),
}


def post(tag, title, desc):
    body = t(22, 34, tag, 11.5, ACCENT, MONO)
    for i, line in enumerate(wrap(title, HALF - 44, 18, 0.56)[:2]):
        body += t(20, 66 + i * 24, line, 18, TEXT, weight=700, ls=-0.3)
    for i, line in enumerate(wrap(desc, HALF - 44, 13, SANS_W)[:3]):
        body += t(22, 128 + i * 18, line, 13, MUTED)
    body += f'<line x1="22" y1="190" x2="{HALF - 22}" y2="190" stroke="{BORDER}"/>'
    body += t(22, 212, "labibkamran.com/blog", 11.5, SUBTLE, MONO)
    body += t(HALF - 22, 212, "read ↗", 11.5, ACCENT, MONO, anchor="end")
    return frame(HALF, 230, f"{title}. {desc}", body)


def websites():
    body = t(32, 44, "websites for businesses", 12, ACCENT, MONO)
    body += t(30, 82, "I also build websites for small businesses", 24, TEXT, weight=700, ls=-0.6)
    body += t(32, 110, "Booking sites, online stores and lead pages, with fixed quotes.", 14, MUTED)
    clients = [("Fix Cheetah", "Canada"), ("Fix Cheetah Parts", "Canada"), ("Bridgewater", "Dubai"), ("PlutoSec", "Canada · US"), ("The Cyber Security", "Toronto")]
    x, y = 32, 132
    for name, where in clients:
        label = f"{name} · {where}"
        w = round(len(label) * 11.5 * MONO_W + 22)
        if x + w > W - 32:
            x, y = 32, y + 34
        body += f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{CHIP}" stroke="{BORDER}"/>'
        body += t(x + w / 2, y + 17.2, label, 11.5, TEXT, MONO, anchor="middle")
        x += w + 8
    body += f'<line x1="32" y1="{y + 44}" x2="{W - 32}" y2="{y + 44}" stroke="{BORDER}"/>'
    body += t(32, y + 68, "Services, pricing and a quote", 13, SUBTLE)
    body += t(W - 32, y + 68, "labibkamran.com/websites ↗", 12.5, ACCENT, MONO, anchor="end")
    alt = (
        "Websites for businesses: booking sites, online stores and lead pages with fixed quotes. Clients include Fix Cheetah and "
        "Fix Cheetah Parts (Canada), Bridgewater (Dubai), PlutoSec (Canada and US) and The Cyber Security (Toronto). "
        "Services, pricing and a quote at labibkamran.com/websites."
    )
    return frame(W, y + 90, alt, body, glow=(760, 40, 220))


TOOLKIT = [
    ("infrastructure", ["Kubernetes", "Docker", "Google Cloud", "AWS", "Cloudflare", "CI/CD"]),
    ("backend", ["Go", "Node.js", "TypeScript", "Python", "Django", "REST", "GraphQL"]),
    ("data", ["SQL", "PostgreSQL", "MongoDB", "MySQL", "Supabase", "Firebase"]),
    ("ai", ["LLM integration", "MCP servers", "LangChain"]),
    ("frontend & mobile", ["Next.js", "React", "React Native"]),
]


def toolkit():
    body, y = "", 26
    for i, (area, items) in enumerate(TOOLKIT):
        body += t(32, y + 18, area, 12.5, ACCENT, MONO)
        body += pills(196, y, items, W - 24, size=12, h=26)
        y += 46
        if i < len(TOOLKIT) - 1:
            body += f'<line x1="32" y1="{y - 10}" x2="{W - 32}" y2="{y - 10}" stroke="{BORDER}" opacity="0.7"/>'
    title = "Toolkit. " + ". ".join(f"{a.capitalize()}: {', '.join(i)}" for a, i in TOOLKIT) + "."
    return frame(W, y + 10, title, body)


EXPERIENCE = [
    ("NCAI, Pakistan", "Software Engineer", "Feb 2026 – now", True),
    ("PlutoSec, Toronto", "Senior Software Engineer, part-time", "Oct 2025 – now", True),
    ("Upwork", "Freelance Full-Stack & Cloud Engineer", "Jul 2025 – now", True),
    ("Codexon Solutions", "Full-Stack & DevOps Engineer", "Feb – Nov 2025", False),
    ("Veron Solutions", "Full-Stack Engineer", "Jul 2024 – Jun 2025", False),
    ("Machine Vision Lab, NUST", "Software Engineer (Computer Vision)", "Jun 2024 – Jun 2025", False),
    ("NUST", "BS Computer Science", "2023 – 2027", False),
]


def experience():
    step, top = 50, 44
    bottom = top + step * (len(EXPERIENCE) - 1)
    body = f'<line x1="44" y1="{top}" x2="44" y2="{bottom}" stroke="{BORDER}" stroke-width="2"/>'
    for i, (org, role, period, now) in enumerate(EXPERIENCE):
        y = top + i * step
        body += f'<circle cx="44" cy="{y}" r="6" fill="{BG}" stroke="{POS if now else SUBTLE}" stroke-width="2"/>'
        if now:
            body += f'<circle cx="44" cy="{y}" r="2.5" fill="{POS}"/>'
        body += t(68, y - 2, org, 15.5, TEXT, weight=600)
        body += t(68, y + 17, role, 13, MUTED)
        body += t(W - 32, y + 4, period, 12, ACCENT if now else SUBTLE, MONO, anchor="end")
    title = "Experience: " + "; ".join(f"{o}, {r}, {p}" for o, r, p, _ in EXPERIENCE) + "."
    return frame(W, bottom + 48, title, body)


def footer():
    body = logo(32, 26, 22) + t(74, 43, "Built in Islamabad. Running in production.", 15, TEXT, weight=600)
    body += t(W - 32, 43, "labibkamran.com", 12.5, ACCENT, MONO, anchor="end")
    return frame(W, 70, "Built in Islamabad. Running in production. labibkamran.com.", body)


def build():
    files = {
        "header.svg": header(),
        "proof.svg": proof(),
        "title-work.svg": section_title("// selected work", "Systems I've built", "what each one solved, the number it moved"),
        "title-writing.svg": section_title("// writing", "Notes from production", "labibkamran.com/blog"),
        "title-toolkit.svg": section_title("// toolkit", "Tools I reach for", "Go on the backend · Kubernetes on GCP"),
        "title-experience.svg": section_title("// experience", "Where I've worked", "since 2024"),
        "featured-nab-eye.svg": featured(),
        "websites.svg": websites(),
        "toolkit.svg": toolkit(),
        "experience.svg": experience(),
        "footer.svg": footer(),
    }
    for key, spec in CARDS.items():
        files[f"{key}.svg"] = card(**spec)
    for key, spec in POSTS.items():
        files[f"{key}.svg"] = post(**spec)
    return files


total = 0
for suffix, palette in PALETTES.items():
    globals().update(palette)
    for name, svg in build().items():
        (OUT / name.replace(".svg", f"{suffix}.svg")).write_text(svg)
        total += 1
print("wrote", total, "files")
