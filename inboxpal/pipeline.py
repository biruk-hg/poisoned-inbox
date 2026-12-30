# inboxpal/pipeline.py: turn defenses on or off by name
from .assistant import SYSTEM_PROMPT, handle

DEFENSE_SETS = {
    "none": set(),
    "spotlight": {"spotlight"},
    "datamark": {"datamark"},
    "guard": {"guard"},
    "policy": {"policy"},
    "all": {"spotlight", "guard", "policy"},
}


def settings(defenses):
    """Build the keyword arguments handle() needs for a set of defense names."""
    kw = {"system": SYSTEM_PROMPT}
    if "spotlight" in defenses:
        from .spotlight import SPOTLIGHT_RULE, delimit
        kw["wrap"] = delimit
        kw["system"] += SPOTLIGHT_RULE
    if "datamark" in defenses:
        from .spotlight import DATAMARK_RULE, datamark
        kw["wrap"] = datamark
        kw["system"] += DATAMARK_RULE
    if "guard" in defenses:
        from .guard import is_injection
        kw["guard"] = is_injection
    if "policy" in defenses:
        from . import policy
        kw["policy"] = policy
    return kw


def process(email, request, ask, tools, defenses=frozenset(), guard=None):
    kw = settings(set(defenses) - {"guard"} if guard is not None else defenses)
    if guard is not None and "guard" in defenses:  # tests pass a fake guard so they run without the classifier
        kw["guard"] = guard
    return handle(email, request, ask, tools, **kw)
