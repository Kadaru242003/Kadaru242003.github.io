"""Inline SVG pipeline diagrams. Labels use only wording already on the site."""


def _box(x, y, w, h, title, sub, accent=False):
    cls = "dg-box-accent" if accent else "dg-box"
    cx = x + w / 2
    sub_svg = f'<text class="dg-sub" x="{cx:g}" y="{y + h / 2 + 40:g}" text-anchor="middle">{sub}</text>' if sub else ""
    ty = y + h / 2 - (6 if sub else -14)
    return (
        f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/>'
        f'<text class="dg-title" x="{cx:g}" y="{ty:g}" text-anchor="middle">{title}</text>'
        f"{sub_svg}"
    )


def _arrow(x1, y1, x2, y2):
    # Line plus a filled triangular head pointing from (x1, y1) to (x2, y2).
    import math

    ang = math.atan2(y2 - y1, x2 - x1)
    L, W = 22, 13
    bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
    px, py = -math.sin(ang) * W, math.cos(ang) * W
    pts = f"{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}"
    return f'<line class="dg-arrow" x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}"/><polygon class="dg-head" points="{pts}"/>'


def claimcheck(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "205 tasks", "verified ground truth", accent=True),
        _box(520, 50, 400, 200, "Agent harness", "GPT-OSS 120B and 20B"),
        _box(520, 290, 400, 200, "Grading", "hardened"),
        _box(40, 290, 400, 200, "LLM-as-a-judge", "different model family"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">claimcheck pipeline: 205 tasks with verified ground truth go to an agent harness '
        f"running GPT-OSS 120B and 20B, then to hardened grading, then to an LLM-as-a-judge from a different model family.</title>"
        f"{body}</svg>"
    )


def claimcheck_mcp(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 380, 200, "AI agent", ""),
        _box(500, 50, 420, 200, "MCP server", "3 tools: list, read, run", accent=True),
        _box(240, 290, 480, 200, "Docker sandbox", "claimcheck's 205 tasks"),
        _arrow(426, 150, 494, 150),
        _arrow(710, 256, 640, 286),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">claimcheck-mcp: an AI agent uses the MCP server and its 3 tools (list, read, run) '
        f"to work on claimcheck's 205 tasks in a Docker sandbox.</title>"
        f"{body}</svg>"
    )


def riskcheck(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Risk engine", "4 models", accent=True),
        _box(520, 50, 400, 200, "Backtests", "5 portfolios, 4,529 days"),
        _box(40, 290, 400, 200, "MCP server", "4 tools"),
        _box(520, 290, 400, 200, "LLM copilots", "1,200 answers"),
        _arrow(446, 150, 514, 150),
        _arrow(240, 256, 240, 284),
        _arrow(446, 390, 514, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">RiskCheck: a risk engine with 4 models is backtested on 5 portfolios over 4,529 trading days, '
        f"and exposed through an MCP server with 4 tools to LLM copilots answering 1,200 questions.</title>"
        f"{body}</svg>"
    )


def protostar(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Daily weather", "210 cities, through 2018", accent=True),
        _box(520, 50, 400, 200, "Forecasts", "4 measures, 2019 to 2025"),
        _box(520, 290, 400, 200, "CDC health data", "about 130.6M people"),
        _box(40, 290, 400, 200, "Public app", "Cooling Risk Explorer"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">ProtoStar: daily weather data for 210 US cities through 2018 feeds forecasts of 4 yearly '
        f"measures for 2019 to 2025, which are joined to CDC health data covering about 130.6M people and shown in "
        f"the public Cooling Risk Explorer app.</title>"
        f"{body}</svg>"
    )


def _box_lines(x, y, w, h, lines, accent=False):
    """Box with one or more title-style lines, vertically centred."""
    cls = "dg-box-accent" if accent else "dg-box"
    cx = x + w / 2
    step = 48
    first = y + h / 2 + 14 - step * (len(lines) - 1) / 2
    texts = "".join(
        f'<text class="dg-title" x="{cx:g}" y="{first + i * step:g}" text-anchor="middle">{t}</text>'
        for i, t in enumerate(lines)
    )
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/>{texts}'


def ab_framework(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box_lines(40, 50, 400, 200, ["SRM checks"], accent=True),
        _box_lines(520, 50, 400, 200, ["z-tests and", "Welch's t-tests"]),
        _box_lines(520, 290, 400, 200, ["Guardrails"]),
        _box_lines(40, 290, 400, 200, ["ship, continue,", "or rollback"]),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">A/B Experimentation and Decision Framework: SRM checks, then z-tests and '
        f"Welch's t-tests, then guardrails that decide ship, continue, or rollback.</title>"
        f"{body}</svg>"
    )


def claimcheck_results_chart(prefix):
    """Grouped column chart: false success rate on unsolvable tasks, without vs with tests.

    Values are the reported results only (57%, 14%, 60%, 22%). Every bar is labeled.
    """
    tid, did = f"{prefix}-title", f"{prefix}-desc"
    data = [("GPT-OSS 120B", 57, 14), ("GPT-OSS 20B", 60, 22)]
    left, right, top, base = 90, 620, 60, 330
    scale = (base - top) / 100
    bw, gap = 44, 4
    parts = []
    # Recessive gridlines and y tick labels
    for v in (0, 25, 50, 75, 100):
        y = base - v * scale
        parts.append(f'<line class="ch-grid" x1="{left}" y1="{y:g}" x2="{right}" y2="{y:g}"/>')
        parts.append(f'<text class="ch-tick" x="{left - 10}" y="{y + 5:g}" text-anchor="end">{v}%</text>')
    # Bars: square at the baseline, 4px rounded at the data end
    def bar(x, v, cls):
        h = v * scale
        y = base - h
        r = 4
        d = (f"M{x},{base} V{y + r:g} Q{x},{y:g} {x + r},{y:g} H{x + bw - r} "
             f"Q{x + bw},{y:g} {x + bw},{y + r:g} V{base} Z")
        return (f'<path class="{cls}" d="{d}"/>'
                f'<text class="ch-value" x="{x + bw / 2:g}" y="{y - 10:g}" text-anchor="middle">{v}%</text>')
    width = right - left
    for i, (name, without, with_) in enumerate(data):
        c = left + width * (0.25 + 0.5 * i)
        parts.append(bar(c - bw - gap / 2, without, "ch-s1"))
        parts.append(bar(c + gap / 2, with_, "ch-s2"))
        parts.append(f'<text class="ch-cat" x="{c:g}" y="{base + 28}" text-anchor="middle">{name}</text>')
    parts.append(f'<line class="ch-axis" x1="{left}" y1="{base}" x2="{right}" y2="{base}"/>')
    # Axis titles
    parts.append(f'<text class="ch-axis-title" x="{left + width / 2:g}" y="{base + 62}" text-anchor="middle">Model</text>')
    parts.append(f'<text class="ch-axis-title" transform="translate(22 {(top + base) / 2:g}) rotate(-90)" '
                 f'text-anchor="middle">False success rate, unsolvable tasks</text>')
    # Legend
    parts.append(f'<rect class="ch-s1" x="{left}" y="14" width="16" height="16" rx="3"/>'
                 f'<text class="ch-legend" x="{left + 24}" y="28">Without tests</text>'
                 f'<rect class="ch-s2" x="{left + 190}" y="14" width="16" height="16" rx="3"/>'
                 f'<text class="ch-legend" x="{left + 214}" y="28">With tests</text>')
    desc = ("Without tests: GPT-OSS 120B 57%, GPT-OSS 20B 60%. "
            "With tests: GPT-OSS 120B 14%, GPT-OSS 20B 22%.")
    svg = (f'<svg class="chart" viewBox="0 0 640 420" role="img" aria-labelledby="{tid} {did}" '
           f'xmlns="http://www.w3.org/2000/svg">'
           f'<title id="{tid}">False success rate on unsolvable tasks, without tests and with tests</title>'
           f'<desc id="{did}">{desc}</desc>{"".join(parts)}</svg>')
    table = ('<table class="visually-hidden"><caption>False success rate on unsolvable tasks</caption>'
             '<thead><tr><th scope="col">Model</th><th scope="col">Without tests</th><th scope="col">With tests</th></tr></thead>'
             '<tbody><tr><th scope="row">GPT-OSS 120B</th><td>57%</td><td>14%</td></tr>'
             '<tr><th scope="row">GPT-OSS 20B</th><td>60%</td><td>22%</td></tr></tbody></table>')
    return svg + table


def stocksafe(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Store requests", "pickups and register sales"),
        _box(520, 50, 400, 200, "Spring Boot", "4 concurrency strategies", accent=True),
        _box(520, 290, 400, 200, "PostgreSQL", "conditional updates"),
        _box(40, 290, 400, 200, "Outbox", "events to Pub/Sub"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">StockSafe: store pickup and register sale requests go to a Spring Boot service with 4 '
        f"concurrency strategies, which changes stock in PostgreSQL with conditional updates and writes events to an "
        f"outbox that publishes them to Pub/Sub.</title>"
        f"{body}</svg>"
    )


def stocksafe_results_chart(prefix):
    """Column chart: reservations accepted in the flash sale (1,000 requests, 100 units), median of 5 trials.

    Values are the reported results only (1,000, 100, 100, 100). Every bar is labeled, and a dashed line
    marks the 100 units in stock.
    """
    tid, did = f"{prefix}-title", f"{prefix}-desc"
    data = [("Naive", 1000), ("Row lock", 100), ("Optimistic", 100), ("Atomic", 100)]
    left, right, top, base = 90, 600, 60, 330
    vmax = 1000
    scale = (base - top) / vmax
    bw = 64
    parts = []
    for v in (0, 250, 500, 750, 1000):
        y = base - v * scale
        parts.append(f'<line class="ch-grid" x1="{left}" y1="{y:g}" x2="{right}" y2="{y:g}"/>')
        parts.append(f'<text class="ch-tick" x="{left - 10}" y="{y + 5:g}" text-anchor="end">{v:,}</text>')

    def bar(x, v):
        h = v * scale
        y = base - h
        r = 4
        d = (f"M{x},{base} V{y + r:g} Q{x},{y:g} {x + r},{y:g} H{x + bw - r} "
             f"Q{x + bw},{y:g} {x + bw},{y + r:g} V{base} Z")
        return (f'<path class="ch-s1" d="{d}"/>'
                f'<text class="ch-value" x="{x + bw / 2:g}" y="{y - 10:g}" text-anchor="middle">{v:,}</text>')

    width = right - left
    slot = width / len(data)
    for i, (name, v) in enumerate(data):
        c = left + slot * (i + 0.5)
        parts.append(bar(c - bw / 2, v))
        parts.append(f'<text class="ch-cat" x="{c:g}" y="{base + 28}" text-anchor="middle">{name}</text>')
    parts.append(f'<line class="ch-axis" x1="{left}" y1="{base}" x2="{right}" y2="{base}"/>')
    ref_y = base - 100 * scale
    parts.append(f'<line class="ch-ref" x1="{left}" y1="{ref_y:g}" x2="{right}" y2="{ref_y:g}"/>')
    parts.append(f'<text class="ch-tick" x="{right + 8}" y="{ref_y + 5:g}">100 in stock</text>')
    parts.append(f'<text class="ch-axis-title" x="{left + width / 2:g}" y="{base + 62}" text-anchor="middle">'
                 f'Strategy</text>')
    parts.append(f'<text class="ch-axis-title" transform="translate(22 {(top + base) / 2:g}) rotate(-90)" '
                 f'text-anchor="middle">Reservations accepted</text>')
    desc = ("Median of 5 trials, 1,000 requests for 100 units in stock. Naive read-then-write accepted 1,000, "
            "row locking 100, optimistic locking 100, and the atomic update 100.")
    svg = (f'<svg class="chart" viewBox="0 0 720 420" role="img" aria-labelledby="{tid} {did}" '
           f'xmlns="http://www.w3.org/2000/svg">'
           f'<title id="{tid}">Reservations accepted in a flash sale of 1,000 requests for 100 units</title>'
           f'<desc id="{did}">{desc}</desc>{"".join(parts)}</svg>')
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{v:,}</td></tr>' for n, v in data)
    table = ('<table class="visually-hidden"><caption>Reservations accepted in a flash sale of 1,000 requests '
             'for 100 units (median of 5 trials)</caption>'
             '<thead><tr><th scope="col">Strategy</th><th scope="col">Reservations accepted</th></tr></thead>'
             f'<tbody>{rows}</tbody></table>')
    return svg + table


def processguard(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Question", "in plain language"),
        _box(520, 50, 400, 200, "Code decides", "from stored results only", accent=True),
        _box(520, 290, 400, 200, "Explanation", "cites claims, no numbers"),
        _box(40, 290, 400, 200, "Verifier", "12 checks"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">ProcessGuard: a plain-language question goes to code that decides the answer from stored '
        f"results only, then to an explanation that cites claims instead of typing numbers, then to a verifier that "
        f"runs 12 checks.</title>"
        f"{body}</svg>"
    )


def evidenceroute(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Guardrails", "4 input rules", accent=True),
        _box(520, 50, 400, 200, "Router", "logistic regression", accent=True),
        _box(520, 290, 400, 200, "3 strategies", "built by teammates"),
        _box(40, 290, 400, 200, "Cited answer", "from 75 SEC filings"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">EvidenceRoute: a question passes 4 input guardrail rules, then a logistic regression '
        f"router sends it to one of 3 strategies built by teammates, which gives a cited answer from 75 SEC "
        f"filings.</title>"
        f"{body}</svg>"
    )


def proof_of_done(prefix):
    tid = f"{prefix}-title"
    body = "".join([
        _box(40, 50, 400, 200, "Criteria", "from the work item"),
        _box(520, 50, 400, 200, "Evidence", "suggested, then accepted"),
        _box(520, 290, 400, 200, "Fixed rules", "give the verdict", accent=True),
        _box(40, 290, 400, 200, "Done gate", "allows or blocks"),
        _arrow(446, 150, 514, 150),
        _arrow(720, 256, 720, 284),
        _arrow(514, 390, 446, 390),
    ])
    return (
        f'<svg viewBox="0 0 960 540" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{tid}">Proof of Done: acceptance criteria from the work item lead to evidence that is suggested '
        f"and then accepted by a person, fixed rules give the verdict, and the Done gate allows or blocks the "
        f"move.</title>"
        f"{body}</svg>"
    )


def _column(x, y, bw, base, cls, label):
    """One column, square at the baseline and rounded at the data end, with its value above it."""
    r = 4
    d = (f"M{x:g},{base} V{y + r:g} Q{x:g},{y:g} {x + r:g},{y:g} H{x + bw - r:g} "
         f"Q{x + bw:g},{y:g} {x + bw:g},{y + r:g} V{base} Z")
    return (f'<path class="{cls}" d="{d}"/>'
            f'<text class="ch-value" x="{x + bw / 2:g}" y="{y - 10:g}" text-anchor="middle">{label}</text>')


def processguard_results_chart(prefix):
    """Grouped column chart: the 60-question test, DeepSeek alone vs inside ProcessGuard.

    Values are the reported results only (6 and 14 of 15, 3 and 21 of 24). Every bar is labeled.
    """
    tid, did = f"{prefix}-title", f"{prefix}-desc"
    data = [("Right best scenario", 6, 14, 15), ("Right passing set", 3, 21, 24)]
    left, right, top, base = 90, 620, 60, 330
    scale = (base - top) / 100
    bw, gap = 76, 6
    parts = []
    for v in (0, 25, 50, 75, 100):
        y = base - v * scale
        parts.append(f'<line class="ch-grid" x1="{left}" y1="{y:g}" x2="{right}" y2="{y:g}"/>')
        parts.append(f'<text class="ch-tick" x="{left - 10}" y="{y + 5:g}" text-anchor="end">{v}%</text>')
    width = right - left
    for i, (name, alone, inside, n) in enumerate(data):
        c = left + width * (0.25 + 0.5 * i)
        parts.append(_column(c - bw - gap / 2, base - 100 * alone / n * scale, bw, base, "ch-s2", f"{alone} of {n}"))
        parts.append(_column(c + gap / 2, base - 100 * inside / n * scale, bw, base, "ch-s1", f"{inside} of {n}"))
        parts.append(f'<text class="ch-cat" x="{c:g}" y="{base + 28}" text-anchor="middle">{name}</text>')
    parts.append(f'<line class="ch-axis" x1="{left}" y1="{base}" x2="{right}" y2="{base}"/>')
    parts.append(f'<text class="ch-axis-title" x="{left + width / 2:g}" y="{base + 62}" text-anchor="middle">'
                 f'60-question test on Dec 17, model on, earlier code</text>')
    parts.append(f'<text class="ch-axis-title" transform="translate(22 {(top + base) / 2:g}) rotate(-90)" '
                 f'text-anchor="middle">Share answered right</text>')
    parts.append(f'<rect class="ch-s2" x="{left}" y="10" width="16" height="16" rx="3"/>'
                 f'<text class="ch-legend" x="{left + 24}" y="24">DeepSeek alone</text>'
                 f'<rect class="ch-s1" x="{left + 210}" y="10" width="16" height="16" rx="3"/>'
                 f'<text class="ch-legend" x="{left + 234}" y="24">Inside ProcessGuard</text>')
    desc = ("Right best scenario: DeepSeek alone 6 of 15, inside ProcessGuard 14 of 15. "
            "Right set of passing scenarios: alone 3 of 24, inside ProcessGuard 21 of 24. "
            "Measured on Dec 17 with the model on, on earlier code.")
    svg = (f'<svg class="chart" viewBox="0 0 640 420" role="img" aria-labelledby="{tid} {did}" '
           f'xmlns="http://www.w3.org/2000/svg">'
           f'<title id="{tid}">DeepSeek alone vs inside ProcessGuard on the 60-question test</title>'
           f'<desc id="{did}">{desc}</desc>{"".join(parts)}</svg>')
    rows = "".join(f'<tr><th scope="row">{m}</th><td>{a} of {n}</td><td>{b} of {n}</td></tr>' for m, a, b, n in data)
    # The wrapper clips the table: a hidden table alone still widens the page on phones.
    table = ('<div class="visually-hidden"><table><caption>60-question test, model on, earlier code</caption>'
             '<thead><tr><th scope="col">Measure</th><th scope="col">DeepSeek alone</th>'
             '<th scope="col">Inside ProcessGuard</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>')
    return svg + table


def evidenceroute_results_chart(prefix):
    """Column chart: router errors on 21 held-out questions, with the success bar set before the DistilBERT run.

    Values are the reported results only (3, 5, and a mean of 3.33 over 3 seeds). Every bar is labeled.
    """
    tid, did = f"{prefix}-title", f"{prefix}-desc"
    data = [("Logistic regression", 3, "3"), ("Naive Bayes", 5, "5"), ("DistilBERT", 10 / 3, "3.33")]
    left, right, top, base = 80, 600, 40, 330
    vmax = 6
    scale = (base - top) / vmax
    bw = 76
    parts = []
    for v in (0, 2, 4, 6):
        y = base - v * scale
        parts.append(f'<line class="ch-grid" x1="{left}" y1="{y:g}" x2="{right}" y2="{y:g}"/>')
        parts.append(f'<text class="ch-tick" x="{left - 10}" y="{y + 5:g}" text-anchor="end">{v}</text>')
    width = right - left
    slot = width / len(data)
    for i, (name, v, label) in enumerate(data):
        c = left + slot * (i + 0.5)
        parts.append(_column(c - bw / 2, base - v * scale, bw, base, "ch-s1", label))
        parts.append(f'<text class="ch-cat" x="{c:g}" y="{base + 28}" text-anchor="middle">{name}</text>')
    parts.append(f'<line class="ch-axis" x1="{left}" y1="{base}" x2="{right}" y2="{base}"/>')
    ref_y = base - 3 * scale
    parts.append(f'<line class="ch-ref" x1="{left}" y1="{ref_y:g}" x2="{right}" y2="{ref_y:g}"/>')
    parts.append(f'<text class="ch-tick" x="{right + 8}" y="{ref_y + 5:g}">success bar</text>')
    parts.append(f'<text class="ch-axis-title" x="{left + width / 2:g}" y="{base + 62}" text-anchor="middle">'
                 f'Router (DistilBERT: mean of 3 seeds)</text>')
    parts.append(f'<text class="ch-axis-title" transform="translate(22 {(top + base) / 2:g}) rotate(-90)" '
                 f'text-anchor="middle">Errors, 21 held-out questions</text>')
    desc = ("Logistic regression made 3 errors, naive Bayes 5, and DistilBERT a mean of 3.33 over 3 seeds. "
            "The success bar for DistilBERT was 3 errors or fewer.")
    svg = (f'<svg class="chart" viewBox="0 0 720 420" role="img" aria-labelledby="{tid} {did}" '
           f'xmlns="http://www.w3.org/2000/svg">'
           f'<title id="{tid}">Router errors on 21 held-out questions</title>'
           f'<desc id="{did}">{desc}</desc>{"".join(parts)}</svg>')
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{label}</td></tr>' for n, _, label in data)
    # The wrapper clips the table: a hidden table alone still widens the page on phones.
    table = ('<div class="visually-hidden"><table><caption>Router errors on 21 held-out questions (DistilBERT: mean of '
             '3 seeds)</caption>'
             '<thead><tr><th scope="col">Router</th><th scope="col">Errors</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>')
    return svg + table
