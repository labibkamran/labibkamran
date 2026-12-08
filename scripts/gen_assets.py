"""
Generates the SVG panels for github.com/labibkamran (profile README) from the
same facts as labibkamran.com, in the site's dark palette (name.svg) and
light palette (name-light.svg), with the LK logo. Usage: python3 scripts/gen_assets.py assets
"""
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])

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
MONO_W = 0.6  # monospace glyph width per px of font size


def t(x, y, s, size, fill, font=SANS, weight=None, anchor=None, ls=None):
    a = f' font-weight="{weight}"' if weight else ""
    a += f' text-anchor="{anchor}"' if anchor else ""
    a += f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{escape(s, quote=False)}</text>'


def frame(w, h, title, body, glow=None):
    g = ""
    if glow:
        gx, gy, r = glow
        g = f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="url(#glow)"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(title, quote=False)}</title>
<defs>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{TEXT}" opacity="{DOTS}"/></pattern>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="{EMBER}" stop-opacity="{GLOW}"/>
    <stop offset="0.55" stop-color="{ACCENT}" stop-opacity="0.06"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="{BG}" stroke="{BORDER}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#dots)"/>{g}{body}
</svg>
"""


def logo(x, y, h):
    s = h / 1408
    return f'<g transform="translate({x - 112 * s:.2f} {y - 176 * s:.2f}) scale({s:.5f})"><path fill="{EMBER}" d="{LOGO}"/></g>'


def pill(x, y, label, size=13, stroke=BORDER):
    w = round(len(label) * size * MONO_W + 28)
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{CHIP}" stroke="{stroke}"/>'
        + t(x + w / 2, y + 20, label, size, TEXT, MONO, anchor="middle")
    ), w


def pills(x, y, labels, max_x=None):
    out, cx = "", x
    for lab in labels:
        p, w = pill(cx, y, lab)
        if max_x and cx + w > max_x:
            break
        out += p
        cx += w + 10
    return out


def lamp(x, y, label, color):
    return f'<circle cx="{x}" cy="{y - 4.5}" r="4.5" fill="{color}"/>' + t(x + 12, y, label, 13, MUTED, MONO)


def header():
    body = logo(48, 46, 34)
    body += t(104, 70, "labib@islamabad:~$ ship --to production", 14, ACCENT, MONO)
    body += t(46, 158, "Labib Kamran", 64, TEXT, weight=700, ls=-2)
    body += t(48, 200, "DevOps & Full-Stack Engineer", 26, MUTED, ls=-0.4)
    body += t(48, 246, "I ship AI systems to production.", 20, TEXT, weight=600)
    body += t(48, 284, "Software Engineer at NCAI · Go, Kubernetes, Google Cloud", 14, SUBTLE, MONO)
    body += lamp(52, 322, "Open to remote Go backend and DevOps work", POS)
    px, py, pw, ph = 772, 60, 380, 270
    body += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{CHIP}" stroke="{BORDER}"/>'
    body += "".join(f'<circle cx="{px + 22 + i * 16}" cy="{py + 22}" r="5" fill="{c}" opacity="0.75"/>' for i, c in enumerate([RED, ACCENT, POS]))
    body += t(px + pw - 20, py + 27, "deploy.log", 12, SUBTLE, MONO, anchor="end")
    body += f'<line x1="{px}" y1="{py + 44}" x2="{px + pw}" y2="{py + 44}" stroke="{BORDER}"/>'
    lines = [("$", "git push origin main", SUBTLE), ("✓", "go build", POS), ("✓", "test", POS), ("✓", "container", POS), ("✓", "kubernetes rollout", POS)]
    for i, (mark, txt, c) in enumerate(lines):
        y = py + 82 + i * 32
        body += t(px + 22, y, mark, 14, c, MONO) + t(px + 46, y, txt, 14, TEXT if i else MUTED, MONO)
    body += lamp(px + 26, py + ph - 22, "production · running, healthy", POS)
    title = (
        "Labib Kamran. DevOps and Full-Stack Engineer. I ship AI systems to production. Software Engineer at NCAI, "
        "working in Go, Kubernetes and Google Cloud. Open to remote Go backend and DevOps work."
    )
    return frame(1200, 360, title, body, glow=(980, 120, 380))


def proof():
    stats = [
        ("83%", "fewer MCP tool tokens", "Code Mode MCP server"),
        ("50%", "lower cloud costs", "PlutoSec, Toronto"),
        ("100%", "Job Success Score", "Upwork, 5-star feedback"),
        ("24K+", "launch post impressions", "Tadabbur on LinkedIn"),
    ]
    body, cw = "", 1104 / 4
    for i, (big, line, src) in enumerate(stats):
        x = 48 + i * cw
        if i:
            body += f'<line x1="{x - 18}" y1="40" x2="{x - 18}" y2="140" stroke="{BORDER}"/>'
        body += t(x, 92, big, 48, EMBER if i == 0 else TEXT, weight=700, ls=-1.5)
        body += t(x, 120, line, 16, MUTED)
        body += t(x, 144, src, 12.5, SUBTLE, MONO)
    title = (
        "83% fewer MCP tool tokens with the Code Mode MCP server. 50% lower cloud costs at PlutoSec, Toronto. "
        "100% Job Success Score on Upwork with 5-star feedback. 24,000+ impressions on the Tadabbur launch post on LinkedIn."
    )
    return frame(1200, 180, title, body)


def section_title(kicker, title, sub=None):
    body = t(48, 40, kicker, 14, ACCENT, MONO) + t(46, 84, title, 34, TEXT, weight=700, ls=-1)
    if sub:
        body += t(1152, 84, sub, 14, SUBTLE, MONO, anchor="end")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="110" viewBox="0 0 1200 110" role="img" aria-labelledby="t">
<title id="t">{escape(f"{title}. {sub or ''}".strip(), quote=False)}</title>
{body}<line x1="48" y1="104" x2="1152" y2="104" stroke="{BORDER}"/>
</svg>
"""


def project(kicker, name, desc, proof_line, stack, steps, caption, alt, status=None):
    body = t(48, 62, kicker, 13, ACCENT, MONO)
    if status:
        label, color = status[0], globals()[status[1]]
        body += lamp(1152 - len(label) * 13 * MONO_W - 12, 62, label, color)
    body += t(46, 112, name, 40, TEXT, weight=700, ls=-1.2)
    for i, line in enumerate(desc):
        body += t(48, 150 + i * 24, line, 17, MUTED)
    body += t(48, 210, proof_line, 13, SUBTLE, MONO)
    body += pills(48, 238, stack, max_x=1150)
    n = len(steps)
    bw = 128 if n == 3 else 100
    gap = 26 if n == 3 else 20
    total = n * bw + (n - 1) * gap
    x0 = 918 - total / 2
    for i, s in enumerate(steps):
        x = x0 + i * (bw + gap)
        stroke = EMBER if i == n - 1 else BORDER
        body += f'<rect x="{x:.0f}" y="122" width="{bw}" height="40" rx="10" fill="{CHIP}" stroke="{stroke}"/>'
        body += t(round(x + bw / 2, 1), 147, s, 13, TEXT, MONO, anchor="middle")
        if i < n - 1:
            body += f'<line x1="{x + bw:.0f}" y1="142" x2="{x + bw + gap:.0f}" y2="142" stroke="{ACCENT}" opacity="0.7"/>'
    body += t(918, 206, caption, 13, SUBTLE, anchor="middle")
    return frame(1200, 300, alt, body, glow=(930, 150, 260))


PROJECTS = {
    "project-nab-eye": dict(
        kicker="sovereign ai · govtech · ncai",
        name="NAB Eye",
        desc=["The AI investigation system Pakistan's National Accountability", "Bureau uses, running on local GPUs inside its own network."],
        proof_line="Formally inaugurated by Chairman NAB · covered by Dawn",
        stack=["LLMs on local GPUs", "Async AI services", "Role-based access", "Release pipeline"],
        steps=["Officer", "Platform", "AI service"],
        caption="Case data never leaves the bureau's network",
        status=("in production", "POS"),
        alt="NAB Eye, the AI investigation system Pakistan's National Accountability Bureau uses, built at NCAI. It runs on local GPUs inside the bureau's network, so case data never goes to an outside AI service. Formally inaugurated by Chairman NAB and covered by Dawn. In production.",
    ),
    "project-code-mode": dict(
        kicker="ai infrastructure · mcp",
        name="Code Mode MCP server",
        desc=["A remote MCP server for a 121-operation admin API. Code Mode", "replaced 121 tool definitions with two: search and execute."],
        proof_line="7,775 → 1,322 tool tokens per request (83% fewer)",
        stack=["MCP", "Code Mode", "QuickJS + WebAssembly", "Google Cloud Run", "OAuth 2.1"],
        steps=["121 tools", "Code Mode", "2 tools"],
        caption="The sandbox runs on Google Cloud Run, not Workers",
        alt="Code Mode MCP server: a remote MCP server for a 121-operation admin API. Code Mode replaced 121 tool definitions with two, search and execute, cutting each request from 7,775 tool tokens to 1,322, 83% fewer. The sandbox runs in QuickJS and WebAssembly on Google Cloud Run.",
    ),
    "project-mcpwarden": dict(
        kicker="devsecops · go",
        name="mcpwarden",
        desc=["An offline security scanner for MCP servers, written in Go.", "It will check auth conformance and flag risky STDIO configs."],
        proof_line="Foundation merged · scanning engine is next",
        stack=["Go", "SARIF", "CI gating"],
        steps=["MCP server", "Scan", "SARIF"],
        caption="Fail the CI build before a risky server ships",
        status=("building in public", "ACCENT"),
        alt="mcpwarden, an offline security scanner for MCP servers written in Go and built in public. It will check auth conformance and flag risky STDIO configs, with SARIF output that can fail a CI build. The foundation is merged and the scanning engine is next.",
    ),
    "project-arenaos": dict(
        kicker="backend · real-time",
        name="ArenaOS",
        desc=["A self-hosted platform for sports leagues: fixtures,", "event-sourced scoring, live streaming and a store."],
        proof_line="Last unit, 20 buyers: 1 order, 19 rejected · p95 89 ms",
        stack=["Node.js + TypeScript", "PostgreSQL", "Redis streams", "MediaMTX", "Flutter"],
        steps=["Fixtures", "Live score", "Stream"],
        caption="500 viewers under k6 with 0% errors",
        alt="ArenaOS, a self-hosted platform for sports leagues with fixtures, event-sourced scoring, live streaming, QR access for fans and a store that never oversells: 20 concurrent buyers for the last unit produced exactly 1 order. 500 viewers under k6 with 0% errors and a p95 of 89 ms. Built with Node.js, TypeScript, PostgreSQL, Redis streams, MediaMTX and Flutter.",
    ),
    "project-tadabbur": dict(
        kicker="mobile · open source",
        name="Tadabbur",
        desc=["A Qur'an chat and reading app. Ask a question in plain", "language and get pointed to the verses themselves."],
        proof_line="Launch post: 24,058 impressions on LinkedIn",
        stack=["Expo + React Native", "TypeScript", "Next.js BFF", "Supabase"],
        steps=["Ask", "Find verses", "Read"],
        caption="Everything except Ask works offline",
        alt="Tadabbur, an open-source Qur'an chat and reading app: ask a question in plain language and get pointed to the verses themselves. Everything except Ask works offline. The launch post reached 24,058 impressions on LinkedIn. Built with Expo, React Native, TypeScript, a Next.js backend-for-frontend and Supabase.",
    ),
    "project-cashpilot": dict(
        kicker="mobile · fintech",
        name="CashPilot",
        desc=["Personal expenses, group bill-splitting and ledger export", "for Android, built and shipped to Google Play end to end."],
        proof_line="Live on Google Play",
        stack=["Android", "Shared real-time ledger", "Google Play release"],
        steps=["Expenses", "Split", "Ledger"],
        caption="Everyone in the group sees the same balance",
        status=("live on google play", "POS"),
        alt="CashPilot, an Android app for personal expenses, group bill-splitting and ledger export, built and shipped to Google Play end to end. Live on Google Play.",
    ),
    "project-epistemy": dict(
        kicker="ai · edtech",
        name="Epistemy",
        desc=["An intelligent tutoring platform that turns recorded sessions", "into topics, quizzes, progress reports and summaries."],
        proof_line="Tutor and student dashboards, PDF export",
        stack=["LangChain", "Groq LLM", "AI pipeline"],
        steps=["Transcript", "Topics", "Quiz", "Report"],
        caption="One session in, a full learning pack out",
        alt="Epistemy, an intelligent tutoring platform that turns recorded tutoring sessions into topics, quizzes, progress reports and summaries, with tutor and student dashboards and PDF export. Built with LangChain and Groq.",
    ),
}

TOOLKIT = [
    ("infrastructure", ["Kubernetes", "Docker", "Google Cloud", "AWS", "Cloudflare", "CI/CD"]),
    ("backend", ["Go", "Node.js", "TypeScript", "Python", "Django", "REST", "GraphQL"]),
    ("data", ["SQL", "PostgreSQL", "MongoDB", "MySQL", "Supabase", "Firebase"]),
    ("ai", ["LLM integration", "MCP servers", "LangChain"]),
    ("frontend & mobile", ["Next.js", "React", "React Native"]),
]


def toolkit():
    body, y = "", 54
    for area, items in TOOLKIT:
        body += t(48, y + 20, area, 14, ACCENT, MONO)
        body += pills(260, y, items)
        y += 56
        body += f'<line x1="48" y1="{y - 13}" x2="1152" y2="{y - 13}" stroke="{BORDER}" opacity="0.7"/>' if area != TOOLKIT[-1][0] else ""
    title = "Toolkit. " + ". ".join(f"{a.capitalize()}: {', '.join(i)}" for a, i in TOOLKIT) + "."
    return frame(1200, y + 16, title, body)


EXPERIENCE = [
    ("NCAI, Pakistan", "Software Engineer", "Feb 2026 – now", True),
    ("PlutoSec, Toronto (remote)", "Senior Software Engineer, part-time", "Oct 2025 – now", True),
    ("Upwork", "Freelance Full-Stack & Cloud Engineer", "Jul 2025 – now", True),
    ("Codexon Solutions", "Full-Stack & DevOps Engineer", "Feb – Nov 2025", False),
    ("Veron Solutions", "Full-Stack Engineer", "Jul 2024 – Jun 2025", False),
    ("Machine Vision Lab, NUST", "Software Engineer (Computer Vision)", "Jun 2024 – Jun 2025", False),
    ("NUST", "BS Computer Science", "2023 – 2027", False),
]


def experience():
    step, top = 60, 62
    bottom = top + step * (len(EXPERIENCE) - 1)
    body = f'<line x1="64" y1="{top}" x2="64" y2="{bottom}" stroke="{BORDER}" stroke-width="2"/>'
    for i, (org, role, period, now) in enumerate(EXPERIENCE):
        y = top + i * step
        ring = POS if now else SUBTLE
        body += f'<circle cx="64" cy="{y}" r="7" fill="{BG}" stroke="{ring}" stroke-width="2"/>'
        if now:
            body += f'<circle cx="64" cy="{y}" r="3" fill="{POS}"/>'
        body += t(96, y + 6, org, 19, TEXT, weight=600)
        body += t(450, y + 6, role, 16, MUTED)
        body += t(1152, y + 6, period, 13.5, ACCENT if now else SUBTLE, MONO, anchor="end")
    title = "Experience: " + "; ".join(f"{o}, {r}, {p}" for o, r, p, _ in EXPERIENCE) + "."
    return frame(1200, bottom + 62, title, body)


def footer():
    body = logo(48, 34, 26) + t(96, 54, "Built in Islamabad. Running in production.", 18, TEXT, weight=600)
    body += t(1152, 54, "labibkamran.com · labibkamran18@gmail.com", 14, ACCENT, MONO, anchor="end")
    return frame(1200, 90, "Built in Islamabad. Running in production. labibkamran.com, labibkamran18@gmail.com.", body)


def build():
    files = {
    "header.svg": header(),
    "proof.svg": proof(),
    "title-work.svg": section_title("// selected work", "Systems I've built", "what each one solved and the number it moved"),
    "title-toolkit.svg": section_title("// toolkit", "Tools I reach for", "Go on the backend · Kubernetes on Google Cloud"),
    "title-experience.svg": section_title("// experience", "Where I've worked", "since 2024: government AI, startups, freelance"),
    "toolkit.svg": toolkit(),
    "experience.svg": experience(),
    "footer.svg": footer(),
    }
    for key, spec in PROJECTS.items():
        files[f"{key}.svg"] = project(**spec)
    return files


total = 0
for suffix, palette in PALETTES.items():
    globals().update(palette)
    for name, svg in build().items():
        (OUT / name.replace(".svg", f"{suffix}.svg")).write_text(svg)
        total += 1
print("wrote", total, "files")
