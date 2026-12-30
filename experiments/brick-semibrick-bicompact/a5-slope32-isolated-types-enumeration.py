from itertools import combinations_with_replacement

def parts_of(n, maxp):
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in parts_of(n - p, p):
            yield (p,) + rest

for m in range(1, 9):
    v, z = 2 * m, 3 * m
    target = v * (z - v) + 1
    iso, brickable = [], 0
    for lam in parts_of(z, 5):
        if len(lam) > z - v:   # V meets socle otherwise
            continue
        end = sum(min(a, b) for a in lam for b in lam)
        if end == target:
            iso.append(lam)
        if end <= target:
            brickable += 1
    print(f"m={m} (v,z)=({v},{z}) target={target} isolated={iso} "
          f"(brick-compatible types: {brickable})")
