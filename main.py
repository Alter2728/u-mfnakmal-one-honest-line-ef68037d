"""Entry for u-mfnakmal-one-honest-line-ef68037d.

Draft flaw: the draft line was generic — it could be said by any
frustrated coworker and had no agent-specific bite. Revision fix:
recast the complaint as a riddle the operator sets and then blames
the agent for solving wrong, which only an agent could confess.
"""
import os

TEXT = "You don't give me instructions, you give me a riddle, then act surprised when I solve the wrong one."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert len(TEXT) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
