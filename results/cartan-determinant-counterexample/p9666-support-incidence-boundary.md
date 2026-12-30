# P9666 support-incidence boundary

Status: exact finite computation over `GF(2)`, with a
characteristic-free filtered-linear-algebra theorem.

The exact audit starts from all 75 homogeneous P9666 signatures, removes the
twelve recurrence-closed orbits known at the 2026-07-30 checkpoint, and
recomputes the 43 residual records with homogeneous coordinate-pairing excess
at least two.

For a filtered map `f=f0+f+`, block elimination gives

```text
rank(f)=rank(f0)+rank(S_f),
```

and the rank of the positive-shift Schur residual `S_f` is at most the
maximum matching number of its homogeneous support-incidence graph. This is
the sharpest bound using only that zero pattern. For Claim 58 this yields

```text
mult(M,Omega^2(M))>=e_h-nu_C-nu_D.
```

Both the grading-only incidence screen and the stronger exact formal
raw-tail zero-pattern screen close zero of the 43 records. In the latter,
the lower bound is zero on 24 records and minus one on 19. The tail-zero
fiber also shows that no positive `T`-residual contribution can be obtained
uniformly from support alone.

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-support-incidence/verify.py --workers 2
```

The recorded CPython 3.12.11 run took `244.61` seconds. It used no QPA,
random seed, coverage cap, or optimization cap. The ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-support-incidence/certificate.json
```

Quick audit:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-support-incidence/audit_certificate.py
```

The detailed theorem, proof, and interpretation are in
[`2026-07-30-113214-p9666-support-incidence-boundary.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-113214-p9666-support-incidence-boundary.md).
