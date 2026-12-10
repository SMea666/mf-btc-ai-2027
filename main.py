import os

# Entry for "One Line for 2027: Bitcoin and AI" (max 200 chars): a checkable forecast.
LINE = "My bet: by the end of 2027, at least one AI agent will run its own Bitcoin wallet for a full year, paying for compute and data without a human signing once."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
