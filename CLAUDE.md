# Catatan untuk Claude

Repo ini (`jhnhp/Kuis`) adalah **Nalarin Kuis** yang berdiri sendiri. Format berkas soal dan cara menambah kuis: lihat `README.md`.

## Peran repo

- Repo ini akan terus ditambah kuis sebanyak-banyaknya, tidak terbatas pada pelajaran sekolah (misalnya Olimpiade Matematika dan kuis TKA).
- **Repo ini sumbernya.** Kuis pelajaran sekolah yang terhubung dengan materi Learn juga ada di folder `Kuis/` di repo `nalarin-learn-html` (di laptop: folder di sebelah repo ini). Buat dan ubah soalnya di sini dulu, lalu salin berkas yang sama ke sana agar tetap identik.

## Jumlah soal

- Aturan 20 soal per bab dan 40 soal per Simulasi/Evaluasi Akhir **tidak berlaku** di repo ini secara umum (kuis Olimpiade boleh 30 soal, mengikuti format lomba aslinya).
- Namun, kuis yang disalin ke `nalarin-learn-html` harus memenuhi aturan di sana: 20 atau 40 soal, komposisi 30% Mudah / 50% Sedang / 20% Sulit, kunci jawaban merata A–D.

## Alur kerja

- Setelah menambah, menghapus, atau mengubah nama kuis: `python3 buat-daftar.py`, lalu commit `daftar.json` bersama kuisnya.
- Commit dan push ke `main`.
