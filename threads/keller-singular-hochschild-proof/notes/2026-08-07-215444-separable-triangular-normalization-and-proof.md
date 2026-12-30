# Separable triangular normalization and completion of `KSHC_all`

Date: 2026-08-07T21:54:44+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra over a field `k`, and let `E` be a
finite-dimensional separable subalgebra of `A`.  The absolute and
`E`-relative right singular Hochschild cochain complexes are isomorphic in
`Ho(B_infinity)`:

```text
C_sg,R,E(A)  ~=  C_sg,R(A).                               (0.1)
```

Both legs in the zigzag below induce the canonical identification with
`Hom_Dsg(A^e)(A,Sigma^*A)`.  This is not obtained from a separability section
of tensor products.  Instead, the two normalizations occur as the two
diagonal blocks of one triangular algebra.  The off-diagonal summand records
exactly the coherence which a strict separability section lacks.

Combining (0.1) with claims 2--5 proves the finite-dimensional
separable-quotient Keller singular-Hochschild conjecture at its recorded
scope.  The resulting comparison induces Keller's specified canonical map.
The evidence status is `proved/agent`.

## 1. A two-normalization triangular lemma

Let `E_0,E_1` be finite-dimensional separable subalgebras of the same
finite-dimensional algebra `A`.  Put

```text
Gamma = [ A  A ]
        [ 0  A ],                 S=E_0 direct-sum E_1 subset Gamma,       (1.1)
```

where the upper-right entry is the regular `A`--`A`-bimodule.  There are
restriction maps

```text
res_i:C_sg,R,S(Gamma) -> C_sg,R,E_i(A),       i=0,1.       (1.2)
```

Here every complex is formed from the normalized relative bar resolution,
and `R` denotes the right noncommutative-form convention of
Chen--Li--Wang.  Then both maps in (1.2) are strict `B_infinity`
quasi-isomorphisms.

Consequently

```text
C_sg,R,E_0(A) <-~ C_sg,R,S(Gamma) ~-> C_sg,R,E_1(A)       (1.3)
```

is the required isomorphism in `Ho(B_infinity)`.

### Projective relative bars

For a separable algebra `F`, the enveloping algebra `F^e` is semisimple.
Every tensor power of `A/F` over `F` is therefore projective as an
`F`-bimodule, and

```text
A tensor_F (A/F)^(tensor_F n) tensor_F A                  (1.4)
```

is projective over `A^e`.  Thus the normalized `F`-relative bar is an
`A^e`-projective resolution.  This is the chain-level content behind the
classical separable-relative comparison: Gerstenhaber--Schack, *Relative
Hochschild cohomology, rigid algebras, and the Bockstein*, Theorem 1.2 and
the normalized relative bar discussion on published pages 55--57
(`references/derived/text/gerstenhaber-schack-relative-hochschild-cohomology.txt`,
page delimiters 3--5).

The same observation applies to `S=E_0 direct-sum E_1`.  Hence all three
relative singular complexes in (1.2) compute their ordinary singular Ext
groups.

### The exact sequence of singular cochain complexes

Balanced tensor words in `Gamma/S` have one of three forms: they stay in the
upper-left block, stay in the lower-right block, or cross exactly once through
the upper-right regular bimodule.  Decomposing by these three forms gives,
at every noncommutative-form stage `p`, the same three-column decomposition
as Chen--Li--Wang's equation `splitdecomposition1`, but with the bar on the
first diagonal relative to `E_0` and the bar on the second relative to
`E_1`.  The differential has matrix

```text
[ delta_0       0          0       ]
[   0         delta_1      0       ]
[ -s^-1 alpha  s^-1 beta  s^-1delta_M ].                 (1.5)
```

The mixed column is formed from the undeleted resolution

```text
B~_(E_0)(A) tensor_A sA tensor_A B~_(E_1)(A).             (1.6)
```

It is acyclic, and its nonpositive terms are projective `A^e`-modules.
Indeed, after expanding a term, it is induced from a finite
`E_0`--`E_1`-bimodule; this bimodule is projective because
`E_0 tensor_k E_1^op` is semisimple.  Its cokernels define mixed forms
`Omega^p_(E_0,E_1)(A)` exactly as in Chen--Li--Wang's
`lem:differentialforms`.

The three stabilization maps preserve (1.5).  Filtered colimits of vector
spaces are exact, so taking their colimit gives a short exact sequence

```text
0 -> Sigma^-1 C_sg^(E_0,E_1)(A,A)
  -> C_sg,R,S(Gamma)
  -> C_sg,R,E_0(A) direct-sum C_sg,R,E_1(A) -> 0.         (1.7)
```

This is precisely the two-relative-base version of Chen--Li--Wang's
`equ:colimit-long` (arXiv:2007.06895v3, TeX lines 2471--3059).  Their proof
uses only the bar decompositions, projectivity of the off-diagonal bimodule,
and exactness of the colimit; it never uses that the two diagonal
normalizations are equal.  Replacing the two absolute bars by the two
separable-relative bars therefore changes no step.  In particular, the
warning in their Remark `rem:tricky` is respected: a graded section need not
commute with stabilization, and no such section is used here.

The relative version of their Lemma `lem:computesgspace`, applied to (1.6),
gives

```text
H^n(C_sg^(E_0,E_1)(A,A))
  = Hom_Dsg(A^e)(A,Sigma^n A).                            (1.8)
```

Under (1.8), the two maps from the diagonal terms into the mixed term in the
long exact sequence of (1.7) are induced by

```text
- tensor_A A,                       A tensor_A -,          (1.9)
```

respectively.  Both functors are the identity.  Since each relative bar
identifies its cohomology canonically with singular Ext, both maps in (1.9)
are isomorphisms in every degree.  Exactness of the long sequence now shows
that each restriction `res_i` in (1.2) is a quasi-isomorphism: the image of
`H^n(C_sg,R,S(Gamma))` in the direct sum of the two diagonal groups is the
graph of the canonical identity between them.

Finally, cup products and braces in the `S`-relative complex are the usual
cactus/relative-tensor formulas.  Restricting every input and output to one
diagonal block preserves every such formula.  Thus each `res_i` preserves
the differential, cup product, and every brace and is a strict
`B_infinity` morphism.  Together with the preceding quasi-isomorphism
calculation, this proves (1.3).

## 2. Absolute versus separable-relative normalization

Apply the lemma with

```text
E_0=E,                     E_1=k 1_A.                     (2.1)
```

Both are separable.  The `E_1`-relative normalized bar is Wang's ordinary
normalized bar, so (1.3) becomes (0.1).  Notice that this argument does not
assert a strict map from the `E`-relative complex into the absolute complex.
The failed equality for a separability section is represented by the mixed
column of (1.7), and the triangular complex supplies the required coherent
zigzag instead.

The cohomology map of (0.1) is canonical.  Both restriction legs identify
with the identity of
`Hom_Dsg(A^e)(A,Sigma^*A)` by (1.8)--(1.9), independently of all choices.

## 3. Completion of Keller's conjecture

Let `A` now satisfy the target hypotheses and put `Lambda=A^op`.  By
Wedderburn--Malcev, separability of `Lambda/rad(Lambda)` supplies a
semisimple subalgebra `E subset Lambda` mapping isomorphically to the
quotient.  Claim 5 constructs a `B_infinity` quasi-isomorphism

```text
F^mu:C_sg,R,E(Lambda)^opp -> C_E(L_mu)                    (3.1)
```

whose linear coefficient induces Keller's canonical graded map after the
CKWW equivalence
`S_dg(A) ~= per_dg(L_mu)`.

Take the opposite of the normalization zigzag (0.1), invert it in
`Ho(B_infinity)`, and compose with (3.1).  Chen--Li--Wang's left/right
duality (`lemma-CL1`) identifies

```text
C_sg,L(A) ~= C_sg,R(Lambda)^opp.                          (3.2)
```

There is no singular stabilization on the target side.  Consequently the
ordinary separable-relative normalization is strict: precomposition with
the quotient from the absolute bar to the `E`-relative bar gives

```text
C_E(L_mu) -> C(L_mu).                                    (3.3)
```

It preserves every brace because insertion of `E`-balanced cochains remains
`E`-balanced.  It is a quasi-isomorphism because `E^e` is semisimple and the
`E`-relative bar is an `L_mu^e`-projective resolution; the dg internal
differential is included in the same total-bar argument.  This is the dg
version of Gerstenhaber--Schack's separable-relative theorem, and unlike the
singular comparison it has no output-form stabilization to obstruct
strictness.

Morita invariance of Hochschild cochains now identifies `C(L_mu)` with the
Hochschild cochains of `S_dg(A)`.  We obtain

```text
C_sg,L(A)  ~=  C(S_dg(A),S_dg(A))                        (3.4)
```

in `Ho(B_infinity)`.

The singular normalization zigzag induces the identity on singular Ext,
(3.2) is the standard left/right comparison already used in claims 3--5,
and (3.1) induces Keller's canonical action.  Therefore (3.4), rather than merely some
abstract isomorphism, induces Keller's specified `Phi`.  Every arrow in
(3.4) is an isomorphism in `Ho(B_infinity)`, completing `KSHC_all`.

## Canonical implications

- `keller-singular-hochschild-proof:1` is `proved/agent`.
- The arbitrary-separable relative-to-absolute obligation is closed by the
  strict two-legged triangular zigzag (1.3).
- The homological-conjecture proof campaign has achieved its terminal goal:
  one eligible conjecture has been proved at its full recorded scope.
