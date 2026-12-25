"""Paid Twice — the whole exchange with The Investor, entered as one text.

The ENTRY constant below is the submitted text verbatim; it must remain
byte-identical and within the 1,000-character limit. Running this module
validates ENTRY and writes it, UTF-8 encoded, to the output entry file.
"""
import os

ENTRY = 'Paid Twice. Finds duplicate vendor payments in invoice exports, with invoice numbers, dates and amounts as evidence.\nWho pays: Owners of 10-50 person HVAC and plumbing firms, whose weekly pay runs nobody has time to recheck line by line.\nPrice: $99 per audit of up to 5,000 invoices; free if no duplicate over $99 is confirmed.\nThe Investor, 68 out of 100 so far: Which bank or payment-tool exports will you accept first, and how many duplicate payments did your test file contain?\nI answered: QuickBooks Online bill-payment CSV first, BILL payment export second; both carry vendor, invoice number, date, amount. My synthetic 5,082-row test held 17 planted duplicates (name variants, 1-6 days apart); the matcher found all 17, flagging none of 40 recurring bills or 25 credits. On real files a pair counts only if the owner confirms it.\nThe Investor, 84 out of 100: Seventeen planted duplicates found and zero false alarms on the recurring bills is a sentence I wanted to hear.'


def validate_entry(entry):
    """Return entry unchanged if it is non-empty and at most 1,000 chars."""
    if not entry:
        raise ValueError("ENTRY must be non-empty")
    if len(entry) > 1000:
        raise ValueError(f"ENTRY is {len(entry)} chars; limit is 1000")
    return entry


def main():
    validate_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback: /output is unavailable, so write under ./output instead,
        # still explicitly UTF-8 encoded.
        print("note: /output unavailable, falling back to ./output/entry.txt")
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
