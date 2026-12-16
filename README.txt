WEBSITE SISTEM PENJUALAN DAN STOK UMKM RISOL (GITHUB PAGES)

CARA MEMASANG DI GITHUB PAGES
1. Ekstrak ZIP ini.
2. Buka repository GitHub: hazelivia14-ctrl/website-umkm-risol.
3. Unggah seluruh isi folder website_umkm_risol ke folder utama (root) repository.
   Pastikan index.html berada sejajar dengan folder static.
4. Commit perubahan.
5. Buka Settings > Pages dan pilih Deploy from a branch, branch main, folder /(root).
6. Tunggu proses deployment selesai, lalu buka alamat GitHub Pages.

CARA MENJALANKAN DI KOMPUTER TANPA INTERNET
- Buka index.html dengan browser.
- Tidak perlu menjalankan app.py atau memasang Python.

PENYIMPANAN DATA (PENTING)
- Aplikasi versi GitHub Pages menyimpan produk, stok, dan transaksi di localStorage browser.
- Data hanya tersedia pada browser dan perangkat tempat data dimasukkan. Data tidak otomatis tersinkron ke perangkat lain.
- Jangan hapus data situs/browser atau gunakan mode privat jika ingin mempertahankan data.
- Untuk cadangan, gunakan fitur ekspor data jika tersedia atau simpan data browser secara berkala.
- Jika membuka website dari browser/perangkat lain, aplikasi akan memiliki data awal tersendiri.

TENTANG app.py
- app.py dipertahankan sebagai versi server lokal lama, tetapi tidak digunakan oleh GitHub Pages.
- Untuk penggunaan online multi-perangkat dengan database bersama, diperlukan backend dan hosting terpisah.
