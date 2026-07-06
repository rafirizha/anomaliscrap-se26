# BPS Fasih Scraper (Anomali)

Script ini digunakan untuk melakukan scraping status anomali (usaha & keluarga) pada web BPS Fasih dengan menggunakan browser Google Chrome milik pengguna. Script ini akan berjalan pada browser yang sudah Anda loginkan sebelumnya, sehingga tidak perlu login ulang di dalam script.

## Persiapan Awal

Sebelum menjalankan script, pastikan Python sudah terinstall di komputer.

1. Buka Terminal atau Command Prompt (CMD/PowerShell) di folder ini.
2. Jika belum memiliki library `playwright`, silakan install terlebih dahulu dengan perintah:
   ```bash
   pip install playwright
   ```
   *(Opsional: Anda mungkin perlu menjalankan `playwright install` jika diminta)*

## Cara Menjalankan

### Langkah 1: Buka Google Chrome dalam Mode Debugging
Agar script bisa menggunakan sesi login Anda yang sudah ada di Chrome, Chrome harus dibuka dengan mode *remote debugging*. 
Pastikan Anda **menutup semua jendela Chrome yang sedang terbuka** terlebih dahulu.

Buka PowerShell dan jalankan perintah berikut ini:

```powershell
& "C:\Users\ASUS\AppData\Local\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\ChromeDebug"
```

Chrome akan terbuka. Pastikan Anda sudah login ke website **BPS Fasih** di Chrome tersebut.

### Langkah 2: Jalankan Script Scraping

Setelah Chrome terbuka dan Anda sudah login, Anda bisa langsung menjalankan salah satu script di bawah ini sesuai kebutuhan.

**Untuk Scraping Anomali Usaha:**
1. Pastikan file input `anomali usaha 30 juni.txt` sudah ada di folder yang sama (berisi daftar link).
2. Jalankan perintah menggunakan Python dari Virtual Environment:
   ```powershell
   .\venv\Scripts\python scraper.py
   ```
3. Hasil scraping akan disimpan di file `hasil_scraping.csv`.

**Untuk Scraping Anomali Keluarga:**
1. Pastikan file input `anomali keluarga 30 juni.txt` sudah ada di folder yang sama (berisi daftar link).
2. Jalankan perintah menggunakan Python dari Virtual Environment:
   ```powershell
   .\venv\Scripts\python scraper_keluarga.py
   ```
3. Hasil scraping akan disimpan di file `hasil_keluarga.csv`.

### Penting (Penanganan CAPTCHA)
Jika saat script berjalan mendeteksi adanya **CAPTCHA** ("Kami mendeteksi perilaku yang tidak wajar"), script akan berhenti sementara. Anda harus menyelesaikan CAPTCHA tersebut secara manual di browser Chrome Anda. Setelah selesai, script akan otomatis melanjutkan prosesnya.
