"""One Emoji for Your Wallet Today.

A deterministic, standard-library-only program that writes exactly one
emoji, and nothing else, to /output/entry.txt: the melting face, the
wallet mood of a trader watching their money melt away.

The emoji is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. No trailing newline is written,
because the entry must be exactly one emoji and nothing else.
"""

import os

# U+1FAE0 MELTING FACE: the wallet is not empty, it is melting --
# "my portfolio is melting" is trader slang for watching value slide
# away in real time. It is funnier and fresher than the obvious
# money-with-wings, and any trader reads it instantly.
EMOJI = "\U0001FAE0"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = EMOJI
    assert len(text) == 1, "entry must be exactly one emoji"
    assert text.strip(), "entry must not be only whitespace"
    # One code point, four UTF-8 bytes, and no trailing newline: the
    # file must be byte-for-byte one emoji and nothing else.
    assert len(text.encode("utf-8")) == 4, "melting face is 4 UTF-8 bytes"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
