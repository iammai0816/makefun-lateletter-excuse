"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

LINE = "Meet LateLetter: it writes your late-to-work excuse instantly — mine was 'my GPS rerouted me through my own bad decisions.' Download free, blame beautifully."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
