# Rancangan — Bot Telegram Sekretaris (Fase 2)

**Versi:** 1.0 — 2026-12-11
**Status:** Disetujui Direktur (lihat [Issue #2](https://github.com/syaifuddinsholehts/VOAIA/issues/2))

## Tujuan

Menjadikan Telegram sebagai wajah Sekretaris: pesan Direktur di Telegram masuk ke inbox repository, dan laporan kantor keluar ke Telegram Direktur — tanpa chat langsung, arsip tetap tunggal di `kantor/inbox/`.

## Arsitektur

```
Direktur (Telegram)
      │  pesan
      ▼
┌─────────────────────────────┐
│  .sekre-bot/sekretaris_bot.py│  dijalankan GitHub Actions
│  1. poll: getUpdates →        │  setiap 2 menit (cron)
│     kantor/inbox/             │
│     dari-direktur.md          │
│  2. push: entri "menunggu"    │
│     di ke-direktur.md →       │
│     sendMessage               │
└─────────────────────────────┘
      │ commit otomatis
      ▼
Repository GitHub (arsip resmi)
```

- **Tanpa server** — memakai GitHub Actions cron (`*/2 * * * *`), jadi kantor tetap "hidup di repository".
- **Tanpa dependensi** — skrip Python stdlib saja (`urllib`), aman dijalankan di runner.
- **State** — `.sekre-bot/state.json` menyimpan offset update & laporan terkirim, ikut di-commit agar tidak hilang antar-run.

## Alur pesan masuk (Telegram → inbox)

1. Direktur mengirim pesan ke bot.
2. `poll` mengambil update; hanya pesan dari chat ID yang terotorisasi yang diterima (allowlist).
3. Pesan ditulis sebagai entri baru di `kantor/inbox/dari-direktur.md` (paling atas), format sesuai `inbox/README.md`, status `menunggu`.
4. Bot membalas ke Telegram: "Terkirim ke inbox kantor ✅".
5. Sekretaris/COO menindaklanjuti entri tersebut lewat issue/PR seperti biasa.

## Alur laporan keluar (inbox → Telegram)

1. Sekretaris menulis laporan di `kantor/inbox/ke-direktur.md` dengan status `menunggu` / `menunggu approval`.
2. `push` memindai entri berstatus `menunggu` yang belum pernah dikirim (dicek terhadap state).
3. Entri dikirim ke Telegram Direktis, lalu ditandai terkirim di state.

## Keamanan

| Risiko | Mitigasi |
|---|---|
| Token bocor | `TELEGRAM_BOT_TOKEN` hanya di **GitHub Secrets** — tidak pernah di file/chat |
| Orang lain chat bot | `TELEGRAM_CHAT_ID` (Secret) = allowlist satu chat; selain itu diabaikan |
| Aksi tak terotorisasi | Workflow hanya punya `contents: write` untuk commit inbox |
| Spam/abuse | Update offset di state — pesan lama tidak diproses ulang |

## Batasan yang diterima

- Latensi ±2 menit (cron) — bukan real-time. Cukup untuk koordinasi kantor.
- GitHub menonaktifkan scheduled workflow setelah 60 hari repo tanpa aktivitas — arsip hidup akan mencegahnya; kalau mati, jalankan manual via `workflow_dispatch`.
- Pesan berupa teks/quote saja; file/foto menyusul (Fase 3).

## Rencana deploy (oleh Direktur, ±10 menit)

1. Buat bot via [@BotFather](https://t.me/BotFather) → salin token.
2. Repo → Settings → Secrets and variables → Actions → tambah:
   - `TELEGRAM_BOT_TOKEN` = token dari BotFather
   - `TELEGRAM_CHAT_ID` = chat ID Anda (kirim pesan ke bot dulu, lalu lihat via `https://api.telegram.org/bot<TOKEN>/getUpdates` — langkah detail di `.sekre-bot/README.md`)
3. Merge branch ini ke `main`.
4. Tab **Actions** → jalankan workflow `Sekretaris Bot` sekali (manual) untuk uji.
5. Kirim pesan ke bot → cek muncul di `kantor/inbox/dari-direktur.md`.

## WhatsApp (catatan)

Butuh WhatsApp Business Cloud API (Meta, resmi, berbayar, per-terusan pesan). Keputusan di tangan Direktur; desain ulang kecil karena lapisan inbox sudah sama.
