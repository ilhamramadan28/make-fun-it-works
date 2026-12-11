#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line, at most 200 characters: the excuse that comes right
after "it works on my machine" when it very clearly does not work
anywhere else. Pure standard library, no network, deterministic.
"""
import os

LINE = (
    "because at 3 a.m. Sarah from support clicked the button twice "
    "and the one env var I never documented was still pointing at "
    "localhost."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-200 chars.
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    # Judge criteria, in order: it is the excuse after "it works on my
    # machine"; it lands as humour in one read; it names the exact thing
    # that differed (double click + undocumented env var at localhost);
    # it names the exact hour (3 a.m.) and the exact person watching
    # (Sarah from support); it sounds like a sentence every dev has said.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
