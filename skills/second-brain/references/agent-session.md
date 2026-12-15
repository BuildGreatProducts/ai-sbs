---
kind: checklist
last-reviewed: 2026-12-15
---

# Opening a chat on the brain

The member needs one standing chat whose only folder is the brain. This file says how in each app as of December 2026. Apps move their buttons often: **confirm the steps live** (the app's own help pages, or the app itself if it's on screen) before you walk the member through them, and say so when something has moved.

## The checks, whichever app

- [ ] The chat is opened on the **brain folder itself**, not its parent and not the product folder. An agent that sees the whole home folder is the thing to avoid.
- [ ] The app can **read and write** files there. Read-only is not enough: "add this" has to save.
- [ ] The app picked up the instructions: `AGENTS.md` (ChatGPT, Codex, Cursor and most others) or `CLAUDE.md` (Claude). The first message below tests this.
- [ ] The member can find the chat again tomorrow: pinned, renamed "Second brain", or saved as a project.
- [ ] If the app asks how much it may do without asking, choose the setting where it may edit files in this folder and asks before anything else.

## Claude

**Desktop app (Mac or Windows), Cowork.** Start a new task in Cowork. Under the message box, open **Project or folder**, choose **Add folder**, and pick the brain folder. Allow access if the system asks. The desktop app has to stay open while it works. Saving it as a project keeps the folder attached for next time.

**Desktop app, Code tab, or Claude Code in a terminal.** Start a new session and choose the brain folder as its folder. In a terminal: go to the brain folder and run `claude`.

Claude reads `CLAUDE.md`, which points it at `AGENTS.md`.

## ChatGPT

**Desktop app (Mac or Windows).** Since mid-2026 the desktop app has three modes, Chat, Work and Codex, and Work and Codex can use files on the computer. Start in **Work** (or **Codex**), choose the brain folder as the working folder or make a project on that folder, and keep the chat. It reads `AGENTS.md`. The plain Chat mode, the website and the phone app can't open a folder: see the fallback.

Confirm this one live every time: the merge of Codex into the desktop app is recent, and where the folder is chosen has moved more than once.

## Cursor and other editors

**File → Open Folder**, choose the brain folder, and open the agent panel. Cursor reads `AGENTS.md`. The same goes for any editor with an agent built in.

## A terminal agent

Go to the brain folder and start the agent there (`claude`, `codex`, or another). It works in the folder it was started in.

## The first message

Have the member send this, and read the answer with them:

> Read AGENTS.md and context.md. Then tell me, in five lines, who I am and what I'm building, and name one thing you'd want to know that isn't here yet.

A good answer sounds like them and uses their numbers. If it's generic, the app didn't read the folder: check the folder it was opened on.

## The three habits

Show each once, in the brain chat:

1. **"Add this:"** followed by anything pasted or typed. The agent files it in the right note, dates it, and says where it went.
2. **"File my inbox."** After dropping files into `Inbox/`.
3. **A question or a job:** "What do you know about my customers?" "Write this email in my voice." "What have I tried that didn't work, and why?"

Good moments to add: after a customer call, after a sale or a refund, after a price test, when an idea changes, when they read something they want to remember.

## The fallback: no folder access

On a phone, on the web, or in an app that can't open a folder, the member can still use the brain to **ask**: upload `context.md` (and any notes that matter) to a project in that app. Say plainly what this can't do: it's a copy, it doesn't update itself, and "add this" won't reach the real folder. Anything they want kept, they add later from a chat that has the folder, or they paste it into a file in `Inbox/`.

## Keeping it safe

- The brain is the member's private file. It isn't put in a public repository or a shared team drive.
- A private sync (iCloud Drive, Dropbox) or a private backup is a good idea; suggest one if the folder is only on one machine.
- If they share their screen or a recording, the brain chat is one to close first.
