import pandas as pd
import os
import json
import sys

def test():
    print("Testing brick integrity...")
    
    # Check Parquet
    if not os.path.exists("brick/data.parquet"):
        print("FAIL: brick/data.parquet missing")
        sys.exit(1)
        
    df = pd.read_parquet("brick/data.parquet")
    print(f"Loaded {len(df)} rows.")
    
    if len(df) < 10:
        print("FAIL: Too few rows")
        sys.exit(1)
        
    # Check Metadata
    required_meta = [".bb/brick.jsonld", ".bb/provenance.jsonld", ".bb/datapackage.json"]
    for f in required_meta:
        if not os.path.exists(f):
            print(f"FAIL: Missing metadata {f}")
            sys.exit(1)
            
    # Check Columns
    # We expect these based on our build
    expected_cols = ['casrn', 'smiles', 'llna_binary_hazard_reference_classification']
    for c in expected_cols:
        if c not in df.columns:
            print(f"FAIL: Missing column {c}")
            sys.exit(1)
            
    print("Validation PASSED")

if __name__ == "__main__":
    test()
