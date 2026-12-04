import subprocess
import time
from multiprocessing import Pool, cpu_count

import numpy as np


GENG_PATH = r"C:\Users\Lykos\miniconda3\Library\bin\geng.exe"
N_LIST = [14, 15]
MAX_DEGREE = 3                      
NUM_WORKERS = cpu_count()
NUM_PARTS = NUM_WORKERS * 8           
MAX_EXAMPLES = 5                       
TOL = 1e-9



def g6_to_masks(g6):
    n = ord(g6[0]) - 63
    adj = [0] * n
    k = 0
    pos = 1
    cur = 0
    for j in range(1, n):
        for i in range(j):
            if k % 6 == 0:
                cur = ord(g6[pos]) - 63
                pos += 1
            if (cur >> (5 - k % 6)) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj



def sequential_distribution(n, adj):
    closed = [adj[v] | (1 << v) for v in range(n)]
    memo = {0: np.concatenate(([1.0], np.zeros(n)))}

    def f(S):
        r = memo.get(S)
        if r is not None:
            return r
        acc = np.zeros(n + 1)
        m = S
        cnt = 0
        while m:
            low = m & -m
            v = low.bit_length() - 1
            m ^= low
            acc[1:] += f(S & ~closed[v])[:-1]
            cnt += 1
        acc /= cnt
        memo[S] = acc
        return acc

    return f((1 << n) - 1)



def static_distribution(n, adj):
    full = (1 << n) - 1
    nonadj = [(~adj[v]) & full & ~(1 << v) for v in range(n)]
    counts = np.zeros(n + 1)

    def bk(size, P, X):
        if not P:
            if not X:
                counts[size] += 1
            return
        best, best_u = -1, -1
        m = P | X
        while m:
            low = m & -m
            u = low.bit_length() - 1
            m ^= low
            c = (P & nonadj[u]).bit_count()
            if c > best:
                best, best_u = c, u
        cand = P & ~nonadj[best_u]
        while cand:
            low = cand & -cand
            v = low.bit_length() - 1
            cand ^= low
            bk(size + 1, P & nonadj[v], X & nonadj[v])
            P &= ~low
            X |= low

    bk(0, full, 0)
    return counts / counts.sum()


def fails_D1(n, adj):
    seq = sequential_distribution(n, adj)
    stat = static_distribution(n, adj)
    return bool(np.any(np.cumsum(stat) < np.cumsum(seq) - TOL))



def process_part(args):
    n, res, mod = args
    cmd = [GENG_PATH, "-q", "-c", f"-D{MAX_DEGREE}", str(n), f"{res}/{mod}"]
    total = 0
    failures = 0
    examples = []
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True, bufsize=1 << 20) as p:
        for line in p.stdout:
            g6 = line.strip()
            if not g6:
                continue
            nn, adj = g6_to_masks(g6)
            total += 1
            if fails_D1(nn, adj):
                failures += 1
                if len(examples) < MAX_EXAMPLES:
                    examples.append(g6)
    if p.returncode not in (0, None):
        raise RuntimeError(f"geng falló en n={n}, parte {res}/{mod}")
    return total, failures, examples


def run(n):
    t0 = time.time()
    tasks = [(n, r, NUM_PARTS) for r in range(NUM_PARTS)]
    total = failures = 0
    examples = []
    with Pool(NUM_WORKERS) as pool:
        for i, (t, f, ex) in enumerate(pool.imap_unordered(process_part, tasks), 1):
            total += t
            failures += f
            examples.extend(ex[: MAX_EXAMPLES - len(examples)])
            print(f"  [n={n}] partes {i}/{NUM_PARTS} | grafos={total} | fallos D1={failures} "
                  f"| {time.time() - t0:.0f}s", flush=True)
    return total, failures, examples

