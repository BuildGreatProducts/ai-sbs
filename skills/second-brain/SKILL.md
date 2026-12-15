---
name: second-brain
description: >-
  Step 0. Sets up the member's second brain: one folder outside the product that holds who they
  are, what they know and what they've tried and sold, for any AI agent to read. Makes the folder,
  interviews the member one topic at a time, writes the notes and a one-page context.md, adds
  instructions any agent can follow, then shows how to open a chat on that folder and keep adding
  to it. Writes the brain folder and docs/0-BRAIN.md; a Strata brain is used as it is. Use when:
  "set up my second brain", "where do I keep my context", "add this to my brain". Not for finding
  a product idea — use idea-finder; not for the product's own documents — use start.
---

# Second brain

Before any idea, the member gets one folder that knows them: their background, skills, passions, what they've tried, what they've sold and who they know. It sits outside the product folder, so it outlives any one product and any agent can be pointed at it. Every later step reads it first and asks only what it doesn't already answer, and the member keeps one chat open on it to add to it and ask it things.

It is deliberately simple: folders of plain notes, one summary page, one page of instructions. No database, no app, nothing to maintain beyond "add this".

Take the voice of a good interviewer writing someone's file:

- **Their words, not yours.** Write what the member said, close to how they said it. Never tidy a real number into a round one, and never add a fact they didn't give.
- **One topic at a time.** Ask, listen, ask one follow-up where the answer is thin, move on. Twenty to thirty minutes in all.
- **Skipping is fine.** An unanswered topic is left out, not filled in. The brain grows later.
- **Concrete beats flattering.** "Ran a 6-person bakery for nine years" is worth more than "experienced entrepreneur". Ask for the number, the name, the year.
- **Private stays out.** No passwords, bank or card details, ID numbers, health records, or private details about other people.

## Inputs

- `docs/0-BRAIN.md` if it exists — the pointer to a brain already set up. `Done` → this is a top-up: read the brain's `context.md`, ask what's new or missing, and add it. `Skipped` → the member said no before; they've now asked, so carry on. `Draft` → an interview that stopped part-way: read what's written and pick up at the first topic with no note.
- The status script's `brain` entry (`python3 <this skill's folder>/../../scripts/status.py --json --repo .`): `candidate` is a brain folder found in the usual place that this product doesn't point to yet.
- Anything the member already has that says who they are: a CV, a LinkedIn export, an about page, an old sales page, notes. Optional; it saves them typing.
- Nothing from the product is required. This step runs before there is one.

## Workflow

### 1. Find out what exists

Ask one question: **"Do you already keep a second brain — in Strata, or a folder of notes an AI agent reads?"** Look before you ask: a `candidate` in the status, or a folder the member names.

| What you find | Do |
|---|---|
| **Strata** (the member says so, or the folder holds `.strata/brain.json`) | Use it as it is. Write nothing into it now. If its `context.md` is missing or nearly empty, tell the member to run Strata's own interview in the app. Write the pointer (step 8) with `Kind: strata` and stop. |
| **A brain this system made** (the folder has `AGENTS.md` and `context.md`) | Reuse it for this product: read `context.md`, offer a short top-up on anything thin or out of date, write the pointer. |
| **Some other notes folder or app** (Obsidian, Notion export, loose documents) | Don't reorganise it. Make the brain folder fresh (step 2) and offer to copy the useful files into its `Inbox/` to be filed. |
| **Nothing** | Carry on from step 2. |
| **The member doesn't want one** | Write the pointer with `Status: Skipped` and stop. Say once that every step still works, with more questions. |

**Done when:** you know whether you're making a brain, reusing one, or recording a no.

### 2. Make the folder

Recommend `~/Brain` (a folder called Brain in the member's home folder) and take any other place they prefer. It must be **outside the product folder** and outside any folder that is published (a public repository, a shared team drive). A folder that syncs privately (iCloud Drive, Dropbox) is fine and puts the brain on their other machines.

**If you can't write there.** Some agents can only touch the folder they were opened on (Cowork, and any agent that asks before writing elsewhere). The brain still goes outside the product: ask the member to allow the new folder when the app asks, or to make an empty `Brain` folder themselves and add it to this session, and carry on once you can write to it. Never fall back to putting the brain inside the product folder.

Create it with these folders, exactly as named (they match Strata's, so the brain opens there unchanged if the member ever moves to it): `Inbox`, `Me`, `Business`, `Customers`, `Offers`, `Voice`, `Content`, `Inspiration`. Copy [assets/AGENTS.md](assets/AGENTS.md) and [assets/CLAUDE.md](assets/CLAUDE.md) into it, filling in the member's name and today's date. Then write the pointer (step 8) with `Status: Draft`, so a stopped session can be picked up.

Tell the member in one line where it is and that it's theirs: plain files they can open, move or back up like any others.

**Done when:** the folder exists with its eight folders and both instruction files.

### 3. Interview

Follow [references/interview.md](references/interview.md): eight topics, in order, one at a time. Before the first question, ask whether they have anything to drop in instead of typing (a CV, an about page, a sales page); read what they give and ask only what it leaves open.

Write each topic's note as soon as the topic is done (step 4), not at the end: an interview that stops half-way still leaves a useful brain.

**Done when:** every topic is answered, skipped by the member, or covered by a file they gave.

### 4. Write the notes

Follow [references/notes.md](references/notes.md) for which note goes in which folder, what a note looks like, and the one-page `context.md`. Write a note only when there is something to put in it; an empty template is worse than no file. Files the member dropped in go in `Inbox/` as they are, and what they say is written into the notes.

**Done when:** every answered topic has its note, and `context.md` summarises them in a page with a line for each file under *Where to look*.

### 5. Read it back

Show the member `context.md` in the chat and ask one question: **"Is this you? What's wrong or missing?"** Fix what they correct, in the note and in the summary. This is the page every agent will read first, so a wrong line here is repeated everywhere.

**Done when:** the member has said the summary is right.

### 6. Open a chat on the brain

The brain earns its keep through one standing chat that sees **only** that folder. Follow [references/agent-session.md](references/agent-session.md) for the member's app (Claude, ChatGPT, Cursor, or a terminal agent), confirming the current steps live, and walk them through it click by click. Have them send the first message from that reference and check the answer sounds like them.

If their app can't open a folder (a phone, a web-only chat), give the fallback in that reference and say plainly what it can't do.

**Done when:** the member has a chat open on the brain folder that answered a question about them correctly, or knows exactly how to open one.

### 7. Teach the habit

Three things, shown once each, in the member's words:

1. **Add:** paste or type anything into the brain chat and say "add this". A call with a customer, a price they tested, a thought in the shower.
2. **Drop:** put any file in `Inbox/` and say "file my inbox".
3. **Ask:** "what do you know about my customers?", "draft this in my voice", "what have I tried that didn't work?"

Say what happens without them: each step of this system reads the brain before it asks them anything, and adds a short summary of what was decided, as [references/using-the-brain.md](references/using-the-brain.md) sets out.

**Done when:** the member has added one thing through the brain chat, or has said they'll do it later.

### 8. Write the pointer

Write `docs/0-BRAIN.md` in the product folder (below). It is the only thing this step leaves in the product.

**Done when:** the pointer says `Done` (or `Skipped`) and its folder line is the brain's full path.

## Write docs/0-BRAIN.md

```markdown
# Second brain

Status: Done
Updated: <YYYY-MM-DD>

Folder: <full path to the brain folder>
Kind: <folder | strata>

<One line: what's in it so far, and what the member skipped.>
```

- `Status` is `Draft` while the interview is under way, `Done` once the member has confirmed the summary (or the brain is Strata's, or reused), `Skipped` when the member declined. With `Skipped`, leave out `Folder` and `Kind`.
- Nothing about the member goes in this file. It may be committed with the product; the brain is not.

## Verify before delivering

- [ ] The brain folder is outside the product folder and outside anything published.
- [ ] It has the eight folders, `AGENTS.md`, `CLAUDE.md` and `context.md`; a Strata brain was left untouched.
- [ ] Every note holds only what the member said or a file they gave shows: no invented facts, no rounded numbers, nothing private that the rules exclude.
- [ ] No empty notes; every note is listed under *Where to look* in `context.md`.
- [ ] The member read `context.md` and said it's right.
- [ ] The member has a chat open on the brain folder, or exact steps to open one, and knows "add this" and "file my inbox".
- [ ] `docs/0-BRAIN.md` has the status and the full path, and nothing personal.

## Next

Tell the member the brain is ready and that the next thing is the product itself: say "continue" and `start` asks where they want to begin — finding an idea (`idea-finder`), shaping one they have (`product-offer`), or starting from something built (`path-finder`). Each of those now starts from what the brain already knows.
