"""
Anomaly Detection
Demonstrates anomaly detection methods
"""

import pandas as pd
import numpy as np

def z_score_detection(df, amount_column='CLM_PMT_AMT', threshold=3.0):
    """
    Z-score based anomaly detection
    
    How it works:
    - Calculates how many standard deviations each value is from the mean
    - Values with |Z-score| > threshold are flagged as anomalies
    
    Args:
        df: DataFrame with claims data
        amount_column: Column containing claim amounts
        threshold: Z-score threshold (default: 3.0 means 99.7% of data is normal)
    
    Returns:
        DataFrame with Z-score and anomaly flag added
    """
    print("\n" + "="*50)
    print("Z-SCORE ANOMALY DETECTION")
    print("="*50)
    
    # Calculate mean and standard deviation
    mean = df[amount_column].mean()
    std = df[amount_column].std()
    
    # Calculate Z-scores
    df['Z_SCORE'] = (df[amount_column] - mean) / std
    
    # Flag anomalies
    df['IS_ANOMALY'] = (np.abs(df['Z_SCORE']) > threshold).astype(int)
    
    anomaly_count = df['IS_ANOMALY'].sum()
    anomaly_pct = (anomaly_count / len(df)) * 100
    
    print(f"\nThreshold: Z-score > {threshold}")
    print(f"Mean: ${mean:,.2f}")
    print(f"Standard Deviation: ${std:,.2f}")
    print(f"\nAnomalies found: {anomaly_count} ({anomaly_pct:.2f}%)")
    
    if anomaly_count > 0:
        anomalies = df[df['IS_ANOMALY'] == 1]
        print(f"Average anomaly amount: ${anomalies[amount_column].mean():,.2f}")
    
    return df


def iqr_detection(df, amount_column='CLM_PMT_AMT', multiplier=1.5):
    """
    IQR (Interquartile Range) based anomaly detection
    
    How it works:
    - Uses quartiles (25th, 50th, 75th percentiles)
    - Calculates IQR = Q3 - Q1
    - Flags values outside Q1 - 1.5*IQR or Q3 + 1.5*IQR
    
    Args:
        df: DataFrame with claims data
        amount_column: Column containing claim amounts
        multiplier: IQR multiplier (default: 1.5 is standard)
    
    Returns:
        DataFrame with IQR anomaly flag added
    """
    print("\n" + "="*50)
    print("IQR ANOMALY DETECTION")
    print("="*50)
    
    # Calculate quartiles
    Q1 = df[amount_column].quantile(0.25)
    Q3 = df[amount_column].quantile(0.75)
    IQR = Q3 - Q1
    
    # Calculate bounds
    lower_bound = Q1 - multiplier * IQR
    upper_bound = Q3 + multiplier * IQR
    
    # Flag anomalies
    df['IQR_ANOMALY'] = (
        (df[amount_column] < lower_bound) | 
        (df[amount_column] > upper_bound)
    ).astype(int)
    
    anomaly_count = df['IQR_ANOMALY'].sum()
    anomaly_pct = (anomaly_count / len(df)) * 100
    
    print(f"\nQ1: ${Q1:,.2f}")
    print(f"Q3: ${Q3:,.2f}")
    print(f"IQR: ${IQR:,.2f}")
    print(f"Lower bound: ${lower_bound:,.2f}")
    print(f"Upper bound: ${upper_bound:,.2f}")
    print(f"\nAnomalies found: {anomaly_count} ({anomaly_pct:.2f}%)")
    
    return df


def high_value_detection(df, amount_column='CLM_PMT_AMT', percentile=95):
    """
    High-value claim detection
    
    How it works:
    - Flags claims above a certain percentile (e.g., top 5%)
    - Threshold-based approach
    
    Args:
        df: DataFrame with claims data
        amount_column: Column containing claim amounts
        percentile: Percentile threshold (default: 95 = top 5%)
    
    Returns:
        DataFrame with high-value flag added
    """
    print("\n" + "="*50)
    print("HIGH-VALUE CLAIM DETECTION")
    print("="*50)
    
    # Calculate threshold
    threshold = df[amount_column].quantile(percentile / 100)
    
    # Flag high-value claims
    df['HIGH_VALUE'] = (df[amount_column] >= threshold).astype(int)
    
    high_value_count = df['HIGH_VALUE'].sum()
    high_value_pct = (high_value_count / len(df)) * 100
    
    print(f"\nThreshold ({percentile}th percentile): ${threshold:,.2f}")
    print(f"High-value claims: {high_value_count} ({high_value_pct:.2f}%)")
    
    if high_value_count > 0:
        high_value = df[df['HIGH_VALUE'] == 1]
        print(f"Average high-value amount: ${high_value[amount_column].mean():,.2f}")
    
    return df


def main():
    """
    Main function demonstrating anomaly detection
    """
    print("="*50)
    print("ANOMALY DETECTION")
    print("="*50)
    
    # Load carrier claims data
    try:
        print("\nLoading data...")
        file_path = "data/carrier.csv"
        
        # Load full dataset
        df = pd.read_csv(file_path, sep='|', low_memory=False)
        print(f"Loaded {len(df):,} claims")
        
        # Select key column for analysis
        if 'CLM_PMT_AMT' not in df.columns:
            print("Error: CLM_PMT_AMT column not found!")
            return
        
        # Convert to numeric and clean
        df['CLM_PMT_AMT'] = pd.to_numeric(df['CLM_PMT_AMT'], errors='coerce')
        df = df[df['CLM_PMT_AMT'].notna() & (df['CLM_PMT_AMT'] > 0)]
        
        print(f"Valid claims: {len(df):,}")
        print(f"Total amount: ${df['CLM_PMT_AMT'].sum():,.2f}")
        
        # Run anomaly detection methods
        df = z_score_detection(df)
        df = iqr_detection(df)
        df = high_value_detection(df)
        
        # Summary
        print("\n" + "="*50)
        print("SUMMARY")
        print("="*50)
        print(f"\nTotal claims analyzed: {len(df):,}")
        print(f"Z-Score anomalies: {df['IS_ANOMALY'].sum():,}")
        print(f"IQR anomalies: {df['IQR_ANOMALY'].sum():,}")
        print(f"High-value claims: {df['HIGH_VALUE'].sum():,}")
        
    except FileNotFoundError:
        print("\nError: Data file not found!")
        print("Please ensure carrier.csv is in ../data/ directory")
    except Exception as e:
        print(f"\nError: {e}")
    


if __name__ == "__main__":
    main()

