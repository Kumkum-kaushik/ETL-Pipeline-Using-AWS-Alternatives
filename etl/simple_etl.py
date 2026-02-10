import pandas as pd
import numpy as np

print("=" * 60)
print("AWS-Style ETL Pipeline - Simulating Glue Job")
print("=" * 60)

# Simulating S3 input
print("\n[STEP 1] Reading data from S3 (simulated)...")
df = pd.read_csv("data/Customer_Data.csv")
print(f"   Loaded {len(df)} records")
print(df.head())

# Glue-style transformations
print("\n[STEP 2] Cleaning data (handling missing values)...")
# Fill missing values for credit_limit and minimum_payments with median
df['credit_limit'] = df['credit_limit'].fillna(df['credit_limit'].median())
df['minimum_payments'] = df['minimum_payments'].fillna(df['minimum_payments'].median())
print(f"   Handled missing values for {len(df)} records")

print("\n[STEP 3] Transforming data (calculating usage_ratio)...")
df_final = df.copy()
# Calculate usage ratio (Balance / Credit Limit)
df_final['usage_ratio'] = df_final['balance'] / df_final['credit_limit']
# Round to 4 decimal places
df_final['usage_ratio'] = df_final['usage_ratio'].round(4)

# Show result (simulating Redshift load)
print("\n[STEP 4] Final data ready for Redshift load (First 5 records):")
print("=" * 80)
print(df_final[['cust_id', 'balance', 'credit_limit', 'usage_ratio', 'payments']].head())
print("=" * 80)
print(f"\n[SUCCESS] ETL Complete! Processed {len(df_final)} records")
print(f"Average Credit Utilization: {df_final['usage_ratio'].mean():.2%}")
