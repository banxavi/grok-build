# SEO topic cluster plan: How I use Grok Build to build products

**Status:** Phase 1 approved. Phase 2 drafted on 24/12/2026 at the author’s request to finish the full plan. Personal data and screenshots are still missing, so articles use `[NEEDS INPUT]` and do not invent results.  
**Author display name:** [NEEDS INPUT: author display name]  
**CTA contact:** [NEEDS INPUT: one CTA contact — email, URL, or social handle]  
**Output language:** English  
**Keyword location:** Vietnam  
**Information last updated:** 24/12/2026  
**Docs re-checked:** 24/12/2026 at https://docs.x.ai/build/overview (page now titled Terminal UI overview; last updated December 8, 2026)

This series is personal content. It is not written for any company or brand. Every product benefit in later drafts must rest on official documentation, visuals, or real task notes.

---

## 0. What changed on the official docs (checked 24/12/2026)

I re-opened https://docs.x.ai/build/overview and followed the current Terminal UI pages it points to. Later articles will use only facts that remain true after this check, and they will paraphrase.

| Topic | Brief (section 2) | Current official docs (24/12/2026) | Plan implication |
|---|---|---|---|
| Product surface | Terminal agent started with `grok` | Still true. Docs also describe a desktop Agents Window. This series stays on the terminal workflow unless the author asks to cover the desktop app. | Keep the cluster focused on the `grok` CLI. |
| Status | Early beta at the time the brief sources were published | The 25 May 2026 news post still says early beta. The current overview UI sample shows a stable channel label. | Do **not** call the product “early beta” in articles unless a current official page still says that. State the date of the source if status is mentioned. |
| Install and start | `grok` inside a repo | Install script, then `cd` into the project and run `grok`. First launch opens a browser to sign in. Windows: PowerShell or WSL. | C1 can document setup from current docs. |
| Plan mode | Approve, comment on steps, or rewrite before execution; diffs after approval | Plan mode still exists. Enter with `/plan` or `Shift+Tab`. Only Markdown can be edited until approval. Review shortcuts include approve (`a`), request changes (`s`), and comment on a line or range (`c`). Auto and always-approve do not skip plan review. | C2 stays. Add the current review shortcuts. Caveat: plan mode gates edit tools; shell redirection can still write files. |
| Diff review | Every change appears as a diff | The May 2026 news post still describes diffs after plan approval. Current plan-mode docs focus on the approval screen. | Keep diff review as a planned benefit. Support it with `03-diff-review.webp`. |
| Subagents and worktrees | Parallel subagents; each can get its own worktree | Still documented. Subagents are independent child sessions. Worktrees isolate git checkouts so parallel agents do not overwrite each other’s files. | C3 stays. |
| Headless | `grok -p` for scripts and CI | Still documented. Also `--output-format` (`plain`, `json`, `streaming-json`) and `--always-approve`. CI sign-in can use an API key. | C4 stays. Mention `--always-approve` only as a risk to control, never as a quality guarantee. |
| ACP | Embed in editors or build bots | Still documented as `grok agent stdio`. | Mention in the pillar and C4 as an official capability. No first-person ACP story unless the author supplies one. |
| Extensibility | Skills, plugins, hooks, subagents, MCP; reads AGENTS.md; Real Python notes Claude Code style config | Still documented. Current AGENTS.md page also lists `CLAUDE.md` among files Grok loads. Skills, plugins, hooks, and MCP remain. | C6 and the pillar can cover shared rules. Do not rank Grok Build against other tools. |
| File references and tests | `@path`; agent can run the test suite | Overview still shows `@` file references. Real Python still says the agent can run the test suite. Current Agents Window docs discuss tests as a verification signal, not as proof of correctness. | Keep test runs as a benefit supported by docs and `06-test-run.webp`. Always add the caveat that passing tests are not a full quality guarantee. |
| Forbidden items now visible on docs | Prices, plans, model names, performance numbers | Current pages show account/credit language, model labels, and a stable version string. | Articles still omit prices, subscription plans, model names, version-speed claims, and rankings. |

Sources used for this check:

- https://docs.x.ai/build/overview
- https://docs.x.ai/build/features/plan-mode
- https://docs.x.ai/build/cli/headless-scripting
- https://docs.x.ai/build/features/project-rules
- https://docs.x.ai/build/features/hooks
- https://x.ai/news/grok-build-cli
- https://realpython.com/ref/ai-coding-tools/grok-build/

---

## 1. Cluster table

Keyword volumes were **not** checked in Google Keyword Planner. Google Trends for Vietnam refused the request (HTTP 429) on 24/12/2026. Every volume cell is therefore **volume not checked, to verify**. No volume numbers are invented. The product is new, so volume may be low.

Intent labels: informational, commercial investigation, or mixed.  
Audience A = business owners and managers. Audience B = developers and freelancers.

| ID | Slug | Proposed H1 | Primary keyword | Secondary keywords | Search intent | Primary audience | Word range | Required images | Internal links |
|---|---|---|---|---|---|---|---|---|---|
| Pillar | `how-i-use-grok-build` | How I Use Grok Build to Build Products in Daily Work | grok build | grok build CLI; AI coding agent; grok build plan mode; grok build workflow | Informational. Source: product name + “how I use” query shape matching the series topic. Volume not checked, to verify. | Audience A (business owners and managers), with workflow detail for Audience B | 1,800–2,500 | `02-plan-mode.webp`, `06-test-run.webp`, `08-final-product.webp` | All six clusters |
| C1 | `install-grok-build` | How to Install Grok Build and Start From Scratch | install grok build | grok build setup; grok command; grok build Windows; grok login | Informational / how-to. Source: setup intent; “grok build install” appears as a tutorial-shaped query in public keyword lists. Volume not checked, to verify. | Audience B | 1,200–1,500 | `01-install-and-login.webp` | Pillar; C2; C4 |
| C2 | `grok-build-plan-mode` | Grok Build Plan Mode: How I Review the Plan and the Diff | grok build plan mode | grok build diff review; approve AI coding plan; AI agent code review; plan before coding | Informational. Source: feature name + quality-control intent. Volume not checked, to verify. | Audience A (quality and risk), with commands for Audience B | 1,200–1,500 | `02-plan-mode.webp`, `03-diff-review.webp`, `06-test-run.webp` | Pillar; C3; C5; C6 |
| C3 | `grok-build-subagents` | Grok Build Subagents: Splitting Large Tasks in Parallel | grok build subagents | grok build worktrees; parallel coding agents; split large refactor; git worktree agent | Informational. Source: feature name + “large task” intent. Volume not checked, to verify. | Audience B | 1,200–1,500 | `04-subagents-parallel.webp` | Pillar; C2; C5 |
| C4 | `grok-build-headless-ci` | Running Grok Build Headless in CI and Scripts | grok build headless | grok -p; grok build CI; grok build scripts; headless coding agent | Informational / how-to. Source: command and CI intent. Volume not checked, to verify. | Audience B | 1,200–1,500 | `05-headless-ci.webp` | Pillar; C1; C6 |
| C5 | `build-landing-page-with-grok-build` | Building a Landing Page With Grok Build, From Brief to Demo | build landing page with grok build | grok build website; AI landing page workflow; requirements to demo; grok build frontend | Mixed: informational how-to with a commercial-investigation edge for owners who want a demo. Source: task + product name. Volume not checked, to verify. | Audience A | 1,200–1,500 | `08-final-product.webp`; also `02-plan-mode.webp` if the author’s real landing-page task used plan mode | Pillar; C2; C3; C6 |
| C6 | `grok-build-for-business` | Grok Build for Business: Benefits, Limits, and Risks to Control | grok build for business | AI coding agent for business; AI coding agent risks; when to use an AI coding agent; AGENTS.md | Commercial investigation. Source: buyer-style “for business / benefits / limits” intent. Volume not checked, to verify. | Audience A | 1,200–1,500 | `07-agents-md-skills.webp` | Pillar; C2; C4; C5 |

### Why this structure

The proposed pillar + six clusters already match the two audiences and the evidence types in the brief. I kept that map.

Small slug adjustments, with reasons:

- Pillar slug is `how-i-use-grok-build` so the URL carries the product keyword and the first-person series angle.
- C4 slug is `grok-build-headless-ci` so the URL includes both the headless mode and the CI use case.
- C5 slug is `build-landing-page-with-grok-build` so the URL matches the task keyword.
- C6 slug is `grok-build-for-business` so the business article stays inside this product cluster 

C5 cannot be written as a first-person case until the author replaces the EXAMPLE landing-page row with a real product or task. If the real work was not a website or landing page, C5 should be retitled to that real deliverable before Phase 2.

---

## 2. Internal link map

Only slugs in this plan. Anchors will be written naturally in Phase 2. No external links except the three sources in the brief, placed next to the claim they support.

### Cluster → pillar

| From | To | Why |
|---|---|---|
| `install-grok-build` | `how-i-use-grok-build` | Setup is the first step in the daily workflow. |
| `grok-build-plan-mode` | `how-i-use-grok-build` | Plan and diff review are the control loop of the pillar. |
| `grok-build-subagents` | `how-i-use-grok-build` | Parallel work is one way I split product tasks. |
| `grok-build-headless-ci` | `how-i-use-grok-build` | Headless runs extend the same agent into automation. |
| `build-landing-page-with-grok-build` | `how-i-use-grok-build` | The landing-page piece is one product story under the pillar. |
| `grok-build-for-business` | `how-i-use-grok-build` | Business readers start from outcomes, then read the full method. |

### Pillar → clusters

| From | To | Why |
|---|---|---|
| `how-i-use-grok-build` | `install-grok-build` | Readers who have not installed the CLI. |
| `how-i-use-grok-build` | `grok-build-plan-mode` | Quality control before and after edits. |
| `how-i-use-grok-build` | `grok-build-subagents` | Large tasks. |
| `how-i-use-grok-build` | `grok-build-headless-ci` | Scripts and CI. |
| `how-i-use-grok-build` | `build-landing-page-with-grok-build` | One concrete product path. |
| `how-i-use-grok-build` | `grok-build-for-business` | Benefits, limits, and when not to delegate. |

### Related cluster ↔ cluster

| Pair | Why |
|---|---|
| `install-grok-build` ↔ `grok-build-plan-mode` | After the first launch, the next habit is plan review. |
| `install-grok-build` ↔ `grok-build-headless-ci` | Interactive setup and CI sign-in are different paths. |
| `grok-build-plan-mode` ↔ `grok-build-subagents` | Plan first, then split a large approved task. |
| `grok-build-plan-mode` ↔ `build-landing-page-with-grok-build` | A demo should still go through plan and diff review. |
| `grok-build-plan-mode` ↔ `grok-build-for-business` | Managers care about review gates and residual risk. |
| `grok-build-subagents` ↔ `build-landing-page-with-grok-build` | A multi-section page can be split, if the author’s real task did that. |
| `grok-build-headless-ci` ↔ `grok-build-for-business` | Automation saves repetition and adds pipeline risk. |
| `build-landing-page-with-grok-build` ↔ `grok-build-for-business` | A demo is a business outcome; limits still apply. |

---

## 3. Master shot-list

Folder on disk: `C:\Users\ASUS\Desktop\local\seo-content\grok-build\images\`  
Brief path: `local/seo-content/grok-build/images/`  

| File | Status | Articles | What must be visible | What it is meant to prove | Redact before publishing |
|---|---|---|---|---|---|
| `01-install-and-login.webp` | **Missing** | C1 | Terminal after install and the first `grok` launch. The prompt or signed-in session should be readable. | Setup is straightforward on the author’s machine. | Account email |
| `02-plan-mode.webp` | **Missing** | Pillar, C2; C5 only if that task used plan mode | A plan with the author’s comments on individual steps. Step text and at least one comment should be readable. | The author stays in control before execution. | Internal repo names |
| `03-diff-review.webp` | **Missing** | C2 | Diff view of an edited file, with added and removed lines visible. | Every change is reviewable. | Secrets, client names |
| `04-subagents-parallel.webp` | **Missing** | C3 | Several subagents exploring or working in parallel in one session. | Large tasks are split up. | Internal service names |
| `05-headless-ci.webp` | **Missing** | C4 | A pipeline step or console that calls `grok -p`. The command must be readable. | The agent runs in automation. | Tokens, credentials, hostnames |
| `06-test-run.webp` | **Missing** | Pillar, C2 | The agent running the project’s tests, with the command and a result summary visible. | Changes are checked automatically. Passing tests are still not a full quality guarantee. | Internal paths |
| `07-agents-md-skills.webp` | **Missing** | C6 | `AGENTS.md` and the skills folder in the repo, with file names readable. | Conventions are reusable across sessions. | Anything confidential |
| `08-final-product.webp` | **Missing** | C5, Pillar | Browser view of the finished page or product screen. | The real outcome of the author’s work. | Client logos or data |

### Per-article image minimum

Each benefit H2 in Phase 2 needs at least one image. Visuals may be screenshots or illustrative/AI-generated images.

| Article | Minimum images once files exist |
|---|---|
| Pillar | 02, 06, 08 |
| C1 | 01 |
| C2 | 02, 03, 06 |
| C3 | 04 |
| C4 | 05 |
| C5 | 08, plus 02 if plan mode was used |
| C6 | 07 |

---

## 4. Evidence map for Phase 2 (benefits only if proven)

A benefit stays only if it has (a) a fact from the brief/docs or (b) the author’s real data. First-person results wait for section 3.

| Benefit candidate | Official evidence available now | Author evidence still needed | Likely articles |
|---|---|---|---|
| Control through plan and diff | Plan mode docs; news post on diffs | Real plan comments; screenshots 02 and 03; real corrections | Pillar, C2, C5, C6 |
| Parallel work | Subagent and worktree docs | Real large task; screenshot 04 | Pillar, C3, C5 |
| Automation in CI | `grok -p` docs | Real pipeline or script; screenshot 05 | Pillar, C4, C6 |
| Shared rules through AGENTS.md / skills / hooks | AGENTS.md, skills, hooks docs | Real repo conventions; screenshot 07 | Pillar, C6 |
| Automatic test runs | Real Python; tests as a verification signal in current docs | Real test run; screenshot 06 | Pillar, C2 |
| Less repetitive work | Follows from headless mode, rules, and agent file edits | Real task notes. No hours-saved claim unless the author supplies numbers. | Pillar, C4, C5, C6 |

Honest-limits section in every article needs the author’s real limitations, mistakes, and hand corrections. That field is still empty.

Real numbers field is empty, so articles will state **no** before/after figures, hours saved, or bug counts.

The three table rows in the brief are marked EXAMPLE. They are **not factual** and will not be used.

---

## 5. Phase 2 writing order (after approval)

1. Author fills every `[NEEDS INPUT]` item and replaces EXAMPLE rows.  
2. Add image files (screenshots or illustrative/AI-generated visuals), with any sensitive details redacted.  
3. I write the pillar only, then stop for voice review.  
4. After pillar approval, I write C1–C6.  
5. Each article is saved as `local/seo-content/grok-build/<slug>.md` in this folder. Nothing is published or committed to a website.

Each article will follow: introduction → short context → 3–5 numbered benefits → limits and caveats → how to start → conclusion + CTA.  
Each article will include onpage fields, image lead-in / alt / caption, a fact-check table, and a QC block.  
Word counts, title length, and meta length will be measured with a script.

---

## 6. Blocking inputs (section 3)

These must be filled before any article is drafted. Empty fields stay `[NEEDS INPUT]`. EXAMPLE rows stay unused.

1. Author display name  
2. One CTA contact (email, URL, or social handle)  
3. Real products and tasks (replace all three EXAMPLE rows)  
4. Real numbers, or an explicit “leave empty / state no numbers”  
5. Real limitations, mistakes, and hand corrections  
6. The eight screenshot files, or confirmation that some will stay missing  

---

## 7. Approval

Approved on 24/12/2026. No slug, keyword, audience, or structure changes were requested.

Phase 2 still waits on section 3 for personal product details. The pillar will not be drafted from EXAMPLE rows or guessed results.
