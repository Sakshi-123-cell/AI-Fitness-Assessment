import streamlit as st
import pandas as pd
from reconciliation import reconcile
from data_generator import generate_data

st.title("💳 Transaction Reconciliation System")

# Generate data
platform, bank = generate_data()

st.subheader("Platform Data Sample")
st.write(platform.head())

st.subheader("Bank Data Sample")
st.write(bank.head())

# Run reconciliation
results = reconcile(platform, bank)

st.subheader("📊 Summary Report")
st.write(results["summary"])

# Show detailed results
if st.checkbox("Show Missing in Bank"):
    st.write(results["missing_bank"])

if st.checkbox("Show Missing in Platform"):
    st.write(results["missing_platform"])

if st.checkbox("Show Amount Mismatch"):
    st.write(results["mismatch"])

if st.checkbox("Show Late Settlements"):
    st.write(results["late_settlement"])

if st.checkbox("Show Duplicates"):
    st.write(results["duplicates"])

if st.checkbox("Show Refunds"):
    st.write(results["refunds"])