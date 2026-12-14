---
kind: research
last-reviewed: 2026-12-14
---

# Production: tools and the by-hand way

How to get the mechanical jobs done — a transcript, cut clips, a rendered carousel, a schedule, the numbers — with whatever this member already has. The tools in this market change every few months, so this file holds the jobs and how to choose, never a product list. Every job has a by-hand way, and the factory works with none of the tools at all.

## Contents

- [Rules](#rules)
- [Start with what's connected](#start-with-whats-connected)
- [The jobs](#the-jobs)
- [Carousels](#carousels)
- [Clips](#clips)
- [Scheduling and posting](#scheduling-and-posting)
- [Reading the numbers](#reading-the-numbers)
- [Picking a tool](#picking-a-tool)
- [What to bring back](#what-to-bring-back)

## Rules

- **The by-hand way first.** Run the first two weeks with what's already here. Add a tool for the one job that cost the member the most time, and only then.
- **Free tier or trial.** No annual plan until a tool has held up for four weeks.
- **Never sign the member up, connect an account or accept terms for them.** Say what's needed and let them do it.
- **Nothing is posted, scheduled or sent without the member's yes on that piece.** Where a tool can save as a draft, use the draft.
- **The member's files stay the member's.** Before sending a recording to an outside service, say which service and ask.

## Start with what's connected

List what this harness can already do before looking anywhere else: installed plugins, connected tools and their skills. Look for:

- a **video editing** tool or plugin that can read a transcript, cut, reframe and caption;
- a **programmatic video or motion** tool that renders from code;
- a **scheduling** tool with the member's social accounts attached;
- a **design** tool or canvas ([../../brand-identity/references/design-tools.md](../../brand-identity/references/design-tools.md));
- a **browser** tool, for reading analytics pages the member is signed in to;
- **scheduled tasks**, to prompt the weekly run on the making day.

Test a connected tool once on something small before building the week around it.

## The jobs

| Job | With a tool | By hand |
|---|---|---|
| **Transcript with times** | A connected video tool's transcript; or a speech-to-text model run locally on the recording | The video platform's own transcript, copied by the member from the published video; or the member's notes with rough times |
| **Cutting clips** | A connected editing or clipping tool, driven from the cut list | The member cuts in any phone or desktop editor from the cut list you give them |
| **Reframing and captions** | The same tool; or `ffmpeg` on the member's machine for a centre crop and burned-in captions | The editor's auto-captions and vertical preset |
| **Carousels** | The renderer below; or a connected design tool | Open the slides page in a browser and print to PDF |
| **Thumbnails and quote images** | A connected design or image tool, in the design system's colours and type | The same slides page with one slide |
| **Scheduling** | A connected scheduler | The queue in `pieces.md`, posted by the member at the times given |
| **Numbers** | The scheduler's or an analytics tool's figures per post | The member reads them off each platform on review day |

## Carousels

The default is the renderer that ships with this system: it needs only Python and a Chromium-family browser (Chrome, Edge, Brave or Chromium) on the member's machine.

1. Copy [../assets/carousel.html](../assets/carousel.html) into the week's `carousel/` folder as `slides.html`.
2. Set the variables at the top of its `<style>` block from `docs/4-DESIGN.md`: background, text, accent and muted colours, the heading and body fonts, the corner radius. Set the handle and the product name in the footer.
3. Write one `<section class="slide …">` per slide from the agreed text. The page documents the slide kinds: `cover`, `point`, `list`, `quote`, `number`, `close`.
4. Render:

   ```
   python3 <this skill's folder>/../../scripts/carousel.py docs/content/<YYYY>-W<NN>/carousel/slides.html
   ```

   It writes `slide-01.png` onwards (for Instagram) and `carousel.pdf` (for LinkedIn) beside the page, at 1080×1350.
5. Look at the images before showing the member: text inside the margins, nothing cut off, the cover readable at thumbnail size. Fix the page and render again.

No browser the script can find → it says so and exits; open `slides.html` in any browser and print to PDF (the page size is already set), or take the slides to a connected design tool. No Python → the same.

## Clips

Whatever does the cutting, you write the **cut list** first ([repurposing.md](repurposing.md) → A clip from the long video): start and end times, the new first line, the caption text. Then:

- A connected editing tool → follow its own skill or guide; make one clip, show the member, then the rest.
- `ffmpeg` present and the member is happy to use it → cut each span, crop to 9:16 around the centre, and burn in captions from the transcript. A centre crop only works when the face or the action is centred: check a frame from each clip, and hand any that fail to the member's editor instead.
- Neither → the member cuts from the list. Offer to check each exported clip's length and first line against it.

Always export without any app's watermark.

## Scheduling and posting

- A connected scheduler is the simplest route: one tool, the member's accounts already attached, drafts supported. Queue only approved pieces.
- Posting straight to the platforms' own programming interfaces is rarely worth it for one person: several of them hold new apps to private-only posts until an audit, and some charge per post. Use a scheduler, or post by hand.
- Automated replies and direct messages get accounts restricted on most platforms. Replies stay with the member.
- For the long video itself, the member uploads: title, thumbnail, description and chapters come from `long.md`.

## Reading the numbers

Per piece, in this order: clicks on the tagged link, signups or sales the product recorded from that tag, replies and messages from people who look like customers, saves and sends, then views. Personal-profile figures on some platforms aren't available to outside tools at all; where a tool returns nothing, the member reads the number off the post. Put what was read, and where, in the scoreboard.

## Picking a tool

1. **Name the job in one line:** "cut five captioned vertical clips from a 20-minute talking video each week".
2. **Search for current options:** "best [job] tool [current year]", "[job] for solo creators", "[known tool] alternative"; read recent posts from people who use them, not the tools' own lists. Check whether the harness has a connector for it.
3. **Check two or three on their own pricing and documentation pages:** a free tier or trial that covers the member's weekly volume; whether it exports without a watermark on that tier; whether it can be driven from this harness or only by hand; updates in the last few months.
4. **Recommend one,** with the reason and the by-hand way, and let the member choose.

## What to bring back

For each tool in the member's document: the name and link, the job it does here, the price or free tier as read on its own page with the date, and the by-hand way. Put the pages in `docs/9-CONTENT-FACTORY.md` → Sources. No web search available: say so, name the job and the by-hand way, and mark any tool the member suggests **[member, unverified]**.
