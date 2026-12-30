# Smooth positive A-infinity diagonal boundary

Date: 2026-07-24T07:20:32+09:00
Agent: codex; proof attack supplied by internal agent
`smooth_connective_ainfinity`, independently audited by internal agent
`audit_smooth_ainfinity`

## Outcome

Smoothness removes Claim 12's determinant-negative bare
`A_infinity` model, but the standard consequences of smoothness still do
not orient the Euler determinant.

For every split-basic finite-dimensional algebra `A` of finite global
dimension, its minimal Yoneda algebra

```text
E=Ext_A^*(S,S),       S=A/J=k^n,
```

is a proper, smooth, minimal, strictly unital positive `A_infinity`
algebra with `E^0=S`.  Its Euler matrix is

```text
X_E=C(A)^(-T)
```

under the campaign convention.  Its Koszul dual has finite-dimensional
cohomology concentrated in degree zero and recovers `A` up to the fixed
opposite-side convention.

Consequently the proposed theorem

```text
smooth proper positive E with E^0=k^n
  implies det X_E=+1                              (T)
```

would prove the Cartan determinant conjecture.  It is not a simpler
known theorem, and this attack neither proved `(T)` nor produced a smooth
determinant-negative countermodel.

The exact finite-cell consequence of smoothness is

```text
D^T=X_E^(-1),                                      (1)
```

where `D` is the signed cell matrix of a perfect diagonal resolution.
This gives unimodularity but no component orientation.  The scalar
one-object theorem, positive-DG hearts, top exterior powers, motive
duality, and higher-product scaling all stop at the same boundary.

## Exact Yoneda hypotheses

Let `A` be split basic over a field and of finite global dimension.  The
minimal model

```text
E=Ext_A^*(S,S)
```

satisfies

```text
E^p=0 for p<0,
E^0=S,
m_1=0.
```

It is finite dimensional because all simple Ext groups are finite and
vanish above the global dimension.  Every simple summand of `S` is
perfect, the simples generate `D^b(mod A)=per(A)`, and hence `S` is a
compact generator.  Derived Morita theory transports properness and
smoothness from `A` to `RHom_A(S,S)` and to `E`.

The distinguished augmentation has the stronger double-centralizer
property

```text
E! = RHom_E(S,S) ~= A
```

up to opposite algebra.  What is required here is that `H^*(E!)` be
finite dimensional and concentrated in degree zero.  A chosen chain-level
bar or cobar model of `E!` need not itself be finite dimensional.

For an arbitrary smooth proper positive `E`, smoothness makes the
augmentation module `S` perfect, so `RHom_E(S,S)` is proper.  It need not
have cohomology concentrated in degree zero.  That concentration is the
load-bearing extra condition in the ordinary-algebra problem.

## Claim 12 fails exactly at smoothness

Claim 12's determinant-negative formal table supports a finite minimal
positive `A_infinity` algebra with vanishing products on the reduced
part.  It is proper.  Its reduced cobar differential is zero, and the two
off-diagonal degree-one generators give arbitrarily long alternating
degree-zero words.  Hence

```text
dim H^0(RHom_E(S,S))=infinity.
```

If this `E` were smooth, its finite-dimensional augmentation module `S`
would be perfect.  Properness of `E` would then make the Hom complex
between the perfect objects `S` and `S` proper, contradicting the displayed
infinite-dimensional cohomology.  Thus Claim 12 is not smooth.

This is an actual exclusion of the current formal negative model.  It
does not prove that every smooth positive `E` has determinant `+1`.

## The diagonal cell identity

Let a finite perfect `E`-bimodule resolution of the diagonal have signed
cell-multiplicity matrix `D`.  Pairing its cells with the primitive
projectives on the two sides gives, in the campaign convention,

```text
X_E=X_E D^T X_E.                                    (2)
```

Since `X_E` is invertible, (2) is equivalent to (1).  This is the matrix
form of smooth diagonal duality.

At the purely additive level the Claim 12 matrices already satisfy it:

```text
X=[[-4,3],
   [ 3,-2]],

D=X^(-1)=[[2,3],
          [3,4]],

det X=det D=-1.
```

Thus even an entrywise nonnegative diagonal cell matrix, together with all
`K_0` identities from duality, permits the wrong component.  A proof must
use the actual diagonal differential or higher-composition coherence, not
only its cell counts.

The associated determinant functor produces an isomorphism of graded
lines, not a preferred nonzero element after cell lines are trivialized.
Cell order and orientation introduce the same sign issue.  Smoothness
gives dualizability, not an unshifted trivialization of the determinant
line.

## The one-object theorem does not iterate

Raedschelders--Stevenson prove:

> If a DG algebra is smooth and proper, has `H^0=k`, and is connective or
> coconnective, then it is quasi-isomorphic to `k`.

The exact source is

```text
references/items/arxiv/1903.02849v4/source/
proper-connective-dgas_-_journal_revision_2.tex,
lines 1561--1579.
```

After strictifying the relevant one-object positive minimal
`A_infinity` model, this gives the rank-one conclusion `X=[1]`.

It cannot be applied vertex by vertex.  The corner `e_i E e_i` remains
proper and positive with `H^0=k`, but need not be smooth.  If it were
smooth, the theorem would make it quasi-isomorphic to `k`.  Derived
elimination through the other vertices is a different operation and can
lose properness, smoothness, finite generation, or minimality.

Claim 28 independently gives the scalar first-return factor

```text
1-chi(W_i)=1/C_ii>0.
```

That factor moves the entire sign into the complementary principal block.
It is not an output of the one-object theorem.  Iterating scalar corners
therefore either loses the theorem's hypotheses or recovers only the
already tautological positive factors.

## Why top exterior power is circular

On Euler lattices, a top exterior operation would have the desired rank

```text
chi(wedge^n E)=det X_E.
```

The required ordinary one-object positive DG realization is precisely
what is missing.  When `n!` is invertible, the explicit symmetric-group
corner constructions have the following outcomes:

```text
ordinary invariant/sign corner     -> permanent,
super or parity-graded corner      -> determinant,
ordinary repeated-label quotient  -> determinant data erased.
```

The determinant survives only as the superdimension of a graded rank-one
object.  Its parity is the unknown sign.  Forgetting parity loses the
detector, while asserting that the object is `k` without an odd shift
assumes the desired orientation.  Forcing odd permutations to become
actual shifts would impose two-periodicity, incompatible with bounded Ext
for a nonzero object here.

Thus the one-object theorem cannot be applied after exteriorization
without first constructing the missing unshifted ordinary realization.

## Smooth stress models

Orlov's generalized Green DG algebras are finite dimensional, minimal,
smooth, proper, split, and have zero differential.  Elementary factors in
even and odd positive degrees realize the elementary matrices
`I+e_ij` and `I-e_ij`; their twisted products realize every matrix in
`SL_n(Z)`.  The local source is

```text
references/items/arxiv/2305.19799v2/source/arxiv-source.tex,
lines 1506--1516 and 1809--1871.
```

For example, with

```text
U=I+e_12,
L=I-e_21,
```

one has

```text
(U L U)^2=-I_2.
```

The corresponding six-factor positive DG algebra has Euler matrix
`-I_2`.  Therefore smooth positive DG hypotheses do not imply positive
definiteness, triangularity, positive entries, or an exceptional basis.
These examples have determinant `+1`, so they do not decide `(T)`.

Choosing the arrow degrees strictly negative gives a connective version
of the same `SL_n(Z)` stress family.  Raedschelders--Stevenson's
unit-motive theorem applies in that convention, showing that unit-type
motive data still allow every determinant-positive integral Euler matrix.
The motive theorem does not directly apply to an arbitrary positive
`E`, and in either convention it gives no orientation of the transition
automorphism.

Schnuerer's positive-DG heart similarly provides a finite-length
categorical package but no sign.  Its simple objects are the primitive
projective DG summands, not the augmentation simples.  The exact source is

```text
references/items/arxiv/0809.4782v2/source/arxiv-source.tex,
lines 641--795.
```

The transition between that heart and the augmentation-simple basis is
again the Cartan orientation problem.

## Higher-product scaling

Every minimal `A_infinity` structure has a one-parameter degeneration

```text
m_2^(t)=m_2,
m_n^(t)=t^(n-2)m_n       for n>=3.                  (3)
```

All terms in a Stasheff identity of fixed total arity acquire the same
power of `t`, so (3) remains an `A_infinity` structure.  For `t!=0`,
degree scaling

```text
x |-> t^(|x|) x
```

is a strict isomorphism to the original model.  At `t=0`, the higher
products vanish.

The Euler matrix is constant, but the formal special fiber can lose
smoothness and degree-zero Koszul-dual concentration.  This is the same
structural failure as a leading-term degeneration whose special fiber
acquires an infinite resolution cycle.  Smoothness is not closed under
this specialization, so the formal fiber cannot be used to apply Claim
7's determinant-one result.

## Exact remaining theorem

The broad assertion `(T)` remains open.  For the Cartan campaign one can
retain the sharper endpoint hypothesis

```text
H^*(RHom_E(S,S)) is finite dimensional and concentrated in degree zero.
```

A proof by this route must:

1. use the actual higher products or finite diagonal differential;
2. couple several vertices rather than iterate nonsmooth corners;
3. survive Orlov's full `SL_n(Z)` stress family;
4. fail on Claim 12 because its augmentation module is not perfect;
5. use degree-zero Koszul-dual concentration in the ordinary-algebra case;
   and
6. orient the determinant line without choosing cell order, mutation path,
   or a left/right motive inverse.

The unresolved datum is a homotopy-coherent orientation of the finite
diagonal/Koszul evaluation pairing whose decategorification trivializes
`det X_E`, rather than its square.

## Verification

The matrix conventions, nonsymmetric diagonal identity, Claim 12
smoothness obstruction, Orlov factorization, exterior parity, and
higher-product scaling were checked by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  smooth-connective-ainfinity/verify_boundaries.py
```

The script reports

```text
smooth-positive A-infinity boundary checks: OK
```

The one-object theorem and the cited DG constructions were checked at the
local TeX line ranges above.

## Canonical implications

- Add Claim 34.
- Claim 12 is excluded by smoothness, but finite diagonal cell counts and
  standard smooth/proper formalisms do not orient the sign.
- The scalar one-object theorem cannot be iterated through nonsmooth
  corners, and top exteriorization retains the determinant only as the
  unknown parity of a graded line.
- The viable smooth route is the unresolved multi-vertex orientation
  theorem using actual higher-composition coherence and, for ordinary
  algebras, degree-zero Koszul-dual concentration.
