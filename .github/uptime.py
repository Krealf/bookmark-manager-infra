"""Check public URLs independently from the VPS. Cache only failing endpoint names."""
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

TARGETS = {
    'Bookmark Manager': ('https://bookmarks.krealf.com/', b'<title>Bookmark Manager</title>'),
    'Bookmark API': ('https://bookmarks.krealf.com/api/health', b'OK'),
    'Issue Tracker': ('https://issues.krealf.com/', b'<title>Issue Tracker</title>'),
}
STATE = Path('uptime-state.json')


def probe(name):
    url, marker = TARGETS[name]
    for delay in (0, 30, 45):
        time.sleep(delay)
        try:
            with urlopen(url, timeout=15) as response:
                body = response.read(65536).strip()
                matches = body == marker if marker == b'OK' else marker in body
                if response.status == 200 and matches:
                    return True
                reason = 'unexpected response'
        except OSError as error:
            reason = getattr(error, 'code', type(error).__name__)
        print(f'{name} failed: {reason}', flush=True)
    return False


def notify(message):
    token = os.environ['TELEGRAM_BOT_TOKEN']
    payload = json.dumps(dict(chat_id=os.environ['TELEGRAM_CHAT_ID'], text=message,
                              disable_web_page_preview=True)).encode()
    try:
        request = Request(f'https://api.telegram.org/bot{token}/sendMessage', data=payload,
                          headers={'Content-Type': 'application/json'})
        with urlopen(request, timeout=15) as response:
            if not json.load(response)['ok']:
                raise ValueError()
    except Exception:
        raise SystemExit('Telegram delivery failed. Check bot credentials and chat access.') from None


def main():
    if not all(os.getenv(key) for key in ('TELEGRAM_BOT_TOKEN', 'TELEGRAM_CHAT_ID')):
        raise SystemExit('Missing Telegram Actions secrets')
    previous = set(json.loads(STATE.read_text())) if STATE.exists() else set()
    with ThreadPoolExecutor(max_workers=len(TARGETS)) as pool:
        results = dict(zip(TARGETS, pool.map(probe, TARGETS)))
    down = {name for name, ok in results.items() if not ok}
    lines = []
    for name, ok in results.items():
        print(name, 'UP' if ok else 'DOWN')
        if (name in previous) != (name in down):
            status = '✅ Снова доступен' if ok else '🔴 Сбой проверки'
            lines.append(f'{status} — {name}\n{TARGETS[name][0]}')
    if lines:
        notify('\n\n'.join(lines))
    if previous != down or not STATE.exists():
        STATE.write_text(json.dumps(sorted(down)))
        with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
            print('changed=true', file=output)
    if down:
        print('::warning::Failed checks: ' + ', '.join(sorted(down)))


if __name__ == '__main__':
    main()
