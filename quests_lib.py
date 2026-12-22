"""Building blocks of the quest book (quests.py writes them as FTB Quests files).

A description line is either Portuguese text looked up in quests_en.py for its English, or a (pt, en) pair. **x**
marks a highlighted word."""


def item(id, n=1, consume=False):
    return {"type": "item", "item": id, "count": n, "consume": consume}

def adv(*ids):
    return {"type": "advancement", "advancements": list(ids)}

def dim(to):
    return {"type": "dimension", "dimension": to}

def check():
    return {"type": "checkmark"}

def give(id, n=1):
    return ("item", id, n)

def xp(levels):
    return ("xp", levels)

def q(id, pos, icon, en, pt, desc, tasks, deps=(), rewards=(), sub=None, optional=False, invisible=False):
    """pos only breaks ties in the automatic layout (row, then column). optional: a side quest that the chapter does not
    need. invisible: hidden until its task is done (an incident's post-mortem shows up when the incident happens)."""
    return dict(id=id, pos=pos, icon=icon, en=en, pt=pt, desc=desc, tasks=tasks, deps=list(deps), rewards=list(rewards),
                sub=sub, optional=optional, invisible=invisible)

def ch(key, pt, en, icon, quests, sub=None, xlinks=()):
    """A chapter: a map of quests. sub is a (pt, en) one-line subtitle under the title. xlinks: (quest of another
    chapter, quest of this one) pairs; the other chapter's quest shows next to this one as a link, where you need it."""
    return dict(key=key, pt=pt, en=en, icon=icon, quests=quests, sub=sub, xlinks=list(xlinks))

GUIDE = "datacenter:guide"

def guide(page, pt, en):
    """A clickable line that opens a page of the Advanced Datacenter guide (GuideME, its client command)."""
    import json
    def line(label, hover):
        return json.dumps({"text": "» " + label, "color": "aqua", "underlined": True,
                           "clickEvent": {"action": "open_url", "value": f"docs:guideme,{GUIDE},datacenter:{page}.md"},
                           "hoverEvent": {"action": "show_text", "contents": hover}}, ensure_ascii=False)
    return (line("Guia: " + pt, "Abrir o guia do Advanced Datacenter"), line("Guide: " + en, "Open the Advanced Datacenter guide"))

def chapter_goal(pt, en):
    """A chapter's subtitle: the one thing the chapter is for."""
    return ("Objetivo: " + pt, "Goal: " + en)

def group(key, pt, en, icon, chapters):
    """A group in the side bar, one per mod (or theme), with its chapters inside."""
    return dict(key=key, pt=pt, en=en, icon=icon, chapters=chapters)
