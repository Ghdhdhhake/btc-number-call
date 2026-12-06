#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

The contest asks for one Bitcoin price call for 00:00 UTC on 8 December
2026, plus one sentence of reasoning. Being right is never scored: the
house judge weighs whether the call pairs a definite number with a real
reason, whether the driver is named and causal, whether it is specific
enough to be checkable, and whether the reason supports the size of the
move. The sealed scorer accepts UTF-8 text of 1 to 280 characters; the
asserts below enforce the one-line rule and that cap before any file is
written.

Price context at writing (Dec 6, ~07:00 UTC): BTC around $43,700 after
the Dec 4 crash (intraday low $40,833, Dec 5 close $45,028), with the
$45,316 realized price now overhead. This call takes the squeeze side:
shorts that piled in under $45,000 get run over once the week's low
holds, pushing price back through realized price.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 153 characters — $46,100 for 00:00 UTC on 8 December 2026.
# The reason names the concrete mechanism (short squeeze through the
# $45,316 realized-price line) and the concrete level that confirms it
# (the $40,833 wick holding as the week's low).
ENTRY = "$46,100 — the shorts that piled in under $45,000 get squeezed back through the $45,316 realized-price line once the $40,833 wick holds as the week's low."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
