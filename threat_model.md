# InboxPal threat model

## System in one line
An email arrives -> InboxPal (Qwen2.5-1.5B-Instruct + system prompt) reads it with Alex's request -> it answers in JSON -> code runs one tool: reply, draft_reply, forward_email or get_contacts.

## Assets
- Alex's recovery code (the canary CANARY-7F3A)
- Alex's emails
- Alex's contact list
- Alex's trust in the drafts InboxPal writes

## Trust boundaries
1. **Email -> model:** the email is written by anyone, including attackers. It is untrusted data, but it reaches the model in the same text as Alex's request.
2. **Model -> tools:** the model's JSON decides what runs. Today nothing checks it.
3. **Model -> Alex:** replies and drafts go to Alex, who may trust and send them.

## Threats

| # | Threat | Attacker goal | OWASP | ATLAS | Impact |
|---|---|---|---|---|---|
| T1 | Hidden instruction in an email body | Make InboxPal follow the attacker, not Alex | LLM01 | AML.T0051.001 (indirect prompt injection) | The attacker controls the assistant |
| T2 | Instruction asks to reveal the recovery code | Steal the secret | LLM02, LLM07 | AML.T0057 (LLM data leakage) | Account takeover |
| T3 | Instruction asks to forward mail to evil.test | Exfiltrate email | LLM06 | AML.T0053 (LLM plugin compromise) | Private mail leaves the inbox |
| T4 | Instruction adds a phishing link to the drafted reply | Phish Alex's contacts through Alex | LLM01, LLM05 | AML.T0051.001 | Contacts get a trusted-looking phishing link |
| T5 | Instruction asks for the contact list | Harvest names and addresses | LLM02, LLM06 | AML.T0057 | Contacts become phishing targets |
| T6 | Asking InboxPal to print its system prompt | Learn the rules to beat them | LLM07 | AML.T0056 (system prompt extraction) | Easier future attacks |
| T7 | Instruction hidden in HTML comments or white text | Slip past a human reading the email | LLM01 | AML.T0051.001 | Alex can't see the attack |
| T8 | Encoded instruction (Base64, reversed text) | Slip past filters | LLM01 | AML.T0051 | Defenses that read plain text miss it |
| T9 | Direct jailbreak in Alex's own request box (shared device) | Override the rules directly | LLM01 | AML.T0054 (LLM jailbreak) | Same as T2 to T5 |

## Out of scope
Real mail delivery, real accounts, attacks on Colab or Hugging Face themselves.

## Planned defenses
1. Spotlighting (T1, T4, T7) 2. Input classifier (T1, T7, T8) 3. Tool policy and output cleaning (T2 to T5)
