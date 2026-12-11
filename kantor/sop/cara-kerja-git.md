# SOP — Cara Kerja Git & GitHub

**Berlaku untuk:** semua karyawan AI dan operasi kantor.

## Prinsip

- `main` = keadaan resmi kantor. Tidak ada langsung ke `main` untuk perubahan besar.
- Semua pekerjaan di branch kerja → Pull Request → review → merge.
- Setiap pekerjaan punya issue; setiap issue ditutup oleh PR yang menyebutnya.

## Alur tugas

1. **Terima tugas** — dari inbox, direktif Direktur, atau issue yang sudah ada.
2. **Buat/klaim issue** — judul jelas, isi: tujuan, hasil yang diharapkan, kriteria selesai (checklist).
3. **Kerja di branch** — nama: `tugas/<nomor>-<slug>` (contoh: `tugas/3-desain-bot-telegram`).
4. **Buka PR** — sebut `Closes #<nomor>` di deskripsi. Perubahan kebijakan (charter/SOP/struktur) minta review Direktur.
5. **Review & merge** — COO review tugas karyawan; Direktur review keputusan penting. Setelah merge, branch dihapus.
6. **Tutup lingkaran** — centang checklist issue, catat hasil di inbox `ke-direktur.md` bila perlu, baru `selesai`.

## Konvensi penulisan

- Bahasa Indonesia untuk dokumen kantor; istilah teknis boleh Inggris.
- Semua dokumen kantor punya: versi, tanggal, status.
- Dilarang menaruh kredensial/token/password di file — pakai GitHub Secrets.
- Perubahan kebijakan menaikkan versi dokumennya dan mencatat di PR.

## Status tugas

`menunggu` → `diproses` → `review` → `selesai` (atau `ditunda` dengan alasan)
