import pandas as pd
import sys

try:
    df_old = pd.read_excel(r"d:\BPS\Fasih\anomali\[Cleaned] Anomali 30 Juni\Final 30 Juni\Anomali Keluarga Final.xlsx")
    df_new = pd.read_excel(r"d:\BPS\Fasih\anomali\[Cleaned] Anomali 30 Juni\Cleaned_AnomaliKeluarga_2105_20260629_100919.xlsx")

    print("=== OLD COLUMNS ===")
    print(list(df_old.columns))
    
    print("\n=== NEW COLUMNS ===")
    print(list(df_new.columns))
    
    print("\n=== OLD SAMPLE ===")
    print(df_old.head(1).to_dict())
    
    print("\n=== NEW SAMPLE ===")
    print(df_new.head(1).to_dict())
    
except Exception as e:
    print(f"Error: {e}")
