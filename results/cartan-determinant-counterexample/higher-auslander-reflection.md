# An integral Euler reflection for A(12,6)

Date: 2026-12-03T03:35:41+09:00
Agent: /root/dg (construction and certificate), /root (replay)
Status: verified-computationally for the single 924-dimensional integral lattice and the vector specified below.

The lattice has basis the six-subsets of {1,…,12} in lexicographic order. Its projective Euler matrix is the sixth exterior power of the upper triangular matrix of ones. The Serre operator is the exterior power of its inverse times its transpose. All coefficients, including the twelve nonzero entries used to construct the vector, are embedded in the [verification program](../../experiments/cartan-determinant-counterexample/higher_auslander_reflection.py). The [lattice argument](../../threads/cartan-determinant-counterexample/notes/2026-12-03-033541-higher-auslander-symmetries-and-a-negative-euler-reflection.md) describes the construction and proves the determinant sign.

From the repository root run

```text
uv run python experiments/cartan-determinant-counterexample/higher_auslander_reflection.py
```

The deterministic integer calculation used CPython 3.12.11 and uv 0.13.7 on x86_64 GNU/Linux. It uses the Python standard library. Its checks give

```text
rank 924, Serre invariance holds, Euler square -2
462 projectives pair to zero; first three coordinate pairs verified
fixed P_{123789} has seventh-Serre Euler square 1
```

The last line concerns the projective indexed by {1,2,3,7,8,9}. The [categorical obstruction](../../threads/cartan-determinant-counterexample/notes/2026-12-03-033541-secondary-trace-excludes-involutive-negative-reflections.md) uses its odd pairing. The verified integers do not assert an algebra of negative Cartan determinant.
