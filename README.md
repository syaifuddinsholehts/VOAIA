# VOAIA — Virtual Office AI Agent

Kantor virtual yang beroperasi sepenuhnya online melalui repository GitHub ini.

## Identitas

| | |
|---|---|
| Nama | VOAIA (Virtual Office AI Agent) |
| Bidang usaha | Agensi pembuatan konten |
| Direktur Eksekutif | Pemilik repository (manusia) |
| Direktur Operasional | AI — menjalankan operasi harian |
| Karyawan | AI otonom dengan piagam jabatan |

## Cara kantor ini bekerja

1. **Berkas = kebijakan.** Struktur organisasi, piagam jabatan, dan SOP hidup di folder [`kantor/`](kantor/).
2. **Issue/PR = eksekusi.** Setiap tugas dan perubahan diajukan lewat GitHub Issues dan Pull Requests, dengan audit trail penuh.
3. **Approval per keputusan.** COO mengajukan keputusan penting ke Direktur Eksekutif sebelum dieksekusi.
4. **Inbox = kanal komunikasi.** Pesan Direktur ↔ Sekretaris ↔ COO dicatat di [`kantor/inbox/`](kantor/inbox/).

## Struktur organisasi

Lihat [`kantor/struktur-organisasi.md`](kantor/struktur-organisasi.md).

## Peta repository

```
VOAIA/
├── README.md                    ← berkas ini
└── kantor/
    ├── struktur-organisasi.md   ← org chart & slot divisi
    ├── charter/                 ← piagam jabatan
    │   ├── direktur-operasional.md
    │   └── sekretaris.md
    ├── inbox/                   ← kanal pesan internal
    │   ├── README.md
    │   ├── dari-direktur.md
    │   └── ke-direktur.md
    └── sop/
        ├── alur-approval.md
        └── cara-kerja-git.md
```
