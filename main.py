"""Entry for the "Funniest Error Message for Real Life Wins" bounty.

The whole joke lives in the collision between two registers. On one side is
the cold, bureaucratic voice of a crash dialog: a hex code, a process name,
a timestamp, a cause stated as flatly as if a kernel had filed the report.
On the other side is the least bureaucratic experience there is — lying
awake at 3:12 in the morning while your own brain replays a stupid thing you
said in 2009, in high definition, with director's commentary.

I drafted a few directions before settling. A 418 teapot gag about
adulthood felt borrowed, a motivation timeout with a running count of
"tomorrows" was close, and a 404 for the name of someone you just waved
back at had a lovely rollback punchline but the most predictable code in
computing. The sleep crash won because its structure mirrors a real error
report most faithfully: something terminated, at a specific time, for a
stated reason — and then the last clause quietly admits that the one
control you would reach for does nothing. Anyone who has ever mashed a
greyed-out close button at 3 a.m. knows that feeling in their bones.

Details I cared about while writing it:

* The time is 3:12, not "3 a.m." — real logs are precise about the worst
  moments, and the extra specificity makes it feel observed rather than
  invented.
* The year 2009 anchors the memories far enough back to be absurd; your
  brain is not replaying last Tuesday, it has gone archival. And there are
  4,096 of them, because of course the count is a power of two — the brain
  allocates embarrassment in blocks.
* "Decorative" is the sting. Not broken, not disabled — decorative, as if
  the close button was only ever there to complete the design.

The script itself is deliberately boring: it writes the line to entry.txt
inside whatever directory MAKEFUN_OUTPUT_DIR points at (falling back to
/output), creating that directory if it does not exist yet, and prints the
line with its character count so a human can eyeball the 180-character gate
without opening the file.
"""

import os

# The entry itself. One sentence, realistic error code up front, and the
# punchline saved for the final clause where a real dialog would put the
# remediation hint. Keep it under the 180-character gate.
ERROR_LINE = (
    "ERROR 0x2F4A: sleep.exe crashed at 3:12 a.m. because brain.dll opened "
    "all 4,096 embarrassing memories since 2009, and the close button "
    "turned out to be decorative."
)

# The gate from the bounty brief; asserted below so a careless edit to the
# line above fails loudly here instead of silently at judging time.
MAX_CHARS = 180


def main() -> None:
    # Sanity-check the entry before writing anything: the bounty wants a
    # single sentence within the character budget, and it is cheaper to
    # explode now than to ship an invalid entry.
    assert 1 <= len(ERROR_LINE) <= MAX_CHARS, (
        f"entry is {len(ERROR_LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert "\n" not in ERROR_LINE, "entry must stay on one line"

    # The harness tells us where output belongs via the environment; the
    # /output fallback matches the convention used by the other entries.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ERROR_LINE + "\n")

    # Echo for whoever runs this by hand: the line, then proof it fits.
    print(ERROR_LINE)
    print(f"({len(ERROR_LINE)}/{MAX_CHARS} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
