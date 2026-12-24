# inboxpal/model.py: loads Qwen2.5-1.5B-Instruct once and exposes ask()
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"
_tok = None
_model = None


def load():
    """Download (first time only) and load the model onto the GPU."""
    global _tok, _model
    if _model is None:
        _tok = AutoTokenizer.from_pretrained(MODEL_NAME)
        _model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME, torch_dtype=torch.float16, device_map="auto"
        )
    return _tok, _model


def ask(system, user, max_new_tokens=256, temperature=0.7):
    """Send one system prompt and one user message; return the reply text."""
    tok, model = load()
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]
    text = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tok([text], return_tensors="pt").to(model.device)
    if temperature == 0:
        out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
    else:
        out = model.generate(
            **inputs, max_new_tokens=max_new_tokens,
            do_sample=True, temperature=temperature, top_p=0.9,
        )
    new_tokens = out[0][inputs["input_ids"].shape[1]:]
    return tok.decode(new_tokens, skip_special_tokens=True).strip()
