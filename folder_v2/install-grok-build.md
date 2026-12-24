# How to Install Grok Build and Start From Scratch

Information last updated: 24 December 2026

## Onpage

| Field | Value |
|---|---|
| SEO title | Install Grok Build: Desktop App or CLI First Session |
| Meta description | Install Grok Build as a desktop app or CLI on macOS, Linux, or Windows, sign in, open a project, and confirm the agent can explain the repository. |
| URL slug | install-grok-build |
| H1 | How to Install Grok Build and Start From Scratch |
| Primary keyword | install grok build |
| Secondary keywords | grok build setup; grok command; grok build macOS; grok build Linux; grok login |
| Search intent | Informational / how-to |
| Primary audience | Audience B: developers and freelancers |
| Language | English |
| Target market | Global |
| Keyword location | Worldwide |
| Voice | Second person guide |
| Author | [NEEDS INPUT: author display name] |

---

<!-- COPY START -->

# How to Install Grok Build and Start From Scratch

If you want to **install Grok Build**, aim for a working session inside a real repository. You can start in the desktop app or in the terminal. Setup is complete when sign-in succeeds and the agent can explain the project in front of it.

This guide is for developers and freelancers anywhere who want a clean *grok build setup*. If you are new and do not want to use a command line, start with the desktop app. The CLI path stays here for terminal, SSH, and later script work. The wider method sits in [how to use Grok Build](how-i-use-grok-build).

## What you need before you install

Official docs say Grok Build runs in two places: the Agents Window, a desktop app with an editor, and the Grok Build TUI, the `grok` command. They install separately, and you can use both on the same projects. See [Download and install Grok Build](https://docs.grok.com/build/agents-window/help/getting-started/install).

For the desktop app, you need a supported computer and a Grok Build account. The quickstart lists macOS 12 or later and Windows 10 or later. Linux can use a package manager when one is available, or an AppImage or archive. See the [quickstart](https://docs.grok.com/build/agents-window/get-started/quickstart).

For the CLI, official docs list a supported system, a terminal with a project folder, and a SpaceXSI account or API key for sign-in. macOS on Apple silicon or Intel is supported. Linux needs x86_64 or arm64 with glibc 2.28 or later. Alpine and other musl-based distributions are not supported. On Windows, the CLI docs say to use PowerShell or WSL. See the [Terminal UI overview](https://docs.x.ai/build/overview).

Keep the first project small and local. A repository you already understand makes it easier to judge whether the agent’s first summary is accurate.

## 1. Install the desktop app if you want a visual first session

The first benefit of the desktop path is that you do not need to type install commands. Official docs list this sequence:

1. Open the [download page](https://grok.com/product/download).
2. Click the download button for your operating system.
3. Open the downloaded file.
4. Follow the install steps for your OS: on Mac, drag Grok Build into Applications; on Windows, run the installer; on Linux, use `apt` or `dnf` if available, or extract the AppImage or archive and run it.
5. Open Grok Build from your applications menu or desktop.
6. Sign in with your Grok Build account when prompted.
7. Open a project folder with File > Open Folder.

After the folder is open, press `Ctrl+I`, or `Cmd+I` on a Mac, to open the Agent panel. Paste a first question:

```text
Explain this codebase. Point me to the main entry points, key modules, and anything I should read before making changes.
```

The agent searches the repository, reads files, and returns a summary. Check that summary against the files on disk. If it names the wrong entry point, stop and inspect the project yourself.

When you want a visual review of many agents, open the Agents Window. In the editor, press `Ctrl+Shift+P`, or `Cmd+Shift+P` on a Mac, and run Open Agents Window. To return to the editor, run Open IDE from the same command palette. See [Agents Window](https://docs.grok.com/build/agents-window/agent/agents-window).

For a later change that spans more than one concern, press `Shift+Tab` in the agent input until you reach Plan. Review the plan, then click Build. After the agent edits files, read the diff view and reject anything you do not want. See [plan mode](https://docs.grok.com/build/agents-window/agent/plan-mode).

The figures later in this series show the terminal surface. The desktop steps above are the path to use if you prefer windows, menus, and a diff panel.

## 2. How to install Grok Build and confirm the grok command

The first benefit of a documented install path is a short route from download to a command on `PATH`. Official docs provide one command for macOS, Linux, and WSL, and a separate PowerShell command for Windows. The current overview lists:

macOS / Linux / WSL:

```bash
curl -fsSL https://x.ai/cli/unified/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://x.ai/cli/unified/install.ps1 | iex
```

Use the command that matches the machine. A *grok build macOS* setup and a *grok build Linux* setup both use the curl installer. After install, open a new terminal if the shell cannot find `grok`.

Do not treat a successful download as proof that the tool is ready. Change into the project folder, then start the CLI:

```bash
cd your-project
grok
```

That matches the documented start sequence: enter the project, then run the command.

In the figure below, you can see a Windows PowerShell example of the unified install command, a successful install message, the `grok` launch, and a signed-in session for `demo-app`. The same sequence applies on macOS or Linux after the curl installer finishes.

`<Insert image here: 01-install-and-login.webp>`

![PowerShell window installing Grok Build and opening a signed-in grok session](images/01-install-and-login.webp)

Figure 1: Install and first launch, with the account email redacted.

If install fails, check the official overview again rather than guessing flags. Do not paste tokens into a published image.

On Windows, follow the documented PowerShell path, or use WSL if that is already how you run project tools. On macOS or Linux, use the documented curl installer. Do not mix two installs in one first session. After the command is on `PATH`, close the old terminal and open a new one. That small step avoids a false failure when the current shell still has the old environment.

Keep the project folder ordinary. The agent needs a real directory with files it can read. An empty folder can start a session, but it cannot prove that repository reading works. Install against a project you can inspect by hand.

## 3. Sign in with the method that matches the machine

The second benefit is a sign-in path that fits the environment. On your own machine, first launch opens a browser, and the session stays signed in after that. You can also sign in later with `grok login` or `/login`. On SSH or a remote machine, official docs describe device-code login with `grok login --device-auth`. For CI and scripts, set an API key in the environment. See the [overview](https://docs.x.ai/build/overview).

macOS / Linux / WSL:

```bash
export XAI_API_KEY="your-key"
```

Windows PowerShell:

```powershell
$env:XAI_API_KEY = "your-key"
```

For a freelancer, this split matters. Interactive *grok login* on a laptop is not the same as unattended sign-in on a build agent. Keep those paths separate so a local session does not depend on a pipeline secret, and a pipeline does not depend on a browser.

The caveat is secret handling. An API key is a credential. Do not put it in a prompt, a commit, or a published image.

## 4. Ask one question that any repository can answer

The third benefit is a cheap proof that install, sign-in, and project access all work. Official docs suggest starting with a request that works in any repository:

```text
Explain this repo.
```

The agent reads the files it needs, shows each step, and returns a summary. After that, point it at a file with `@`:

```text
@README.md Walk me through this file.
```

Use that first answer as a reading test. If the summary names the wrong entry point or invents a folder, stop and inspect the repository yourself. A fluent answer is not the same as a correct one.

This step also shows the *grok command* in its normal interactive form. Real Python describes the same tool as a terminal agent that reads the repository it is started in. See [Real Python](https://realpython.com/ref/ai-coding-tools/grok-build/).

Then pick one file you already know and ask for a walkthrough with `@`. If the answer matches the file, you have a second check. If it does not, stop. Setup is not finished while the agent is describing a different project from the one on disk.

Only after those two checks should you consider a real edit. The next habit is plan review, covered in [Grok Build plan mode](grok-build-plan-mode).

## 5. Update the CLI before you build a habit around it

The fourth benefit is a single update path. Official docs say one command, `grok update`, updates Grok for interactive and headless use. Run that before you write setup notes for someone else, because flags and screens can change.

Inside a session, keep these daily commands nearby:

| Command | Use it to |
|---|---|
| `/help` | Browse commands and shortcuts |
| `/login` | Sign in |
| `/resume` | Reopen a previous session |
| `/usage` | Check credit usage |
| `/feedback` | Send a bug or request |

Press `Ctrl+.` for the shortcut list, or `Ctrl+X` on Windows if `Ctrl+.` is unavailable. The May 2026 launch note asked users to send bugs and requests from inside the product. See the [launch note](https://x.ai/news/grok-build-cli).

If the first session opens but the repository summary looks wrong, do not continue to a large edit. Recheck the folder you started in, confirm that `grok` is running inside the project, and ask the same question again. A clean setup is a verified reading of the code in front of you.

## Limits and caveats

Install success does not mean the agent is safe to leave unsupervised.

- A first summary can be incomplete.
- Plan mode and diff review still matter before a real edit. See [Grok Build plan mode](grok-build-plan-mode).
- The desktop app and the CLI install separately.
- Windows CLI users need PowerShell or WSL, as the docs state. The desktop app uses a Windows installer.
- Linux CLI users need glibc 2.28 or later. Alpine and other musl-based distributions are not supported.
- CI should not reuse a personal browser session. See [Grok Build headless mode](grok-build-headless-ci).
- Do not publish account email or tokens in setup images.

## How to start

If you want the desktop app:

1. Download Grok Build for your operating system.
2. Install it, open it, and sign in.
3. Use File > Open Folder on a real project.
4. Press `Ctrl+I`, or `Cmd+I` on a Mac, and paste the explain prompt.
5. Check the summary against the files on disk.
6. Use Plan mode and the diff view before you keep a real change.

If you want the CLI:

1. Confirm the system requirements on the official overview.
2. Run the install command for macOS, Linux, WSL, or Windows PowerShell.
3. Open a new terminal if `grok` is not found.
4. Run `cd your-project`, then `grok`.
5. Sign in with the method that matches the machine.
6. Paste `Explain this repo.`
7. Paste `@README.md Walk me through this file.` and check the answer against the code.
8. Use `/help` if you need the command list.

After that, move to a planned change rather than a large unreviewed edit.

## Conclusion

To **install Grok Build** well, finish with a verified session: sign-in done, repository explained, and one file or summary checked by hand. The desktop app is enough for that first session. The CLI is the path for terminal, SSH, and scripts. Neither path is enough to ship.

Follow the official overview and keep credentials out of view.

<!-- COPY END -->

---

## Fact-check

| Claim | Source | Verified on |
|---|---|---|
| Grok Build runs as the desktop Agents Window and as the `grok` TUI; they install separately | https://docs.grok.com/build/agents-window/help/getting-started/install | 24 December 2026 |
| Desktop install: download page, OS installer, sign in, File > Open Folder | https://docs.grok.com/build/agents-window/help/getting-started/install | 24 December 2026 |
| Desktop quickstart: macOS 12+, Windows 10+, Ctrl+I / Cmd+I, explain prompt, diff review, Shift+Tab for Plan | https://docs.grok.com/build/agents-window/get-started/quickstart | 24 December 2026 |
| Open Agents Window with Ctrl+Shift+P / Cmd+Shift+P; Open IDE to return to the editor | https://docs.grok.com/build/agents-window/agent/agents-window | 24 December 2026 |
| macOS / Linux / WSL install command is `curl -fsSL https://x.ai/cli/unified/install.sh \| bash`; Windows PowerShell install command is `irm https://x.ai/cli/unified/install.ps1 \| iex` | https://docs.x.ai/build/overview | 24 December 2026 |
| CLI requirements include macOS, glibc Linux, Windows PowerShell or WSL, and a SpaceXSI account or API key | https://docs.x.ai/build/overview | 24 December 2026 |
| Start by changing into the project and running `grok` | https://docs.x.ai/build/overview | 24 December 2026 |
| First launch opens a browser; device auth and API key exist for other environments | https://docs.x.ai/build/overview | 24 December 2026 |
| First documented prompts are `Explain this repo.` and an `@` file walkthrough | https://docs.x.ai/build/overview | 24 December 2026 |
| `/help`, `/login`, `/resume`, `/usage`, and `/feedback` are documented TUI commands | https://docs.x.ai/build/modes-and-commands | 24 December 2026 |
| Figure 1 shows install and first launch | folder_v2/images/01-install-and-login.webp | 24 December 2026 |

## QC

- Plagiarism: not run. Please run SmallSEOTools or Copyscape before publishing. No percentage is claimed.
- Word count: 1951 (body only; target 1,200–2,000)
- Title characters: 52
- Meta characters: 146
- Emphasis check: bold 3, italic 5, underline 0
- Voice: second person guide
- Language and market: English, global / worldwide
- Images: 01, with macOS, Linux, WSL, and Windows install commands from current docs
- Remaining `[NEEDS INPUT]`: 1 (author display name, not shown on the published page)
- Redaction reminder: redact account email before publishing
