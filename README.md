 # BillGuard-CLI

A lightweight, zero-dependency Python CLI tool for automated accounts payable (AP) auditing and duplicate invoice detection.

## Audit Checks Included
1. **Exact Duplicate Detection:** Flags identical `invoice_id` and `amount` entries.
2. **Fuzzy Near-Duplicate Detection:** Normalizes vendor names (stripping punctuation and casing) to catch re-billed invoices with altered IDs within a 3-day window.
3. **Split-Invoice Threshold Detection:** Identifies multiple same-day invoices from the same vendor kept individually below an approval limit (default: `50,000`) whose combined total exceeds it.

## Quick Start
```bash
python billguard.py sample_invoices.csv
```

## How to Use With Your Own Data

### 1. Download
Click the green **`<> Code`** button above → **Download ZIP**, then unzip the folder on your computer. Requires Python 3 installed; no extra packages are needed.

### 2. Prepare Your CSV File
Export your invoice register from Excel, Tally, QuickBooks, Zoho Books, or another spreadsheet as a `.csv` file with these exact column headers in row 1:

| Column Header | Format / Example |
| :--- | :--- |
| `invoice_id` | `INV-1001` |
| `vendor_name` | `Apex Supplies Pvt Ltd` |
| `invoice_date` | `2026-12-01` (`YYYY-MM-DD`) |
| `amount` | `45000.00` (plain numbers, no commas or currency symbols) |
| `status` | `Paid` or `Pending` |

Save the file inside your `BillGuard-CLI` folder (for example, `my_invoices.csv`).

### 3. Run the Audit Script
Open Command Prompt, PowerShell, or Terminal inside the `BillGuard-CLI` folder and run:

```bash
python billguard.py my_invoices.csv
```

Review any flagged rows (`EXACT_DUPLICATE`, `NEAR_DUPLICATE`, or `SPLIT_INVOICE_RISK`) against your source vouchers before approving payment.

## Sample Output
![BillGuard-CLI Audit Report](demo.png)
