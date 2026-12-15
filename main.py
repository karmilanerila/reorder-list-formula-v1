import os

ENTRY = """The reorder list that writes itself (Excel 365)
Paste in F2; it spills urgent orders, most urgent first:
=LET(cover,IF(ISNUMBER(B2:B801)*ISNUMBER(C2:C801)*(C2:C801>0),B2:B801/C2:C801,999),SORT(FILTER(HSTACK(A2:A801,ROUND(cover,1),D2:D801),cover<=D2:D801),2,1))
A=item B=stock C=sold/day D=lead days; cover=days of stock left.
Input A:D            Spill F:H
Tape  0   2  5       Tape  0    5
Pens  42  5  10      Glue  3.3  4
Paper 200 10 7       Pens  8.4  10
Glue  10  3  4
Clips 50  0  4       Paper (20 days) and Clips (never sells) stay out.
Use it at the weekly stock count: no dividing, sorting and deleting across 800 SKUs for an hour - paste once, order from the spill.
Checklist:
- #SPILL!: clear cells below/right of F2.
- C blank, 0 or text ("n/a"): row skipped (cover 999); enter a real daily rate or it never reorders.
- B typed as text: also skipped; retype stock as a number.
- SKUs past row 801 or blank D: extend all four ranges together and fill lead days, or rows vanish.
"""


def main():
    assert 1 <= len(ENTRY) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
