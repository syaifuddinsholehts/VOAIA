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
├── .github/workflows/
│   └── sekre-bot.yml            ← cron: sinkron Telegram ↔ inbox
├── .sekre-bot/                  ← kode bot Telegram (stdlib Python)
│   ├── sekretaris_bot.py
│   └── README.md                ← panduan deploy
└── kantor/
    ├── struktur-organisasi.md   ← org chart & slot divisi
    ├── visualisasi/
    │   ├── index.html           ← papan visual kantor (buka via browser)
    │   └── ilustrasi-kantor.png
    ├── rencana/
    │   └── bot-telegram.md      ← rancangan Fase 2 sekretaris
    ├── charter/                 ← piagam jabatan
    │   ├── direktur-operasional.md
    │   ├── sekretaris.md
    │   └── manajer-proyek.md
    ├── inbox/                   ← kanal pesan internal
    │   ├── README.md
    │   ├── dari-direktur.md
    │   └── ke-direktur.md
    └── sop/
        ├── alur-approval.md
        └── cara-kerja-git.md
```
