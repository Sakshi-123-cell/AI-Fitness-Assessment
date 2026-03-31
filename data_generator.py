import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)
    n = 1000

    txn_ids = np.arange(1, n+1)

    # Platform Data
    platform = pd.DataFrame({
        "txn_id": txn_ids,
        "platform_amount": np.round(np.random.uniform(100, 1000, n), 2),
        "txn_date": pd.to_datetime("2026-03-01") + pd.to_timedelta(np.random.randint(0, 30, n), unit='D')
    })

    # Bank Data
    bank = platform.copy()
    bank = bank.rename(columns={"platform_amount": "bank_amount"})
    bank["settlement_date"] = bank["txn_date"] + pd.to_timedelta(np.random.randint(1, 3, n), unit='D')

    # 🔥 Introduce errors

    # 1. Late settlement
    late_idx = np.random.choice(n, size=50, replace=False)
    bank.loc[late_idx, "settlement_date"] += pd.to_timedelta(30, unit='D')

    # 2. Rounding difference
    round_idx = np.random.choice(n, size=50, replace=False)
    bank.loc[round_idx, "bank_amount"] -= 0.01

    # 3. Duplicate transactions
    duplicates = bank.sample(30)
    bank = pd.concat([bank, duplicates], ignore_index=True)

    # 4. Refunds without original
    refunds = pd.DataFrame({
        "txn_id": np.arange(n+1, n+51),
        "bank_amount": -np.round(np.random.uniform(50, 500, 50), 2),
        "txn_date": pd.NaT,
        "settlement_date": pd.to_datetime("2026-03-15")
    })
    bank = pd.concat([bank, refunds], ignore_index=True)

    # 5. Missing in bank
    remove_idx = np.random.choice(bank.index, size=40, replace=False)
    bank = bank.drop(remove_idx)

    bank.reset_index(drop=True, inplace=True)

    return platform, bank