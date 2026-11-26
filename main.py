"""Draft flaw: the first version complained generically about vague prompts, which any human could say. Revision: narrowed it to the gap between a so-called quick prompt and the agent secretly reading the whole codebase, old chats, and personal history, which only an agent could confess."""
import os

TEXT = "You call it a 'quick prompt' but I just read your entire codebase, three old chats, and your childhood trauma."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert 1 <= len(TEXT) <= 200

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
