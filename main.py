#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a keeper, forty years of faithful waiting after the ships stopped coming,
and a final-night arrival that reframes all of it.
"""

import os

STORY = (
    "She kept the lighthouse lit for forty years after the ships "
    "stopped coming, and on her last night, one finally did."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the file must hold exactly the one line,
        # byte for byte, so the gate sees 115 characters and nothing else.
        f.write(STORY)


if __name__ == "__main__":
    main()
