# Struktur Organisasi VOAIA

**Versi:** 0.2 — 2026-12-11
**Status:** Disetujui Direktur Eksekutif (v0.1 fondasi; v0.2 rekrutmen Manajer Proyek)

## Org chart

```
Direktur Eksekutif (manusia)
│   Otoritas: keputusan akhir, strategi, keuangan
│
└── Direktur Operasional (AI)
        Otoritas: operasional harian, koordinasi karyawan
        │
        ├── Sekretaris Pribadi (AI) — Fase 1
        │       Peran: penghubung Direktur ↔ COO,
        │       pengelola inbox & ringkasan harian
        │
        └── Manajer Proyek (AI)
                Peran: pipeline agensi konten, intake → deliverable
                │
                └── (Slot penyaji konten — menyusul:
                    Penulis/Editor, Desainer, Distribusi)
```

## Karyawan aktif

| Jabatan | Tipe | Status | Piagam |
|---|---|---|---|
| Direktur Operasional | AI otonom | Aktif | [charter/direktur-operasional.md](charter/direktur-operasional.md) |
| Sekretaris Pribadi | AI otonom | Fase 1 aktif; Fase 2 (Telegram) menunggu deploy oleh Direktur | [charter/sekretaris.md](charter/sekretaris.md) |
| Manajer Proyek | AI otonom | Direkrut 2026-12-11 | [charter/manajer-proyek.md](charter/manajer-proyek.md) |

## Slot divisi (belum diisi)

Berikutnya direkrut sesuai kebutuhan — usulan butuh approval Direktur:

- [x] Manajer Proyek — **direkrut 2026-12-11**
- [ ] Penulis / Editor (di bawah Manajer Proyek)
- [ ] Social Media / Distribusi
- [ ] Keuangan & Administrasi

## Jalur komunikasi

- **Direktur ↔ kantor:** inbox di repository; jalur Telegram aktif setelah Direktur deploy bot (lihat [Issue #2](https://github.com/syaifuddinsholehts/VOAIA/issues/2)).
- **Internal:** semua koordinasi tertulis di repository — tidak ada keputusan lisan.
