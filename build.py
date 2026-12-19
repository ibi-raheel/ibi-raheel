"""Build the GitHub profile README art as a metro map: "The Ibi Line".

Every chapter of the journey is a line, every project a station.
All art is static SVG in assets/. Run:  python3 build.py  (writes assets/ and README.md)
"""
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)

BG, PANEL, EDGE = "#111317", "#181a20", "#262932"
FG, MUTED, DIM = "#f3f4f6", "#a2a6b0", "#737885"
RED = "#ff4f4f"
SIGN = "'Helvetica Neue',Helvetica,-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
BOARD = "#ffb02e"  # departure-board amber


class Line:
    def __init__(self, key, letter, name, color, ink, when):
        self.key, self.letter, self.name, self.color, self.ink, self.when = key, letter, name, color, ink, when


LINES = {
    "S": Line("S", "S", "Shop Floor Line", "#8a8f9c", "#ffffff", "2024–2025"),
    "A": Line("A", "A", "Agents Line", "#ff4f8b", "#ffffff", "Spring 2026"),
    "F": Line("F", "F", "Founder Line", "#9b6bff", "#ffffff", "2026"),
    "R": Line("R", "R", "Robotics Line", "#ffc233", "#111317", "Nov 2026"),
    "Q": Line("Q", "Q", "Quality Line", "#27c4e8", "#111317", "Nov 2026"),
    "M": Line("M", "M", "Markets Line", "#3ddc84", "#111317", "Nov 2026"),
    "O": Line("O", "O", "AI Ops Line", "#ff7a29", "#111317", "Nov 2026"),
}

V = "https://{}.vercel.app"
D = "https://ibiraheel.com/demos/{}/"
GH = "https://github.com/ibi-raheel/{}"

# (line, slug, map name, station name, headline, measured on, link, link label, private?)
STATIONS = [
    ("S", "exelon", "Exelon/BGE", "Exelon / BGE", "Gas transmission engineering co-op",
     "April to September 2024", None, "CO-OP", False),
    ("S", "stonhard", "Stonhard", "Stonhard", "Caught pigment drift the SOP missed",
     "A 2+ ΔE shift from unshaken barrels. Proved by DOE, fixed with an ERP tracker", None, "CO-OP", False),
    ("S", "fsae", "Formula SAE", "Formula SAE", "Lead designer on Drexel's race car",
     "Lean Six Sigma Green Belt along the way", None, "DREXEL", False),

    ("A", "vault", "Vault", "Vault Librarian", "1st place, GalaxyGate track: 2,746 messages in, 94 tokens out",
     "Memory that follows you across every model and agent", GH, "VIEW REPO", False),
    ("A", "ai-receptionist-v2", "Receptionist", "Emotion-aware dispatcher", "Every call answered, every lead captured",
     "A voice agent that hears how the caller feels", GH, "VIEW REPO", False),
    ("A", "aria-os", "Aria OS", "Aria OS", "139 personal outreach messages sent, 174 people tracked",
     "Five agents on a schedule; markdown files are the state", GH, "VIEW REPO", False),
    ("A", "leaseiq", "LeaseIQ", "LeaseIQ", "$15,538 a year found in two real leases",
     "A forensic audit of what a retail tenant shouldn't pay", GH, "VIEW REPO", False),
    ("A", "caferadar", "CafeRadar", "CafeRadar", "1,911 products and 6 commodity indexes tracked",
     "Nightly supplier scrapers for a café owner", GH, "VIEW REPO", False),
    ("A", "arcadia", "Arcadia", "Arcadia", "An MVP in six phases, then eight more",
     "A 2.5D multiplayer world with an AI scribe", GH, "VIEW REPO", False),

    ("F", "slate", "Slate CRE", "Slate CRE", "Interactive offering memos for CRE brokers",
     "A productized service: listing in, explorable OM out", "https://slatecre.co", "SLATECRE.CO", False),
    ("F", "luno", "LUNO", "LUNO", "A tabletop game master in a stone",
     "NFC Quest Stone. Provisional patent filed; Drexel Startup Fund", GH, "VIEW REPO", False),
    ("F", "parcel-scout", "Parcel Scout", "Parcel Scout", "Who really owns the building",
     "8 data sources, 4 counties, one ownership graph", GH, "VIEW REPO", False),

    ("R", "deployment-task-scout", "Task Scout", "Deployment Task Scout", "Which stations to automate first, with payback",
     "Trained on 85,000 real assembly steps", V, "LIVE DEMO", True),
    ("R", "pilot-task-scoper", "Pilot Scoper", "Pilot Task Scoper", "Promise 101 picks an hour, not 172",
     "Whole-body reach + 95,562 real robot episodes", D, "LIVE DEMO", True),
    ("R", "gripper-geometry-lab", "Gripper Lab", "Gripper Geometry Lab", "An AI that designs robot fingers",
     "MuJoCo on 550 scanned household objects", V, "LIVE DEMO", True),
    ("R", "tending-cell-layout-scout", "Tending Cell", "Tending Cell Layout Scout", "Where the robot stands: ~4 more parts a shift",
     "Real UR5e kinematics across 39 new CNC cells", V, "LIVE DEMO", True),
    ("R", "cobot-cell-stop-lens", "Cobot Stops", "Cobot Cell Stop Lens", "71% of stops come from one 4-second move",
     "Real UR3 cobot telemetry, 108 protective stops", D, "LIVE DEMO", True),
    ("R", "solar-build-window", "Solar Build", "Solar Build Window", "How many days a solar-build robot can really lift",
     "34 US plants, 21 years of hourly weather", V, "LIVE DEMO", True),
    ("R", "parcel-sort-cell-sizer", "Parcel Sort", "Parcel Sort Cell Sizer", "Average sizing left 3 of 6 stations a cell short",
     "Simulated on 899,387 real parcels", D, "LIVE DEMO", True),
    ("R", "takt-line-balancer", "Takt Balancer", "Takt Line Balancer", "An exact solver beat the textbook on 15 of 20 lines",
     "20 published benchmark assembly lines", D, "LIVE DEMO", True),
    ("R", "cycle-drift-sentinel", "Cycle Study", "Assembly Cycle Study", "Operators explain 57% of cycle-time variance",
     "217 real assembly cycles, 41 operators", V, "LIVE DEMO", True),

    ("Q", "cnc-process-window-lens", "CNC Window", "CNC Process-Window Lens", "About 20 good parts to re-trust CNC limits",
     "1,702 real production recordings, 3 mills", D, "LIVE DEMO", True),
    ("Q", "yield-root-cause-lens", "Yield Lens", "Yield Root-Cause Lens", "12 of 22 flagged signals were just a date",
     "1,567 units × 590 test signals each", D, "LIVE DEMO", True),
    ("Q", "lens-tolerance-yield", "Lens Yield", "Lens Tolerance Yield", "The RSS stack overstates yield by 11 points",
     "6,000 ray-traced phone-camera lens modules", D, "LIVE DEMO", True),
    ("Q", "cad-variant-triage-board", "CAD Triage", "CAD Variant Triage Board", "11.5% of near-identical CAD parts fail DFM",
     "Real DeepCAD solids, OpenCascade + FEA", V, "LIVE DEMO", True),
    ("Q", "inline-inspection-drift-lens", "X-ray Drift", "Inline Inspection Drift Lens", "A weld X-ray anomaly detector at 0.9997 AUROC",
     "5,490 held-out radiograph patches", V, "LIVE DEMO", True),
    ("Q", "hydraulic-centerline-lens", "Hydraulics", "Hydraulic Centerline Lens", "False alarms cut from 21 of 30 to zero",
     "2,205 real hydraulic test-rig cycles", D, "LIVE DEMO", True),
    ("Q", "sheet-break-precursor-lab", "Sheet Breaks", "Sheet-Break Precursor Lab", "Which alarms to trust with few failures",
     "124 real paper-machine sheet breaks", D, "LIVE DEMO", True),
    ("Q", "chiller-drift-console", "Chillers", "Chiller Drift Console", "8 plants carry half the excess cooling load",
     "474 real chilled-water plants", D, "LIVE DEMO", True),
    ("Q", "actuator-thermal-margin", "Motor Thermal", "Actuator Thermal Margin", "A virtual magnet sensor at 3× under the best published error",
     "185 hours of real motor test-bench data", D, "LIVE DEMO", True),

    ("M", "automation-profit-hourglass", "Hourglass", "Automation Profit Hourglass", "The profit 'hourglass' was mostly re-drawn segments",
     "14 years, 34 companies, 462 SEC filings", V, "LIVE DEMO", True),
    ("M", "industrial-pricing-power-lab", "Pricing Power", "Industrial Pricing Power Lab", "Margin forecasts 30% better than the rule of thumb",
     "2,603 held-out company-quarters", V, "LIVE DEMO", True),
    ("M", "industrial-software-takeout-lens", "Take-out", "Software Take-out Lens", "Who's next after a landmark take-out, and at what price",
     "856 companies' XBRL, 27 real take-outs", V, "LIVE DEMO", True),
    ("M", "capex-to-capacity-lens", "Capex", "Capital to Capacity", "Construction down 37% while backlog is up 33%",
     "Census, Fed, BEA, EIA and SEC data", V, "LIVE DEMO", True),
    ("M", "power-pipeline-realization", "Power Pipeline", "Power Pipeline Realization", "85 GW scheduled, about 45 GW on time",
     "11 years of federal generator filings", V, "LIVE DEMO", True),
    ("M", "reshoring-ramp-atlas", "Reshoring", "Reshoring Ramp Atlas", "Build speed, not money, limits reshoring",
     "312 US manufacturing industries", V, "LIVE DEMO", True),
    ("M", "factory-waterline", "Waterline", "Factory Waterline", "Upgrade or move? Answered for 310 industries",
     "Public trade, cost and productivity data", V, "LIVE DEMO", True),

    ("O", "agent-fleet-cascade", "Agent Fleet", "Agent Fleet Cascade", "23% less per successful agent run",
     "4,448 real, published LLM agent runs", D, "LIVE DEMO", True),
    ("O", "process-ai-value-lab", "Process AI", "Process AI Value Lab", "Where AI pays back: ~$171k a year in purchase-to-pay",
     "A 1.6-million-event purchase-order log", D, "LIVE DEMO", True),
    ("O", "leadtime-signals", "Lead Time", "Lead Time", "Caught 40% of defect probes a median 87 days early",
     "8 years of NHTSA vehicle-safety complaints", None, "PRIVATE", True),
    ("O", "discharge-call-planner", "Discharge", "Discharge Call Planner", "Top 20% of calls reach 41% of readmissions",
     "24,744 held-out real hospital discharges", D, "LIVE DEMO", True),
    ("O", "earbud-pain-roadmap", "Earbuds", "Earbud Pain-to-Roadmap", "A dead earbud costs 1.72 stars",
     "120,000 public reviews to a traced roadmap", D, "LIVE DEMO", True),
    ("O", "floorline", "FloorLine", "FloorLine", "A shift-handover and maintenance copilot",
     "SPC drift and SOP-vs-practice conflicts", None, "PRIVATE", True),
]


def stations(key):
    return [s for s in STATIONS if s[0] == key]


def link_of(s):
    tmpl = s[6]
    if not tmpl:
        return None
    return tmpl.format(s[1]) if "{}" in tmpl else tmpl


def width_of(s, size, mono=False):
    if mono:
        return len(s) * 0.61 * size
    w = 0.0
    for ch in s:
        if ch in "il.,:;'|!1 ()·/":
            w += 0.29
        elif ch in "mwMW@%":
            w += 0.86
        elif ch.isupper():
            w += 0.67
        elif ch.isdigit():
            w += 0.56
        else:
            w += 0.53
    return w * size


def wrap(s, size, width, max_lines):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if width_of(trial, size) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    if len(lines) > max_lines:
        raise ValueError(f"too long for {max_lines} lines: {s!r}")
    return lines


def t(x, y, s, size, fill, weight=400, family=SIGN, anchor="start", spacing=0, extra=""):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}{extra}>{escape(s)}</text>')


STYLE = ("<style>"
         "@keyframes run{to{stroke-dashoffset:-44}}.train{animation:run 1.4s linear infinite}"
         "@keyframes beat{0%,100%{opacity:1}50%{opacity:.25}}.beat{animation:beat 1.6s ease-in-out infinite}"
         "@keyframes ping{0%{transform:scale(1);opacity:.8}100%{transform:scale(3);opacity:0}}"
         ".ping{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}"
         "@keyframes flip{0%,92%{opacity:1}96%{opacity:.35}100%{opacity:1}}.flip{animation:flip 4s steps(1) infinite}"
         "</style>")


def open_svg(W, H, label):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label)}">',
            f"<defs>{STYLE}</defs>"]


def save(name, parts):
    parts.append("</svg>")
    open(os.path.join(OUT, name), "w").write("\n".join(parts))


def bullet(cx, cy, r, line, size=None):
    size = size or r * 1.15
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{line.color}"/>'
            + t(cx, cy + size * 0.36, line.letter, size, line.ink, 800, anchor="middle"))


def track(pts, color, width=12):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path class="train" d="{d}" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3" '
            f'stroke-dasharray="2 42" stroke-linecap="round"/>')


def stop(x, y, r=9):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{BG}" stroke-width="4"/>'


# ---------------------------------------------------------------- hero map
def hero():
    W, H = 1280, 900
    p = open_svg(W, H, "The Ibi Line: a metro map of Muhammad Ibrahim Raheel's work. Seven lines, 43 stations.")
    p.append(f'<rect width="{W}" height="{H}" rx="32" fill="{BG}"/>')
    p.append(t(56, 74, "MUHAMMAD IBRAHIM RAHEEL", 15, DIM, 700, spacing=4))
    p.append(t(52, 140, "The Ibi Line.", 66, FG, 800, spacing=-2.5))
    p.append(t(56, 180, "Engineer who builds businesses. Every project is a station; every field is a line.", 21, MUTED))
    keys = "SAFRQMO"
    for i, k in enumerate(keys):
        x = W - 56 - 14 - (len(keys) - 1 - i) * 40
        p.append(bullet(x, 66, 14, LINES[k], 15))
    p.append(t(W - 56, 112, "7 LINES  ·  43 STATIONS  ·  2024 → NOW", 13, DIM, 700, anchor="end", spacing=2.2))

    hub = (330, 560)
    rows = {"A": 270, "F": 350, "R": 450, "Q": 560, "M": 670, "O": 780}
    x_end = 1210
    p.append(track([(70, hub[1]), hub], LINES["S"].color))
    offs = {"A": 0, "F": 22, "R": 44, "M": 22, "O": 0}
    for k, y in rows.items():
        dy = y - hub[1]
        x0 = hub[0] + 34 + offs.get(k, 0)
        pts = [hub, (x0, hub[1]), (x0 + abs(dy), y), (x_end, y)] if dy else [hub, (x_end, y)]
        p.append(track(pts, LINES[k].color))
    for k, y in rows.items():
        sts = stations(k)[:6]
        n = len(sts)
        xa, xb = 690, 1120
        step = (xb - xa) / (n - 1) if n > 3 else 190
        for i, s in enumerate(sts):
            x = xa + i * step
            p.append(stop(x, y))
            up = i % 2 == 0
            p.append(t(x, y - 20 if up else y + 32, s[2], 14, "#dde0e6", 600, anchor="middle"))
        extra = len(stations(k)) - n
        p.append(bullet(x_end + 4, y, 17, LINES[k], 18))
        if extra:
            p.append(t(x_end + 4, y + 40, f"+{extra}", 13, DIM, 700, anchor="middle"))
    for x in (110, 190, 270):
        p.append(stop(x, hub[1]))
    p.append(t(110, hub[1] + 32, "Exelon/BGE", 14, "#dde0e6", 600, anchor="middle"))
    p.append(t(190, hub[1] - 20, "Stonhard", 14, "#dde0e6", 600, anchor="middle"))
    p.append(t(262, hub[1] + 32, "Formula SAE", 14, "#dde0e6", 600, anchor="middle"))
    p.append(f'<rect x="{hub[0]-30}" y="{hub[1]-30}" width="60" height="60" rx="30" fill="#fff" stroke="{BG}" stroke-width="5"/>')
    p.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="17" fill="{BG}"/>')
    p.append(t(hub[0] - 10, hub[1] - 44, "DREXEL ME", 14, FG, 800, anchor="middle", spacing=2.5))
    yx, yy = 1120, rows["O"]
    p.append(f'<circle class="ping" cx="{yx}" cy="{yy}" r="9" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    p.append(f'<circle cx="{yx}" cy="{yy}" r="9" fill="{RED}" stroke="{BG}" stroke-width="4"/>')
    p.append(t(yx, yy + 54, "YOU ARE HERE", 11, RED, 800, anchor="middle", spacing=1.8))
    p.append(f'<rect x="56" y="{H-58}" width="{W-112}" height="1.5" fill="{EDGE}"/>')
    p.append(t(56, H - 28, "31 LAB STATIONS  ·  29 LIVE DEMOS  ·  16 AGENTS SHIPPED  ·  6 HACKATHON WINS  ·  1 PROVISIONAL PATENT",
               13, MUTED, 700, spacing=1.6))
    save("map.svg", p)


# ---------------------------------------------------------------- line headers (in-car route diagram)
def line_header(k, chapter, blurb):
    L = LINES[k]
    sts = stations(k)
    W, H = 1280, 320
    p = open_svg(W, H, f"{L.name}: {len(sts)} stations.")
    p.append(f'<rect width="{W}" height="{H}" rx="28" fill="{L.color}"/>')
    p.append(f'<path d="M0 12H{W}V{H-28}a28 28 0 0 1-28 28H28a28 28 0 0 1-28-28Z" fill="{BG}"/>')
    p.append(bullet(88, 92, 32, L, 36))
    p.append(t(140, 82, f"CHAPTER {chapter}  ·  {L.when.upper()}  ·  {len(sts)} STATIONS", 13, DIM, 700, spacing=2.4))
    p.append(t(138, 122, L.name, 42, FG, 800, spacing=-1.4))
    p.append(t(W - 56, 122, blurb, 18, MUTED, 400, anchor="end"))
    y = 262
    x1, x2 = 90, W - 90
    p.append(track([(x1, y), (x2, y)], L.color, 10))
    n = len(sts)
    for i, s in enumerate(sts):
        x = x1 + 40 + (x2 - x1 - 80) * (i / (n - 1) if n > 1 else 0.5)
        p.append(stop(x, y, 8))
        p.append(t(x + 4, y - 22, s[2], 15, "#dde0e6", 600, extra=f' transform="rotate(-32 {x + 4:.1f} {y - 22:.1f})"'))
    save(f"line-{k}.svg", p)


# ---------------------------------------------------------------- station cards
def station_card(idx, s):
    k, slug, short, name, head, data, tmpl, label, private = s
    L = LINES[k]
    W, H = 420, 300
    pad, inner = 28, 420 - 56
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(name)}: {escape(head)}. {escape(data)}.">',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{PANEL}" stroke="{EDGE}" stroke-width="2"/>',
         f'<path d="M1 21a20 20 0 0 1 20-20h{W-42}a20 20 0 0 1 20 20v9H1z" fill="{L.color}"/>']
    p.append(bullet(pad + 15, 66, 15, L, 16))
    p.append(t(pad + 40, 71, f"STATION {idx:02d}", 12.5, DIM, 700, spacing=2))
    if private:
        rx = W - pad
        p.append(t(rx, 71, "PRIVATE", 11.5, DIM, 700, anchor="end", spacing=1.8))
        kx = rx - width_of("PRIVATE", 11.5) - 1.8 * 7 - 14
        p.append(f'<rect x="{kx:.1f}" y="62" width="10" height="8" rx="1.5" fill="none" stroke="{DIM}" stroke-width="1.4"/>'
                 f'<path d="M{kx+2.2:.1f} 62v-2.6a2.8 2.8 0 0 1 5.6 0V62" fill="none" stroke="{DIM}" stroke-width="1.4"/>')
    y = 116
    for line in wrap(head, 24, inner, 3):
        p.append(t(pad, y, line, 24, FG, 700, spacing=-0.4))
        y += 30
    y += 4
    for line in wrap(data, 16, inner, 2):
        p.append(t(pad, y, line, 16, MUTED))
        y += 21
    p.append(f'<rect x="{pad}" y="{H-60}" width="{inner}" height="1.2" fill="{EDGE}"/>')
    lab_w = width_of(f"{label} →", 12.5) + 1.4 * len(label)
    ns = 18
    while width_of(name, ns) + lab_w + 14 > inner and ns > 14:
        ns -= 0.5
    p.append(t(pad, H - 27, name, ns, FG, 700))
    if tmpl:
        p.append(t(W - pad, H - 27, f"{label} →", 12.5, L.color, 800, anchor="end", spacing=1.4))
    else:
        p.append(t(W - pad, H - 27, label, 12.5, DIM, 700, anchor="end", spacing=1.4))
    p.append("</svg>")
    open(os.path.join(OUT, f"st-{slug}.svg"), "w").write("\n".join(p))


# ---------------------------------------------------------------- departure board (awards)
AWARDS = [
    ("2026", "GALAXYGATE TRACK", "COFFEE & CODE AI HACK", "1ST"),
    ("2026", "COMCAST AI AWARD", "PHILLY CODEFEST", "+RUNNER-UP"),
    ("2026", "STUDENT ENTREPRENEUR AWDS", "NORTH AMERICA", "TOP 15"),
    ("2026", "GSEA PHILADELPHIA", "CITY CHAMPION", "1ST"),
    ("2026", "BAIADA INNOVATION", "DREXEL, 100+ TEAMS", "1ST"),
    ("2026", "HULT PRIZE", "DREXEL CAMPUS", "WINNER"),
    ("2026", "AWS 10,000 AIDEAS", "OF 50,000", "TOP 300"),
    ("NOW", "NINA HENDERSON", "PROVOST SCHOLAR", "HONOR"),
]


def board():
    W = 1280
    row_h, top = 54, 136
    H = top + len(AWARDS) * row_h + 40
    p = open_svg(W, H, "Departures board of awards: " + "; ".join(f"{a[1]} {a[2]} {a[3]}" for a in AWARDS))
    p.append(f'<rect width="{W}" height="{H}" rx="28" fill="#0a0a0b"/>')
    p.append(f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="16" fill="none" stroke="#24252a" stroke-width="2"/>')
    p.append(t(56, 80, "DEPARTURES", 30, BOARD, 800, MONO, spacing=6))
    p.append(t(W - 56, 80, "HONOURS · ALL ON TIME", 14, "#8a6a2a", 700, MONO, anchor="end", spacing=3))
    cw = 17.6
    counts = [4, 25, 21, 10]
    cols, x = [], 56
    for h, c in zip(["YEAR", "DESTINATION", "VIA", "STATUS"], counts):
        cols.append((x, h, c * cw))
        x += c * cw + 30
    for x, h, _ in cols:
        p.append(t(x - 4, 118, h, 12, "#7a6230", 700, MONO, spacing=3))
    for i, row in enumerate(AWARDS):
        y = top + i * row_h
        for (x, _, w), txt in zip(cols, row):
            for j in range(round(w / cw)):
                p.append(f'<rect x="{x - 4 + j * cw:.1f}" y="{y}" width="{cw - 2.6:.1f}" height="{row_h - 12}" rx="2.5" fill="#1a1a1d"/>')
            p.append(f'<rect x="{x - 4}" y="{y + (row_h - 12) / 2:.1f}" width="{w}" height="1.2" fill="#0a0a0b"/>')
            status = x == cols[3][0]
            body = ""
            for j, ch in enumerate(txt):
                body += t(x - 4 + j * cw + (cw - 2.6) / 2, y + 29, ch, 19, "#ffd36b" if status else BOARD, 700, MONO, anchor="middle")
            p.append(f'<g class="flip">{body}</g>' if status else body)
    save("board.svg", p)


# ---------------------------------------------------------------- rolling stock (stack)
STACK = ["Claude", "Claude Code", "MCP", "Python", "TypeScript", "React", "Next.js", "FastAPI", "Supabase",
         "Postgres", "PyTorch", "LightGBM", "scikit-learn", "MuJoCo", "OpenCascade", "OR-Tools", "OpenAI", "Gemini",
         "AWS Bedrock", "Twilio", "ElevenLabs", "ESP32", "Vercel"]


def stack():
    W = 1280
    pad, gap, chip_h, size = 48, 12, 46, 17
    palette = [LINES[k].color for k in "AFRQMO"]
    rows, cur, x = [], [], pad
    for s in STACK:
        w = width_of(s, size) + 58
        if x + w > W - pad:
            rows.append(cur)
            cur, x = [], pad
        cur.append((s, w))
        x += w + gap
    rows.append(cur)
    H = 2 * pad + 46 + len(rows) * chip_h + (len(rows) - 1) * gap
    p = open_svg(W, H, "Rolling stock: " + ", ".join(STACK))
    p.append(f'<rect width="{W}" height="{H}" rx="28" fill="{BG}"/>')
    p.append(t(pad, pad + 16, "ROLLING STOCK", 14, DIM, 700, spacing=3.5))
    y, n = pad + 46, 0
    for row in rows:
        x = pad
        for s, w in row:
            c = palette[n % len(palette)]
            n += 1
            p.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chip_h}" rx="23" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>')
            p.append(f'<circle cx="{x + 23:.1f}" cy="{y + chip_h / 2}" r="6" fill="{c}"/>')
            p.append(t(x + 38, y + 29, s, size, "#e3e5ea", 600))
            x += w + gap
        y += chip_h + gap
    save("stack.svg", p)


# ---------------------------------------------------------------- next train
def next_train():
    W, H = 1280, 300
    p = open_svg(W, H, "Next train: chapter 06, 2027. Open to forward-deployed, solutions and automation engineering roles.")
    p.append(f'<rect width="{W}" height="{H}" rx="28" fill="#0a0a0b"/>')
    p.append(f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="16" fill="none" stroke="#24252a" stroke-width="2"/>')
    p.append(t(56, 82, "NEXT TRAIN", 16, "#8a6a2a", 700, MONO, spacing=4))
    p.append(t(56, 150, "CHAPTER 06 · 2027", 52, BOARD, 800, MONO, spacing=4))
    p.append(t(58, 196, "Open to forward-deployed, solutions and automation engineering roles.", 21, "#c9a35a", 400))
    p.append('<circle class="beat" cx="66" cy="244" r="7" fill="#3ddc84"/>')
    p.append(t(84, 250, "NOW BOARDING", 16, "#3ddc84", 800, MONO, spacing=3))
    y = 244
    p.append(f'<line x1="400" y1="{y}" x2="{W-60}" y2="{y}" stroke="#2a2a2e" stroke-width="10" stroke-linecap="round"/>')
    p.append(f'<line class="train" x1="400" y1="{y}" x2="{W-60}" y2="{y}" stroke="{BOARD}" stroke-opacity=".8" stroke-width="3" stroke-dasharray="2 42"/>')
    for k, x in zip("SAFRQMO", range(470, W - 60, 110)):
        p.append(bullet(x, y, 15, LINES[k], 16))
    save("next.svg", p)


# ---------------------------------------------------------------- README
LINKS = ('**[ibiraheel.com](https://ibiraheel.com)** &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/muhammad-i-raheel/)'
         ' &nbsp;·&nbsp; [ir336@drexel.edu](mailto:ir336@drexel.edu)')

CHAPTERS = [
    ("S", "00", "Where the work is physical.",
     "I'm a mechanical engineer first. Before I wrote an agent, I was standing next to gas lines, paint barrels and a race car, learning that the expensive problems hide in plain sight on the floor."),
    ("A", "01", "Software that does the work.",
     "Then I started teaching software to do the work: voice agents that pick up real phones, agents that run on a schedule, and products built end to end with agentic workflows."),
    ("F", "02", "Owning the problem, not just the code.",
     "Shipping code wasn't enough. I wanted to own the customer and the outcome."),
    ("R", "03", "Robots, cells and lines.",
     "Then I went back to the factory with real public data. Every station below is a question a robotics or automation team actually asks, answered with a measured number and a live demo. **The code stays private; the results don't.**"),
    ("Q", "03", "Quality, yield and reliability.",
     "Same rules on this line: real data, measured answers, nothing planted."),
    ("M", "03", "The money behind the machines.",
     "Filings, prices and federal data, read by models and checked against simple baselines."),
    ("O", "03", "AI inside the operation.",
     "Where AI actually pays back once it's inside a real process, and what it costs when it doesn't."),
]


def grid(items):
    n = len(items)
    rows = [3] * (n // 3) if n % 3 == 0 else ([3] * ((n - 4) // 3) + [2, 2] if n % 3 == 1 else [3] * (n // 3) + [2])
    out, i = [], 0
    for r in rows:
        cells = []
        for s in items[i:i + r]:
            img = f'<img src="assets/st-{s[1]}.svg" alt="{escape(s[3])}: {escape(s[4])}. {escape(s[5])}." width="32%">'
            url = link_of(s)
            cells.append(f'<a href="{url}">{img}</a>' if url else img)
        out.append('<p align="center">\n' + "\n".join(cells) + "\n</p>")
        i += r
    return "\n".join(out)


def readme():
    parts = [f'''<div align="center">

<img src="assets/map.svg" alt="The Ibi Line: a metro map of Muhammad Ibrahim Raheel's work, from the shop floor through Drexel mechanical engineering into agents, founder work, robotics, quality, markets and AI operations." width="100%">

<br><br>

{LINKS}

</div>

<br>
''']
    for k, ch, blurb, text in CHAPTERS:
        sts = stations(k)
        parts.append(f'<img src="assets/line-{k}.svg" alt="{LINES[k].name}, chapter {ch}: {", ".join(s[3] for s in sts)}." width="100%">\n\n'
                     f'{text}\n\n{grid(sts)}\n')
        if k == "A":
            parts.append('''<details>
<summary><b>Other stops on this line</b></summary>
<br>

- [SG CPA voice receptionist](https://github.com/ibi-raheel/sg-receptionist): after-hours calls answered, zero hallucinated answers
- [Plushie](https://github.com/ibi-raheel/plushie): a plushie that talks back
- [Drexel ELO Recommender](https://github.com/ibi-raheel/elo-recommender): 2,429 opportunities crawled and classified
- [Ahbab feasibility builder](https://github.com/ibi-raheel/ahbab-feasibility-dashboard): reproduces a feasibility study to the rupee
- [One Rainy Day](https://github.com/ibi-raheel/One-rainy-day): café cost per serving, recalculated live

</details>
''')
        parts.append("<br>\n")
    parts.append(f'''<img src="assets/board.svg" alt="Departures board of awards: GalaxyGate track 1st, Coffee and Code AI hackathon; Comcast AI Award and runner-up, Philly Codefest; Top 15 North America, Global Student Entrepreneur Awards; GSEA Philadelphia champion; 1st of 100+ teams, Baiada Innovation Tournament; Hult Prize Drexel campus winner; Top 300 of 50,000, AWS 10,000 AIdeas; Nina Henderson Provost Scholar." width="100%">

<br>

<img src="assets/stack.svg" alt="Rolling stock: {", ".join(STACK)}." width="100%">

<br>

<img src="assets/next.svg" alt="Next train: chapter 06, 2027. Open to forward-deployed, solutions and automation engineering roles." width="100%">

<div align="center">

<br>

{LINKS}

<sub>29 of the 31 lab stations open a live demo. The code is private on purpose.</sub>

</div>
''')
    open(os.path.join(ROOT, "README.md"), "w").write("\n".join(parts))


if __name__ == "__main__":
    for f in os.listdir(OUT):
        if f.endswith(".svg"):
            os.remove(os.path.join(OUT, f))
    hero()
    for k, ch, blurb, _ in CHAPTERS:
        line_header(k, ch, blurb)
    for i, s in enumerate(STATIONS, 1):
        station_card(i, s)
    board()
    stack()
    next_train()
    readme()
    print("built", len(os.listdir(OUT)), "svgs")
