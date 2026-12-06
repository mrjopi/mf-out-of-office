#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line out-of-office auto-reply.

The line inhabits the out-of-office format itself: polite corporate
opening, then the break on the last words. Machine-log numbers
(10,000 / 9,999) do the setup; the reader's own email is the final
straw. 129 characters, one line, no trailing newline.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = "Thank you for your email. I am out of office and will answer my 10,000 unread messages on return; 9,999 answered. Yours broke me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
