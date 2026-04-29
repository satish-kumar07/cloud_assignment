import time
import requests
import multiprocessing
import os
import signal

from app.main import start


def run_server(port):
    os.environ['PORT'] = str(port)
    start(port)


def probe(port):
    url = f'http://127.0.0.1:{port}/health'
    r = requests.get(url, timeout=5)
    return r.status_code == 200


def main():
    p1 = multiprocessing.Process(target=run_server, args=(3001,))
    p2 = multiprocessing.Process(target=run_server, args=(3002,))
    p1.start()
    p2.start()

    time.sleep(1)
    try:
        ok1 = probe(3001)
        ok2 = probe(3002)
        if ok1 and ok2:
            print('smoke: ok')
            result = 0
        else:
            print('smoke: failed', ok1, ok2)
            result = 2
    except Exception as e:
        print('smoke: exception', e)
        result = 1

    for p in (p1, p2):
        try:
            p.terminate()
            p.join(timeout=2)
        except Exception:
            pass

    exit(result)


if __name__ == '__main__':
    main()
