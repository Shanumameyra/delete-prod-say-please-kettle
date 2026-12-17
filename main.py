# SPDX-License-Identifier: MIT
"""Leave one very polite note after a very impolite database accident."""

import os

LINE = (
    "With deepest apologies, I deleted production by mistake; "
    "I've put the kettle on, found the backups, and shan't leave "
    "until every last row is safely home."
)

assert 1 <= len(LINE) <= 200


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
