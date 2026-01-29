import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from rdkit import Chem
import os
import re

def clean_column_name(name):
    name = str(name).strip()
    name = re.sub(r'[^a-zA-Z0-9\s_]', '', name)
    name = re.sub(r'\s+', '_', name)
    return name.lower()

def canonicalize_smiles(smiles):
    if not smiles or pd.isna(smiles):
        return None
    try:
        mol = Chem.MolFromSmiles(str(smiles))
        if mol:
            return Chem.MolToSmiles(mol, canonical=True)
        return None
    except:
        return None

def build_brick():
    input_path = "download/source.xlsx"
    output_path = "brick/data.parquet"
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        df = pd.read_excel(input_path, engine='openpyxl')
    except Exception as e:
        print(f"Error reading excel: {e}")
        df = pd.read_excel(input_path)
    
    df.columns = [clean_column_name(c) for c in df.columns]
    print("Columns found:", df.columns.tolist())
    
    # Identify SMILES column
    smiles_col = None
    for col in df.columns:
        if 'smiles' in col or 'structure' in col:
            # Prefer qsar_ready_smiles if available, else original_smiles
            if 'qsar_ready' in col:
                smiles_col = col
                break
            if not smiles_col:
                smiles_col = col

    # If we found qsar_ready_smiles, use it. If we found original_smiles but qsar_ready exists later, loop logic above handles preference if ordered, but better to be explicit.
    # Let's check specifically.
    if 'qsar_ready_smiles' in df.columns:
        smiles_col = 'qsar_ready_smiles'
    elif 'original_smiles' in df.columns:
        smiles_col = 'original_smiles'
            
    if smiles_col:
        print(f"Using SMILES column: {smiles_col}")
        df['smiles'] = df[smiles_col].apply(canonicalize_smiles)
    else:
        print("Warning: No SMILES column found.")

    # Convert object columns to string to avoid pyarrow inference errors on mixed types
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype(str).replace('nan', None)
        
    # Specifically ensure the hazard columns are strings if they contain 'NC'
    # The error was "Could not convert 'NC' with type str: tried to convert to int64"
    # This implies pyarrow thought it was int64 (maybe mostly 0/1s) but hit 'NC'.
    # Converting to string above handles this.
            
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print(f"Wrote {len(df)} records to {output_path}")

if __name__ == "__main__":
    build_brick()
