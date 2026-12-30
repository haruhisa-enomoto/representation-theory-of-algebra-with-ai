# Automorphism descent and matrix-unit transport

Date: 2026-08-26T13:49:36+09:00
Agent: codex
Status: open at the stated scope; the formal transports are conditional

## Audit correction

The automorphism descent and matrix-unit arguments are formal only after the
normalization and form classification have been established.  Those inputs
failed audit, so this note is not evidence for the stated global result.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

For a basic connected representation-finite ray category `P` in
characteristic two, the relative forms are the categories `P_Y`,
`Y⊆R(P)`, and the unmarked isomorphism classes are

```text
Aut(P) \ 𝒫(R(P)).                                        (1.1)
```

For an arbitrary finite-dimensional representation-finite algebra over the
algebraically closed field, pass to its basic algebra and then amplify the
normed ray basis by matrix units.  This gives an explicit normed
multiplicative basis compatible with every radical power.  Morita classes
have the same form classification as the basic algebra.  With a fixed block
multiplicity vector, ordinary algebra isomorphism classes are the orbits of
the stabilizer of that vector.

## 1. Every ray automorphism lifts

Let `φ∈Aut(P)`.  Criticality is the intrinsic ray condition `δrβ≠0`, so `φ`
permutes `R(P)`.  Extend `φ` linearly on the nonzero ray basis.  The
partial-stem formula of Claim 21 is intrinsic:

```text
pq≠0,
pq=0 and p r_x q≠0,
```

and the choice whether `x` lies in the marked subset.  Consequently the
linear extension is an isomorphism

```text
kφ:P_Y → P_{φ(Y)}.                                      (2.1)
```

No scalar choice occurs because both tables are normed.

## 2. Unmarked isomorphisms are exactly automorphism orbits

Let `F:P_Y→P_Z` be an arbitrary category isomorphism.  Rayification gives an
automorphism `φ=ray(F)` of `P`.  Compose `F` on the target with the inverse
linear lift of `φ`.  The resulting isomorphism

```text
P_Y → P_{φ⁻¹(Z)}                                        (3.1)
```

induces the identity on `P`.  Relative uniqueness in Claim 21, equivalently
the detector coordinates of Claim 20, gives

```text
Y=φ⁻¹(Z),             so             Z=φ(Y).             (3.2)
```

Conversely, (2.1) supplies an isomorphism whenever (3.2) holds.  This proves
(1.1).  When `2≠0`, `R(P)` is empty and the same argument gives the single
standard form.

## 3. The explicit nonbasic block algebra

Let `B` be the basic algebra in the Morita class and choose primitive
idempotents `(e_i)`.  Every algebra in the class is

```text
A ≅ End_B(⊕_i (e_iB)^{n_i})ᵒᵖ                         (4.1)
```

for positive integers `n_i`, after deleting zero summands.  Its `(j,i)`
block is the matrix space

```text
M_{n_j×n_i}(e_jBe_i).                                  (4.2)
```

Let `𝔅_{ji}` be the normed multiplicative basis of `e_jBe_i` supplied by
Claims 19 and 21.  For `b∈𝔅_{ji}` and matrix positions `a,c`, write

```text
E^{ji}_{ac}(b)                                          (4.3)
```

for the matrix with entry `b` in position `(a,c)` and zero elsewhere.  The
union of all elements (4.3) is a basis of `A`, and

```text
E^{kj}_{ab}(p) E^{ji}_{cd}(q)
  = 0                         if b≠c,
  = E^{ki}_{ad}(pq)           if b=c.                   (4.4)
```

Since `pq` is zero or one basis element, (4.4) is a normed multiplicative
table.  The diagonal elements `E^{ii}_{aa}(e_i)` are its primitive
idempotents, and their sums are the block identities.

## 4. Radical layers and Morita invariance

The categorical radical between indecomposable projectives of `B` is
`e_j rad(B)e_i`, and composition of `m` radical morphisms gives
`e_j rad^m(B)e_i`.  Repeating isomorphic projectives only adds matrix
positions.  Hence

```text
rad^m A
 = ⨁_{i,j} M_{n_j×n_i}(e_j rad^m(B)e_i).                (5.1)
```

The elements (4.3) with `b∈rad^m B` therefore form a basis of `rad^m A`.
Thus radical-layer compatibility transports exactly, not merely up to an
abstract Morita equivalence.

The basic algebra of (4.1) is recovered by one diagonal matrix unit from each
isomorphism class, so the ray category and the subset `Y` are Morita
invariants.  Therefore Morita-equivalence classes are classified by the
basic theory above.

For literal algebra isomorphism, the multiplicities are also visible: the
indecomposable projective corresponding to `i` occurs `n_i` times in the
regular module.  Thus a ray automorphism may identify two amplified forms
only when it transports the pair `(Y,(n_i))` to the other pair.  For one
fixed vector `n`, the acting group is

```text
Aut(P,n)={φ∈Aut(P): n_{φ(i)}=n_i for all i}.             (5.2)
```

This is the promised distinction between basic-form classification, Morita
classification, and nonbasic algebra isomorphism classification.

## Canonical implications

- The basic characteristic-two forms are exactly the `Aut(P)`-orbits of
  subsets of `R(P)`.
- Every nonbasic representation-finite algebra has an explicit normed
  multiplicative matrix-unit basis compatible with radical powers.
- The complete target remains only to assemble the theorem statement and
  audit the dependency closure independently.
