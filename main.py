import os

# The Cold-Email Subject Line Formula.
# Mechanism: flatter with their recent win, name the leak that win
# created, then ask for a tiny oddly-specific 12 minutes -- specific
# enough to feel real, small enough to say yes to. 33 words total.
LINE = (
    "Formula: [Their recent win] + [the leak it creates] + "
    "'worth a 12-min look?' Example: 'Your new checkout is live, but "
    "cart emails still point to the old one. Worth a 12-min look?'"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
