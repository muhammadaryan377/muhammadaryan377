"""Render the profile calendar using only GitHub's public-facing aggregate data."""

from datetime import date, timedelta
from pathlib import Path
import json
import os
import subprocess

QUERY = """
query Profile($login: String!) {
  user(login: $login) {
    repositories(privacy: PUBLIC, ownerAffiliations: [OWNER]) { totalCount }
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""
COLORS = {
    "NONE": "#29223f",
    "FIRST_QUARTILE": "#6c58a5",
    "SECOND_QUARTILE": "#b089ec",
    "THIRD_QUARTILE": "#f2939b",
    "FOURTH_QUARTILE": "#ffcf83",
}


def read_activity(login):
    data = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}"],
        timeout=45,
    )
    reply = json.loads(data)
    if reply.get("errors") or not reply.get("data", {}).get("user"):
        raise ValueError("Incomplete GitHub response")
    return reply["data"]["user"]


def calendar_days(user):
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [
        (date.fromisoformat(day["date"]), day["contributionCount"], COLORS[day["contributionLevel"]])
        for week in weeks for day in week["contributionDays"]
    ][-365:]
    if not days or any(type(n) is not int or n < 0 for _, n, _ in days):
        raise ValueError("Missing or invalid contribution counts")
    if any(day[0] != days[0][0] + timedelta(days=i) for i, day in enumerate(days)):
        raise ValueError("Non-contiguous contribution calendar")
    return days


def draw(user):
    days = calendar_days(user)
    repos = user["repositories"]["totalCount"]
    if type(repos) is not int or repos < 0:
        raise ValueError("Invalid repository count")
    total = active = streak = longest = 0
    for _, count, _ in days:
        total += count
        active += count > 0
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    start, end = days[0][0], days[-1][0]
    dates = f"{start:%d %b %Y} – {end:%d %b %Y}"
    metrics = [(f"{total:,}", "Contributions"), (f"{active}", "Active days"),
               (f"{longest} day{'s' if longest != 1 else ''}", "Longest streak"),
               (f"{repos:,}", "Public repos")]
    summary = (f"{total:,} contributions, {active} active days, longest streak of "
               f"{longest} days, {repos:,} public repos")
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="364"
 viewBox="0 0 1080 364" role="img" aria-labelledby="title description">
<title id="title">GitHub activity · {dates}</title>
<desc id="description">{summary}. Each square is a day, starting on Sunday in each column.</desc>
<defs>
  <radialGradient id="bg" cx=".15" cy="0" r=".9">
    <stop stop-color="#291a38"/><stop offset=".55" stop-color="#161329"/><stop offset="1" stop-color="#0e0d1c"/>
  </radialGradient>
  <linearGradient id="light">
    <stop stop-color="#ffe4bc"/><stop offset="1" stop-color="#ffaf88"/>
  </linearGradient>
  <clipPath id="edge"><rect width="1080" height="364" rx="24"/></clipPath>
</defs>
<style>
  text {{ font-family: Arial, sans-serif; fill:#d9d1e9; font-size:21px }}
  .value {{ fill:#fffbf7; font-size:48px; font-weight:700; letter-spacing:-1.6px }}
  .primary {{ fill:url(#light) }}
  .trail {{ stroke-dashoffset: 100; animation: slither 34s linear infinite }}
  @keyframes slither {{ to {{ stroke-dashoffset: -7200 }} }}
  @media (prefers-reduced-motion: reduce) {{ .trail {{ display:none }} }}
</style>
<rect x=".75" y=".75" width="1078.5" height="362.5" rx="24" stroke="#483856" stroke-width="1.5" fill="url(#bg)"/>
<g clip-path="url(#edge)">
  <g transform="rotate(-22 1050 0)" fill="none" stroke="#fbc299" stroke-opacity=".26">
    <ellipse cx="1080" cy="34" rx="131" ry="23"/>
    <ellipse cx="1080" cy="34" rx="145" ry="28"/>
    <circle cx="998" cy="52" r="3" fill="#ffe1ac"/>
  </g>
</g>''']
    for x, (number, label) in zip((40, 310, 558, 835), metrics):
        if x > 40:
            svg.append(f'<path d="M{x-43} 38v69" stroke="#453559" stroke-width="1.5"/>')
        style = "value primary" if x == 40 else "value"
        svg.append(f'<text x="{x}" y="73" class="{style}">{number}</text>')
        svg.append(f'<text x="{x}" y="110">{label}</text>')
    # Align the last day to the right. Calendar columns run Sunday to Saturday.
    offset = (start.weekday() + 1) % 7
    columns = (len(days) + offset + 6) // 7
    left = 540 - ((columns - 1) * 19 + 15) / 2
    for i, (_, _, fill) in enumerate(days, offset):
        col, row = divmod(i, 7)
        svg.append(f'<rect x="{left+19*col:g}" y="{146+19*row}" width="15" height="15" rx="3.5" fill="{fill}"/>')
    # Serpentine path. A thin contrasting trail leaves cell intensities visible.
    if columns >= 2:
        span = (columns - 1) * 19
        path = f"M{left+7.5:g} 153.5"
        for row in range(7):
            path += f"h{span if row % 2 == 0 else -span}"
            if row < 6:
                path += f"a9.5 9.5 0 0 {1-row%2} 0 19"
        for length, width, color in [(90, 4, "#926ac7"), (54, 6, "#fda797"), (12, 9, "#fff1bd")]:
            svg.append(f'<path class="trail" d="{path}" fill="none" stroke="{color}" '
                       f'stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{length} 9000"/>')
    svg.append(f'<text x="40" y="326">{dates}</text>')
    svg.append('<text x="804" y="326">Less</text>')
    for i, fill in enumerate(COLORS.values()):
        svg.append(f'<rect x="{864+i*22}" y="311" width="16" height="16" rx="3" fill="{fill}"/>')
    svg.append('<text x="983" y="326">More</text>\n</svg>\n')
    return "\n".join(svg)


if __name__ == "__main__":
    result = draw(read_activity(os.environ["GITHUB_REPOSITORY_OWNER"]))
    path = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"
    path.parent.mkdir(exist_ok=True)
    path.write_text(result, encoding="utf-8")
