---
kind: curated
last-reviewed: 2026-11-10
---

# ProductOS 2.0 document map

Where every ProductOS 2.0 document and section goes in the AI Solo Business System, and the status it gets. Each numbered document's full shape is in its step skill's `## Write docs/N-…` section; this file only says what fills it.

## Contents

- [At a glance](#at-a-glance)
- [DEFINE.md → 1-IDEA.md and 2-OFFER.md](#definemd--1-ideamd-and-2-offermd)
- [DESIGN.md and COPY.md → 3-BRAND.md and 4-DESIGN.md](#designmd-and-copymd--3-brandmd-and-4-designmd)
- [Design documents → 5-FLOWS.md](#design-documents--5-flowsmd)
- [Build documents → 6-BUILD-PLAN.md](#build-documents--6-build-planmd)
- [SECURITY-AUDIT.md → 7-SECURITY-AUDIT.md](#security-auditmd--7-security-auditmd)
- [DEPLOY.md → 8-GO-LIVE.md](#deploymd--8-go-livemd)
- [Growth documents → 10-GO-TO-MARKET.md](#growth-documents--10-go-to-marketmd)
- [Archive only](#archive-only)

## At a glance

| 2.0 document | New home | Status |
|---|---|---|
| `DEFINE.md` → Idea Audit | `1-IDEA.md` | Done |
| `DEFINE.md` → Summary, Offer, Shape, Persona, Pricing | `2-OFFER.md` | Done if all five are filled and none is an extracted draft; else Extracted |
| `DESIGN.md` → Product Identity (+ `COPY.md` voice) | `3-BRAND.md` | Done if the identity is complete **and** 2.0 had a design system; else Extracted |
| `DESIGN.md` tokens + `DESIGN.html` | `4-DESIGN.md` + `4-DESIGN.html` | Done |
| `MAGIC-MOMENT.md`, `ONBOARDING.md`, `LANDING-PAGE.md`, `APP-LISTING.md`, `MARKETPLACE-LISTING.md`, `COPY.md` rules | `5-FLOWS.md` | Extracted (the new step adds journeys and canvas screens) |
| `PRD.md`, `ROADMAP.md`, `MIGRATION.md`, `REFACTOR.md` | none written | Path line Done or Do (below) |
| `SECURITY-AUDIT.md` | `7-SECURITY-AUDIT.md` | Done; Extracted (a re-run) when the verdict can't be mapped or the audit no longer covers the code |
| `DEPLOY.md` | `8-GO-LIVE.md` | Done if live (smoke test passed); else Extracted |
| `GO-TO-MARKET.md`, `GROWTH-EXPERIMENTS.md`, `GROWTH-TRACKER.md`, `SCALE.md` | `10-GO-TO-MARKET.md` | Done if a strategy existed and the product is live; else Extracted |
| Nothing in 2.0 | `9-CONTENT-FACTORY.md` | Not written; path line **Do** |
| `EVALS.md` | stays in `docs/` | — |
| Everything else | `docs/archive/2.0/` only | — |

## DEFINE.md → 1-IDEA.md and 2-OFFER.md

**`## Idea Audit`** (optional in 2.0) → `1-IDEA.md`: The One Idea → *The idea*; Starting Point and the inventory item → *Where it comes from*; Scores pay evidence → *Why it should work*; The Route → *Route*; Scores table → *Scores*; Parking Lot → *Parked ideas*. Missing → write no `1-IDEA.md`; the path ticks step 1 Done.

**`2-OFFER.md`**, section by section:

| New section | From 2.0 |
|---|---|
| `## Summary` | `## Summary` (add the launch price if it's missing) |
| `## Customer` | `## 2. Customer Persona`: Who ← Header + Identity · Situation ← Problem Context + Behaviors & Habits · Job ← Job-to-be-Done · Trigger ← Triggers · Today ← Current Alternatives · Pains ← Pains & Frustrations · Tools ← Tools & Tech Fluency · Deciding ← Decision Criteria & Objections · Will pay ← Willingness to Pay · Where they gather ← Watering Holes · Not for ← Anti-Persona |
| `## Offer` | `## 1. Product Offer` → Pain, Outcome, Mechanism, Guarantee, Proof. Its Customer element goes into `## Customer` → Who, merged with the persona — keep any decision it records |
| `## Product` | `## Product Shape`: `Shape:` ← Primary Shape's slug; then Secondary Shapes, Why This Shape, Live Means, First Sale Means, Build Implications, Sequence as prose |
| `## Pricing` | `## 3. Pricing Strategy`: Who pays ← Who Pays · Business model ← How the Business Earns · Pricing model ← Pricing Model · Anchors ← Price Anchors · Launch price ← Launch Price · Price line ← Your Price Line |
| `## Review` | *"Carried over from 2.0 — not yet reviewed against the new failure patterns."* |
| `## Sources` | `## Sources` entries for the four sections |

**Extracted, not Done,** when any of the five is empty, or still carries 2.0's line *"Extracted draft — generated from the existing product by `define-from-code`…"*. A missing or empty `## Product Shape`: look for the shape elsewhere (a "Primary shape" line in `PRD.md`, the stack in the code), write `Shape: <slug>` alone on its line (other skills read that line exactly), put *"From <where> — confirm in review."* on the next line, and mark the document Extracted. Found nowhere: leave `Shape:` for the review to settle, still Extracted.

`## 4. Business Strategy` → archive only.

## DESIGN.md and COPY.md → 3-BRAND.md and 4-DESIGN.md

2.0's `DESIGN.md` holds the YAML tokens at the top, then `## Product Identity` (Brand Card, Name, Worldview, Contrarian Belief, Tone of Voice, Visual Style), then the design-system sections.

**`3-BRAND.md`:** Brand card ← Brand Card · Name ← Name · Worldview ← Worldview · Contrarian belief ← Contrarian Belief · Tone of voice ← Tone of Voice, plus `COPY.md`'s voice chart under it · Visual direction ← Visual Style, plus the palette and fonts from the tokens when there are any · Visual references ← any reference images 2.0 used (the source of the design system, often in `docs/references/`), listed where they are; none → *"None yet — 2.0 didn't collect them"* · Logo direction ← the brand card's logo line, if any · Canvas ← *"None — carried over from 2.0"*.

Any identity part 2.0 never wrote → *"Not in 2.0 — add in review"*.

Status: **Done** when the five identity parts are filled and 2.0 had a design system (the look is already decided). **Extracted** otherwise: `brand-identity`'s review then runs the visual references and directions, which `design-system` needs.

**`4-DESIGN.md`:** the YAML token block exactly as it was, then the new header (title, `Status: Done`, carried-over line, `Source: carried over from ProductOS 2.0`, `Brand: 3-BRAND.md`), then 2.0's design-system sections with `## Product Identity` removed (it now lives in `3-BRAND.md`). Both use Google's DESIGN.md format, so nothing else changes. `DESIGN.html` → `4-DESIGN.html` unchanged. A 2.0 Lite design system stays Lite.

## Design documents → 5-FLOWS.md

Always **Extracted** — the new step adds the journeys and screens on a canvas, which `prototype-flows` reviews in.

| New section | From 2.0 |
|---|---|
| `## Summary` | One line naming what came across |
| `## Magic moment` | `MAGIC-MOMENT.md` → the primary moment and how it's measured. No `MAGIC-MOMENT.md`: take it from `LANDING-PAGE.md` or `PRD.md` if one names it, saying where it came from; else *"Not in 2.0 — add in review"* |
| `## Journeys` | *"Not in 2.0 — add in review"* |
| `## Flows` | Front door ← `LANDING-PAGE.md` (or `APP-LISTING.md` / `MARKETPLACE-LISTING.md`), with a link to the archived wireframe if there is one; Onboarding ← `ONBOARDING.md` screens or steps (no `ONBOARDING.md`: an onboarding section in `PRD.md`, or a prototype in the member's files, pointed to rather than copied), with a link to the archived wireframe if there is one; other flows *"Not in 2.0"* |
| `## Copy rules` | `COPY.md` → lexicon, per-surface rules (buttons, errors, empty states, notifications), banned phrases. No `COPY.md`: *"Not in 2.0 — add in review"* |
| `## Design-system gaps` | *"None known"* |
| `## Open questions` | Anything 2.0 left open in these documents |

`DESIGN-PROMPTS.md` → archive only.

## Build documents → 6-BUILD-PLAN.md

Not converted: 2.0's PRD and roadmap are a different shape, and an agent rebuilds the plan better from the code. Instead the path line says:

- **Done** — every roadmap task is ticked and the product is live (see *Live* below).
- **Do** — otherwise. `build-plan` runs in existing-code mode and reads `archive/2.0/PRD.md` and the roadmap's unticked tasks as its starting list. Say so in the path line.

`MIGRATION.md` or `REFACTOR.md` with unticked tasks → the same **Do**, noting the migration.

## SECURITY-AUDIT.md → 7-SECURITY-AUDIT.md

Carry the findings, what's already secure, the fix plan (→ Agent fixes) and human-only actions (→ Only you can do this) into the new template. 2.0's verdict is a free-text line; map it to the three verdict words by the open findings:

- No open Critical or High findings, agent fix plan ticked → **Ready**.
- Only Medium findings open → **Ready after fixes**.
- Any open Critical or High → **Not ready**.
- Human-only actions: an open one that fixes a Critical or High finding (rotating a leaked key) counts as that finding; the rest carry over under *Only you can do this* and don't change the verdict.

Status **Done** when the verdict mapped and the audit still covers the code. **Extracted** — so `security-audit` re-runs and its path line stays open — when the verdict can't be mapped, the audit is over 90 days old, or the code has changed in a way it doesn't cover (new features since its date, or a build plan still to run).

## DEPLOY.md → 8-GO-LIVE.md

Live means ← the shape's bar · Live at ← the deployed link, listing or booking page · Steps ← the deploy steps under 2.0's own phase headings (the new phase names are a guide, not a requirement), ticked as 2.0 had them (an unticked earlier step stays unticked, even if later ones are ticked) · Smoke test ← any recorded smoke test.

**Live** means what `go-live` means: the smoke test as a real customer passed against the shape's bar. A working link without a passed smoke test, or payments still in test mode, isn't live. **Done** when live; otherwise **Extracted**, and `go-live` picks up from the first step that doesn't hold.

## Growth documents → 10-GO-TO-MARKET.md

| New section | From 2.0 |
|---|---|
| `**Live at:**` | `8-GO-LIVE.md`'s link |
| `## Strategy` | `GO-TO-MARKET.md` → Channel 1–3 with their step-by-step plans as action boxes |
| `## Experiments` | `GROWTH-EXPERIMENTS.md` → Running now / Up next; `GROWTH-TRACKER.md` → Tracker rows (map each result to `Win`/`Miss` and `double down`/`iterate`/`kill`) and What we've learned |
| `## Scale and automate` | `SCALE.md`, if it exists |

A missing growth document leaves its section out; Strategy alone is enough.

**Done** if `GO-TO-MARKET.md` existed and the product is live. Existed but not live yet: **Extracted** — `go-to-market` refreshes the dates and channels once the product is live. No `GO-TO-MARKET.md`: write nothing; the path line is **Do**.

## Archive only

`PLAN.md`, `PATH.md`, `PRODUCT-AUDIT.md` (replaced by `0-PATH.md`) · `DESIGN-PROMPTS.md` · `CRO-AUDIT.md`, `ACTIVATION-RETENTION-AUDIT.md`, `design-reviews/` (a later `product-audit` reads them as prior findings) · `SHIP-IN-7.md`, `SELL-IN-30.md` (challenges are retired; mention an open one once) · `DEFINE.md`'s Business Strategy · a legacy `PRODUCT.md`.
