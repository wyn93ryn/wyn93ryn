---
feature: thumbnails/external/4d3b31679bc5b603f229795fa419dc89.svg
thumbnail: thumbnails/external/4d3b31679bc5b603f229795fa419dc89.svg
---
<div align="center">

# 👋 Hi, I'm wyn93ryn

**Robotics · Embedded Systems · AI at the Edge**<br>
I build robot software with ROS 2, Gazebo and ship it with reproducible Linux and DevOps tooling.

</div>

---

## 🎯 Current Focus

<p align="center">
  <a href="https://github.com/wyn93ryn/my_bot"><img src="assets/focus/ros2.svg" width="160" alt="ROS 2 robotics"></a>
  <a href="#-current-focus"><img src="assets/focus/edge-ai.svg" width="160" alt="Embedded and edge AI"></a>
  <a href="#-current-focus"><img src="assets/focus/devops.svg" width="160" alt="Linux DevOps"></a>
  <a href="./claude"><img src="assets/focus/claude.svg" width="160" alt="AI-assisted development"></a>
</p>

- 🤖 **Robotics with ROS 2**: nodes, launch files, and robot bring-up in Python and C++
- 🔌 **Embedded & edge AI**: running inference on constrained hardware
	- Odyssey SBC (Seeed Studio)
	- ESP32 s3 devkit C-type 
	- Google Coral USB (TPU)
- 🐧 **Linux DevOps**: Docker images and GitHub Actions for build-and-test pipelines
- 🧠 **AI-assisted development**: a versioned Claude Code setup (see below)

## 🗂️ Featured Systems & Repositories

| Repo                                         | What it is                                 | Lang                    | ⭐   |
| -------------------------------------------- | ------------------------------------------ | ----------------------- | --- |
| [my_bot](https://github.com/wyn93ryn/my_bot) | Robot bot project                          | Python                  | 0   |
| [claude/](./claude)                          | My global Claude Code config (`~/.claude`) | Markdown · JSON · Shell | —   |

## ⚙️ Claude Code Global Config

My `~/.claude` setup, mirrored in [`claude/`](./claude):

| File | Purpose |
|------|---------|
| [`CLAUDE.md`](./claude/CLAUDE.md) | Global instructions: my domains, core stack, and profile README rules |
| [`commands/build-gh-profile.md`](./claude/commands/build-gh-profile.md) | `/build-gh-profile` slash command that generates this README |
| [`settings.json`](./claude/settings.json) | Theme follows the OS. A `SessionStart` hook reports each session to herdr |
| [`hooks/herdr-agent-state.sh`](./claude/hooks/herdr-agent-state.sh) | Sends the session ID to herdr's socket (no-op outside herdr) |

<details>
<summary><b>CLAUDE.md</b></summary>

```markdown
## Identity & Focus
- Domains: Robotics (ROS 2), Embedded Systems, AI/Edge Computing, Python & Linux DevOps
- Core Stack: Python, C++, ROS 2, Linux, Docker, GitHub Actions

## GitHub Profile README Rules
- Keep layout scannable: concise intro, current focus bullets, pinned project highlights, and clean badges.
- Avoid bloated third-party stats widgets that frequently time out or break dark-mode contrast.
- Use relative or verified raw asset paths for banners/emblems.
```

</details>

**Use it:**

```bash
mkdir -p ~/.claude && cp -R claude/. ~/.claude/
```

> The hook script is installed and managed by herdr; updating herdr overwrites it.

## 🛠️ Core Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![ROS 2](https://img.shields.io/badge/ROS_2-22314E?style=flat-square&logo=ros&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)

---

<div align="center"><sub>Config shown here is synced from my local <code>~/.claude</code>.</sub></div>
