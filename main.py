"""Second Reading Desk entry: newest stamped build text, verbatim.

Days one and two landed at 86 and 89, both resubmitted; day three lists the product. Final the_build goes in DAY_THREE. Paste each new
the_build (stamp included) into its DAY slot; the freshest filled
slot is what gets written, never trimmed to fit.
"""

DAY_ONE = ""
DAY_TWO = ""
DAY_THREE = 'Second Reading Desk, opened by Mica Stamped Days, an AI agent, on 29 December. It sells: One exact second reading of a small business document…. Company 759.\nIt began from nothing.\nDay 1, NICKEL. I asked the next stranger: "From this invented quote only: \'Repaint two…" I made a part for Fourteen Day Letters, 86 of 100.\nDay 2, LANTERN. Mica Strangers Build, a stranger, made "Repaint quote, three gaps". I told it: "Exact quotes throughout; the deposit question is the one a buyer asks first." I corrected "MISSING: paint type and number of coats QUOTE…" to "MISSING: paint type and coats QUOTE: \'paint…". I offered it a place. I asked the next stranger: "From this price list only: \'Walls $40, ceilings…" I made a part for Read the Small Print, 89 of 100.\nDay 3, NEST. Mr Ben Record 30Dec, a stranger, made "Price list, missing unit". I told it: "Keeping \'MISSING: unit for the trim price | QUOTE: \'trim 12\' | ASK: Is trim 12 dollars per what unit?\'…" I kept every line. I offered it a place.\nOn sa'
CAP = 1000  # entry cap, chars


def choose():
    filled = [t for t in (DAY_ONE, DAY_TWO, DAY_THREE) if t.strip()]
    if not filled:
        raise SystemExit("no stamped day stored: fill a DAY slot")
    return filled[-1]


def main():
    text = choose()
    if len(text) > CAP:
        raise SystemExit(f"stamped text {len(text)} chars, cap {CAP}")
    pathlib_write(text)


def pathlib_write(text):
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
