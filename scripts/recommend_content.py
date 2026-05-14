from __future__ import annotations

from datetime import date

from common import EXPORTS, difficulty_label, load_logs, write_text


EASY = [
    ("Radio Sweden pa latt svenska", "https://sverigesradio.se/radioswedenpalattsvenska", "10-15 min, transcript allowed"),
    ("8 Sidor", "https://8sidor.se", "read one article, summarize aloud"),
    ("Klartext", "https://sverigesradio.se/klartext", "short news, repeat twice"),
]

NORMAL = [
    ("SVT Nyheter", "https://www.svt.se/nyheter", "one short clip or article"),
    ("SVT Play", "https://www.svtplay.se", "10 min with Swedish subtitles"),
    ("Svenska med Kalle", "https://www.youtube.com/results?search_query=Svenska+med+Kalle", "one learner-friendly clip"),
]

STRETCH = [
    ("SweClockers", "https://www.sweclockers.com", "tech article, summarize your opinion"),
    ("Teknikveckan", "https://www.youtube.com/results?search_query=Teknikveckan+svenska", "native tech listening"),
    ("Reddit r/sweden", "https://www.reddit.com/r/sweden/", "read one thread for slang and culture"),
]


def main() -> None:
    entries = load_logs()
    mode = difficulty_label(entries)
    pool = EASY if mode == "simplify" else STRETCH if mode == "increase" else NORMAL
    lines = [
        f"# Content Recommendations - {date.today().isoformat()}",
        "",
        f"Difficulty mode: {mode}",
        "",
    ]
    for name, link, task in pool:
        lines.append(f"- [{name}]({link}) - {task}")
    lines.extend(
        [
            "",
            "Rule: consume one item, repeat it if comprehension is below 70%, then summarize aloud in Swedish.",
        ]
    )
    write_text(EXPORTS / "content_today.md", "\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

