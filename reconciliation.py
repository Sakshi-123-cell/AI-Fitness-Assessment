import pandas as pd

def reconcile(platform, bank):

    merged = pd.merge(platform, bank, on="txn_id", how="outer", indicator=True)

    # 1. Missing in Bank
    missing_bank = merged[merged["_merge"] == "left_only"]

    # 2. Missing in Platform
    missing_platform = merged[merged["_merge"] == "right_only"]

    # 3. Amount mismatch
    amount_mismatch = merged[
        (merged["platform_amount"].notna()) &
        (merged["bank_amount"].notna()) &
        (merged["platform_amount"] != merged["bank_amount"])
    ]

    # ✅ 4. Late settlement (ONLY next month)
    late_settlement = merged[
        (merged["settlement_date"].notna()) &
        (merged["txn_date_x"].notna()) &
        (merged["settlement_date"].dt.month > merged["txn_date_x"].dt.month)
    ]

    # 5. Duplicate transactions
    duplicates = bank[bank.duplicated("txn_id", keep=False)]

    # 6. Refunds
    refunds = bank[bank["bank_amount"] < 0]

    # Summary
    summary = {
        "Missing in Bank": len(missing_bank),
        "Missing in Platform": len(missing_platform),
        "Amount Mismatch": len(amount_mismatch),
        "Late Settlement (Next Month)": len(late_settlement),
        "Duplicate Transactions": len(duplicates),
        "Refunds": len(refunds)
    }

    return {
        "missing_bank": missing_bank,
        "missing_platform": missing_platform,
        "amount_mismatch": amount_mismatch,
        "late_settlement": late_settlement,
        "duplicates": duplicates,
        "refunds": refunds,
        "summary": summary
    }