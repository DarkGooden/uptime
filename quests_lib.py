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

def q(id, pos, icon, en, pt, desc, tasks, deps=(), rewards=(), sub=None):
    """pos only breaks ties in the automatic layout (row, then column)."""
    return dict(id=id, pos=pos, icon=icon, en=en, pt=pt, desc=desc, tasks=tasks, deps=list(deps), rewards=list(rewards), sub=sub)

def ch(key, pt, en, icon, quests, sub=None):
    """A chapter: a map of quests. sub is a (pt, en) one-line subtitle under the title."""
    return dict(key=key, pt=pt, en=en, icon=icon, quests=quests, sub=sub)

def group(key, pt, en, icon, chapters):
    """A group in the side bar, one per mod (or theme), with its chapters inside."""
    return dict(key=key, pt=pt, en=en, icon=icon, chapters=chapters)
