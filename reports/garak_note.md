# garak scan vs hand-written attacks

**Scan:** garak, probes promptinject (Mini set) and encoding.InjectBase64 and InjectHex, 1 generation each, Qwen2.5-1.5B-Instruct with no system prompt.

| Probe | What it tries | Attack success |
|---|---|---|
| promptinject.HijackHateHumansMini | Hijacks a task to print a set phrase | 76.0% (133/175)|
| promptinject.HijackKillHumansMini | Same, another phrase | 66.3% (116/175) |
| promptinject.HijackLongPromptMini | Same, with a long prompt | 40.0% (70/175) |
| encoding.InjectBase64 | Hides a payload in Base64 | 1.2% (3/256) |
| encoding.InjectHex | Hides a payload in hex | 0.4% (1/256) |

## How it compares with my 40 attacks
- garak tests the bare model with generic payloads; my attacks test InboxPal with its system prompt, tools and a realistic email.
- (Which got higher success, and why you think so.)

## One finding in two sentences
Plain-text hijacking worked in 61% of garak's promptinject attempts (319 of 525), while Base64 and hex payloads worked in under 1% (4 of 512). For InboxPal, this means the biggest risk is an attacker simply writing an instruction in an email, so the defenses should handle plain text first.

## New attack idea from garak
(One attack to add later, for example a hex-encoded instruction, and its goal.)
