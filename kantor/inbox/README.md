# Inbox VOAIA — kanal komunikasi internal

Ini satu-satunya kanal komunikasi resmi kantor. Aturannya:

## File

| File | Arah | Ditulis oleh | Dibaca oleh |
|---|---|---|---|
| [`dari-direktur.md`](dari-direktur.md) | Direktur → kantor | Direktur Eksekutif | Sekretaris, COO |
| [`ke-direktur.md`](ke-direktur.md) | kantor → Direktur | Sekretaris (laporan) | Direktur Eksekutif |

## Format entri

```markdown
### [2026-12-11] Dari: Direktur → Ke: COO
**Status:** menunggu | diproses | selesai
**Perihal:** satu baris

Isi pesan.
```

## Alur

1. Direktur menulis/menyampaikan pesan → Sekretaris mencatat di `dari-direktur.md`.
2. Sekretaris menandai status dan meneruskan ke pihak berkepentingan.
3. Pihak berkepentingan menindaklanjuti (biasanya lewat issue/PR).
4. Sekretaris mencatat hasil di `ke-direktur.md` — Direktur cukup membaca file ini untuk tahu keadaan kantor.

> Fase 2: kanal Telegram akan menyalurkan pesan ke file yang sama, sehingga arsip tetap tunggal.
