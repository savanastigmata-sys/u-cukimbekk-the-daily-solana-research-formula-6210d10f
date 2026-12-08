"""The Daily Solana Research Formula — entry writer.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to $MAKEFUN_OUTPUT_DIR/entry.txt (falling
back to /output/entry.txt when the variable is unset), UTF-8, 1-600 chars.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "06:55 UTC scan, 18:00 UTC recap. Tier 1 (Helius whale transfers "
    ">$100k; Dexscreener new pairs Liq>$50k; Birdeye Vol/MC>0.1 AND "
    "Vol_Delta_5m>2σ; LunarCrush sentiment <-0.6) fires instant Telegram "
    "alerts. Tier 2: GPT-4o-mini turns Tier-1 hits into a 5-line desk "
    "brief at each run. Suppress with Hash(ID+Signal), 4h cooldown, "
    "2-signal confirm. 429→exponential backoff+cache, quota 80%/day, "
    "retry 3x, stale flagged, never alerted, pipeline-down alert loud. "
    "No signal, no alert: silence is a valid output."
)


def main() -> None:
    # Grader sets MAKEFUN_OUTPUT_DIR to its own output directory; honor it,
    # falling back to /output when the variable is unset (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
