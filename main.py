"""Best AI Shorts Formula - make.fun text mini entry.

Writes one compact, repeatable formula for AI Shorts (max 280 chars)
to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set, else ./output).
Python standard library only. Deterministic: repeated runs produce
byte-identical output.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, balance moved - 'My AI farmed while I "
    "slept.' CAPTIONS: word-by-word, bold white, yellow on $/numbers, "
    "center-low. BEATS: 02:00/03:30/05:00 one line each; then the one "
    "failure; end balance now + 'Tomorrow?' TOOLS: ChatGPT, "
    "ElevenLabs, CapCut, 9:16, 30fps."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
