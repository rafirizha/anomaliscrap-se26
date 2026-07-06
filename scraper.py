import time
# pyrefly: ignore [missing-import]
from playwright.sync_api import sync_playwright
# pyrefly: ignore [missing-import]
from playwright.sync_api import sync_playwright
import csv
import os

def run():
    input_file = "anomali usaha 30 juni.txt"
    output_file = "hasil_scraping.csv"

    # Pastikan file ada
    if not os.path.exists(input_file):
        print(f"File {input_file} tidak ditemukan di direktori saat ini.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        links = [line.strip() for line in f if line.strip()]

    with sync_playwright() as p:
        print("Mencoba terhubung ke Google Chrome milik Anda...")
        try:
            # Terhubung ke browser Chrome yang sudah dibuka dengan remote-debugging
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
        except Exception as e:
            print("\n[ERROR] Gagal terhubung ke Chrome Anda!")
            print("Pastikan Anda sudah menutup SEMUA jendela Chrome biasa, lalu buka Chrome lewat terminal menggunakan perintah berikut:")
            print(r'& "C:\Users\ASUS\AppData\Local\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\ChromeDebug"')
            print("Setelah Chrome terbuka dan Anda login ke BPS Fasih, barulah jalankan script ini lagi.\n")
            return

        # Gunakan context/profil asli dari browser Chrome Anda (cookie, login, dsb akan terbawa)
        context = browser.contexts[0]
        page = context.new_page()
        
        results = []

        browser_closed = False
        for link in links:
            if browser_closed:
                break
                
            print(f"\nMengakses: {link}")
            status = "TIDAK DITEMUKAN"
            
            while True:
                try:
                    page.goto(link, wait_until='domcontentloaded', timeout=120000)
                    
                    while True:
                        if page.locator("text=Kami mendeteksi perilaku yang tidak wajar").is_visible():
                            print("⚠️ CAPTCHA terdeteksi! Silakan selesaikan CAPTCHA di browser...")
                            page.locator("text=Kami mendeteksi perilaku yang tidak wajar").wait_for(state="hidden", timeout=0)
                            print("✅ CAPTCHA selesai, melanjutkan...")
                            time.sleep(2)
                            
                        try:
                            selector = 'span[class="f:max-w-[120px] f:truncate f:sm:max-w-[300px]"]'
                            page.wait_for_selector(selector, timeout=120000)
                            
                            elements = page.locator(selector).all()
                            if elements:
                                status = elements[0].inner_text()
                            break
                        
                        except Exception as e:
                            if page.locator("text=Kami mendeteksi perilaku yang tidak wajar").is_visible():
                                continue
                            
                            alt_selector = 'span:has-text("BY ")'
                            if page.locator(alt_selector).is_visible():
                                status = page.locator(alt_selector).first.inner_text()
                                break
                            
                            print("Elemen status tidak ditemukan dalam 2 menit. Melakukan reload halaman...")
                            raise Exception("TIMEOUT_2_MENIT")
                            
                    break
                    
                except Exception as e:
                    error_msg = str(e)
                    if "Target page, context or browser has been closed" in error_msg:
                        print("\n[!] Browser ditutup secara manual. Menghentikan proses scraping...")
                        browser_closed = True
                        break
                        
                    if "TIMEOUT_2_MENIT" in error_msg or "Timeout" in error_msg:
                        print("Waktu tunggu habis (2 menit). Reloading...")
                        time.sleep(2)
                        continue
                    
                    print(f"Error saat mengakses {link}: {error_msg}. Mencoba reload...")
                    time.sleep(2)
                    continue 

            if browser_closed:
                break

            print(f"Status: {status}")
            
            results.append({"link": link, "status": status})
                
        # Simpan hasil ke file CSV
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['link', 'status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for row in results:
                writer.writerow(row)
                
        print(f"\nSelesai! Berhasil memproses {len(results)} link.")
        print(f"Hasil telah disimpan di file: {output_file}")

if __name__ == "__main__":
    run()
