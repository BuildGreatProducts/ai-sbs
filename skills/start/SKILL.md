---
name: start
description: >-
  The front door of the AI Solo Business System. Sets it up in the member's product folder (root
  CLAUDE.md / AGENTS.md guidelines, version history when the build starts), then reads docs/, tells
  the member in plain words where they are and what the next step does for them, and runs that
  step. Use when the member says "start", "set up the AI Solo Business System", "continue", "what's
  next", "where was I" or "pick up where I left off". Not for carrying on a task already under way
  in this conversation — just keep going with it.
---

# Start

One word for the member to remember: **"continue"**. This skill sets the system up the first time, offers the member a second brain before anything else, and every time after that it works out where the member is and runs the next step. It decides nothing about the product itself — each step's skill does that.

## Workflow

### 1. Check the setup

Find the member's **product folder** — the folder that holds everything for this product: `docs/`, the root guidelines, and later any code.

- The current folder is this system's own folder (it has `AUTHORING.md` and `skills/` at the top) → this isn't the product folder. Ask whether the product already has a folder; if not, make one next to it named after the product (default `my-product`). If the system isn't installed as a plugin, copy this folder into the product folder as `ai-sbs/`. Ask the member to reopen their agent in the product folder, in one plain line, and stop.
- A general folder (home, Desktop, Downloads, Documents) isn't a product folder either: ask the same question.

Then, in the product folder:

1. **Root guidelines.** No root `CLAUDE.md` / `AGENTS.md` → copy them whole from this system's `setup/` folder. They exist → never overwrite: append the block between `<!-- BEGIN AI-SBS -->` and `<!-- END AI-SBS -->` from the matching file in `setup/`, or, on a re-run, replace everything between those markers with the fresh block. A block between the older `<!-- BEGIN PRODUCTOS -->` and `<!-- END PRODUCTOS -->` markers is this system under its earlier name (ProductOS 2.0 or 3.0): replace it, markers included, with the fresh block instead of appending a second one. A file from ProductOS 2.0 also has 2.0's coding guidelines *after* its `END` marker: remove them as `upgrade` step 6 says, so there's only one set. Wire whichever files match the member's coding agent; the default is both.
2. **A copied-in system stays out of history.** If the system lives in the product folder as `ai-sbs/`, make sure `.gitignore` has that line. An older `productos/` copy (ProductOS 2.0 or 3.0) is replaced by this system: offer to remove it, and remove it only on a yes. The member's own documents in `docs/` are theirs and stay tracked.

Tell the member what you did in one line: *"I've set up your product folder; everything we write together goes in `docs/`."*

**Done when:** the root guidelines carry exactly one AI Solo Business System block.

### 2. Read where they are

Run `python3 <this skill's folder>/../../scripts/status.py --json --repo .` from the product folder. Without Python, read the `Status:` line at the top of each numbered document in `docs/` and the checkboxes in `docs/0-PATH.md`.

The status also says where the member's second brain stands (`brain`): its status, its folder, and a `candidate` when a brain was found on this computer that this product doesn't point to yet. Without Python, read `docs/0-BRAIN.md`.

If the status shows a document under an old name (`rename`: go to market's document was `docs/9-GO-TO-MARKET.md` before the content factory became step 9), rename it to the new name — with `git mv` when the folder has version history — and say so in one line.

If `docs/0-PATH.md` exists, tick every unticked line whose step document now says `Status: Done` (product audit: once `docs/audit/REPORT.md` exists; build plan: only once every box under `## Build phases` is ticked), so the path stays true. A path with no content factory line was written before that step existed: add `- [ ] 9. Content factory — **Do** — a weekly content rhythm for the product` just before its go to market line, renumber that line to `10.`, and tell the member in one line.

**Done when:** you know the next step.

### 3. Pick the next step

The first match wins:

| The state | Next |
|---|---|
| A ProductOS 2.0 folder: `docs/DEFINE.md`, `docs/PLAN.md`, `docs/PRD.md` or `docs/ROADMAP.md`, and no numbered documents | `upgrade` — it carries the 2.0 work into the numbered documents and writes the path |
| No step started, and no second brain yet (`brain.status` is `Not set up` or `Draft`) | `second-brain` — it comes before everything else. When it finishes, or the member says no, come back and ask the one question below |
| Nothing in `docs/` but the second brain's pointer | Ask the one question below |
| `docs/0-PATH.md` exists | The first unticked line on the path |
| A step document says `Draft` or `Extracted` | That step — carry on or review it |
| `docs/6-BUILD-PLAN.md` says `Done` but boxes under `## Build phases` are unticked | Keep building: the next unticked box, working as the root guidelines say |
| Otherwise | The first step whose document doesn't exist yet, in order 1–10 (step 1 counts as done once `docs/2-OFFER.md` exists — the member came with an idea) |
| All ten are `Done` | `content-factory` if the status says this week's content isn't started, otherwise `go-to-market` again (its next stage or a fresh round of experiments); offer a `product-audit` of what's live |

**The one question**, asked as a three-way choice. Look before you ask: code beyond `docs/`, a platform export, a live URL in a README. If the folder points to an answer, put it first and say why.

> **Where would you like to start?**
> 1. **Find an idea** — you have a skill, a service or a craft, but no product idea yet. → `idea-finder`
> 2. **Start from an idea you have** — you know what you want to make, and nothing's built yet. → `product-offer`
> 3. **Start from something you've built** — code, a prototype, an app on Lovable or Bolt, a live site, service or listing. → `path-finder`

**The second brain, for a member already under way.** When steps are started and `brain.status` is `Not set up`, offer it once, in step 4, in one line: what it is, that it takes about 20 minutes, and that every later step then asks them less. If the status has a `candidate`, say you found one and ask whether to use it. On a yes, run `second-brain` and then carry on with the next step. On a no, write `docs/0-BRAIN.md` with `Status: Skipped` (its shape is in that skill) so it isn't offered again. It never blocks a step.

**Done when:** one next step is chosen.

### 4. Tell the member, in plain words

Two or three lines, with no step numbers, file names or skill names unless they ask:

- where they are — how many of the ten steps are done, or that they're following their product's path;
- what the next step does for them, in one sentence (the status script's plain summary has the wording);
- for a new member, that the first thing is their second brain: one folder that holds who they are and what they know, which every step after reads;
- once the content factory is set up, whether this week's content is still to do (the status says so), as one line: it runs alongside whatever step is next;
- that they can stop after any step, and "continue" picks up from there next time.

> You've shaped your offer and set your brand. Next, we'll turn your chosen look into the colours, type and building blocks everything else is made from. Ready?

Wait for a yes, or a different request, before running it.

### 5. Run the step

Run the next step's skill from its first step and follow it.

## Version history

When the build starts (the build plan's phase 0, or any time the member asks), the product folder needs version history if the product is built from code here. Already a git repository → nothing to do. Otherwise run `git init`, check `.gitignore` (step 1), and save everything as the first commit, *Start version history*. Tell the member in one line: *"I've turned on version history: every change from here is saved and can be undone."* No git on the machine → say so plainly and give the one thing to do (on a Mac, accept the developer-tools prompt; on Windows, install Git from git-scm.com).

## Rules

- **Route only.** The order lives in this skill's table and `docs/0-PATH.md`; the steps' skills own everything else.
- **Plain words.** Say what a step does, not what it's called. Explain a technical term in a few words the first time it comes up.
- **The member's request wins.** If they ask for something specific, do that; "continue" is the default, not a gate.

## Verify before handing over

- [ ] The root guidelines carry exactly one AI Solo Business System block.
- [ ] The member heard where they are and what's next, in plain words.
- [ ] A member with no second brain was offered one, once, and a no is recorded in `docs/0-BRAIN.md`.
- [ ] The next step is the first match in the table, and it ran from its first step.
