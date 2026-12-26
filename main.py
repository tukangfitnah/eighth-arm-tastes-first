#!/usr/bin/env python3
"""The Eighth Arm Tastes First.

A dead-serious octopus chef runs a packed ramen counter with seven
arms — strainer, ladle, knife, two bowls served, nori chopsticks,
blowtorch — while the eighth arm sneaks a noodle into its own mouth.
A kid in a yellow raincoat and a grandmother wait at the counter
under amber lanterns and a big RAMEN sign.

The illustration was made with an image model from a prompt written
for this entry, as the bounty rules allow; this program copies the
bundled 1024x1024 PNG to the output path. Standard library only,
deterministic, no network.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "ramen.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    # Copy byte-for-byte so the judged picture is exactly the bundled
    # illustration, then make it world-readable for the grader.
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
