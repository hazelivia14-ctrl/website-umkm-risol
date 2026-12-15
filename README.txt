WEBSITE SISTEM PENJUALAN DAN STOK UMKM RISOL

CARA MENJALANKAN (Windows):
1. Ekstrak folder website_umkm_risol.zip.
2. Pastikan Python 3 sudah terpasang.
3. Buka folder website_umkm_risol.
4. Klik address bar File Explorer, ketik cmd, lalu tekan Enter.
5. Jalankan perintah: python app.py
6. Buka browser dan akses: http://127.0.0.1:8000
7. Untuk menghentikan server tekan Ctrl+C di terminal.

CARA MENJALANKAN (Linux/macOS):
1. Buka terminal pada folder aplikasi.
2. Jalankan: python3 app.py
3. Buka http://127.0.0.1:8000

CATATAN:
- Tidak memerlukan instalasi library tambahan; backend memakai Python standard library.
- Data tersimpan otomatis pada data_risol.json di folder aplikasi.
- Saat pertama dijalankan, data JSON dibuat otomatis berisi 12 varian risol dari program sumber.
- Backup data_risol.json secara berkala. Jangan hapus file tersebut jika ingin mempertahankan data.
- Server default hanya menerima koneksi dari komputer yang menjalankannya (127.0.0.1).
