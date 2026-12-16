# BillGuard-CLI

A lightweight, zero-dependency Python CLI tool for automated accounts payable (AP) auditing and duplicate invoice detection.

## Audit Checks Included
1. **Exact Duplicate Detection:** Flags identical `invoice_id` and `amount` entries.
2. **Fuzzy Near-Duplicate Detection:** Normalizes vendor names (stripping punctuation/casing) to catch re-billed invoices with altered IDs within a 3-day window.
3. **Split-Invoice Threshold Detection:** Identifies multiple same-day invoices from the same vendor kept individually below an approval limit (default: `50,000`) whose combined total exceeds it.

## Quick Start
```bash
python billguard.py sample_invoices.csv
## Sample Output
![BillGuard-CLI Audit Report](demo.png)
