import csv
import re
import sys
from collections import defaultdict
from datetime import datetime


def normalize_vendor(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def audit_invoices(filepath: str, split_threshold: float = 50000.0):
    with open(filepath, mode="r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    seen_exact = set()
    seen_fuzzy = {}
    daily_vendor_totals = defaultdict(list)
    flags = []

    for idx, row in enumerate(rows, start=2):
        inv_id = row["invoice_id"].strip().upper()
        vendor_raw = row["vendor_name"].strip()
        vendor_norm = normalize_vendor(vendor_raw)
        inv_date = row["invoice_date"].strip()
        amount = float(row["amount"])

        # Rule 1: Exact duplicate invoice ID + amount
        exact_key = (inv_id, amount)
        if exact_key in seen_exact:
            flags.append((idx, inv_id, vendor_raw, amount, "EXACT_DUPLICATE"))
        seen_exact.add(exact_key)

        # Rule 2: Same normalized vendor + amount within 3 days (different invoice ID)
        fuzzy_key = (vendor_norm, amount)
        dt = datetime.strptime(inv_date, "%Y-%m-%d")
        if fuzzy_key in seen_fuzzy:
            prev_dt, prev_id = seen_fuzzy[fuzzy_key]
            if prev_id != inv_id and abs((dt - prev_dt).days) <= 3:
                flags.append((idx, inv_id, vendor_raw, amount, f"NEAR_DUPLICATE (matches {prev_id})"))
        seen_fuzzy[fuzzy_key] = (dt, inv_id)

        daily_vendor_totals[(vendor_norm, inv_date)].append((idx, inv_id, vendor_raw, amount))

    # Rule 3: Split-invoice detection (multiple same-day bills just below approval threshold)
    for (vendor_norm, inv_date), entries in daily_vendor_totals.items():
        if len(entries) > 1:
            total = sum(e[3] for e in entries)
            if all(e[3] < split_threshold for e in entries) and total >= split_threshold:
                ids = ", ".join(e[1] for e in entries)
                flags.append((entries[-1][0], ids, entries[0][2], total, f"SPLIT_INVOICE_RISK (exceeds {split_threshold:,.0f})"))

    print(f"\n=== BillGuard-CLI Audit Report ({filepath}) ===")
    print(f"Total Rows Scanned: {len(rows)} | Red Flags Found: {len(flags)}\n")
    for row_num, inv, vendor, amt, reason in flags:
        print(f"[Row {row_num}] {inv} | {vendor} | {amt:,.2f} -> {reason}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "sample_invoices.csv"
    audit_invoices(target)