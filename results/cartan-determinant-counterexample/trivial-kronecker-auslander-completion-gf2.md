# Trivial-Kronecker Auslander-completion obstruction over GF(2)

## Scope

This is an exact computation over `GF(2)` with right modules. Let `H` be the
two-arrow Kronecker path algebra and let `T=T(H)` be its eight-dimensional
trivial extension. In the doubled presentation there are arrows

```text
a0,a1: 1 -> 2,       c0,c1: 2 -> 1
```

with cross products zero and equal diagonal cycles:

```text
a0 c1=a1 c0=c0 a1=c1 a0=0,
a1 c1=a0 c0,         c1 a1=c0 a0.
```

Write `T1,T2` for the indecomposable projective `T`-modules, `P1` for
the inflated `H`-projective of dimension vector `(1,2)`, and `X` for the
inflated regular brick of dimension vector `(1,1)` on which `a0` is the
identity and `a1,c0,c1` vanish. The fixed core is

```text
M_minus = T1 direct_sum T2 direct_sum P1 direct_sum X.
```

The completion pool consists of the eight pairwise nonisomorphic modules

```text
P2, I1, I2, coOmega(P1), coOmega(P2),
Omega(I1), Omega(I2), Omega(X),
```

obtained from the remaining inflated hereditary projective, the two inflated
hereditary injectives, and first syzygies/cosyzygies after basicization. All
`2^8=256` subsets of this fixed pool were checked.

## Result

The Hom matrix of the negative core is

```text
[[2,2,1,1],
 [2,2,2,1],
 [1,2,1,1],
 [1,1,0,1]],
```

and has determinant `-1`. Exactly three of the 256 completions retain
determinant `-1`:

```text
M_minus,
M_minus direct_sum I1,
M_minus direct_sum coOmega(P2).
```

Each corresponding endomorphism algebra has infinite global dimension. For
one of its simples `S`, QPA verifies in each case that

```text
Omega^9(S) isomorphic_to (Omega^5(S))^4.
```

The three respective `Omega^5` dimension vectors are

```text
(6,4,8,4),
(8,4,8,4,0),
(8,12,0,4,16).
```

They are nonzero, and minimal syzygy commutes with finite direct sums, so the
displayed recurrence iterates and certifies infinite projective dimension.

The Coelho--Platzeck-shaped completion

```text
T1,T2,P1,P2,I1,I2,coOmega(P1),coOmega(P2)
```

has an 88-dimensional endomorphism algebra of global dimension `3` and Cartan
determinant `1`. Adjoining `X` gives a 105-dimensional endomorphism algebra,
again of global dimension `3` and determinant `1`. Thus the standard
finite-global-dimension completion repairs the negative orientation exactly
in this scope.

The pool was motivated by F. U. Coelho and M. I. Platzeck, *On the
representation dimension of some classes of algebras*, J. Algebra 275 (2004),
615--628, DOI `10.1016/j.jalgebra.2003.09.022`, especially their first/second
type description and Theorem 3.3. The finite global dimensions above are
nevertheless checked directly and do not depend on identifying the QPA
modules with the paper's notation.

## Reproduction manifest

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-qpa.py --resolution-bound 8 --output data/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.json
```

The backend is the `qpa` Python binding to the source-faithful Rust QPA port;
the installed binding exposes no package version. The computation uses the
stable Python API, `GF(2)`, right modules, the presentation above, complete
endomorphism-algebra relations, minimal simple resolutions, and exact module
isomorphism tests. Machine-readable output is stored locally at
`data/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.json`
and is ignored by Git.
