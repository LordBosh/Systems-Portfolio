import sys
import urllib.request


def check(url, timeout=5):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return 200 <= response.status < 400
    except Exception:
        return False


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
    ok = check(target)
    print(f"{'UP' if ok else 'DOWN'} {target}")
    raise SystemExit(0 if ok else 1)

