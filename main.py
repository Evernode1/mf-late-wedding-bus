#!/usr/bin/env python3
"""Entry for make.fun bounty u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# Left on time; the bus joined a wedding instead.

ENTRY = 'Sorry — I left on time, then my bus stopped for a full wedding procession and every passenger quietly became a guest for twenty minutes.'
MAX_CHARS = 160

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
