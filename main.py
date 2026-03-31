from data_generation import generate_data
from reconciliation import reconcile

# Step 1: Generate data
platform, bank = generate_data()

print("Platform shape:", platform.shape)
print("Bank shape:", bank.shape)

# Step 2: Reconcile
results = reconcile(platform, bank)

# Step 3: Professional Report
print("\n📊 FINAL RECONCILIATION REPORT")
print("-" * 45)

for key, value in results["summary"].items():
    print(f"{key:<30} : {value}")

print("-" * 45)

# Step 4: Show samples
print("\n📌 Sample Missing in Bank:\n", results["missing_bank"].head())
print("\n📌 Sample Missing in Platform:\n", results["missing_platform"].head())
print("\n📌 Sample Amount Mismatch:\n", results["amount_mismatch"].head())
print("\n📌 Sample Late Settlement:\n", results["late_settlement"].head())
print("\n📌 Sample Duplicates:\n", results["duplicates"].head())
print("\n📌 Sample Refunds:\n", results["refunds"].head())