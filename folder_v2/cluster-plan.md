# SEO topic cluster plan: How to use Grok Build (folder_v2)

**Status:** folder_v2 publish copy. Reader-facing pages cover the desktop app and the CLI. Draft banners such as “Preview only” and illustration disclaimers have been removed. Publishing still waits on author, CTA, keyword-volume check, and plagiarism check.  
**Author display name:** [NEEDS INPUT: author display name]  
**CTA contact:** [NEEDS INPUT: one CTA contact — email, URL, or social handle]  
**Output language:** English  
**Keyword location:** Worldwide  
**Target market:** Global  
**Information last updated:** 24 December 2026  
**Docs re-checked:** 24 December 2026 at https://docs.x.ai/build/overview (Terminal UI overview; last updated 8 December 2026) and https://docs.grok.com/build/agents-window/help/getting-started/install (desktop app and TUI; last updated 9 December 2026)

This series is a second-person English guide. It is written for readers in any country. It is not targeted at a single national keyword market. Product claims rest on official documentation. Figures currently show the terminal workflow. Desktop steps are written in the articles for readers who do not want to start in a CLI.

---

## 0. Official docs re-check (24 December 2026)

| Topic | Current official docs | Plan implication |
|---|---|---|
| Product surface | Desktop app with editor and Agents Window, plus the `grok` TUI. They install separately. | Cover the desktop UI for beginners, and keep the CLI path for terminal, SSH, and CI. |
| Install | Desktop: download page, OS installer, sign in, File > Open Folder. CLI: macOS / Linux / WSL `curl -fsSL https://x.ai/cli/unified/install.sh \| bash`. Windows PowerShell: `irm https://x.ai/cli/unified/install.ps1 \| iex`. Then `cd` into the project and run `grok`. | C1 must show the desktop path and both CLI install paths. |
| Sign-in | Desktop: sign in with a Grok Build account on first open. CLI: first launch opens a browser. SSH: `grok login --device-auth`. CI: API key. Current overview asks for a SpaceXSI account or an API key. | Document desktop sign-in and the three CLI sign-in paths. Do not add prices or subscription plans. |
| Plan mode | Desktop: `Ctrl+I` / `Cmd+I`, `Shift+Tab`, review the plan, click Build. CLI: `/plan` or `Shift+Tab`. Markdown-only edits until approval. Shortcuts: `a`, `s`, `c`. | C2 stays, with both surfaces. |
| Headless | `grok -p`, `--output-format`, `--always-approve`, `--no-auto-update`. | C4 stays. Treat `--always-approve` as a risk setting. |
| Rules | `AGENTS.md` and related rule files, including `CLAUDE.md`. | Pillar and C6 stay. |
| Forbidden items | Prices, plans, model names, performance numbers, rankings. | Still omitted. |

Sources:

- https://docs.grok.com/build
- https://docs.grok.com/build/agents-window/help/getting-started/install
- https://docs.grok.com/build/agents-window/get-started/quickstart
- https://docs.grok.com/build/agents-window/agent/agents-window
- https://docs.grok.com/build/agents-window/agent/plan-mode
- https://docs.x.ai/build/overview
- https://docs.x.ai/build/features/plan-mode
- https://docs.x.ai/build/cli/headless-scripting
- https://docs.x.ai/build/features/project-rules
- https://x.ai/news/grok-build-cli
- https://realpython.com/ref/ai-coding-tools/grok-build/

---

## 1. Cluster table

Keyword volumes were **not** checked in a global keyword tool. Every volume cell is **volume not checked, to verify**. No volume numbers are invented.

Intent labels: informational, commercial investigation, or mixed.  
Audience A = business owners and managers. Audience B = developers and freelancers.

| ID | Slug | H1 | Primary keyword | Secondary keywords | Search intent | Primary audience | Word range |
|---|---|---|---|---|---|---|---|
| Pillar | `how-i-use-grok-build` | How to Use Grok Build to Build Products in Daily Work | grok build | grok build CLI; AI coding agent; grok build plan mode; grok build workflow | Informational | Audience A, with workflow detail for Audience B | 1,800–2,800 |
| C1 | `install-grok-build` | How to Install Grok Build and Start From Scratch | install grok build | grok build setup; grok command; grok build macOS; grok build Linux; grok login | Informational / how-to | Audience B | 1,200–2,000 |
| C2 | `grok-build-plan-mode` | Grok Build Plan Mode: How to Review the Plan and the Diff | grok build plan mode | grok build diff review; approve AI coding plan; AI agent code review; plan before coding | Informational | Audience A, with commands for Audience B | 1,200–2,000 |
| C3 | `grok-build-subagents` | Grok Build Subagents: Splitting Large Tasks in Parallel | grok build subagents | grok build worktrees; parallel coding agents; split large refactor; git worktree agent | Informational | Audience B | 1,200–2,000 |
| C4 | `grok-build-headless-ci` | Running Grok Build Headless in CI and Scripts | grok build headless | grok -p; grok build CI; grok build scripts; headless coding agent | Informational / how-to | Audience B | 1,200–2,000 |
| C5 | `build-landing-page-with-grok-build` | Building a Landing Page With Grok Build, From Brief to Demo | build landing page with grok build | grok build website; AI landing page workflow; requirements to demo; grok build frontend | Mixed | Audience A | 1,200–2,000 |
| C6 | `grok-build-for-business` | Grok Build for Business: Benefits, Limits, and Risks to Control | grok build for business | AI coding agent for business; AI coding agent risks; when to use an AI coding agent; AGENTS.md | Commercial investigation | Audience A | 1,200–2,000 |

C1 no longer uses `grok build Windows` as a secondary keyword. Windows remains in the setup steps, beside macOS, Linux, and WSL.

---

## 2. Editorial rules for folder_v2

- Write in English only.
- Use second person.
- Target a worldwide English-speaking audience.
- Use American English spelling for consistency with the official docs (`summarize`, `organization`, `artifacts`).
- Write dates as `24 December 2026`, not `24/12/2026`.
- Keep install instructions valid on macOS, Linux, WSL, and Windows.
- Show the desktop app path for beginners, and keep the CLI path for terminal, SSH, and CI.
- Do not invent personal results, hours saved, or rankings.
- Keep figure captions descriptive. Do not add draft banners such as “Preview only.”
- Leave author name and CTA contact as `[NEEDS INPUT]` until supplied.
- Include desktop first-session steps, copy-paste commands, first-session prompts, and the shortcuts a reader needs to complete the task.

---

## 3. Internal link map

Anchors stay natural. Every cluster links back to the pillar. The pillar links to all six clusters.

| From | To |
|---|---|
| Pillar | C1, C2, C3, C4, C5, C6 |
| C1 | Pillar, C2, C4 |
| C2 | Pillar, C1, C3, C5, C6 |
| C3 | Pillar, C1, C2, C5 |
| C4 | Pillar, C1, C2, C6 |
| C5 | Pillar, C2, C3, C6 |
| C6 | Pillar, C2, C4, C5 |

---

## 4. On-page SEO check (24 December 2026)

Measured from the article files after the usability and SEO pass. Title target: 50–60 characters. Meta target: 140–160 characters. Word counts are body only.

| Article | Words | Title chars | Meta chars | Primary keyword in H1 and opening | Notes |
|---|---|---|---|---|---|
| Pillar | 2,549 | 51 | 143 | Yes | Desktop first session added. FAQ + JSON-LD present. |
| C1 | 1,951 | 52 | 146 | Yes | Desktop install path plus CLI commands for macOS, Linux, WSL, and Windows. |
| C2 | 1,395 | 52 | 141 | Yes | Desktop Plan and Build steps, plus CLI shortcuts `a` / `s` / `c` / `q` / `Tab`. |
| C3 | 1,270 | 51 | 143 | Yes | Sample parallel prompt and worktree commands included. |
| C4 | 1,273 | 54 | 140 | Yes | `grok -p`, output formats, and CI key snippets included. |
| C5 | 1,263 | 51 | 143 | Yes | Desktop and CLI plan paths, plus browser check. |
| C6 | 1,270 | 52 | 143 | Yes | Desktop start noted for managers. `AGENTS.md` starter and `grok inspect` included. |

Preview HTML now carries the SEO title, meta description, Open Graph tags, Twitter card tags, and the pillar FAQ JSON-LD.

What this pass does **not** claim:

- Keyword volumes are still unchecked.
- Plagiarism has not been run.
- Reader-facing pages no longer carry preview or illustration disclaimers.
- No prices, plans, model names, rankings, or invented results were added.
- Canonical URLs wait for a live domain.

---

## 5. Remaining inputs before publishing

1. Author display name  
2. One CTA contact (email, URL, or social handle)  
3. Keyword-volume check in a global tool  
4. Plagiarism check  
5. Live domain, if canonical and sitemap URLs will be added
6. Desktop screenshots, if the figures should show the Agents Window as well as the terminal

## 6. Static publish folder

The reader-facing site is `site/`. Build it from `folder_v2` with:

```text
python build-preview.py
python build-site.py
```

`site/index.html` is the home page. Image paths in `site/` use `images/`.
