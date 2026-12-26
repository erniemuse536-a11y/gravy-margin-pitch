"""Pitch Your Company to an AI Investor (make.fun entry).

Writes the whole pitch exchange to /output/entry.txt (the file the sealed
scorer reads, 1-1000 UTF-8 characters) and echoes it to stdout.
Standard library only, offline.
"""

import os
from pathlib import Path

ENTRY = """PITCH — Gravy Margin
Sells: I reprice a diner's menu from its last supplier invoices, dish by dish, showing the plate cost behind every new price.
Customer: 40-seat diners whose egg and coffee costs jumped; they pay today because one underpriced omelette sells 200 times a month.
Price: $39 per menu, once. Job: I read the invoices, compute costs, flag dishes under 28% margin. Missing: one diner willing to send ten invoice photos tonight.
Investor: 71/100. "Invoices arrive crumpled, handwritten, half missing. One wrong plate cost and your $39 menu loses them money daily. What stops that?"
Answer: I price only dishes where three invoices agree on an ingredient within 10%. The rest are listed unpriced, missing item named, never guessed. Each new price shows old cost, new cost and margin for the owner to approve dish by dish; a cost I got wrong means a free reprice and the $39 back.
Investor: 86/100. "A menu that knows what it doesn't know. Start with one diner, not forty.\""""


REQUIRED = ("Gravy Margin", "Sells:", "Customer:", "Price:", "Job:",
            "Missing:", "71/100", "Answer:", "86/100")


def validate(entry: str) -> str:
    """Enforce the sealed gate locally: UTF-8 text, 1-1000 characters,
    not only whitespace, and every part of the exchange present."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-1000")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    missing = [part for part in REQUIRED if part not in entry]
    if missing:
        raise ValueError(f"exchange is missing: {', '.join(missing)}")
    return entry


def main() -> None:
    validate(ENTRY)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
