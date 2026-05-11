"""
Data Exploration
Script to load and explore healthcare claims data
"""

import pandas as pd
import numpy as np

def load_data(file_path):
    """
    Load the full dataset
    
    Args:
        file_path: Path to the CSV file
    
    Returns:
        DataFrame with data
    """
    print("Loading data...")
    
    # CMS data uses pipe delimiter
    df = pd.read_csv(file_path, sep='|', low_memory=False)
    
    print(f"Loaded {len(df):,} rows with {len(df.columns)} columns")
    return df


def calculate_statistics(df, amount_column='CLM_PMT_AMT'):
    """
    Calculate statistics on claim amounts
    
    Args:
        df: DataFrame with claims data
        amount_column: Name of the column containing claim amounts
    """
    if amount_column not in df.columns:
        print(f"Column '{amount_column}' not found!")
        return
    
    print("\n" + "="*50)
    print("STATISTICS")
    print("="*50)
    
    # Convert to numeric if needed
    df[amount_column] = pd.to_numeric(df[amount_column], errors='coerce')
    
    # Remove missing values
    df_clean = df[df[amount_column].notna() & (df[amount_column] > 0)]
    
    print(f"\nTotal Claims: {len(df_clean):,}")
    print(f"Total Amount: ${df_clean[amount_column].sum():,.2f}")
    print(f"Average Claim: ${df_clean[amount_column].mean():,.2f}")
    print(f"Median Claim: ${df_clean[amount_column].median():,.2f}")
    print(f"Min Claim: ${df_clean[amount_column].min():,.2f}")
    print(f"Max Claim: ${df_clean[amount_column].max():,.2f}")
    
    # Percentiles
    print(f"\nPercentiles:")
    for p in [25, 50, 75, 90, 95]:
        value = df_clean[amount_column].quantile(p/100)
        print(f"  {p}th percentile: ${value:,.2f}")


def explore_data_structure(df):
    """
    Explore the structure of the dataset
    
    Args:
        df: DataFrame to explore
    """
    print("\n" + "="*50)
    print("DATA STRUCTURE")
    print("="*50)
    
    print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    print("\nColumn Names (first 20):")
    for i, col in enumerate(df.columns[:20], 1):
        print(f"  {i}. {col}")
    
    if len(df.columns) > 20:
        print(f"  ... and {len(df.columns) - 20} more columns")
    
    print("\nData Types:")
    print(df.dtypes.value_counts())
    
    print("\nMissing Values (top 10):")
    missing = df.isnull().sum().sort_values(ascending=False).head(10)
    for col, count in missing.items():
        if count > 0:
            pct = (count / len(df)) * 100
            print(f"  {col}: {count:,} ({pct:.1f}%)")


def identify_key_fields(df):
    """
    Identify key fields for anomaly detection
    
    Args:
        df: DataFrame to analyze
    """
    print("\n" + "="*50)
    print("KEY FIELDS FOR ANOMALY DETECTION")
    print("="*50)
    
    # Look for common field patterns
    key_fields = {
        'Claim Amount': ['CLM_PMT_AMT', 'CLM_TOT_CHRG_AMT', 'TOT_CHRG_AMT'],
        'Service Code': ['HCPCS_CD', 'PRCDR_CD', 'SERVICE_CODE'],
        'Provider ID': ['PRF_PHYSN_NPI', 'PRVDR_NUM', 'PROVIDER_ID'],
        'Beneficiary ID': ['BENE_ID', 'PATIENT_ID'],
        'Date': ['CLM_FROM_DT', 'CLM_DT', 'DATE']
    }
    
    found_fields = {}
    for field_type, possible_names in key_fields.items():
        matches = [col for col in df.columns 
                  if any(name in col.upper() for name in possible_names)]
        if matches:
            found_fields[field_type] = matches[0]
            print(f"\n{field_type}: {matches[0]}")
    
    if not found_fields:
        print("\nNo standard key fields found. Manual review needed.")


def main():
    """
    Main function for data exploration
    """
    print("="*50)
    print("DATA EXPLORATION")
    print("="*50)
    
    # Load carrier claims data
    try:
        # Load from local data directory
        file_path = "data/carrier.csv"
        df = load_data(file_path)
        
        # Explore structure
        explore_data_structure(df)
        
        # Statistics
        calculate_statistics(df)
        
        # Identify key fields
        identify_key_fields(df)
        
        print("\n" + "="*50)
        print("EXPLORATION COMPLETE")
        print("="*50)
        print("\nData exploration completed.")
        print("Full analysis will be conducted in the extended project.")
        
    except FileNotFoundError:
        print("\nData file not found.")
        print("Please ensure the data file is in the correct location.")
        print("This is a template for data exploration.")


if __name__ == "__main__":
    main()

