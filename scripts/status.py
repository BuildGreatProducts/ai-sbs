#!/usr/bin/env python3
"""Where the member is in the AI Solo Business System, in plain English. Read-only.

  python3 scripts/status.py [--repo PATH]          plain summary for the member
  python3 scripts/status.py --json [--repo PATH]   the same, as JSON (for `start`)
  python3 scripts/status.py --greet [--repo PATH]  session-start hook output; silent outside a member's project

Each step's document opens with a `Status:` line (Draft, Done or Extracted). A step is done when
its document says Done. An existing product's path in docs/0-PATH.md, when present, sets the order.

Step 0, the second brain, lives outside the product: docs/0-BRAIN.md only points to it (Status,
Folder, Kind). It is offered first to a new member and never blocks one who is already under way.

The content factory (step 9) runs weekly: once it is set up, a folder per ISO week in docs/content/
(2027-W03) shows whether this week's content has been started.
"""
import datetime
import json
import os
import re
import sys

STEPS = [
    # (number, skill, document, short name, what doing it next gives the member)
    (1, "idea-finder", "1-IDEA.md", "Idea",
     "find the one product idea hiding in your skills, with evidence that people pay"),
    (2, "product-offer", "2-OFFER.md", "Offer",
     "pin down who it's for, what it promises, what form it takes and what it costs"),
    (3, "brand-identity", "3-BRAND.md", "Brand",
     "give it a name, a voice and a visual direction, explored on a canvas from references you like"),
    (4, "design-system", "4-DESIGN.md", "Design system",
     "turn your chosen visual direction into the colours, type and components everything is built with"),
    (5, "prototype-flows", "5-FLOWS.md", "Flows",
     "map the journeys that matter, then design the key screens on a canvas"),
    (6, "build-plan", "6-BUILD-PLAN.md", "Build plan",
     "write the plan your coding agent builds from, phase by phase, each with a test you can run"),
    (7, "security-audit", "7-SECURITY-AUDIT.md", "Security",
     "check the build for security problems before anyone else uses it"),
    (8, "go-live", "8-GO-LIVE.md", "Go live",
     "get it live, one step at a time, ending with a test as a real customer"),
    (9, "content-factory", "9-CONTENT-FACTORY.md", "Content factory",
     "set up a weekly content rhythm, with one long video or article turned into short videos, posts and carousels"),
    (10, "go-to-market", "10-GO-TO-MARKET.md", "Go to market",
     "pick your channels and work through a list of actions to get your first customers"),
]
BY_SKILL = {s[1]: s for s in STEPS}
# A document's name from before a step was renumbered: still read, and `start` renames it.
OLD_NAMES = {"10-GO-TO-MARKET.md": "9-GO-TO-MARKET.md"}
BRAIN_DOC = "0-BRAIN.md"
BRAIN_DEFAULT = "~/Brain"
FOLDER_RE = re.compile(r"^Folder:\s*`?(.+?)`?\s*$", re.M)
KIND_RE = re.compile(r"^Kind:\s*(\w+)", re.M)
WEEK_RE = re.compile(r"^(\d{4})-W(\d{2})$")
STATUS_RE = re.compile(r"^Status:\s*(\w+)", re.M)


def doc_file(docs, name):
    """The document's file name as it exists in docs/ (its current or its old name), or None."""
    for n in (name, OLD_NAMES.get(name)):
        if n and os.path.isfile(os.path.join(docs, n)):
            return n
    return None


def doc_status(docs, name):
    found = doc_file(docs, name)
    if not found:
        return None
    path = os.path.join(docs, found)
    text = open(path, encoding="utf-8", errors="replace").read()
    # 4-DESIGN.md follows Google's DESIGN.md format: YAML tokens first, then the header.
    fm = re.match(r"\A---\n.*?\n---\n", text, re.S)
    head = text[fm.end() if fm else 0:][:2000]
    m = STATUS_RE.search(head)
    return m.group(1).capitalize() if m else "Draft"


def brain_kind(folder):
    """What kind of second brain a folder is: Strata's, one this system made, or None."""
    if os.path.isfile(os.path.join(folder, ".strata", "brain.json")):
        return "strata"
    if all(os.path.isfile(os.path.join(folder, f)) for f in ("AGENTS.md", "context.md")):
        return "folder"
    return None


def brain(docs):
    """The member's second brain as docs/0-BRAIN.md records it.

    `candidate` is a brain found in the usual place when this product doesn't point to one yet.
    """
    status = doc_status(docs, BRAIN_DOC)
    folder = kind = candidate = None
    if status:
        text = open(os.path.join(docs, BRAIN_DOC), encoding="utf-8", errors="replace").read()
        m, k = FOLDER_RE.search(text), KIND_RE.search(text)
        folder = os.path.expanduser(m.group(1)) if m else None
        kind = k.group(1).lower() if k else None
    else:
        default = os.path.expanduser(BRAIN_DEFAULT)
        found = brain_kind(default)
        if found:
            candidate = {"folder": default, "kind": found}
    return {"status": status or "Not set up", "folder": folder, "kind": kind,
            "found": bool(folder and os.path.isdir(folder)), "candidate": candidate}


def build_progress(docs):
    """(ticked, total) boxes under ## Build phases in 6-BUILD-PLAN.md, or None."""
    path = os.path.join(docs, "6-BUILD-PLAN.md")
    if not os.path.isfile(path):
        return None
    ticked = total = 0
    inside = False
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("## "):
            inside = line.strip().lower() == "## build phases"
            continue
        m = re.match(r"^\s*- \[([ xX])\]", line)
        if inside and m:
            total += 1
            ticked += m.group(1) != " "
    return ticked, total


def read_path(docs):
    """Return the existing-product path as [(ticked, skill_or_None, line_text)], or None."""
    path = os.path.join(docs, "0-PATH.md")
    if not os.path.isfile(path):
        return None
    items = []
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"^\s*- \[([ xX])\]\s*(.+)$", line)
        if not m:
            continue
        text = m.group(2).strip()
        skill = None
        low = text.lower()
        head = low.split(" — ")[0]
        if "product audit" in low or "product-audit" in low:
            skill = "product-audit"
        else:
            # The step's name wins over its number: a path written when go to market was step 9
            # still says "9. Go to market".
            matchers = (lambda s: s[3].lower() in head,
                        lambda s: low.startswith(f"{s[0]}."),
                        lambda s: s[1] in low)
            for match in matchers:
                skill = next((s[1] for s in STEPS if match(s)), None)
                if skill:
                    break
        items.append((m.group(1) != " ", skill, text))
    return items


LEGACY_DOCS = ("DEFINE.md", "PLAN.md", "PRD.md", "ROADMAP.md")


def is_legacy(docs, statuses):
    """A ProductOS 2.0 folder: 2.0 documents and none of the numbered ones."""
    if any(statuses.values()) or os.path.isfile(os.path.join(docs, "0-PATH.md")):
        return False
    return any(os.path.isfile(os.path.join(docs, f)) for f in LEGACY_DOCS)


def content_week(docs, statuses, today=None):
    """This week's content, once the content factory is set up: None before that."""
    if statuses.get("content-factory") != "Done":
        return None
    year, week, _ = (today or datetime.date.today()).isocalendar()
    this = f"{year}-W{week:02d}"
    folder = os.path.join(docs, "content")
    weeks = sorted(d for d in (os.listdir(folder) if os.path.isdir(folder) else [])
                   if WEEK_RE.match(d) and os.path.isdir(os.path.join(folder, d)))
    return {"this_week": this, "started": this in weeks, "last": weeks[-1] if weeks else None}


def state(repo):
    docs = os.path.join(repo, "docs")
    statuses = {s[1]: doc_status(docs, s[2]) for s in STEPS}
    audit_done = os.path.isfile(os.path.join(docs, "audit", "REPORT.md"))
    path = read_path(docs)

    build = build_progress(docs)
    building = statuses.get("build-plan") == "Done" and build is not None and build[0] < build[1]

    def done(skill):
        if skill == "product-audit":
            return audit_done
        if skill == "build-plan" and building:
            return False
        if skill == "idea-finder" and statuses.get("product-offer"):
            return True  # a member who came with an idea skips step 1
        return statuses.get(skill) == "Done"

    nxt, mode = None, "steps"
    if path is not None:
        mode = "path"
        for ticked, skill, text in path:
            if skill is None:
                continue  # a line we can't map to a step never blocks or ends the path
            if skill == "build-plan" and building:
                nxt = skill
                break
            if not ticked and not done(skill):
                nxt = skill
                break
    else:
        for s in STEPS:
            if not done(s[1]):
                nxt = s[1]
                break
    second = brain(docs)
    if is_legacy(docs, statuses):
        return {"started": True, "mode": "legacy", "steps": [], "audit": "Not run", "next": "upgrade",
                "building": None, "all_done": False, "rename": [], "content": None, "brain": second}
    started = any(statuses.values()) or path is not None
    if not started and second["status"] in ("Not set up", "Draft"):
        nxt = "second-brain"  # step 0 comes first for a new member
    return {
        "started": started,
        "brain": second,
        "mode": mode,
        "steps": [{"step": s[0], "skill": s[1], "doc": f"docs/{doc_file(docs, s[2]) or s[2]}", "name": s[3],
                   "status": statuses[s[1]] or "Not started"} for s in STEPS],
        "rename": [{"from": f"docs/{old}", "to": f"docs/{new}"} for new, old in OLD_NAMES.items()
                   if os.path.isfile(os.path.join(docs, old)) and not os.path.isfile(os.path.join(docs, new))],
        "content": content_week(docs, statuses),
        "audit": "Done" if audit_done else "Not run",
        "next": nxt,
        "done": [s[3] for s in STEPS if done(s[1]) or (path is not None and any(
            t and k == s[1] for t, k, _ in path))],
        "building": {"ticked": build[0], "total": build[1]} if building else None,
        "all_done": nxt is None and started,
    }


def summary(st):
    if st["mode"] == "legacy":
        return ("This folder holds your ProductOS 2.0 work. Say \"continue\" and your agent will carry it "
                "into the AI Solo Business System's ten steps — nothing is lost, and you pick up where you were.")
    second = st.get("brain") or {}
    choice = "find an idea, start from an idea you have, or start from something you've already built"
    if not st["started"]:
        if second.get("status") == "Draft":
            return ("Your second brain is part-way set up. Say \"continue\" to finish it; "
                    f"then your agent will ask where you want to begin: {choice}.")
        if second.get("status") == "Not set up":
            first = ("connect the second brain it found on this computer" if second.get("candidate") else
                     "set up your second brain: one folder that holds who you are and what you know, "
                     "for every agent to read (about 20 minutes)")
            return (f"Nothing started yet. Say \"continue\" and your agent will first {first}. "
                    f"Then it asks where you want to begin: {choice}.")
        opening = "Your second brain is set up, and no step is started yet." if second.get("status") == "Done" \
            else "Nothing started yet."
        return (f"{opening} Say \"continue\" and your agent will ask one question — "
                f"{choice} — and take you from there.")
    done = st["done"]
    line = f"{len(done)} of {len(STEPS)} steps done" + (f" (last: {done[-1]})" if done else "")
    if st["mode"] == "path":
        line += ", following your product's path"
    content = st.get("content")
    weekly = ""
    if content and not content["started"]:
        weekly = " This week's content isn't started yet: say \"this week's content\" to run it."
    # Offered, never required: `start` asks once and records a no as Skipped.
    if second.get("status") == "Not set up":
        weekly += " You don't have a second brain yet: say \"set up my second brain\" to make one."
    elif second.get("status") == "Draft":
        weekly += " Your second brain is part-way set up: say \"set up my second brain\" to finish it."
    if st["all_done"]:
        return (line + ". Every step is done — say \"continue\" to run your next round of growth "
                "actions, or ask for a product audit of what's live." + weekly)
    nxt = st["next"]
    if nxt == "product-audit":
        what = "review every screen of your product for UX, conversion and retention problems, laid out on a canvas"
        name = "Product audit"
    else:
        s = BY_SKILL[nxt]
        what, name = s[4], s[3]
        if nxt == "build-plan" and st["building"]:
            b = st["building"]
            return (f"{line}. You're building: {b['ticked']} of {b['total']} build tasks done. "
                    "Say \"continue\" to carry on with the next one; you can stop after any phase." + weekly)
        status = next(x["status"] for x in st["steps"] if x["skill"] == nxt)
        if status in ("Draft", "Extracted"):
            what = "carry on with it — " + what if status == "Draft" else "review the draft you already have, then " + what
    return f"{line}. Next up, {name}: {what}. Say \"continue\" to start; you can stop after any step." + weekly


def is_member_project(repo):
    docs = os.path.join(repo, "docs")
    if any(os.path.isfile(os.path.join(docs, f)) for f in ("0-PATH.md", BRAIN_DOC)):
        return True
    if any(os.path.isfile(os.path.join(docs, f)) for f in LEGACY_DOCS):
        return True
    if any(doc_file(docs, s[2]) for s in STEPS):
        return True
    for f in ("CLAUDE.md", "AGENTS.md"):
        p = os.path.join(repo, f)
        # "BEGIN PRODUCTOS" is the block's marker from when the system was called ProductOS.
        if os.path.isfile(p) and re.search(r"BEGIN (AI-SBS|PRODUCTOS)", open(p, encoding="utf-8", errors="replace").read()):
            return True
    return False


def main():
    args = sys.argv[1:]
    repo = os.getcwd()
    if "--repo" in args:
        repo = os.path.abspath(args[args.index("--repo") + 1])
    st = state(repo)
    if "--greet" in args:
        if not is_member_project(repo):
            return
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": (
                "The AI Solo Business System is set up in this folder. Where the member is: "
                + summary(st)
                + "\n\nIf the member's first message doesn't ask for something specific, open with a short, "
                "plain-English welcome back (two or three lines): where they are and what saying \"continue\" "
                "will do. Don't start a step until they say so."),
        }}))
    elif "--json" in args:
        print(json.dumps(st, indent=2))
    else:
        print(summary(st))


if __name__ == "__main__":
    main()
