#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the upgraded one-pack instant noodle recipe to /output/entry.txt
and verifies the file afterwards.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 1000

RECIPE = (
    "One-Pack Miso Butter Ramen\n"
    "\n"
    "Broth boost: whisk 1 tbsp miso, 1 tsp soy sauce, 1 tsp sesame oil, "
    "1/2 tsp chilli crisp and 10 g butter into 350 ml hot water and the "
    "seasoning sachet; simmer 1 minute until glossy.\n"
    "Protein: 1 soft-boiled egg (6.5 min, peeled, halved) and 60 g "
    "shredded roast chicken.\n"
    "\n"
    "Vegetables: 1 spring onion, sliced; 40 g baby spinach; 30 g "
    "sweetcorn.\n"
    "\n"
    "Cook: boil the noodles 3 minutes on medium-high heat, drain most water, "
    "add the boosted broth, simmer 1 minute. Finish with 1/2 lime, 1 tsp "
    "sesame seeds and chilli flakes. Serve at once: "
    "springy noodles, rich broth.\n"
    "\n"
    "Variations: (1) Swap the chicken for 80 g garlic pan-fried mushrooms. "
    "(2) Swap the miso for 1 tbsp peanut butter plus extra lime, "
    "satay-style.\n"
    "\n"
    "Tips: (1) Cook the noodles apart for a firmer bite, then fold into "
    "the broth. (2) Add the spinach last so it wilts, not stews. "
    "(3) Taste before salting, miso and soy already season it, and serve at "
    "once so the noodles stay springy."
)


def validate(text):
    """Check the recipe text meets the entry gates."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        return False, "length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN)
    if not text.strip():
        return False, "entry is whitespace only"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not valid UTF-8 text"
    return True, "ok"


def verify_written_file(path, expected_text):
    """Read the file back and confirm it matches the validated text exactly.

    Independent of the write step: re-opens the file, decodes as UTF-8,
    and compares byte-for-byte with the expected content.
    """
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as exc:
        return False, "cannot read back %s: %s" % (path, exc)
    try:
        actual = raw.decode("utf-8")
    except UnicodeDecodeError:
        return False, "file is not valid UTF-8"
    if actual != expected_text:
        return False, "read-back differs from expected text"
    ok, msg = validate(actual)
    if not ok:
        return False, "read-back failed validation: %s" % msg
    if len(raw) != len(expected_text.encode("utf-8")):
        return False, "byte length mismatch"
    return True, "verified %d chars, %d bytes" % (len(actual), len(raw))


def main():
    ok, msg = validate(RECIPE)
    if not ok:
        print("validation failed: %s" % msg, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    ok, msg = verify_written_file(OUTPUT_PATH, RECIPE)
    if not ok:
        print("verification failed: %s" % msg, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (OUTPUT_PATH, msg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
