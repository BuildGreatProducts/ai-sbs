# Changelog

## 1.2.0 — 2026-12-15

A step before the first: the second brain.

- **Second brain is step 0.** Before the idea, the system interviews the member once (background, skills, passions and hobbies, life and limits, the idea, what they've tried, what they've sold, who they know) and writes the answers as plain notes in a folder of their own, outside the product. A one-page `context.md` is what every agent reads first, and `AGENTS.md` in the folder tells any agent how the brain works.
- **One chat on the brain.** The step walks the member through opening a chat on that folder alone (Claude, ChatGPT, Cursor or a terminal agent) and teaches three habits: "add this", "file my inbox", and asking it questions.
- **The steps read it and write back.** Idea finder, product offer, brand identity, content factory and go to market read the brain before they ask anything, and add a short summary of what was decided when they finish.
- **Strata brains are used as they are.** The folder layout matches Strata's, so a brain made here opens in Strata unchanged, and a Strata brain is only pointed to.
- **Offered, never required.** `start` runs it first for a new member and offers it once to a member already under way. `docs/0-BRAIN.md` holds only the pointer (status, folder, kind); a no is recorded as `Skipped`. The ten numbered steps and their documents are unchanged.
- The status script reports the brain (`brain` in its JSON) and finds one in `~/Brain` that a new product doesn't point to yet.

## 1.1.1 — 2026-12-15

Two fixes from running the content factory end to end.

- **The article and the email get their own files.** They were written inside `pieces.md`, where their headings ran into the piece headings. They now go in `article.md` and `email.md` in the week's folder, each listed in `pieces.md` like any other piece.
- **The week's folder name comes from the status script** (`content.this_week`), so the agent doesn't work out the week number itself.

## 1.1.0 — 2026-12-14

A tenth step: the content factory.

- **Content factory is step 9**, before go to market. It sets up one long piece a week (a video or an article), picks two or three platforms from where the customer is, keeps an idea backlog drawn from the offer, the brand and the results, and turns each long piece into short videos, posts, a carousel in the brand and an email. Nothing is scheduled or posted without the member's yes. It writes `docs/9-CONTENT-FACTORY.md` and a folder a week in `docs/content/`, and can start any time after the brand step.
- **Go to market is step 10.** Its document is now `docs/10-GO-TO-MARKET.md`; `start` renames an existing `docs/9-GO-TO-MARKET.md`, and the status script reads either name. A content channel in a go-to-market plan is run by the content factory.
- **A carousel renderer.** `scripts/carousel.py` turns the slide page in `skills/content-factory/assets/` into 1080×1350 images and a PDF, using a Chromium-family browser already on the member's machine.
- **A weekly nudge.** Once the content factory is set up, the session greeting says when this week's content hasn't been started.
- Platform facts (sizes, limits, what each platform marks down) are dated December 2026 in `references/platforms.md`, and the step confirms them live before relying on them.
- Path finder scores the content factory and puts it on every path; `upgrade` marks it **Do** for folders coming from ProductOS 2.0.

## 1.0.0 — 2026-12-14

The first release of the AI Solo Business System. It is ProductOS 3.0 under a new name: a ground-up simplification of ProductOS 2.0, aimed at people turning a skill into a solo AI business.

- **Nine steps, one skill each**, numbered in order, each writing one document to `docs/`: idea finder, product offer, brand identity, design system, prototype flows, build plan, security audit, go live, go to market.
- **The skill is the step.** No phase folders, checklists, worksheets or routing files. Reference material moved into the skill that uses it, trimmed, and tagged `curated`, `checklist` or `research` with a `last-reviewed` date; anything that goes stale is researched live instead of stored.
- **One offer document.** Customer, offer, product and pricing are one skill and one document.
- **Design on a canvas.** Brand identity explores three directions side by side from the member's visual references; the design system builds from the chosen direction; prototype flows design the key screens with real copy.
- **A lean build plan** in place of the PRD and roadmap, modelled on a real plan: stack, key choices, architecture, data model, core logic, and phases that each end in a test you can run. Existing codebases get a current → target mode.
- **Security audit** gates go live; **go live** walks the member through one step at a time.
- **Go to market** keeps strategy, experiments and scale, written as actions to tick off.
- **Existing products:** `path-finder` scores what exists and writes the path; `product-audit` tears down every screen for UX, conversion, retention and product, with a canvas per flow.
- **`start`** replaces setup and continue.
- **Upgrading from ProductOS 2.0:** `upgrade` carries a 2.0 folder's work into the numbered documents (originals archived in `docs/archive/2.0/`, nothing deleted) and writes a path that skips the steps already done.
- **Coming from ProductOS 3.0:** the numbered documents are unchanged. `start` swaps the old `PRODUCTOS` guidelines block for the new one.
- **New names:** the plugin is `ai-sbs`, a copied-in folder is `ai-sbs/`, and the guidelines block sits between `<!-- BEGIN AI-SBS -->` and `<!-- END AI-SBS -->`. Published at `github.com/BuildGreatProducts/ai-sbs`.
- Removed since ProductOS 2.0: the four phase orchestrators, coach-composed plans, the Ship in 7 and Sell in 30 challenges, and the separate listing, prompt, eval, CRO, design-review and feature-finder skills (their useful material lives on as references).
