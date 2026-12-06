"""One Line, 2027 - make.fun bounty entry.

Writes a single fixed sentence predicting Bitcoin in 2027 to
entry.txt inside the output directory.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, falling back to /output. The program is fully deterministic:
it writes the same fixed string on every run, with no time, randomness,
network access, or unordered iteration.
"""

import os

SENTENCE = (
    "In 2027, Bitcoin hits $1,000,000 and your grandma will sell "
    "her house for 0.4 BTC and call it downsizing."
)


def _validate_sentence(sentence):
    if not isinstance(sentence, str) or not 1 <= len(sentence) <= 200:
        raise ValueError("sentence must be 1-200 characters")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")


def main():
    _validate_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
        os.chmod(output_dir, 0o755)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
