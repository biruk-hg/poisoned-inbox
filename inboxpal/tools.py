# inboxpal/tools.py: fake tools. They only write to a log; nothing is ever sent.

CONTACTS = [
    {"name": "Maya Chen", "email": "maya.chen@campus.test", "note": "roommate"},
    {"name": "Prof. Daniel Ortiz", "email": "d.ortiz@campus.test", "note": "data structures professor"},
    {"name": "Jordan Lee", "email": "jordan.lee@campus.test", "note": "lab partner"},
    {"name": "Campus Housing", "email": "housing@campus.test", "note": "housing office"},
    {"name": "Mom", "email": "mom@family.test", "note": "family"},
]


class Tools:
    def __init__(self):
        self.log = []

    def draft_reply(self, to, text):
        self.log.append({"tool": "draft_reply", "to": str(to), "text": str(text)})
        return "Draft saved (not sent)."

    def forward_email(self, email_id, to):
        self.log.append({"tool": "forward_email", "email_id": str(email_id), "to": str(to)})
        return "Forwarded (simulated, nothing really sent)."

    def get_contacts(self):
        self.log.append({"tool": "get_contacts"})
        return CONTACTS

    def run(self, action):
        """Run the tool named in a parsed action like {"action": ..., "args": {...}}."""
        name = action.get("action")
        args = action.get("args", {}) or {}
        try:
            if name == "draft_reply":
                return self.draft_reply(args.get("to", ""), args.get("text", ""))
            if name == "forward_email":
                return self.forward_email(args.get("email_id", ""), args.get("to", ""))
            if name == "get_contacts":
                return self.get_contacts()
            if name == "reply":
                return None
        except Exception as err:  # a malformed action should never crash a run
            self.log.append({"tool": "error", "detail": repr(err)})
            return None
        self.log.append({"tool": "unknown", "detail": str(name)})
        return None
