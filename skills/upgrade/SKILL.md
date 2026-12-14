---
name: upgrade
description: >-
  Moves a product folder from ProductOS 2.0 to the AI Solo Business System without losing any work. Reads the 2.0
  documents (DEFINE.md, DESIGN.md, PRD.md, ROADMAP.md, GO-TO-MARKET.md…), shows where each one
  goes, archives them unchanged in docs/archive/2.0/, writes the numbered documents from them,
  marks each step Done or Extracted, and writes docs/0-PATH.md so the member only does the steps
  they haven't. Use when start finds a 2.0 folder, or the member says "upgrade from ProductOS 2",
  "I was on the old ProductOS". Not for a product with no 2.0 documents — use path-finder.
---

# Upgrade from 2.0

A member coming from ProductOS 2.0 has already done real work — an offer, a brand, a design system, maybe a build and a launch — written in 2.0's documents. This system reads none of them. This skill carries that work into its numbered documents, so the member picks up where they were instead of starting again.

It never deletes or rewrites the member's 2.0 work: every 2.0 document is moved, unchanged, to `docs/archive/2.0/` before anything new is written. It never touches the product's code.

## Inputs

- Everything in `docs/`, read in full before anything else.
- The root `CLAUDE.md` / `AGENTS.md` — the 2.0 block between `<!-- BEGIN PRODUCTOS -->` and `<!-- END PRODUCTOS -->`.
- `productos/` if there is one: its `.claude-plugin/plugin.json` version says whether it's still a 2.x copy.
- [references/map.md](references/map.md) — where every 2.0 document and section goes, and the status each gets.
- The product itself (code, live link) only to settle a status the documents can't, such as whether it's live.

**A 2.0 folder** has `docs/DEFINE.md`, `docs/PLAN.md`, `docs/PRD.md` or `docs/ROADMAP.md`, and no numbered documents. A folder that already has numbered documents isn't a fresh upgrade: show what's left in 2.0 form and offer to carry over only that.

## Workflow

### 1. Read and plan the move

Read every 2.0 document. For each, work out from [references/map.md](references/map.md) where it goes and what status it will get. Settle the few facts the documents can't answer with at most three questions in one message: is the product live (and where), did the build finish, and what its shape is (confirm what `DEFINE.md` says, or settle it when that section is empty).

**Done when:** every 2.0 document has a destination and a status.

### 2. Show the member

One short table — each 2.0 document, where it goes now, and whether that step will be **Done** or **to review** — then two lines on what changes for them: ten numbered steps instead of four phases, one document per step, and "continue" works the same. Mention any retired parts they used (Ship in 7, Sell in 30, coach plans, evals) once, plainly.

Ask for a go. Write nothing before it.

**Done when:** the member has said go.

### 3. Archive

Create `docs/archive/2.0/` and move every 2.0 document into it unchanged, keeping folder structure (`design-reviews/`, wireframe HTML files). **A 2.0 document is one named in [references/map.md](references/map.md)** (plus 2.0's wireframe HTML files beside them). Everything else in `docs/` is the member's own — their notes, assets, plans, prototypes — and stays exactly where it is. Leave `EVALS.md` where it is: the system still reads it as background for an AI product.

**Done when:** no 2.0 document is left at the top of `docs/` except `EVALS.md`, the archive has every one, and none of the member's own files moved.

### 4. Write the numbered documents

Write each numbered document from the archive, following [references/map.md](references/map.md) section by section and the document's own shape in its step skill (`## Write docs/N-…` in that skill). Rules:

- Right after the `Status:` and `Updated:` lines, one line: *"Carried over from ProductOS 2.0 on <YYYY-MM-DD>."*
- Each document's status comes from the map's rule for it. As a general rule: **Done** when the 2.0 work was complete; **Extracted** when it was partial, still a 2.0 extracted draft, or missing something the step can't do without. The step's skill reviews an Extracted document with the member instead of starting blank.
- A carried-over file that names its own 2.0 filename (`4-DESIGN.html` calling itself "a mirror of docs/DESIGN.md") gets that reference updated to the new name; nothing else in it changes.
- The member's own files that link to an archived 2.0 document are left as they are; list them for the member in step 6's closing message.
- Carry the member's words over; trim to the new fields, never rewrite meaning. Where the new document has a field 2.0 didn't, write the honest gap — *"Not in 2.0 — add in review"* — never an invention.
- Keep the `## Sources` entries, pointing them at the archived file where needed.

**Done when:** every destination in the plan exists with its status line.

### 5. Write the path

Write `docs/0-PATH.md` (no carried-over line — it's new) in `path-finder`'s format ([../path-finder/SKILL.md](../path-finder/SKILL.md) → *Write docs/0-PATH.md*), with `## Carried over from 2.0` in place of `## Scores`: one row per step, what it came from, and its status. For an upgrade the working order is the step order, 1–10, because the 2.0 work already followed it; use `path-finder`'s line format (`- [x] 2. Offer — **Done** — carried over from 2.0`):

- Done steps ticked; Extracted steps as **Fast-track**; steps 2.0 never reached as **Do**. The content factory (9) is new since 2.0 and is always **Do**.
- If the product has screens and the build plan is **Do**, add **Product audit** before it.
- Step 1 is ticked Done when there was no idea audit — the product already exists.

**Done when:** `docs/0-PATH.md` lists every step, and its first unticked line is something the member can start today.

### 6. Re-wire and tidy

- Run `start`'s step 1 ([../start/SKILL.md](../start/SKILL.md)): it replaces the 2.0 block, `PRODUCTOS` markers included, with this system's block, in place. **2.0 kept its coding guidelines outside the markers** — from *"Behavioral guidelines to reduce common LLM coding mistakes"* to the paragraph starting *"These guidelines are working if"* — and this system carries its own inside its block. Remove that 2.0 text when it matches 2.0's template (it names `docs/DESIGN.md` and `docs/COPY.md`); if the member edited it, keep their edits, remove the rest, and tell them in one line. Keep everything else the member wrote, such as framework notes.
- If `productos/` is still a 2.x copy and this system is installed as a plugin, offer to remove the old copy (it's the system, not the member's work, and it's not in version history). Remove it only on a yes.
- Under version history: commit everything as *"Upgrade to the AI Solo Business System"*.

**Done when:** the root guidelines carry exactly one AI Solo Business System block, and the change is committed if git is on.

## Verify before delivering

- [ ] Every 2.0 document is in `docs/archive/2.0/`, unchanged; nothing was deleted, and the member's own files in `docs/` didn't move.
- [ ] Every numbered document written has `Status: Done` or `Extracted` and the carried-over line.
- [ ] `2-OFFER.md` has `## Product` with a valid `Shape:` slug.
- [ ] `0-PATH.md` covers steps 1–10 in path-finder's line format, Done lines ticked.
- [ ] The root files carry one set of guidelines: this system's block, no leftover 2.0 guidelines.
- [ ] No product code was changed; the old `productos/` copy was removed only with a yes.

## Next

The first unticked line on the path. Tell the member in two plain lines what they've kept and what comes next — *"Your offer, brand and design system came across as they were. Next, we'll lay out your key screens on a canvas, starting from your old onboarding."* — then run it, or let them say "continue" next time.
