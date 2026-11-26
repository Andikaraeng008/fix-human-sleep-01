"""Fix Human Sleep: Funniest Patch Note -- make.fun entry.

Writes one line of patch notes announcing that human sleep is fixed
to the grader's output directory.
"""

import os

# v2.0.2: sleep now installs overnight with zero downtime, but the brain
# still reboots at 3 a.m. to install updates you never approved.
# Line length: 143 characters.
LINE = "v2.0.2: sleep now installs overnight with zero downtime. Known issue: your brain still reboots at 3 a.m. to install updates you never approved."


def main() -> None:
    # The grader mounts the repo read-only; the only writable output
    # directory is $MAKEFUN_OUTPUT_DIR (default /output), so the entry
    # must be written there as an absolute path, never under output/.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
