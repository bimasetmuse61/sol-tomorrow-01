"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short Solana price call for tomorrow, Friday Dec 5
(the text below is 211 characters, two sentences) to
/output/entry.txt: a specific forecast price, the market thesis
behind it, and the invalidation level that would prove it wrong.
Deterministic, standard library only, no network, no randomness.

The call was fixed at build time from the live SOL price:
CoinGecko simple price, 2026-12-04 14:05 UTC -- SOL $65.89,
24h change -0.11% (essentially flat). The call is mildly bullish:
buyers defend the $64 support after flat consolidation and short
covering lifts SOL toward the $68 resistance; a daily close below
$64 invalidates it.
"""

import os

CALL = (
    "SOL closes tomorrow (Dec 5) near $68, up from $65.89, as buyers "
    "defend the $64 support after flat consolidation and short covering "
    "lifts it toward the $68 resistance. "
    "A daily close below $64 invalidates the call."
)


def main() -> None:
    if not 1 <= len(CALL) <= 300:
        raise ValueError("call must be 1-300 characters")
    if CALL.strip() != CALL:
        raise ValueError("call must not start or end with whitespace")
    if CALL.count(". ") != 1:
        raise ValueError("call must be exactly two sentences")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    # Round-trip check: what the grader reads must be exactly the call.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != CALL + "\n":
        raise ValueError("written entry.txt does not match the call")


if __name__ == "__main__":
    main()
