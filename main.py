#!/usr/bin/env python3
"""128 Big Numbers Divisor Sum: exact sigma(X) for 128 large integers."""
import math
import os
import random
from collections import Counter

VERSION = "1.1.0"
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
TINY_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def probable_prime(n):
    if n < 2:
        return False
    for p in TINY_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    for a in MR_BASES:
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def split(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def prime_multiset(n, counts):
    if n == 1:
        return
    if probable_prime(n):
        counts[n] += 1
        return
    d = split(n)
    prime_multiset(d, counts)
    prime_multiset(n // d, counts)


def sigma(n):
    counts = Counter()
    prime_multiset(n, counts)
    return math.prod((p ** (e + 1) - 1) // (p - 1) for p, e in counts.items())


def main():
    in_dir, out_dir = '/input', '/output'
    files = [f for f in os.listdir(in_dir) if not f.startswith('.')]
    if not files:
        return
    tokens = open(os.path.join(in_dir, files[0]), encoding='utf-8').read().split()
    answers = [str(sigma(int(x))) for x in tokens[1:]]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, files[0].replace('.in', '.out')), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
