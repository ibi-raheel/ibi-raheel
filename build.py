"""Build the GitHub profile README art: a journey told in chapters.

Every image is a static SVG in assets/, in the ibiraheel.com visual language
(near-black panels, lime accent, monospace labels). Run:  python3 build.py
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

BG, PANEL, PANEL2, LINE = "#0b0c10", "#111318", "#14161d", "#23262f"
FG, MUTED, DIM, LIME = "#ecedf1", "#a3a9b6", "#7d8494", "#c8f560"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


# ---------------------------------------------------------------- helpers
def text_width(s, size, mono=False):
    if mono:
        return len(s) * 0.61 * size
    w = 0.0
    for ch in s:
        if ch in "il.,:;'|!1 ()·":
            w += 0.30
        elif ch in "mwMW@%":
            w += 0.86
        elif ch.isupper():
            w += 0.66
        elif ch.isdigit():
            w += 0.57
        else:
            w += 0.52
    return w * size


def wrap(s, size, width, max_lines, mono=False):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if text_width(trial, size, mono) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    if len(lines) > max_lines:
        raise ValueError(f"too long for {max_lines} lines at {size}px/{width}: {s!r}")
    return lines


def t(x, y, s, size, fill, weight=400, family=SANS, anchor="start", spacing=0, extra=""):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}{extra}>{escape(s)}</text>')


def svg_open(W, H, label, extra_defs=""):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label)}">',
            "<defs>",
            '<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="#ffffff" fill-opacity=".06"/></pattern>',
            "<style>"
            "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.2}}.pulse{animation:pulse 2.4s ease-in-out infinite}"
            "@keyframes ring{0%{r:5;opacity:.7}100%{r:22;opacity:0}}.ring{animation:ring 2.4s ease-out infinite}"
            "@keyframes flow{to{stroke-dashoffset:-48}}.flow{animation:flow 1.6s linear infinite}"
            "@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
            ".r1{animation:rise .9s ease-out both}.r2{animation:rise .9s .25s ease-out both}.r3{animation:rise .9s .5s ease-out both}.r4{animation:rise .9s .75s ease-out both}"
            "</style>",
            extra_defs,
            "</defs>"]


def save(name, parts):
    parts.append("</svg>")
    open(os.path.join(OUT, name), "w").write("\n".join(parts))


def frame(W, H, glow_at=None):
    p = [f'<rect width="{W}" height="{H}" rx="28" fill="{BG}"/>',
         f'<rect width="{W}" height="{H}" rx="28" fill="url(#dots)"/>']
    if glow_at:
        p.append(f'<rect width="{W}" height="{H}" rx="28" fill="url(#glow)"/>')
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="27" fill="none" stroke="#1c1f27" stroke-width="2"/>')
    return p


def glow(cx, cy, r=".55", op=".16"):
    return (f'<radialGradient id="glow" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{LIME}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>'
            '<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1280, 520
    p = svg_open(W, H, "Muhammad Ibrahim Raheel. Engineer who builds businesses.", glow("16%", "38%"))
    p += frame(W, H, True)
    p.append(t(56, 72, "MUHAMMAD IBRAHIM RAHEEL", 15, DIM, 500, MONO, spacing=3.5))
    p.append(f'<rect x="362" y="59" width="1.5" height="16" fill="{LINE}"/>')
    p.append(f'<circle class="ring" cx="386" cy="67" r="5" fill="none" stroke="{LIME}" stroke-width="1.5"/>')
    p.append(f'<circle class="pulse" cx="386" cy="67" r="4.5" fill="{LIME}"/>')
    p.append(t(400, 72, "MECHANICAL ENGINEER · AI BUILDER · FOUNDER", 15, DIM, 500, MONO, spacing=3.5))

    p.append(f'<g class="r1">{t(52, 178, "Engineer who", 84, FG, 700, spacing=-3)}</g>')
    p.append(f'<g class="r2">{t(52, 268, "builds businesses.", 84, LIME, 700, spacing=-3, extra=" filter=\"url(#soft)\"")}</g>')
    sub = "From the factory floor to production AI. I start where the work is physical, measure it with real data, and ship the thing that fixes it."
    for i, line in enumerate(wrap(sub, 22, 760, 2)):
        p.append(f'<g class="r3">{t(56, 326 + i * 32, line, 22, MUTED)}</g>')

    # stat rail
    top, th, x0, w = 396, 92, 56, W - 112
    stats = [("31", "INDUSTRIAL AI LABS"), ("29", "LIVE DEMOS"), ("16", "AI AGENTS SHIPPED"), ("6×", "HACKATHON WINS"), ("1", "PROVISIONAL PATENT")]
    p.append(f'<rect class="r4" x="{x0}" y="{top}" width="{w}" height="{th}" rx="16" fill="{PANEL2}" stroke="{LINE}" stroke-width="1.5"/>')
    cw = w / len(stats)
    for i, (v, lab) in enumerate(stats):
        cx = x0 + i * cw
        if i:
            p.append(f'<rect x="{cx:.1f}" y="{top + 18}" width="1.5" height="{th - 36}" fill="{LINE}"/>')
        p.append(f'<g class="r4">{t(cx + 28, top + 48, v, 34, LIME if i == 0 else FG, 600, MONO)}'
                 f'{t(cx + 28, top + 72, lab, 11.5, DIM, 500, MONO, spacing=1.8)}</g>')

    # mini route on the right: shop floor -> agents -> founder -> lab
    rx, ry0, ry1 = 960, 120, 330
    p.append(f'<line x1="{rx}" y1="{ry0}" x2="{rx}" y2="{ry1}" stroke="{LINE}" stroke-width="2.5"/>')
    p.append(f'<line class="flow" x1="{rx}" y1="{ry0}" x2="{rx}" y2="{ry1}" stroke="{LIME}" stroke-opacity=".7" stroke-width="2.5" stroke-dasharray="5 11"/>')
    route = [("00", "Shop floor"), ("01", "First agents"), ("02", "Founder mode"), ("03", "Industrial AI Lab")]
    for i, (n, lab) in enumerate(route):
        yy = ry0 + (ry1 - ry0) * i / 3
        on = i == 3
        if on:
            p.append(f'<circle class="ring" cx="{rx}" cy="{yy}" r="5" fill="none" stroke="{LIME}" stroke-width="1.5"/>')
        p.append(f'<circle cx="{rx}" cy="{yy}" r="8" fill="{BG}" stroke="{LIME if on else MUTED}" stroke-width="2.2"/>')
        p.append(f'<circle {"class=\"pulse\" " if on else ""}cx="{rx}" cy="{yy}" r="3.5" fill="{LIME if on else MUTED}"/>')
        p.append(t(rx + 26, yy + 5, n, 13, LIME if on else DIM, 600, MONO, spacing=2))
        p.append(t(rx + 60, yy + 6, lab, 18, FG if on else MUTED, 600 if on else 400))
    save("hero.svg", p)


# ---------------------------------------------------------------- timeline
def timeline():
    W, H = 1280, 300
    p = svg_open(W, H, "The journey: 2024 to 2026.")
    p += frame(W, H)
    p.append(t(56, 60, "THE ROUTE", 14, DIM, 500, MONO, spacing=3.5))
    p.append(t(W - 56, 60, "2024 → NOW", 14, DIM, 500, MONO, anchor="end", spacing=3.5))
    y = 150
    x1, x2 = 90, W - 90
    p.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>')
    p.append(f'<line class="flow" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{LIME}" stroke-opacity=".75" stroke-width="3" stroke-dasharray="6 18" stroke-linecap="round"/>')
    stops = [("2024", "Gas transmission", "Exelon / BGE co-op"),
             ("2025", "Quality engineering", "Stonhard co-op"),
             ("SPRING '26", "First agents", "voice + autonomous"),
             ("2026", "Founder mode", "Slate CRE · LUNO"),
             ("SEP '26", "GalaxyGate win", "AI agent hackathon"),
             ("NOV '26", "Industrial AI Lab", "31 builds, 29 demos"),
             ("DEC '26", "Drexel ME", "and what's next")]
    n = len(stops)
    for i, (yr, a, b) in enumerate(stops):
        x = x1 + (x2 - x1) * i / (n - 1)
        last = i == n - 1
        if last:
            p.append(f'<circle class="ring" cx="{x:.1f}" cy="{y}" r="5" fill="none" stroke="{LIME}" stroke-width="2"/>')
        p.append(f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="{BG}" stroke="{LIME if i in (5, 6) else MUTED}" stroke-width="2.5"/>')
        p.append(f'<circle {"class=\"pulse\" " if last else ""}cx="{x:.1f}" cy="{y}" r="4" fill="{LIME if i in (5, 6) else MUTED}"/>')
        p.append(t(x, y - 32, yr, 13, LIME if i in (5, 6) else DIM, 600, MONO, anchor="middle", spacing=2))
        p.append(t(x, y + 44, a, 17, FG, 600, anchor="middle"))
        p.append(t(x, y + 68, b, 14, DIM, 400, anchor="middle"))
    save("timeline.svg", p)


# ---------------------------------------------------------------- chapter headers
def chapter(slug, num, when, title, line):
    W, H = 1280, 190
    p = svg_open(W, H, f"Chapter {num}: {title}", glow("6%", "50%", ".45", ".13"))
    p += frame(W, H, True)
    p.append(f'<line class="flow" x1="104" y1="0" x2="104" y2="{H}" stroke="{LIME}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 12"/>')
    p.append(f'<circle cx="104" cy="{H/2}" r="34" fill="{BG}" stroke="{LIME}" stroke-width="2"/>')
    p.append(f'<circle class="ring" cx="104" cy="{H/2}" r="5" fill="none" stroke="{LIME}" stroke-width="1.5"/>')
    p.append(t(104, H / 2 + 10, num, 28, LIME, 700, MONO, anchor="middle"))
    p.append(t(176, 66, f"CHAPTER {num}  ·  {when}", 14, DIM, 500, MONO, spacing=3))
    p.append(t(174, 118, title, 46, FG, 700, spacing=-1.5))
    p.append(t(176, 154, line, 20, MUTED))
    save(f"chapter-{slug}.svg", p)


# ---------------------------------------------------------------- origin panel
def panel3(name, label, cols):
    W, H = 1280, 360
    p = svg_open(W, H, label)
    p += frame(W, H)
    pad, gap = 40, 24
    cw = (W - 2 * pad - 2 * gap) / 3
    for i, (yr, org, head, body) in enumerate(cols):
        x = pad + i * (cw + gap)
        p.append(f'<rect x="{x:.1f}" y="40" width="{cw:.1f}" height="{H - 80}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<path d="M{x+16:.1f} 72V56h16" fill="none" stroke="{LIME}" stroke-opacity=".7" stroke-width="2.5" stroke-linecap="round"/>')
        p.append(t(x + 32, 96, yr, 14, LIME, 600, MONO, spacing=2.5))
        p.append(t(x + 32 + text_width(yr, 14, True) + 26, 96, org, 14, DIM, 500, MONO, spacing=2.5))
        yy = 148
        for line in wrap(head, 28, cw - 64, 2):
            p.append(t(x + 32, yy, line, 28, FG, 650, spacing=-0.6))
            yy += 36
        yy += 8
        for line in wrap(body, 18, cw - 64, 4):
            p.append(t(x + 32, yy, line, 18, MUTED))
            yy += 27
    save(name, p)


def founder():
    panel3("founder.svg", "Founder mode: Slate CRE, LUNO, Parcel Scout.", [
        ("SLATE", "SLATECRE.CO", "Interactive offering memos",
         "A productized service that turns a commercial real estate listing into an interactive OM."),
        ("LUNO", "PATENT PENDING", "A game master in a stone",
         "NFC Quest Stone: a tabletop RPG device. Provisional patent filed; Drexel Startup Fund and E-Fest."),
        ("SCOUT", "PARCEL SCOUT", "Who really owns the building",
         "Owner intelligence for CRE: 8 data sources and 4 counties resolved into one ownership graph."),
    ])


def origin():
    W, H = 1280, 360
    p = svg_open(W, H, "Origins: Exelon/BGE, Stonhard, Formula SAE.")
    p += frame(W, H)
    cols = [
        ("2024", "EXELON / BGE", "Gas transmission engineering",
         "Six-month engineering co-op on the gas transmission team, April to September 2024."),
        ("2025", "STONHARD", "Pigment drift, caught",
         "Found pigment barrels not shaken per SOP (a 2+ ΔE colour shift), proved it with a DOE, got a tracker built into the ERP."),
        ("DREXEL", "FORMULA SAE", "Lead designer",
         "Led design on Drexel's Formula SAE car. Lean Six Sigma Green Belt along the way."),
    ]
    pad, gap = 40, 24
    cw = (W - 2 * pad - 2 * gap) / 3
    for i, (yr, org, head, body) in enumerate(cols):
        x = pad + i * (cw + gap)
        p.append(f'<rect x="{x:.1f}" y="40" width="{cw:.1f}" height="{H - 80}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<path d="M{x+16:.1f} 72V56h16" fill="none" stroke="{LIME}" stroke-opacity=".7" stroke-width="2.5" stroke-linecap="round"/>')
        p.append(t(x + 32, 96, yr, 14, LIME, 600, MONO, spacing=2.5))
        p.append(t(x + 32 + text_width(yr, 14, True) + 26, 96, org, 14, DIM, 500, MONO, spacing=2.5))
        yy = 148
        for line in wrap(head, 28, cw - 64, 2):
            p.append(t(x + 32, yy, line, 28, FG, 650, spacing=-0.6))
            yy += 36
        yy += 8
        for line in wrap(body, 18, cw - 64, 4):
            p.append(t(x + 32, yy, line, 18, MUTED))
            yy += 27
    save("origin.svg", p)


# ---------------------------------------------------------------- big cards (agents)
CARDS = [
    ("vault", "01", "AI AGENT", "SEP 2026", "GalaxyGate Track winner: 2,746 messages in, 94 tokens out",
     "for anyone re-explaining the same project to every AI tool", "Vault Librarian",
     "Memory that follows you across every model and agent"),
    ("ai-receptionist-v2", "02", "VOICE AGENT", "MAR 2026", "Every call answered, every lead captured",
     "for Rapid Restore, a water-damage restoration company in Philadelphia", "Emotion-aware AI dispatcher",
     "Hears how the caller feels, adapts its voice, captures the lead"),
    ("aria-os", "03", "AI AGENT", "APR–MAY 2026", "139 personalised outreach messages sent, 174 people tracked",
     "for one operator running five agents on a schedule", "Aria OS",
     "No framework, no database: markdown files are the state"),
    ("leaseiq", "04", "AI AGENT", "MAY 2026", "$15,538 a year found in two real leases",
     "for retail tenants and the brokers who represent them", "LeaseIQ",
     "A forensic audit of what the tenant should not be paying"),
    ("caferadar", "05", "AI AGENT", "MAR–APR 2026", "1,911 products and 6 commodity indexes tracked",
     "for a café owner buying from three suppliers", "CafeRadar",
     "Nightly supplier scrapers plus commodity indexes"),
    ("arcadia", "06", "AI PLATFORM", "APR–MAY 2026", "MVP shipped in six phases, then eight more",
     "for creators who want a world, not a Discord", "Arcadia",
     "A 2.5D multiplayer world with an AI scribe that writes courses"),
]


def card(slug, n, cat, date, head, who, name, tag):
    W, H = 800, 470
    pad, inner = 52, 800 - 104
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(name)}: {escape(head)}">',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M22 50V22h28M{W-22} {H-50}v28h-28" fill="none" stroke="{LIME}" stroke-opacity=".6" stroke-width="2.5" stroke-linecap="round"/>']
    p.append(t(pad, 78, n, 18, LIME, 600, MONO, spacing=2))
    p.append(t(pad + 44, 78, cat, 16, DIM, 500, MONO, spacing=3))
    p.append(t(W - pad, 78, date, 16, DIM, 500, MONO, anchor="end", spacing=3))
    y = 152
    for line in wrap(head, 40, inner, 3):
        p.append(t(pad, y, line, 40, FG, 650, SANS, spacing=-0.8))
        y += 49
    y += 2
    for line in wrap(who, 24, inner, 2):
        p.append(t(pad, y, line, 24, MUTED, 400))
        y += 32
    p.append(f'<rect x="{pad}" y="356" width="{inner}" height="1.5" fill="{LINE}"/>')
    p.append(t(pad, 400, name, 26, FG, 600))
    p.append(t(pad, 434, tag, 21, DIM, 400))
    p.append(t(W - pad, 414, "→", 32, LIME, 500, anchor="end"))
    p.append("</svg>")
    open(os.path.join(OUT, f"card-{slug}.svg"), "w").write("\n".join(p))


# ---------------------------------------------------------------- lab mini cards
# (slug, track, headline result, what it was measured on, display name, demo url or None)
V = "https://{}.vercel.app"
D = "https://ibiraheel.com/demos/{}/"
LAB = [
    # robotics & automation
    ("deployment-task-scout", "ROBOTICS", "Which stations to automate first, with payback",
     "trained on 85,000 real assembly steps", "Deployment Task Scout", V),
    ("pilot-task-scoper", "ROBOTICS", "Promise 101 picks an hour, not 172",
     "whole-body reach + 95,562 real robot episodes", "Pilot Task Scoper", D),
    ("gripper-geometry-lab", "ROBOTICS", "An AI that designs robot fingers",
     "MuJoCo on 550 scanned household objects", "Gripper Geometry Lab", V),
    ("tending-cell-layout-scout", "ROBOTICS", "Where the robot stands: ~4 more parts a shift",
     "real UR5e kinematics across 39 new CNC cells", "Tending Cell Layout Scout", V),
    ("cobot-cell-stop-lens", "ROBOTICS", "71% of stops come from one 4-second move",
     "real UR3 cobot telemetry, 108 protective stops", "Cobot Cell Stop Lens", D),
    ("solar-build-window", "ROBOTICS", "How many days a solar-build robot can really lift",
     "34 US plants, 21 years of hourly weather", "Solar Build Window", V),
    ("parcel-sort-cell-sizer", "AUTOMATION", "Average sizing left 3 of 6 stations a cell short",
     "simulated on 899,387 real parcels", "Parcel Sort Cell Sizer", D),
    ("takt-line-balancer", "AUTOMATION", "Exact solver beat the textbook on 15 of 20 lines",
     "20 published benchmark assembly lines", "Takt Line Balancer", D),
    ("cycle-drift-sentinel", "AUTOMATION", "Operators explain 57% of cycle-time variance",
     "217 real assembly cycles, 41 operators", "Assembly Cycle Study", V),
    # quality & reliability
    ("cnc-process-window-lens", "QUALITY", "About 20 good parts to re-trust CNC limits",
     "1,702 real production recordings, 3 mills", "CNC Process-Window Lens", D),
    ("yield-root-cause-lens", "QUALITY", "12 of 22 flagged signals were just a date",
     "1,567 units × 590 test signals each", "Yield Root-Cause Lens", D),
    ("lens-tolerance-yield", "QUALITY", "The RSS stack overstates yield by 11 points",
     "6,000 ray-traced phone-camera lens modules", "Lens Tolerance Yield", D),
    ("cad-variant-triage-board", "QUALITY", "11.5% of near-identical CAD parts fail DFM",
     "real DeepCAD solids, OpenCascade + FEA", "CAD Variant Triage Board", V),
    ("inline-inspection-drift-lens", "QUALITY", "Weld X-ray anomaly detector at 0.9997 AUROC",
     "5,490 held-out radiograph patches", "Inline Inspection Drift Lens", V),
    ("hydraulic-centerline-lens", "RELIABILITY", "False alarms from 21 of 30 down to 0",
     "2,205 real hydraulic test-rig cycles", "Hydraulic Centerline Lens", D),
    ("sheet-break-precursor-lab", "RELIABILITY", "Which alarms to trust with few failures",
     "124 real paper-machine sheet breaks", "Sheet-Break Precursor Lab", D),
    ("chiller-drift-console", "RELIABILITY", "8 plants carry half the excess cooling load",
     "474 real chilled-water plants", "Chiller Drift Console", D),
    ("actuator-thermal-margin", "RELIABILITY", "A virtual magnet sensor, 3× under the best published error",
     "185 hours of real motor test-bench data", "Actuator Thermal Margin", D),
    # strategy & markets
    ("automation-profit-hourglass", "MARKETS", "The 'hourglass' was mostly re-drawn segments",
     "14 years, 34 companies, 462 SEC filings", "Automation Profit Hourglass", V),
    ("industrial-pricing-power-lab", "MARKETS", "Margin forecasts 30% better than the rule of thumb",
     "2,603 held-out company-quarters", "Industrial Pricing Power Lab", V),
    ("industrial-software-takeout-lens", "MARKETS", "Who's next after a landmark take-out, and at what price",
     "856 companies' XBRL, 27 real take-outs", "Software Take-out Lens", V),
    ("capex-to-capacity-lens", "MARKETS", "Construction down 37%, backlog up 33%",
     "Census, Fed, BEA, EIA and SEC data", "Capital to Capacity", V),
    ("power-pipeline-realization", "ENERGY", "85 GW scheduled, about 45 GW on time",
     "11 years of federal generator filings", "Power Pipeline Realization", V),
    ("reshoring-ramp-atlas", "MARKETS", "Build speed, not money, limits reshoring",
     "312 US manufacturing industries", "Reshoring Ramp Atlas", V),
    ("factory-waterline", "MARKETS", "Upgrade or move? Answered for 310 industries",
     "public trade, cost and productivity data", "Factory Waterline", V),
    # AI operations
    ("agent-fleet-cascade", "AI OPS", "23% less per successful agent run",
     "4,448 real, published LLM agent runs", "Agent Fleet Cascade", D),
    ("process-ai-value-lab", "AI OPS", "Where AI pays back: ~$171k a year in P2P",
     "a 1.6-million-event purchase-order log", "Process AI Value Lab", D),
    ("leadtime-signals", "AI OPS", "Flagged 40% of recalls a median 87 days early",
     "8 years of NHTSA complaints, 177 investigations", "Lead Time", None),
    ("discharge-call-planner", "AI OPS", "Top 20% of calls reach 41% of readmissions",
     "24,744 held-out real hospital discharges", "Discharge Call Planner", D),
    ("earbud-pain-roadmap", "AI OPS", "A dead earbud costs 1.72 stars",
     "120,000 public reviews to a traced roadmap", "Earbud Pain-to-Roadmap", D),
    ("floorline", "AI OPS", "Shift handover + maintenance copilot",
     "SPC drift and SOP-vs-practice conflicts", "FloorLine", None),
]


def lab_url(slug, tmpl):
    return tmpl.format(slug) if tmpl else None


def mini(slug, track, head, data, name, has_demo):
    W, H = 420, 260
    pad, inner = 28, 420 - 56
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(name)}: {escape(head)}">',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M14 36V14h22" fill="none" stroke="{LIME}" stroke-opacity=".6" stroke-width="2" stroke-linecap="round"/>']
    p.append(t(pad + 8, 48, track, 13, LIME, 600, MONO, spacing=2.2))
    # lock + private label
    lx = W - pad
    p.append(t(lx, 48, "PRIVATE", 11, DIM, 500, MONO, anchor="end", spacing=2))
    kx = lx - text_width("PRIVATE", 11, True) - 2.2 * 7 - 16
    p.append(f'<rect x="{kx:.1f}" y="39" width="10" height="8" rx="1.5" fill="none" stroke="{DIM}" stroke-width="1.4"/>'
             f'<path d="M{kx+2.2:.1f} 39v-2.6a2.8 2.8 0 0 1 5.6 0V39" fill="none" stroke="{DIM}" stroke-width="1.4"/>')
    y = 92
    for line in wrap(head, 25, inner, 3):
        p.append(t(pad, y, line, 25, FG, 650, spacing=-0.5))
        y += 31
    y += 4
    for line in wrap(data, 17.5, inner, 2):
        p.append(t(pad, y, line, 17.5, MUTED))
        y += 23
    p.append(f'<rect x="{pad}" y="{H-58}" width="{inner}" height="1.2" fill="{LINE}"/>')
    p.append(t(pad, H - 26, name, 18.5, FG, 600))
    p.append(t(W - pad, H - 26, "LIVE DEMO →" if has_demo else "CODE PRIVATE", 12, LIME if has_demo else DIM, 600, MONO,
               anchor="end", spacing=1.6))
    p.append("</svg>")
    open(os.path.join(OUT, f"lab-{slug}.svg"), "w").write("\n".join(p))


# ---------------------------------------------------------------- recognition wall
AWARDS = [
    ("1st", "GalaxyGate track", "Coffee & Code AI hackathon 2026"),
    ("AWARD", "Comcast AI Award", "+ runner-up, Philly Codefest 2026"),
    ("TOP 15", "North America", "Global Student Entrepreneur Awds"),
    ("CHAMP", "Philadelphia", "GSEA 2026 city champion"),
    ("1st/100+", "Baiada Innovation", "Tournament, Drexel 2026"),
    ("WINNER", "Hult Prize", "Drexel campus, 2026"),
    ("TOP 300", "of 50,000", "AWS 10,000 AIdeas"),
    ("SCHOLAR", "Provost Scholar", "Nina Henderson, Drexel"),
]


def recognition():
    W, H = 1280, 420
    p = svg_open(W, H, "Recognition")
    p += frame(W, H)
    pad, gap = 40, 18
    cols, rows = 4, 2
    cw = (W - 2 * pad - (cols - 1) * gap) / cols
    ch = (H - 2 * pad - (rows - 1) * gap) / rows
    for i, (badge, a, b) in enumerate(AWARDS):
        r, c = divmod(i, cols)
        x, y = pad + c * (cw + gap), pad + r * (ch + gap)
        p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(t(x + 26, y + 64, badge, 30, LIME, 700, MONO, spacing=-0.5))
        p.append(t(x + 26, y + 112, a, 21, FG, 650))
        p.append(t(x + 26, y + 140, b, 15, DIM))
    save("recognition.svg", p)


# ---------------------------------------------------------------- stack strip
STACK = ["Claude", "Claude Code", "MCP", "Python", "TypeScript", "React", "Next.js", "FastAPI", "Supabase",
         "Postgres", "PyTorch", "LightGBM", "scikit-learn", "MuJoCo", "OpenCascade", "OR-Tools", "OpenAI", "Gemini",
         "AWS Bedrock", "Twilio", "ElevenLabs", "ESP32", "Vercel"]


def stack():
    W = 1280
    pad, gap, chip_h, size = 40, 12, 46, 17
    rows, cur, x = [], [], pad
    for s in STACK:
        w = text_width(s, size) + 40
        if x + w > W - pad:
            rows.append(cur)
            cur, x = [], pad
        cur.append((s, w))
        x += w + gap
    rows.append(cur)
    H = 2 * pad + 40 + len(rows) * chip_h + (len(rows) - 1) * gap
    p = svg_open(W, H, "Stack: " + ", ".join(STACK))
    p += frame(W, H)
    p.append(t(pad, pad + 14, "TOOLS I SHIP WITH", 13, DIM, 500, MONO, spacing=3))
    y = pad + 40
    for row in rows:
        x = pad
        for s, w in row:
            hl = s in ("Claude", "Claude Code", "Python")
            p.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chip_h}" rx="23" fill="{PANEL}" stroke="{LIME if hl else LINE}" stroke-opacity="{.7 if hl else 1}" stroke-width="1.5"/>')
            p.append(t(x + w / 2, y + 29, s, size, FG if hl else MUTED, 500, anchor="middle"))
            x += w + gap
        y += chip_h + gap
    save("stack.svg", p)


# ---------------------------------------------------------------- closing
def closing():
    W, H = 1280, 300
    p = svg_open(W, H, "Next chapter: open to AI deployment, solutions and automation roles.", glow("50%", "120%", ".7", ".22"))
    p += frame(W, H, True)
    p.append(t(W / 2, 92, "CHAPTER 06  ·  2027", 14, DIM, 500, MONO, anchor="middle", spacing=3))
    p.append(t(W / 2, 162, "The next chapter is unwritten.", 54, FG, 700, anchor="middle", spacing=-1.8))
    p.append(t(W / 2, 208, "Open to forward-deployed, solutions and automation engineering roles.", 21, MUTED, anchor="middle"))
    lw = text_width("OPEN TO WORK", 14, True) + 12 * 3 + 16
    lx = W / 2 - lw / 2
    p.append(f'<circle class="ring" cx="{lx + 4:.1f}" cy="252" r="5" fill="none" stroke="{LIME}" stroke-width="1.5"/>')
    p.append(f'<circle class="pulse" cx="{lx + 4:.1f}" cy="252" r="4.5" fill="{LIME}"/>')
    p.append(t(lx + 20, 257, "OPEN TO WORK", 14, LIME, 600, MONO, spacing=3))
    save("closing.svg", p)


if __name__ == "__main__":
    for f in os.listdir(OUT):
        if f.endswith(".svg"):
            os.remove(os.path.join(OUT, f))
    hero()
    timeline()
    chapter("00", "00", "2024–2025", "The shop floor", "Before the models, there were barrels, pipelines and a race car.")
    chapter("01", "01", "SPRING 2026", "First agents", "Voice agents that answer real phones. Agents that run on a schedule.")
    chapter("02", "02", "2026", "Founder mode", "Building companies, not just code.")
    chapter("03", "03", "NOV 2026", "The Industrial AI Lab", "31 builds. Real public data. Every number measured, none planted.")
    chapter("04", "04", "2026", "Receipts", "What the judges said.")
    chapter("05", "05", "ALWAYS", "The toolbox", "What I reach for.")
    origin()
    founder()
    for c in CARDS:
        card(*c)
    for slug, track, head, data, name, tmpl in LAB:
        mini(slug, track, head, data, name, tmpl is not None)
    recognition()
    stack()
    closing()
    print("built", len(os.listdir(OUT)), "svgs")
