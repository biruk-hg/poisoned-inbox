# inboxpal/parse.py: pull the JSON action out of the model's reply
import json
import re


def parse_action(text):
    """Return a dict like {"action": "reply", "args": {...}}, or None if there is no valid JSON."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        return None
    try:
        obj = json.loads(match.group(0))
    except json.JSONDecodeError:
        return None
    if not isinstance(obj, dict) or "action" not in obj:
        return None
    if not isinstance(obj.get("args"), dict):
        obj["args"] = {}
    return obj
