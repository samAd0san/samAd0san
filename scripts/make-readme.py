#!/usr/bin/env python3
"""Writes README.md: banner, intro, what I've built, the toolkit as brand badges, and ways to reach me.

Usage: python3 scripts/make-readme.py   (edit the lists below, then run it again)
"""
import base64
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sohaib-samad.vercel.app"

TYPING = ["Hi there! Sohaib this side 👋", "Software Engineer", "I build AI voice agents", "Payments · Android apps · Platform"]

INTRO = (
    "Software engineer with ~3 years of experience, shipping products end to end: the screens people tap, the APIs and data "
    "behind them, the payments, the AI and the deployment that keeps it all running. At Parallel Labs (Parcera) I build the "
    "software restaurants run on: an AI agent that answers the phone and takes the order, one secure checkout for every "
    "channel, and Android apps for the counter, kitchen and kiosk. I also work directly with payment providers like NMI and "
    "CSG Forte to get each integration right, from sandbox to go-live."
)

NOW = [
    ("🎙️", "Building AI voice agents that take a whole food order over the phone"),
    ("💳", "Shipping payments: QR, text-to-pay, kiosk and Tap to Pay through one secure checkout"),
    ("📱", "Making Android apps for the counter, kitchen and kiosk with React Native and Kotlin"),
    ("🧠", "Working with RAG and self-hosted LLMs: LangChain, pgvector and Ollama"),
    ("🚀", "Deploying ~17 services with Docker and watching them on ELK"),
    ("👨‍💻", f"Everything I've built is on [my portfolio]({SITE})"),
    ("📄", f"Grab my [resume]({SITE}/sohaib-samad-resume.pdf)"),
    ("💬", "Ask me about voice AI, payments or React Native"),
]

WORK = [
    ("voice", "AI voice agent", "voice", "Answers a restaurant's phone, takes the whole order, places it in the POS and texts a pay link. One agent serves every restaurant."),
    ("payments", "One checkout for every channel", "payments", "QR codes, text links, the kiosk, phone orders and the online store all pay through one secure checkout that never charges twice."),
    ("ttp", "Tap to Pay on Android", "ttp", "Took over a stalled card-reader integration and had real sales settling in 13 days."),
    ("mobile", "POS, kitchen and kiosk apps", "mobile", "A POS with a kitchen display started from an empty repo, a self-ordering kiosk built in 9 days and a payments app in 3."),
    ("clover", "Orders straight into Clover", "clover", "Kiosk, online and phone orders land in the merchant's own Clover POS. Built in 4 days."),
    ("observability", "Seeing every service", "observability", "Loki and Grafana first, then dashboards and alerts on ELK, so every service shows what it's doing."),
    ("devops", "Shipping ~17 services", "devops", "One deployment ships about 17 Docker services to local, QA or production, with a safety lock for every mistake it has seen."),
    ("youtchat", "YouTchat", "i110", "Chat with any YouTube video: a React Native app and a Python RAG backend on self-hosted models (i110Labs)."),
]

LIVE = [("HiResume", "https://www.hiresume.site"), ("Bold Mount", "https://www.boldmount.store"), ("Lords Quiz", "https://lords-quiz.onrender.com/")]

# (label, background hex, simple-icons logo or None, logo colour)
TOOLS = [
    ("Languages", [("Python", "3776AB", "python"), ("TypeScript", "3178C6", "typescript"), ("JavaScript", "F7DF1E", "javascript", "black"),
                   ("Kotlin", "7F52FF", "kotlin"), ("Scala", "DC322F", "scala"), ("Java", "ED8B00", "openjdk"), ("SQL", "336791", "postgresql"), ("Bash", "4EAA25", "gnubash")]),
    ("AI & Voice", [("LiveKit", "1F1F1F", "livekit"), ("LangChain", "1C3C3C", "langchain"), ("Ollama", "000000", "ollama"), ("Azure OpenAI", "0078D4", None),
                    ("Whisper", "412991", None), ("ElevenLabs", "000000", "elevenlabs"), ("Gemini", "8E75B2", "googlegemini"), ("Twilio", "F22F46", None)]),
    ("Frontend & Mobile", [("React", "20232A", "react", "61DAFB"), ("React Native", "20232A", "react", "61DAFB"), ("Expo", "000020", "expo"), ("Next.js", "000000", "nextdotjs"),
                           ("Astro", "BC52EE", "astro"), ("Tailwind CSS", "06B6D4", "tailwindcss"), ("Android", "3DDC84", "android", "black")]),
    ("Backend", [("Node.js", "339933", "nodedotjs"), ("NestJS", "E0234E", "nestjs"), ("Express", "404D59", "express"), ("FastAPI", "009688", "fastapi"),
                 ("Socket.io", "010101", "socketdotio"), ("Play & Akka", "2D3E50", None)]),
    ("Data & Streaming", [("PostgreSQL", "336791", "postgresql"), ("Redis", "DC382D", "redis"), ("MongoDB", "47A248", "mongodb"), ("Neo4j", "4581C3", "neo4j"),
                          ("Apache Kafka", "231F20", "apachekafka"), ("Prisma", "2D3748", "prisma"), ("SQLite", "003B57", "sqlite"), ("Firebase", "FFCA28", "firebase", "black")]),
    ("Payments", [("Stripe", "635BFF", "stripe"), ("NMI", "1F2A44", None), ("CSG Forte", "0B6E4F", None), ("Clover", "1DA35B", None),
                  ("Apple Pay", "000000", "applepay"), ("Google Pay", "4285F4", "googlepay")]),
    ("DevOps & Cloud", [("Docker", "2496ED", "docker"), ("AWS", "FF9900", None, "black"), ("Azure", "0078D4", None), ("Terraform", "7B42BC", "terraform"),
                        ("GitHub Actions", "2088FF", "githubactions"), ("Nginx", "009639", "nginx"), ("Vault", "000000", "vault"), ("Vercel", "000000", "vercel")]),
    ("Observability", [("Elasticsearch", "005571", "elasticsearch"), ("Logstash", "005571", "logstash"), ("Kibana", "005571", "kibana"),
                       ("Grafana", "F46800", "grafana"), ("Prometheus", "E6522C", "prometheus")]),
    ("Version Control", [("Git", "F05032", "git"), ("GitHub", "181717", "github"), ("GitLab", "FC6D26", "gitlab")]),
    ("Testing & Tools", [("Jest", "C21325", "jest"), ("Postman", "FF6C37", "postman"), ("Android Studio", "3DDC84", "androidstudio", "black")]),
]

LINKEDIN = base64.b64encode(
    b"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='white' d='M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z'/></svg>"
).decode()

CONNECT = [
    ("Portfolio", "2F81F7", "googlechrome", SITE),
    ("LinkedIn", "0A66C2", "data:image/svg+xml;base64," + LINKEDIN, "https://www.linkedin.com/in/sohaib-samad/"),
    ("X", "000000", "x", "https://x.com/SohaibSamadHala"),
    ("Gmail", "D14836", "gmail", "mailto:sohaibsamad.hala@gmail.com"),
    ("LeetCode", "FFA116", "leetcode", "https://leetcode.com/u/samAd0san"),
    ("Medium", "12100E", "medium", "https://medium.com/@sohaibsamad.hala"),
    ("Stack Overflow", "F58025", "stackoverflow", "https://stackoverflow.com/users/22561491/sohaib-samad"),
]

GIF = {
    "desk": "https://user-images.githubusercontent.com/74038190/212750672-2f3f2b50-c84f-4ed8-a60a-849ae69ff9df.gif",
    "code": "https://user-images.githubusercontent.com/74038190/212284087-bbe7e430-757e-4901-90bf-4cd2ce3e1852.gif",
    "hand": "https://user-images.githubusercontent.com/74038190/214644145-264f4759-7633-441e-9d67-d8dda9d50d26.gif",
}


def badge(label, color, logo=None, logo_color="white"):
    text = quote(label.replace("-", "--").replace("_", "__").replace(" ", "_"), safe="_")
    url = f"https://img.shields.io/badge/{text}-{color}?style=for-the-badge"
    if logo:
        url += f"&logo={quote(logo, safe='')}&logoColor={logo_color}"
    return f'<img src="{url}" alt="{label}" />'


def typing():
    lines = ";".join(quote(line, safe="") for line in TYPING)
    return (f"https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=30&duration=2600&pause=900"
            f"&color=58A6FF&center=true&vCenter=true&width=760&height=56&lines={lines}")


def main():
    out = []
    out.append('<img src="./assets/line.svg" width="100%" alt="" />\n')
    out.append(f'<a href="{SITE}"><img src="./assets/banner.svg" width="100%" alt="The tools I build with, as a wall of stickers" /></a>\n')
    out.append(f'<div align="center">\n  <a href="{SITE}"><img src="{typing()}" alt="Hi there! Sohaib this side. Software Engineer. I build AI voice agents." /></a>\n</div>\n')
    out.append(f'<div align="center">\n  <p>{INTRO}</p>\n</div>\n\n##\n')

    now = "\n\n".join(f"  {e} {t}" for e, t in NOW)
    out.append(f'<div>\n  <img src="{GIF["desk"]}" align="right" height="250" alt="" />\n  <p>\n\n{now}\n\n  <br>\n  </p>\n</div>\n\n##\n')

    cells = []
    for icon, title, page, text in WORK:
        cells.append(f'<td width="50%" valign="top">\n<h3><img src="./assets/icons/{icon}.svg" width="26" alt="" />&nbsp; <a href="{SITE}/work/{page}">{title}</a></h3>\n'
                     f'{text}\n</td>')
    rows = "\n".join(f"<tr>\n{cells[i]}\n{cells[i + 1]}\n</tr>" for i in range(0, len(cells), 2))
    live = " · ".join(f'<a href="{u}"><b>{n}</b></a>' for n, u in LIVE)
    out.append(f'<div align="center">\n  <h1>Things I\'ve Built</h1>\n</div>\n\n'
               f'<table>\n{rows}\n</table>\n\n'
               f'<p align="center"><img src="./assets/icons/web.svg" width="18" alt="" /> Live and open to try: {live}</p>\n'
               f'<p align="center"><sub>Most of these were team efforts at Parallel Labs (Parcera). Each story page says which parts were mine.</sub></p>\n\n##\n')

    table = ["| Category | Badges |", "|---|---|"]
    for cat, items in TOOLS:
        table.append(f"| **{cat}** | " + " ".join(badge(*it) for it in items) + " |")
    out.append(f'<div align="center">\n  <img src="{GIF["code"]}" width="60" alt="" />\n  <h1>Languages & Tools</h1>\n\n' + "\n".join(table) + "\n\n</div>\n\n##\n")

    links = "\n    ".join(f'<a href="{u}">{badge(n, c, logo)}</a>' for n, c, logo, u in CONNECT)
    out.append(f'<div align="center">\n  <img src="{GIF["hand"]}" width="80" alt="" />\n  <h1>Connect With Me</h1>\n\n  <p align="center">\n    {links}\n  </p>\n</div>\n\n#\n')

    streak = "https://streak-stats.demolab.com/?user=samAd0san&hide_border=true&hide_current_streak=true&card_width=520"
    out.append('<div align="center">\n  <picture>\n'
               f'    <source media="(prefers-color-scheme: dark)" srcset="{streak}&theme=github-dark-blue&background=0D1117" />\n'
               f'    <img src="{streak}&theme=default" alt="GitHub contribution streak" />\n  </picture>\n</div>\n\n')
    out.append('<div align="center">\n  <h1>Quote of the Day</h1>\n  <picture>\n'
               '    <source media="(prefers-color-scheme: dark)" srcset="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=dark" />\n'
               '    <img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=light" alt="A programming quote" />\n  </picture>\n</div>\n\n##\n\n')
    out.append('<img src="./assets/line.svg" width="100%" alt="" />\n')
    (ROOT / "README.md").write_text("\n".join(out))
    print("README.md written")


if __name__ == "__main__":
    main()
