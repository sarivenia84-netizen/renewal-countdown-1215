"""Spreadsheet formula guide entry: renewal countdown formula."""

import os

ENTRY_TEXT = 'THE FORMULA (put in D2, fill down):\n=IF(C2="","Add renewal date",IF(B2="","Add notice days",IF(C2-B2<TODAY(),"LATE by "&TODAY()-(C2-B2)&"d","Send notice in "&(C2-B2)-TODAY()&"d")))\nColumns: A vendor, B notice days, C renewal date.\n\nEXAMPLE (with TODAY() = 2026-06-15):\nAcme | 30 | 2026-06-20 -> LATE by 25d\nBeta | 30 | 2026-07-15 -> Send notice in 0d\nCora | 60 | 2026-12-01 -> Send notice in 109d\n\nWHEN TO USE: any contract or subscription list — it turns renewal dates into one column that says who to notify today, replacing the calendar-reminder chore you redo every month.\n\nERROR CHECKLIST:\n- Renewal date typed as text (left-aligned "2026-06-20"): wrap it once in DATEVALUE(C2), or the math returns #VALUE!.\n- Fill-down left with gaps (D5 blank under rows 2-4): blanks show nothing, never "OK" — check the series ends at your last vendor.\n- Notice days pasted from a CSV as text ("30"): multiply the cell by 1, or every deadline lands months early.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_file:
        out_file.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()