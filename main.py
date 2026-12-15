#!/usr/bin/env python3
"""Write the spreadsheet-formula entry to /output/entry.txt.

The piece teaches one Google Sheets QUERY formula that replaces the
copy-sort-subtotal routine: it groups raw order rows by customer,
counts orders, sums amounts, and sorts biggest spender first.
"""

import os

ENTRY = """One-formula pivot (Google Sheets). Paste in D1; A:C from row 2 is Customer | Order | Amount:
=QUERY(A2:C,"select A,count(B),sum(C) where A is not null group by A order by sum(C) desc label A 'Customer',count(B) 'Orders',sum(C) 'Total $'",0)

Input A2:C6:
Ana | 101 | 40
Ben | 102 | 25
Ana | 103 | 60
Ben | 104 | 15
Ana | 105 | 10
Returns in D1:F3:
Customer | Orders | Total $
Ana | 3 | 110
Ben | 2 | 40

When to reach for it: order rows keep landing and you would copy, sort, subtotal, or rebuild a pivot; append rows and the summary updates itself.

Error checklist:
- Start at row 2, or the header becomes a fake "Customer" group.
- Text amounts ("$40", leading ') sum as nothing, silently; ISNUMBER(C2) exposes them.
- "Ana " vs "Ana" split totals; trim trailing spaces in names.
- Blank Order cells go uncounted, blank Amounts add 0.
- Keep D1's spill area empty, or Sheets returns #REF!.
- Semicolon locales: ; between arguments, commas stay in the quotes.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, cap is 1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
