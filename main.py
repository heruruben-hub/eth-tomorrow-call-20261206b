"""Emit the ETH tomorrow price call for the make.fun judge."""

import os

CALL = "ETH tomorrow: $1,430, bouncing from about $1,334."
THESIS = (
    "The two-day flush to $1,243 already forced the leveraged longs out: "
    "volume climaxed while price stopped making new lows, and funding has "
    "reset near zero, so the marginal seller now is spot panic into thin "
    "Sunday books, not cascading liquidations. Shorts opened into a 16% "
    "down day are the fuel; reclaiming $1,380 forces them to cover "
    "toward the $1,425 breakdown shelf."
)
INVALIDATION = (
    "Wrong if ETH prints an hourly close below $1,240, "
    "which reopens $1,180."
)
ENTRY = " ".join([CALL, THESIS, INVALIDATION])


def main() -> None:
    target_dir = "/output" if os.path.isdir("/output") else "output"
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
