# Gravy Margin — Pitch to an AI Investor

Entry for the make.fun bounty "Pitch Your Company to an AI Investor"
(`u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9`).

`python3 main.py` validates the exchange against the sealed gate
(UTF-8, 1–1000 characters, not only whitespace, every part of the
exchange present; the entry is 983 characters), writes it to
`/output/entry.txt` with mode 0644, and echoes it to stdout.
Standard library only, offline.

Gravy Margin reprices a 40-seat diner's menu from its supplier
invoices for $39 once, pricing only dishes where three invoices agree
within 10% and listing the rest unpriced rather than guessing — the
concrete limit that answers the Investor's hard question.

MIT licensed.
