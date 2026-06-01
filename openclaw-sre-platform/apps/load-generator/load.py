import argparse
import concurrent.futures
import time
import urllib.request

parser = argparse.ArgumentParser()
parser.add_argument('--url', required=True)
parser.add_argument('--seconds', type=int, default=60)
parser.add_argument('--rps', type=int, default=5)
args = parser.parse_args()

end = time.time() + args.seconds

def hit():
    try:
        with urllib.request.urlopen(args.url, timeout=3) as r:
            return r.status
    except Exception:
        return 599

with concurrent.futures.ThreadPoolExecutor(max_workers=max(2, args.rps)) as pool:
    total = 0
    while time.time() < end:
        futures = [pool.submit(hit) for _ in range(args.rps)]
        statuses = [f.result() for f in futures]
        total += len(statuses)
        print({'sent': total, 'status_counts': {s: statuses.count(s) for s in set(statuses)}})
        time.sleep(1)
