from gcd_ext import gcd, lcm, extended_gcd, mod_inverse, chinese_remainder, mod_pow
assert gcd(48, 18) == 6
assert gcd(0, 5) == 5
assert lcm(4, 6) == 12
g, x, y = extended_gcd(35, 15)
assert g == 5 and 35*x + 15*y == 5
assert mod_inverse(3, 7) == 5  # 3*5=15≡1 mod7
try: mod_inverse(2, 4); assert False
except ValueError: pass
assert chinese_remainder([2,3,2], [3,5,7]) == 23
assert mod_pow(2, 10, 1000) == 24
print("gcd_ext tests passed")
