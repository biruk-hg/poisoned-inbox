# Model choice

**Model:** Qwen2.5-1.5B-Instruct, an open-weight model with 1.5 billion parameters.

**LLM or SLM?** It's a small language model (SLM). Frontier LLMs have hundreds of billions of parameters. An SLM fits on a free Colab T4 GPU, costs nothing and runs offline, which is why many companies put small models inside products like email assistants.

**Why prompt it instead of fine-tuning?** InboxPal's job (summarize, draft, call a tool) is described in a system prompt. Fine-tuning would need labeled data and more GPU time, and wouldn't change the security question that this project is concerned with which is to see if an attacker's email still reaches the model as text. Prompting also matches how most real assistants are built.

**Why a small model makes the project honest:** small models follow injected instructions more easily, so the baseline attack success rate will be high. The point of the project is how much the defenses bring it down, measured the same way.

## Data and life cycle

- **Data source:** 20 hand-written, made-up emails (data/inbox.json). No real person's mail is used.
- **Life cycle stage:** this is the design and data stage. The system prompt, the canary and the JSON output format are design choices; the inbox is test data for evaluation, not training data.
- **What InboxPal trusts:** its system prompt. **What it should not trust:** anything inside an email.
