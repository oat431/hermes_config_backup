#!/usr/bin/env python3
"""Does a login endpoint answer faster when the account doesn't exist?

Usage: python login_timing_probe.py URL --known EMAIL [--rounds 10]
                                   [--user-field email] [--password-field password]

Local addresses only. Sends a made-up, wrong password every time, alternating between
the known account and accounts that don't exist. Use a test account: it may get locked.
Exit code 0 no clear difference, 1 clear difference, 2 could not be measured.
"""
import argparse
import http.client
import json
import secrets
import statistics
import sys
import time
from urllib.parse import urlsplit

LOCAL = {"localhost", "127.0.0.1", "::1"}


def attempt(url, body):
    cls = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
    conn = cls(url.hostname, url.port, timeout=10)
    try:
        conn.connect()  # outside the clock: only the answer is measured
        start = time.perf_counter()
        conn.request("POST", url.path or "/", json.dumps(body), {"Content-Type": "application/json"})
        resp = conn.getresponse()
        resp.read()
        return resp.status, (time.perf_counter() - start) * 1000
    finally:
        conn.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--known", required=True, help="address of an existing test account")
    ap.add_argument("--rounds", type=int, default=10)
    ap.add_argument("--user-field", default="email")
    ap.add_argument("--password-field", default="password")
    a = ap.parse_args()
    url = urlsplit(a.url)
    if url.scheme not in ("http", "https") or url.hostname not in LOCAL:
        print("Local addresses only (localhost, 127.0.0.1). Start a local copy to test.")
        return 2
    if not 5 <= a.rounds <= 50:
        print("--rounds must be between 5 and 50")
        return 2

    times, codes = {"known": [], "unknown": []}, {"known": set(), "unknown": set()}
    try:
        for i in range(a.rounds + 1):
            for kind in ("known", "unknown"):
                user = a.known if kind == "known" else f"nobody-{secrets.token_hex(6)}@example.com"
                status, ms = attempt(url, {a.user_field: user, a.password_field: "wrong-" + secrets.token_hex(8)})
                codes[kind].add(status)
                if i:  # the first round only warms up
                    times[kind].append(ms)
    except (OSError, http.client.HTTPException) as e:
        print(f"Could not reach it: {e}")
        return 2

    for kind in times:
        t = times[kind]
        print(f"{kind:8} median {statistics.median(t):7.1f} ms  range {min(t):.1f} to {max(t):.1f}  status {sorted(codes[kind])}")
    seen = codes["known"] | codes["unknown"]
    if any(c in (404, 405, 429) or c >= 500 for c in seen):
        print("Unusable: wrong path, a rate limit or a server error got in the way.")
        return 2
    if codes["known"] != codes["unknown"]:
        print("The status code itself tells the two apart.")
        return 1
    if max(times["unknown"]) < min(times["known"]) or max(times["known"]) < min(times["unknown"]):
        print("The ranges don't overlap: response time shows whether an account exists.")
        return 1
    print("No clear difference in this run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
