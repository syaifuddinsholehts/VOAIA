#!/usr/bin/env python3
"""Sekretaris Bot — jembatan Telegram <-> inbox VOAIA.

Hanya Python stdlib. Dijalankan GitHub Actions (lihat .github/workflows/sekre-bot.yml).

Subcommand:
  poll    pesan Telegram  -> kantor/inbox/dari-direktur.md
  push    entri 'menunggu' di ke-direktur.md -> Telegram
  sync    poll lalu push
  status  ringkasan singkat (untuk chat langsung / manual)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BOT_DIR = Path(__file__).resolve().parent
REPO = BOT_DIR.parent
INBOX_IN = REPO / "kantor" / "inbox" / "dari-direktur.md"
INBOX_OUT = REPO / "kantor" / "inbox" / "ke-direktur.md"
STATE_PATH = BOT_DIR / "state.json"

MAX_MSG = 3500  # batas aman pesan Telegram


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {"offset": 0, "sent_reports": []}


def save_state(state: dict) -> None:
    STATE_PATH.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def api(method: str, params: dict | None = None) -> dict:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    if not token:
        raise SystemExit("TELEGRAM_BOT_TOKEN belum diatur (GitHub Secret).")
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = urllib.parse.urlencode(params or {}).encode()
    try:
        with urllib.request.urlopen(url, data=data, timeout=30) as resp:
            payload = json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        body = ""
        try:
            body = exc.read().decode(errors="replace")[:500]
        except OSError:
            body = str(exc.reason)
        raise SystemExit(f"Telegram {method} -> HTTP {exc.code}: {body}")
    except urllib.error.URLError as exc:
        raise SystemExit(f"Gagal memanggil Telegram ({method}): {exc.reason}")
    if not payload.get("ok"):
        raise SystemExit(f"Telegram {method} error: {payload.get('description')}")
    return payload["result"]


def allowed_chat_id() -> str:
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not chat_id:
        raise SystemExit(
            "TELEGRAM_CHAT_ID belum diatur (GitHub Secret) — allowlist kosong, "
            "bot menolak semua pesan."
        )
    return chat_id


def now_stamp() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def entry_text(message: dict) -> str:
    text = message.get("text") or message.get("caption") or "(pesan tanpa teks)"
    text = text.strip()
    if len(text) > MAX_MSG:
        text = text[:MAX_MSG] + "… (dipotong)"
    sender = message.get("from", {})
    name = sender.get("first_name") or sender.get("username") or "Direktur"
    return (
        f"### [{now_stamp()}] Dari: Direktur ({name}) → Ke: COO\n"
        f"**Status:** menunggu\n"
        f"**Perihal:** pesan Telegram via Sekretaris Bot\n\n"
        f"{text}\n"
    )


def insert_into_inbox(text: str) -> None:
    """Sisipkan entri tepat setelah baris '---' pertama."""
    content = INBOX_IN.read_text(encoding="utf-8")
    marker = "\n---\n"
    idx = content.find(marker)
    if idx == -1:
        content = content.rstrip("\n") + "\n\n---\n\n" + text
    else:
        pos = idx + len(marker)
        content = content[:pos] + "\n" + text + "\n" + content[pos:]
    INBOX_IN.write_text(content, encoding="utf-8")


def send(text: str) -> None:
    api("sendMessage", {"chat_id": allowed_chat_id(), "text": text})


def poll() -> int:
    chat_id = allowed_chat_id()  # fail-fast sebelum memanggil API
    state = load_state()
    updates = api(
        "getUpdates",
        {
            "offset": state["offset"],
            "timeout": 0,
            "allowed_updates": json.dumps(["message"]),
        },
    )
    handled = 0
    for upd in updates:
        state["offset"] = upd["update_id"] + 1
        msg = upd.get("message")
        if not msg:
            continue
        if str(msg.get("chat", {}).get("id")) != chat_id:
            continue  # bukan Direktur — abaikan
        text = (msg.get("text") or "").strip()
        if text.startswith("/"):
            if text.split()[0] == "/status":
                send(status_text())
            continue  # perintah tidak masuk inbox
        insert_into_inbox(entry_text(msg))
        send("Pesan diterima ✅ Tercatat di inbox kantor, menunggu tindak lanjut Sekretaris/COO.")
        handled += 1
    save_state(state)
    return handled


def parse_reports() -> list[tuple[str, str]]:
    """Kembangkan [(header, isi), ...] dari ke-direktur.md."""
    if not INBOX_OUT.exists():
        return []
    entries: list[tuple[str, str]] = []
    current: list[str] | None = None
    header = ""
    for line in INBOX_OUT.read_text(encoding="utf-8").splitlines():
        if line.startswith("### ["):
            if current is not None:
                entries.append((header, "\n".join(current).strip()))
            header, current = line.strip(), []
        elif line.strip() == "---":
            if current is not None:
                entries.append((header, "\n".join(current).strip()))
                current = None
        elif current is not None:
            current.append(line)
    if current is not None:
        entries.append((header, "\n".join(current).strip()))
    return entries


def _fingerprint(header: str, body: str) -> str:
    """Kunci unik per entri laporan — cegah duplikat walau judul sama."""
    import hashlib

    return hashlib.sha1((header + "\n" + body).encode("utf-8")).hexdigest()[:16]


def push() -> int:
    state = load_state()
    sent = state.setdefault("sent_reports", [])
    known = set(sent)
    n = 0
    for header, body in parse_reports():
        key = _fingerprint(header, body)
        if key in known:
            continue
        if not re.search(r"\*\*Status:\*\*\s*menunggu", body):
            continue
        payload = f"{header}\n\n{body}"
        if len(payload) > MAX_MSG:
            payload = payload[:MAX_MSG] + "… (lengkap di repository)"
        send(payload)
        sent.append(key)
        known.add(key)
        n += 1
    # jaga agar state tidak tumbuh tanpa batas
    state["sent_reports"] = sent[-200:]
    save_state(state)
    return n


def status_text() -> str:
    def count(path: Path) -> tuple[int, int]:
        if not path.exists():
            return 0, 0
        content = path.read_text(encoding="utf-8")
        menunggu = len(re.findall(r"\*\*Status:\*\*\s*menunggu", content))
        total = len(re.findall(r"^### \[", content, flags=re.M))
        return menunggu, total

    m_in, t_in = count(INBOX_IN)
    m_out, t_out = count(INBOX_OUT)
    return (
        "📊 Status VOAIA\n"
        f"Inbox masuk: {m_in} menunggu / {t_in} entri\n"
        f"Laporan keluar: {m_out} menunggu kirim / {t_out} entri"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Sekretaris Bot VOAIA")
    parser.add_argument("command", choices=["poll", "push", "sync", "status"])
    args = parser.parse_args()
    if args.command == "poll":
        n = poll()
        print(f"poll: {n} pesan masuk inbox")
    elif args.command == "push":
        n = push()
        print(f"push: {n} laporan terkirim")
    elif args.command == "sync":
        n1, n2 = poll(), push()
        print(f"sync: {n1} pesan masuk, {n2} laporan terkirim")
    else:
        print(status_text())


if __name__ == "__main__":
    sys.exit(main())
