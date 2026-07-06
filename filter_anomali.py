import pandas as pd
import os

# --- Konfigurasi File ---
FILE_BARU = r"d:\BPS\Fasih\anomali\[Cleaned] Anomali 30 Juni\Cleaned_AnomaliKeluarga_2105_20260629_100919.xlsx"
FILE_LAMA = r"d:\BPS\Fasih\anomali\[Cleaned] Anomali 30 Juni\Final 30 Juni\Anomali Keluarga Final.xlsx"
OUTPUT_FILE = r"d:\BPS\Fasih\anomali\Anomali_Siap_Webmon.xlsx"

# --- Konfigurasi Kolom ---
KOLOM_ID = "assignment ID"
TEKS_STATUS_TOLAK = "edited by admin kabupaten"

def run():
    print("Membaca file data baru...")
    df_baru = pd.read_excel(FILE_BARU)
    
    print("Membaca file data lama...")
    df_lama = pd.read_excel(FILE_LAMA)
    
    # 1. Cari nama kolom ID sebenarnya (mengabaikan besar/kecil huruf)
    id_baru_col = next((col for col in df_baru.columns if str(col).lower().strip() == KOLOM_ID.lower()), None)
    id_lama_col = next((col for col in df_lama.columns if str(col).lower().strip() == KOLOM_ID.lower()), None)
    
    if not id_baru_col or not id_lama_col:
        print(f"\n[ERROR] Kolom ID dengan nama '{KOLOM_ID}' tidak ditemukan di salah satu file.")
        print(f"Kolom di Data Baru: {list(df_baru.columns)}")
        print(f"Kolom di Data Lama: {list(df_lama.columns)}")
        return
        
    print(f"Berhasil! Menggunakan kolom ID: '{id_baru_col}'")
    
    total_baru_awal = len(df_baru)
    
    # 2. Hapus baris yang statusnya mengandung kata yang ditolak ("edited by admin kabupaten")
    print(f"Menyaring status '{TEKS_STATUS_TOLAK}'...")
    mask_tolak = pd.Series([False]*len(df_baru))
    for col in df_baru.columns:
        if df_baru[col].dtype == object: # Hanya cek di kolom teks
            mask_tolak = mask_tolak | df_baru[col].astype(str).str.lower().str.contains(TEKS_STATUS_TOLAK.lower(), na=False)
    
    df_baru_filtered = df_baru[~mask_tolak]
    print(f" - Berhasil membuang {mask_tolak.sum()} baris dengan status yang tidak perlu.")
    
    # 3. Deduplikasi (Anti-Join) dengan Data Lama
    print("Memulai proses pengecekan duplikat (Anti-Join) dengan file lama...")
    id_lama_list = df_lama[id_lama_col].astype(str).str.strip().tolist()
    
    # Ambil baris yang ID-nya TIDAK ADA (~) di data lama
    mask_bukan_duplikat = ~df_baru_filtered[id_baru_col].astype(str).str.strip().isin(id_lama_list)
    df_final = df_baru_filtered[mask_bukan_duplikat]
    
    jml_duplikat = (~mask_bukan_duplikat).sum()
    print(f" - Berhasil membuang {jml_duplikat} baris karena ID-nya sudah pernah dimasukin ke webmon (sudah ada di data lama).")
    
    # 4. Simpan ke Excel Baru
    print(f"\nMenyimpan hasil bersih ke: {OUTPUT_FILE} ...")
    df_final.to_excel(OUTPUT_FILE, index=False)
    
    print("\n" + "="*40)
    print("                RINGKASAN HASIL                ")
    print("="*40)
    print(f"Total Baris Awal (Data Baru)  : {total_baru_awal}")
    print(f"Dibuang (Berdasarkan Status)  : -{mask_tolak.sum()}")
    print(f"Dibuang (Duplikat Data Lama)  : -{jml_duplikat}")
    print(f"Total Baris Akhir (Siap Pakai): {len(df_final)}")
    print("="*40)

if __name__ == "__main__":
    run()
