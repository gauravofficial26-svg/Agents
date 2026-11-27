#!/usr/bin/env python3
"""Send the AI Dailies brief to WhatsApp through CallMeBot.

Usage: python3 ai-dailies/send_whatsapp.py <message-file>

Reads CALLMEBOT_PHONE (international format, e.g. +919876543210) and
CALLMEBOT_APIKEY from the environment. Long briefs are split into several
messages, because CallMeBot rejects very long texts.
Exit code 0 = every part sent, 1 = config missing, 2 = a send failed.
"""
import os
import sys
import time
import urllib.parse
import urllib.request

MAX_CHARS = 1400  # stay well under CallMeBot's URL/message limits


def chunks(text: str):
    """Split on blank lines (story boundaries) so no story is cut in half."""
    parts, cur = [], ""
    for block in text.strip().split("\n\n"):
        candidate = f"{cur}\n\n{block}" if cur else block
        if len(candidate) > MAX_CHARS and cur:
            parts.append(cur)
            cur = block
        else:
            cur = candidate
    if cur:
        parts.append(cur)
    return parts


def send(phone: str, apikey: str, text: str) -> tuple[bool, str]:
    qs = urllib.parse.urlencode({"phone": phone, "text": text, "apikey": apikey})
    req = urllib.request.Request(
        "https://api.callmebot.com/whatsapp.php?" + qs,
        headers={"User-Agent": "ai-dailies/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read().decode("utf-8", "replace")
            ok = r.status == 200 and "error" not in body.lower()
            return ok, f"HTTP {r.status}"
    except Exception as e:  # network or HTTP error
        return False, type(e).__name__ + ": " + str(e)[:200]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    phone = os.environ.get("CALLMEBOT_PHONE", "").strip()
    apikey = os.environ.get("CALLMEBOT_APIKEY", "").strip()
    if not phone or not apikey:
        print("CALLMEBOT_PHONE and CALLMEBOT_APIKEY must be set.")
        return 1
    with open(sys.argv[1], encoding="utf-8") as f:
        text = f.read()
    parts = chunks(text)
    for i, part in enumerate(parts, 1):
        label = f" ({i}/{len(parts)})" if len(parts) > 1 else ""
        for attempt in range(3):
            ok, info = send(phone, apikey, part + label)
            if ok:
                break
            time.sleep(10 * (attempt + 1))
        print(f"part {i}/{len(parts)}: {'sent' if ok else 'FAILED'} ({info})")
        if not ok:
            return 2
        time.sleep(6)  # CallMeBot asks for a pause between messages
    return 0


if __name__ == "__main__":
    sys.exit(main())
