---
description: Generate or update the GitHub special profile README.md
allowed-tools: Bash(gh *), Bash(git *), Read, Write, Edit
---

Generate a clean, high-signal `README.md` for my GitHub special profile repository (`$ARGUMENTS` or default to my GitHub username).

1. Inspect my pinned and top public repositories using `gh repo list --limit 10 --json name,description,primaryLanguage,stargazerCount,url`.
2. Structure `README.md` with:
   - Header / Banner and 2-line mission statement
   - **Current Focus** (3–4 bullet points)
   - **Featured Systems & Repositories** (compact Markdown table)
   - **Core Stack** (clean shields.io badges)
3. Keep raw Markdown under 120 lines so it renders crisply on both desktop and mobile.