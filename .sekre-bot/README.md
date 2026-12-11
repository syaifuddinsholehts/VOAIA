# Sekretaris Bot

Jembatan Telegram ↔ inbox VOAIA. Rancangan lengkap: [`kantor/rencana/bot-telegram.md`](../../kantor/rencana/bot-telegram.md).

## Cara kerja

| Perintah | Fungsi |
|---|---|
| `poll` | Ambil pesan Telegram Direktur → tulis ke `kantor/inbox/dari-direktur.md` |
| `push` | Kirim entri berstatus `menunggu` di `kantor/inbox/ke-direktur.md` ke Telegram |
| `sync` | `poll` lalu `push` (dipakai workflow) |
| `status` | Ringkasan hitungan inbox |

Dijalankan otomatis GitHub Actions setiap 2 menit (`.github/workflows/sekre-bot.yml`).

## Deploy (sekali saja, oleh Direktur)

1. **Buat bot:** chat [@BotFather](https://t.me/BotFather) → `/newbot` → ikuti instruksi → salin **token**.
2. **Ambil chat ID Anda:**
   - Kirim pesan apa pun ke bot baru Anda.
   - Buka `https://api.telegram.org/bot<TOKEN>/getUpdates` di browser.
   - Salin nilai `"chat":{"id": ...}` (angka, bisa negatif).
3. **Simpan sebagai GitHub Secrets** (repo → *Settings* → *Secrets and variables* → *Actions*):
   - `TELEGRAM_BOT_TOKEN` = token langkah 1
   - `TELEGRAM_CHAT_ID` = chat ID langkah 2
4. **Merge** branch kerja ke `main`, lalu buka tab **Actions** → workflow **Sekretaris Bot** → *Run workflow* (manual) untuk uji pertama.
5. **Uji:** kirim pesan ke bot → muncul di `kantor/inbox/dari-direktur.md` (±2 menit). Balasan bot = pesan diterima.

## Uji lokal (tanpa Telegram)

```bash
python3 .sekre-bot/sekretaris_bot.py status
```

## Keamanan

- Token & chat ID **hanya** di GitHub Secrets — jangan pernah di file, chat, atau log.
- Hanya `TELEGRAM_CHAT_ID` yang diizinkan; chat lain diabaikan bot.
- Skrip tidak punya dependensi eksternal (stdlib Python saja).
