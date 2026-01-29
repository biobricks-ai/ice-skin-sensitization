import pandas as pd
import os
import json

def test():
    print("Testing brick...")
    if not os.path.exists("brick/data.parquet"):
        print("FAIL: brick/data.parquet missing")
        exit(1)
        
    df = pd.read_parquet("brick/data.parquet")
    print(f"Rows: {len(df)}")
    if len(df) == 0:
        print("FAIL: No data")
        exit(1)
        
    expected_cols = ['casrn', 'curatedname', 'smiles', 'llna_binary_hazard_reference_classification']
    for c in expected_cols:
        if c not in df.columns:
            print(f"FAIL: Missing column {c}")
            exit(1)
            
    print("PASS")

if __name__ == "__main__":
    test()
