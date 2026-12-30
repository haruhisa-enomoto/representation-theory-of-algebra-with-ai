# Nonstandard `D9` minimal unit atoms force relative growth

Date: 2026-08-10T14:58:34+09:00

Agent: codex

## Status

The nonstandard RFS presentation and stable-quiver type are
proved/literature.  The explicit `GF(2)` host, complete 45-object stable AR
traversal, mesh-minor census through selected pairs, exact Hom determinants,
and all eighty relative-recurrence certificates are
verified-computationally.  The inference from a direct-summand recurrence to
infinite global dimension is proved/agent.  No Cartan counterexample is
obtained.

## 1. Why `D9` was the next pathology test

The nonstandard `(D6,1/3,1)` host of Claims 80 and 82 has negative stable
mesh minors, but every tested negative selection couples that orientation to
a recurrent relative approximation kernel.  The next member of Asashiba's
same genuinely nonstandard family is

```text
Lambda(3), of type (D9,1/3,1),
stable AR quiver Z D9/<tau^5>.
```

This is not a blind increase in presentation size.  Its mesh calculation
changes qualitatively: negative complementary minors already occur for a
single selected stable object, and determinant `-1` occurs for selected
pairs.  Thus the first viable Cartan atoms can be isolated before any module
computation.

Asashiba, *On a Lift of an Individual Stable Equivalence to a Standard
Derived Equivalence for Representation-Finite Self-injective Algebras*,
Appendix 2, extracted lines 885--897, gives the nonstandard family
presentation for all `m>=2`.  The stable period `2m-1` and the standard--
nonstandard AR correspondence are also stated in Chen--Koehler--Liu,
arXiv:1305.2576v1, source lines 1337--1350 and 1462--1496.

## 2. Explicit host

Over `GF(2)`, let `A` have the oriented three-cycle

```text
v0 --a3--> v2 --a2--> v1 --a1--> v0
```

and a loop `b:v0->v0`.  In QPA's left-to-right path convention impose

```text
a3 a2 a1 = b^2,
a1 a3 a2 a1 = a2 a1 a3 a2 = a3 a2 a1 a3 = 0,
a1 a3 = a1 b a3.
```

This is Asashiba's `Lambda(3)`.  Exact calculation gives

```text
dim A = 18,
C(A) = [[4,2,2],[2,2,1],[2,1,2]],
det C(A) = 4.
```

The three projectives are injective.  Instead of asking QPA for a broad
length-bounded module census, the verifier starts at the three simples and
traverses irreducible morphisms.  It closes after exactly 45 stable
indecomposables.  Computed almost-split translation and the irreducible graph
give an explicit translation-quiver isomorphism with `Z D9/<tau^5>`.

## 3. The complete minimal mesh screen

Index the mesh by `9p+i`, with `p` modulo five.  Its determinant is `4`.
Jacobi's complementary-minor identity gives the complete singleton and pair
distributions:

```text
singletons:
  -4:10, 0:15, 1:10, 4:10;

pairs:
  -24:5, -16:15, -12:5, -9:10, -8:80, -5:10,
  -4:205, -3:40, -2:20, -1:80, 0:380, 1:80, 4:50, 8:10.
```

Claim 81 immediately excludes every negative minor whose magnitude is not
one from finite global dimension.  Thus the singletons, despite being the
first negative minors, cannot be counterexamples.  The complete minimal
viable target consists of the eighty determinant-`-1` pairs.  They form
eight `C5 x C2` mesh-symmetry orbits represented by

```text
[0,7], [0,16], [0,34], [1,7],
[1,25], [1,34], [1,43], [7,25].
```

## 4. Every determinant-minus-one pair recurs

For each of the eighty pairs `{X,Y}`, put

```text
N=A direct_sum X direct_sum Y,
Gamma=End_A(N)^op.
```

Direct Hom calculation checks `det C(Gamma)=-1`.  The verifier then computes
relative projective resolutions of the five simple `Gamma`-modules.  In
every case it finds an exact direct-summand recurrence

```text
K_e is a direct summand of K_l
```

for one simple.  Since relative syzygy is additive, iterating from this
inclusion prevents termination.  Hence `gldim Gamma=infinity` for all eighty
pairs.  The latest recurrence occurs by

```text
K_2 in 13 cases,
K_3 in 34 cases,
K_4 in 28 cases,
K_5 in 5 cases.
```

This direct eighty-pair computation avoids using stable symmetry to transport
the resolution conclusion; the eight orbits only summarize the mesh census.

The maintained verifier and summary are

- [`verify.py`](../../../experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py),
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md).

The ignored machine output is
`data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json`.

## 5. Strategic consequence

Moving from `D6` to `D9` greatly increases the supply of negative stable-mesh
atoms but does not break sign-growth at the first determinant-compatible
level.  This supports a family-level obstruction, but the present evidence is
deliberately narrower: it does not close selected triples or larger selected
sets.

The more promising next test is not to enumerate all 1,215 negative triples.
Finite relative dimension requires the selected objects to break every cycle
in the omitted-summand transition graph, which becomes more plausible only
for a large selected set.  In the factorization of Claim 82, that means
searching first for the smallest connected omitted set `J` with

```text
det M[J,J] = -1,
```

then computing its much smaller quotient and transition graph.  This targets
the categorical mechanism rather than repeating low-cardinality subsets.

## Canonical implications

- The nonstandard type `(D9,1/3,1)` host has dimension 18, three
  projective-injectives, 45 stable indecomposables, and stable mesh determinant
  four over `GF(2)`.
- Its eighty determinant-`-1` selected pairs are the complete minimal viable
  Cartan targets; every associated rank-five endomorphism algebra has infinite
  global dimension by a recurrence no later than `K_5`.
- The nonstandard RFS route remains open only beyond these minimal atoms; the
  next efficient screen is by small connected omitted quotients, not by all
  selected triples.
