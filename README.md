# AI Solo Business System

**Turn your skill into a solo AI business: one person, one product, and AI agents doing the work of a team.**

> **Want 1-1 support?** Join the **Product Studio** for 1-1 support through the system: **[go.buildgreatproducts.com](https://go.buildgreatproducts.com)**

You already have something people pay for, or would: a profession, a service you sell, deep know-how, a craft. The AI Solo Business System takes that skill through ten steps to a live product, a weekly content rhythm and its first customers. You stay the only person in the business: your AI agent does the research, design, build, security check, launch and content work a team would otherwise do. Each step is one skill your agent runs with you, and each writes one document to your product folder's `docs/`. You can stop after any step and say **"continue"** next time.

| # | Step | What you get | Document |
|---|---|---|---|
| 0 | **Second brain** | One folder that holds who you are, what you know and what you've tried and sold, for any AI agent to read | Its own folder, outside your product |
| 1 | **Idea finder** | The one product idea hiding in your skills, with evidence that people pay | `docs/1-IDEA.md` |
| 2 | **Product offer** | Who it's for, what it promises, what form it takes, what it costs — in one document | `docs/2-OFFER.md` |
| 3 | **Brand identity** | A name, a voice and a visual direction, explored side by side on a canvas from references you love | `docs/3-BRAND.md` + canvas |
| 4 | **Design system** | Your chosen direction turned into the colours, type and components everything is built with | `docs/4-DESIGN.md` + `4-DESIGN.html` |
| 5 | **Prototype flows** | The journeys that matter, then the key screens designed on a canvas with real copy | `docs/5-FLOWS.md` + canvas |
| 6 | **Build plan** | A plan your coding agent builds from, phase by phase, each ending in a test you can run | `docs/6-BUILD-PLAN.md` |
| 7 | **Security audit** | A check of the build before anyone else uses it, with a launch verdict and a fix list | `docs/7-SECURITY-AUDIT.md` |
| 8 | **Go live** | Your product live, walked through one step at a time, ending with a test as a real customer | `docs/8-GO-LIVE.md` |
| 9 | **Content factory** | One long video or article a week, turned into short videos, posts and carousels for the platforms your customers use | `docs/9-CONTENT-FACTORY.md` + `docs/content/` |
| 10 | **Go to market** | Your channels and a list of actions for the first customers, then experiments, then scale | `docs/10-GO-TO-MARKET.md` |

It starts before the idea, with your **second brain**: your agent interviews you once, writes what it learns into a folder of plain notes, and shows you how to keep one chat open on that folder so you can add to it and ask it things. Every step after reads it first, so you aren't asked the same things twice. Already use Strata? The system reads your Strata brain as it is.

Already built something? **Path finder** scores it against the ten steps and writes the path for your product (`docs/0-PATH.md`): which steps to do, which to fast-track from what already exists, and which are done. **Product audit** tears down a working product screen by screen for UX, conversion, retention and product problems, with each flow laid out on a canvas (`docs/audit/`).

It works for any shape of product — web, mobile or desktop app, browser extension, agent plugin or skill, MCP server, chat assistant, developer tool, productized service, website or digital product. You pick the shape in step 2, and the later steps adapt to it.

## Install

### Claude Code

```bash
claude plugin install ai-sbs --marketplace BuildGreatProducts/ai-sbs
```

That installs it from GitHub. To install from a copy on your computer instead, point `--marketplace` at the folder:

```bash
claude plugin install ai-sbs --marketplace ./ai-sbs
```

### Codex

```bash
codex plugin marketplace add ./ai-sbs
```

```bash
codex plugin add ai-sbs@ai-sbs
```

### Cursor

`/add-plugin` needs a git clone (a folder with at least one commit), not a ZIP extract. Point it at this folder. Without git, copy the folder to `~/.cursor/plugins/local/ai-sbs` and reload the window.

### Claude Desktop / Cowork (no install)

Copy this folder into your product folder as `ai-sbs/`, and open your **product folder** as the project. The skills are picked up from there.

## Upgrading from ProductOS 2.0

Install the AI Solo Business System (above), open your agent in your product folder and say **"continue"**. It sees your 2.0 documents and runs **upgrade**: it shows you where each one goes, moves the originals unchanged into `docs/archive/2.0/`, writes the numbered documents from them, and writes a path that skips every step you've already done. Your offer, brand, design system, security audit, launch and growth work all come across; your PRD and roadmap become the starting list for a new build plan. Nothing is deleted.

Coming from ProductOS 3.0 instead? This is the same system under its new name, so your numbered documents already fit (unlike ProductOS 2.0's). Install it, say **"continue"**, and you carry on from where you were. One thing moves: go to market is now step 10, so your agent renames `docs/9-GO-TO-MARKET.md` to `docs/10-GO-TO-MARKET.md`, and the content factory becomes your step 9.

## Get started

Open your agent in your product folder — an empty folder is fine — and say **"start"**. It sets up your folder (adding a short guidelines block to `CLAUDE.md` / `AGENTS.md`, never overwriting what's there) sets up your second brain if you don't have one (about 20 minutes, and you can say no), then asks one question:

1. **Find an idea** — you have a skill but no product idea yet.
2. **Start from an idea you have.**
3. **Start from something you've built** — code, a prototype, an app on Lovable or Bolt, a live site or listing.

From then on, say **"continue"** in any session. It tells you where you are and runs the next step. In Claude Code, the plugin greets you with the same summary when a session starts.

## How it's organized

- **`skills/`** — the fifteen skills: `second-brain` (step 0), the ten steps, plus `start`, `path-finder`, `product-audit` and `upgrade`. Each folder holds a `SKILL.md` and the `references/` it loads only when it needs them — worked examples, failure patterns, checklists and research guides.
- **`setup/`** — the guidelines `start` wires into your product folder's root `CLAUDE.md` / `AGENTS.md`, so your coding agent follows your design system, copy rules and build plan.
- **`scripts/status.py`** — where you are, in plain English (`python3 scripts/status.py --repo <your product folder>`). `scripts/carousel.py` renders a content-factory carousel to images and a PDF. `scripts/lint-skills.py` is the maintainer's check of every skill and reference.
- **`hooks/`** — the session-start greeting.
- **`AUTHORING.md`** — how the skills and references are written, for maintainers.

Everything the system writes about your product lives in your product folder's `docs/`. It's yours — share it, commit it, point anyone new at it. Your second brain is the one thing kept apart: it's about you, so it lives in its own folder and stays private.

## Requirements

- Claude Code, Codex, Cursor, Claude Desktop or Cowork.
- Web search turned on — several steps do live research.
- A canvas for steps 3, 4, 5 and the product audit. Best: Claude Code in the Claude desktop app, where `/design` opens a Claude Design canvas right in the app. Elsewhere: Figma, Paper, MagicPath, Pencil or Stitch connected through MCP. Without either, the agent builds an HTML canvas page instead.

## Version

**1.2.0** — see `CHANGELOG.md`. Licensed for individual commercial use — see `LICENSE.md`.
