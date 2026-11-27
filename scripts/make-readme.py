#!/usr/bin/env python3
"""Writes README.md: banner, ways to reach me, an about-me object, what I've built and my toolbox.

Usage: python3 scripts/make-readme.py   (edit the lists below, then run it again)
"""
import base64
from pathlib import Path
from urllib.parse import quote

from years import years_label

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sohaib-samad.vercel.app"
ROBOT = "https://user-images.githubusercontent.com/74038190/221352989-518609ab-b4d1-459e-929f-a08cd2bd9b3c.gif"

ABOUT = f"""const sohaib = {{
  role: "Software Engineer @ Parallel Labs (Parcera)",
  experience: "{years_label()} years, end to end",
  builds: ["AI voice agents", "payments", "Android apps"],
  now: "voice AI that takes a whole order by phone",
  integratesWith: ["NMI", "CSG Forte", "Stripe", "Clover"],
  askMeAbout: ["LLM tool calling", "RAG", "React Native"],
  portfolio: "sohaib-samad.vercel.app",
}};"""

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

# Toolbox rows: (label, skillicons ids, my own tile strip, what has no icon anywhere)
TOOLBOX = [
    ("Languages", "py,ts,js,kotlin,scala,java,bash", None, "SQL"),
    ("AI & voice", None, "ai", "Azure OpenAI Realtime · Azure Speech · Whisper · Silero VAD · Twilio SIP · LLM tool calling · RAG · vector embeddings"),
    ("Frontend & mobile", "react,nextjs,astro,tailwind,threejs,vite,html,css,androidstudio,gradle", "web",
     "React Native · NativeWind · Reanimated · React Navigation · Zustand · MMKV · Recharts"),
    ("Backend & data", "nodejs,nestjs,express,fastapi,postgres,redis,kafka,mongodb,elasticsearch,prisma,sqlite,firebase", "backend",
     "Play Framework · Akka · Slick · pgvector · KafkaJS · ioredis"),
    ("Payments", None, "payments", "Clover and Toast POS integrations · KYC merchant onboarding · refunds and voids"),
    ("Cloud & DevOps", "docker,aws,azure,linux,nginx,githubactions,terraform,vercel,cloudflare,webpack", "devops", "Docker Compose · CI/CD"),
    ("Observability", "grafana,prometheus", "observability", "Elasticsearch · Loki · alerts"),
    ("Testing & tools", "git,github,gitlab,postman,jest,vitest,vscode", "tools", "Playwright · Maestro"),
]

LINKEDIN = base64.b64encode(
    b"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='white' d='M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z'/></svg>"
).decode()

# The portfolio is the one bright pill; the rest stay quiet so it leads.
CONNECT = [
    ("Portfolio", "1F6FEB", "googlechrome", SITE),
    ("Resume", "24292F", "readdotcv", f"{SITE}/sohaib-samad-resume.pdf"),
    ("LinkedIn", "24292F", "data:image/svg+xml;base64," + LINKEDIN, "https://www.linkedin.com/in/sohaib-samad/"),
    ("X", "24292F", "x", "https://x.com/SohaibSamadHala"),
    ("Email", "24292F", "gmail", "mailto:sohaibsamad.hala@gmail.com"),
    ("LeetCode", "24292F", "leetcode", "https://leetcode.com/u/samAd0san"),
    ("Medium", "24292F", "medium", "https://medium.com/@sohaibsamad.hala"),
]


def badge(label, color, logo=None):
    text = quote(label.replace("-", "--").replace("_", "__").replace(" ", "_"), safe="_")
    url = f"https://img.shields.io/badge/{text}-{color}?style=for-the-badge"
    if logo:
        url += f"&logo={quote(logo, safe='')}&logoColor=white"
    return f'<img src="{url}" alt="{label}" />'


def themed(dark, light, alt, extra=""):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}" />'
            f'<img src="{light}" alt="{alt}"{extra} /></picture>')


def main():
    out = []
    out.append(f'<a href="{SITE}"><img src="./assets/banner.svg" width="100%" alt="Sohaib Samad, spelled in stickers. Software Engineer: AI agents, payments, Android." /></a>\n')
    links = "\n  ".join(f'<a href="{u}">{badge(n, c, logo)}</a>' for n, c, logo, u in CONNECT)
    out.append(f'<p align="center">\n  {links}\n</p>\n')

    out.append(f'<table>\n<tr>\n<td width="60%" valign="middle">\n\n```ts\n{ABOUT}\n```\n\n</td>\n'
               f'<td width="40%" align="center" valign="middle">\n<img src="{ROBOT}" width="260" alt="A friendly robot waving: Welcome! Can I help with anything?" />\n</td>\n</tr>\n</table>\n')

    cells = []
    for icon, title, page, text in WORK:
        cells.append(f'<td width="50%" valign="top">\n<h3><img src="./assets/icons/{icon}.svg" width="26" alt="" />&nbsp; <a href="{SITE}/work/{page}">{title}</a></h3>\n{text}\n</td>')
    rows = "\n".join(f"<tr>\n{cells[i]}\n{cells[i + 1]}\n</tr>" for i in range(0, len(cells), 2))
    live = " · ".join(f'<a href="{u}"><b>{n}</b></a>' for n, u in LIVE)
    out.append("## Things I've built\n\n<sub>Each title opens the full story on my portfolio: what it does, the stack, what broke and how I fixed it.</sub>\n\n"
               f"<table>\n{rows}\n</table>\n\n"
               f'<img src="./assets/icons/web.svg" width="18" alt="" /> Live and open to try: {live}<br />\n'
               "<sub>Most of these were team efforts at Parallel Labs (Parcera). Each story page says which parts were mine.</sub>\n")

    rows = []
    for label, ids, strip, caption in TOOLBOX:
        imgs = []
        if ids:
            ids = ids.replace(",", "%2C")  # srcset splits on commas, so they must be encoded
            imgs.append(themed(f"https://skillicons.dev/icons?i={ids}&theme=dark&perline=12", f"https://skillicons.dev/icons?i={ids}&theme=light&perline=12", label))
        if strip:
            height = 74 if strip in ("payments", "ai") else 48  # these rows carry a name under each tile
            imgs.append(themed(f"./assets/tools-{strip}-dark.svg", f"./assets/tools-{strip}-light.svg", label, f' height="{height}"'))
        cap = f"<br /><sub>+ {caption}</sub>" if caption else ""
        rows.append(f'<p align="center">\n<sub><b>{label.upper()}</b></sub><br />\n' + "<br />\n".join(imgs) + f"{cap}\n</p>")
    out.append("## Toolbox\n\n" + "\n\n".join(rows) + "\n")

    out.append(f'<p align="center"><sub>Thanks for reading. Have an idea? <a href="mailto:sohaibsamad.hala@gmail.com">Let\'s build it.</a></sub></p>\n')
    (ROOT / "README.md").write_text("\n".join(out))
    print("README.md written")


if __name__ == "__main__":
    main()
