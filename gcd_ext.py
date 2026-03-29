#!/usr/bin/env python3
"""Extended GCD and modular arithmetic. Zero dependencies."""

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b) if a and b else 0

def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x1, y1 = extended_gcd(b % a, a)
    return g, y1 - (b // a) * x1, x1

def mod_inverse(a, m):
    g, x, _ = extended_gcd(a % m, m)
    if g != 1: raise ValueError(f"No inverse for {a} mod {m}")
    return x % m

def chinese_remainder(remainders, moduli):
    M = 1
    for m in moduli: M *= m
    x = 0
    for r, m in zip(remainders, moduli):
        Mi = M // m
        x += r * Mi * mod_inverse(Mi, m)
    return x % M

def mod_pow(base, exp, mod):
    result = 1; base %= mod
    while exp > 0:
        if exp & 1: result = result * base % mod
        exp >>= 1; base = base * base % mod
    return result

if __name__ == "__main__":
    print(f"gcd(48,18)={gcd(48,18)}, lcm(4,6)={lcm(4,6)}")
