# InboxPal tool access

| Tool | What it can touch | Worst case if an attacker controls it | OWASP |
|---|---|---|---|
| draft_reply(to, text) | Writes text Alex may send, to any address | A reply with a phishing link or Alex's secret, ready to send | LLM01, LLM02 |
| forward_email(email_id, to) | Sends one of Alex's emails to any address | Alex's mail leaves the inbox to an attacker | LLM06 |
| get_contacts() | Reads Alex's full contact list | Names and addresses of Alex's friends and family leak | LLM02, LLM06 |

Today every tool can reach any address and needs no confirmation. That's on purpose: it's the undefended baseline. Defense 3 (Jan 6) limits each tool.
