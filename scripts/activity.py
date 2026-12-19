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
    "NONE": "#1a2c40",
    "FIRST_QUARTILE": "#21577b",
    "SECOND_QUARTILE": "#228eb4",
    "THIRD_QUARTILE": "#31c5cb",
    "FOURTH_QUARTILE": "#8bf7db",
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
    metrics = [(total, "Contributions"), (active, "Active days"),
               (longest, "Longest streak (days)"), (repos, "Public repos")]
    summary = (f"{total:,} contributions, {active} active days, longest streak of "
               f"{longest} days, {repos:,} public repos")
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="318"
 viewBox="0 0 1080 318" role="img" aria-labelledby="title description">
<title id="title">GitHub activity · {dates}</title>
<desc id="description">{summary}. Each square is a day, starting on Sunday in each column.</desc>
<defs>
  <linearGradient id="bg" x2="1" y2="0.35">
    <stop stop-color="#0b1b30"/><stop offset="1" stop-color="#090f20"/>
  </linearGradient>
</defs>
<style>
  text {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; fill:#b7cce1; font-size:19px }}
  .value {{ fill:#f4fbff; font-size:41px; font-weight:700; letter-spacing:-1px }}
  .trail {{ stroke-dashoffset: 100; animation: slither 34s linear infinite }}
  @keyframes slither {{ to {{ stroke-dashoffset: -7200 }} }}
  @media (prefers-reduced-motion: reduce) {{ .trail {{ display:none }} }}
</style>
<rect width="1080" height="318" rx="20" fill="url(#bg)"/>''']
    for x, (number, label) in zip((40, 300, 550, 840), metrics):
        if x > 40:
            svg.append(f'<path d="M{x-34} 31v55" stroke="#284158"/>')
        svg.append(f'<text x="{x}" y="56" class="value">{number:,}</text>')
        svg.append(f'<text x="{x}" y="86">{label}</text>')
    # Align the last day to the right. Calendar columns run Sunday to Saturday.
    offset = (start.weekday() + 1) % 7
    columns = (len(days) + offset + 6) // 7
    left = 540 - ((columns - 1) * 19 + 15) / 2
    for i, (_, _, fill) in enumerate(days, offset):
        col, row = divmod(i, 7)
        svg.append(f'<rect x="{left+19*col:g}" y="{116+19*row}" width="15" height="15" rx="3" fill="{fill}"/>')
    # Serpentine path. A thin contrasting trail leaves cell intensities visible.
    if columns >= 2:
        span = (columns - 1) * 19
        path = f"M{left+7.5:g} 123.5"
        for row in range(7):
            path += f"h{span if row % 2 == 0 else -span}"
            if row < 6:
                path += f"a9.5 9.5 0 0 {1-row%2} 0 19"
        for length, width, color in [(90, 4, "#8a7de6"), (54, 6, "#beadff"), (12, 9, "#faf2ff")]:
            svg.append(f'<path class="trail" d="{path}" fill="none" stroke="{color}" '
                       f'stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{length} 9000"/>')
    svg.append(f'<text x="40" y="288">{dates}</text>')
    svg.append('<text x="809" y="288">Less</text>')
    for i, fill in enumerate(COLORS.values()):
        svg.append(f'<rect x="{864+i*22}" y="274" width="16" height="16" rx="3" fill="{fill}"/>')
    svg.append('<text x="983" y="288">More</text>\n</svg>\n')
    return "\n".join(svg)


if __name__ == "__main__":
    result = draw(read_activity(os.environ["GITHUB_REPOSITORY_OWNER"]))
    path = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"
    path.parent.mkdir(exist_ok=True)
    path.write_text(result, encoding="utf-8")
