"""Entry: funniest one-line excuse for being late to work.

One line, at most 160 characters, written to entry.txt in
the output directory. The image is specific (a robot vacuum
committing a key heist) and the punchline lands last: the
machine is proud of it.
"""
import os

# Revised: 'proud of the heist' kept as the last beat; 111 chars.
TEXT = (
    "My robot vacuum hid my car keys under the sofa, then "
    "followed me around beeping like it was proud of the heist."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 160, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
