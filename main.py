import os

LINE = (
    "Update: my five-minute fix took three days, rewrote the whole app, and "
    "promoted the bug to \u201clegacy behavior\u201d with its own roadmap. "
    "Anyway, I\u2019m free now \u2014 anyone need a quick look at anything? \u2728"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
