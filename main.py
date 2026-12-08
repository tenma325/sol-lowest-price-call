"""A Solana low call built from the shelf that is actually breaking.

Written fresh in this session for the make.fun bounty called
Prediction: Solana's Lowest Price in the Next 24 Hours, this
program carries one line and refuses to carry a second one.
The line names a single exact low, $57.23, rather than a range,
because a range can never be wrong and therefore can never be
a call. The reason points at two concrete levels other traders
can see on the same chart: the $58.68 shelf that held the last
24-hour low, and the $62.13 rejection that started the slide.
If the shelf cracks, the stops parked just below $58 are not
an opinion, they are resting orders, and their sweep is what
carries price the final leg down to the number I printed.
"""

from pathlib import Path

ENTRY = "SOL 24h low $57.23 — the $58.68 shelf cracks under the slide from $62.13, and stop orders below $58 finish the sweep."


def shelf_sits_above_the_call(line: str) -> bool:
    """Check the geometry: shelf above call, rejection above shelf.

    My helper pulls every dollar figure out of the line in
    the order a reader meets them, converts them back into
    numbers, and requires the ordering that makes the story
    physically possible — the predicted low must sit below
    the shelf it claims is cracking, and that shelf must sit
    below the rejection high the slide started from.
    """
    figures = [chunk for chunk in line.split() if chunk.startswith("$")]
    values = [float(chunk.strip("$,.;").replace(",", "")) for chunk in figures]
    return len(values) >= 3 and values[0] < values[1] < values[2]


def call_commits_to_one_number(line: str) -> bool:
    """Confirm the line commits instead of hedging.

    A hedged call would use a range, a maybe, or a second
    candidate low, so this check rejects those words outright
    and requires the exact predicted low to appear once,
    early, where a judge scanning quickly cannot miss it.
    """
    lowered = line.lower()
    return (
        lowered.count("$57.23") == 1
        and "maybe" not in lowered
        and " or " not in lowered
        and "between" not in lowered
    )


def reason_names_a_mechanism(line: str) -> bool:
    """Verify the reason is a mechanism, not a mood.

    The sweep at the end of the line is the mechanism: stops
    below a round number are forced sellers, so naming them
    explains who is doing the selling on the final leg down,
    which a vague feeling about sentiment never could.
    """
    return "stop orders below $58 finish the sweep" in line and "sentiment" not in line


def main() -> None:
    assert shelf_sits_above_the_call(ENTRY), "low must sit below shelf below rejection"
    assert call_commits_to_one_number(ENTRY), "one exact low, no hedge words"
    assert reason_names_a_mechanism(ENTRY), "the reason must name who sells last"
    assert 1 <= len(ENTRY) <= 180, "bounty gate: 1 to 180 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
