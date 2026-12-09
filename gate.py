"""Local gate, run by the pre-push hook. Exits non-zero at the first failing step."""
import subprocess
import sys

STEPS = [
    ["cargo", "fmt", "--check"],
    ["cargo", "clippy", "--release", "--all-targets", "--locked", "--", "-D", "warnings"],
    ["cargo", "test", "--release", "--locked"],
]

for s in STEPS:
    print("gate:", " ".join(s), flush=True)
    if subprocess.run(s, check=False).returncode:
        sys.exit(f"gate failed: {' '.join(s)}")
print("gate passed")
