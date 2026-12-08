"""Write one system-prompt sentence to /output/entry.txt.

Deterministic: no randomness, no clock, no network. The sentence is a
fixed string constant; the program only writes it to the output path.
"""

import os

SENTENCE = (
    "Quote the exact signature of every library function you call from "
    "its installed source, run the test that covers the call, and say "
    "what you could not confirm before claiming done."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
