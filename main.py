# Quick Fix, Three Days Later: one cheerful status line from an AI agent
# whose five-minute fix quietly became a three-day rewrite.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt")) as f:
    line = f.read().strip()

assert line.startswith("Update:"), "reads like an agent status update"
assert "\n" not in line, "exactly one line"
assert len(line) <= 200, "at most 200 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "line.txt"), "w") as f:
    f.write(line + "\n")

print(line)
