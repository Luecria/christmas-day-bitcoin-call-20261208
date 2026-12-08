"""Write a deterministic Christmas Day 2026 Bitcoin outlook.

The supplied scenario puts BTC at $46,805 on 8 December after a quantum-scare
crash and rebound. Fading fear supports a $48,500 Christmas Day call, while
ETF outflows and an expected Fed hike limit upside. The forecast range is
$43,000-$53,000 with 55% confidence; these are judgments, not probabilities
derived from a statistical model.
The output is 725 characters, inside the 1-800 character gate, and deterministic.
"""

import os
from pathlib import Path


# Supplied build-time facts: CoinGecko ~$46,805 (+1.48% in 24h), 8 Dec 2026
# around 08:50 WIB. BTC fell from ~$61,400 (30 Nov) to $40,800 (5 Dec), with
# nine red weeks, daily RSI below 14, and over $11bn in liquidations.
# The 2 Dec NSA migration call followed Anthropic cryptanalysis research and
# had eight large tech backers. Satoshi-era coins moved on 3 Dec; BTC broke
# $55,000, then flash-crashed to $41,700 on 4 Dec. On 5 Dec OpenAI/Anthropic
# said there was no immediate threat to NIST standards. Core prioritized
# post-quantum signatures, with drafts due at the end of January.
# The rebound reached ~$47,500 (+16%) on short covering and dip buying near
# the $50,000 value zone. ETF outflows were ~$1.8bn last week and ~$6.2bn in
# November. Markets expect a 9 Dec 25bp hike to 4.00-4.25%; Standard Chartered
# cut its year-end target from $100,000 to $60,000. Facts are supplied inputs;
# this program intentionally performs no network calls or live updates.
OUTLOOK = "Bitcoin trades at $46,805 on 8 Dec 2026, up 16% from its $40,800 low on 5 Dec but 34% below the 30 Nov high of $61,400. The crash was a quantum scare, not a protocol failure: on 2 Dec the NSA urged a faster move to post-quantum cryptography after Anthropic flagged new cryptanalysis; over $11bn of leveraged longs were liquidated and spot ETFs lost $1.8bn in a week. On 5 Dec OpenAI and Anthropic said the flaws pose no immediate threat and leave NIST standards intact, and Bitcoin Core made post-quantum signatures a priority. ETF outflows ($6.2bn in November) and the Fed's expected 25bp hike on 9 Dec cap the upside; $50,000 is the first resistance. Christmas Day 2026 call: $48,500, range $43,000-$53,000, confidence 55%."


def validate(text: str) -> None:
    """Exit with an error unless text meets the single-line entry gate."""
    if not text.strip():
        raise SystemExit("Error: outlook must not be empty or whitespace.")
    if any(character in text for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise SystemExit("Error: outlook must contain no newline characters.")
    if len(text) > 800:
        raise SystemExit("Error: outlook must not exceed 800 characters.")


def main() -> None:
    """Validate and write the outlook, then print it and its character count."""
    validate(OUTLOOK)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(OUTLOOK.encode("utf-8"))
    print(OUTLOOK)
    print(f"Character count: {len(OUTLOOK)}")


if __name__ == "__main__":
    main()
