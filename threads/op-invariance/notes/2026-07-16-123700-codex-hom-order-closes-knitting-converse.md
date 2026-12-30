Date: 2026-07-16T12:37:00+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-pivots
Related strands: mesh-ladders, auslander-coordinate-defects

# Hom order closes the Hom--Schur knitting converse

## Outcome

For a basic representation-directed algebra over an algebraically closed
field, the numerical Hom--Schur conditions of claims 92--93 are sufficient,
not merely necessary:

```text
E is quotient-closed
iff det H_EE=+/-1,  H_EE^(-1)H_(E,D)>=0,
    and H/H_EE>=0,

E is submodule-closed
iff det H_EE=+/-1,  H_(D,E)H_EE^(-1)>=0,
    and H/H_EE>=0,
```

where `D=(ind A)-E`, inequalities are entrywise, and `H/H_EE` is the
Schur complement.  The previously proved forward implications are recalled
in `2026-07-16-114010-codex-hom-schur-necessary-conditions-and-mesh-pivot-gap-audit.md`.

The converse is not proved by constructing the conjectural approximation
map mesh by mesh.  Instead, a hypothetical nonzero approximation defect
produces a module `T in add E` which has the same dimension vector as an
indecomposable `Y notin E` and lies below `Y` in Hom order.  Zwara's theorem
turns this into a geometric degeneration `T <=_deg Y`.  Directedness makes
`Y` Schur, and orbit dimensions then force `T isomorphic to Y`, a
contradiction.

This closes the knitting gate.  It does not prove OP: the remaining
principal-pivot reciprocity is still target-strength.

## 1. Matrix setup and the old-wall gap

Let `Omega=ind(mod A)`, order it with `E` first and `D=Omega-E` second,
and write

```text
H_(X,Y)=dim_k Hom_A(X,Y),

H = [ A  B ],       U=A^(-1)B,
    [ C  F ]        S=F-C A^(-1)B.                    (1.1)
```

For a representation-directed algebra, `Phi=H^(-1)` is the ambient AR
Euler mesh matrix.  Block inversion gives

```text
Phi_DD=S^(-1),                 U=-Phi_ED S.            (1.2)
```

Let `alpha` be the indicator of the indecomposable projectives.  The
ambient principal-cone criterion, proved in
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md`, says

```text
E is quotient-closed  iff  alpha_D^T S>0 entrywise.    (1.3)
```

Here nonsingularity is automatic from (1.1)--(1.2).  Thus the numerical
converse reduces exactly to proving that `U>=0`, `S>=0`, and
`det A=+/-1` force the strict old-projective-wall condition (1.3).

## 2. A wall-invisible column gives a Hom-order degeneration

Fix `Y in D`.  Put

```text
u=U e_Y in N^E,       s=S e_Y in N^D,
T=direct_sum_(X in E) X^(u_X).                         (2.1)
```

The vectors are integral: `det A=+/-1`, while `B,C,F` are integral.
Multiplying (1.1) by `(-u,e_Y)^T` gives

```text
H (-u,e_Y)^T=(0,s)^T.                                 (2.2)
```

Consequently, for every indecomposable `X`,

```text
dim Hom_A(X,T) <= dim Hom_A(X,Y).                      (2.3)
```

Suppose that this column misses the old projective wall:

```text
alpha_D^T s=0.                                         (2.4)
```

Since `s>=0`, its coordinate at every projective in `D` is zero.  The
top block of (2.2) is already zero, so (2.2) is zero at every
indecomposable projective `P`, whether `P` lies in `E` or `D`.  Hence

```text
dim Hom_A(P,T)=dim Hom_A(P,Y)                           (2.5)
```

for every indecomposable projective `P`.  For a basic algebra these are
the vertex-dimension coordinates, so `T` and `Y` have the same dimension
vector, equivalently the same class in `K_0(A)`.

Now use Grzegorz Zwara, *Degenerations for modules over
representation-finite algebras*, Proc. Amer. Math. Soc. 127 (1999),
1313--1322.  The permanent extraction of the Benson copy is
`references/derived/text/zwara-degenerations-representation-finite.txt`.
The paper defines Hom order and states Hom order equals degeneration order
at lines 50--70.  More precisely for the handedness in (2.3), lines
109--119 prove that, for modules with the same `K_0` class, the outgoing
Hom inequalities are equivalent to the incoming inequalities

```text
dim Hom_A(X,T) <= dim Hom_A(X,Y)  for every X.          (2.6)
```

The source uses left modules; applying it to `A^op` gives the stated
right-module convention.  Thus (2.3)--(2.5) imply

```text
T <=_deg Y,                                             (2.7)
```

meaning that the orbit of `Y` lies in the closure of the orbit of `T`.

## 3. The orbit-dimension contradiction

An indecomposable module over a representation-directed algebra has no
nonzero radical endomorphism: such an endomorphism factors through a path
of irreducible maps and would give an oriented cycle in the AR quiver.
Its endomorphism ring is therefore a finite-dimensional division algebra;
over the algebraically closed base field,

```text
dim_k End_A(Y)=1.                                       (3.1)
```

Orbit dimensions are

```text
dim O(M)=dim GL(d)-dim_k End_A(M).                      (3.2)
```

Degeneration (2.7) gives

```text
dim End_A(T) <= dim End_A(Y)=1.                         (3.3)
```

The module `T` is nonzero by (2.5), hence its identity gives the reverse
inequality.  Equality holds in (3.3), so `O(T)` and `O(Y)` have equal
dimension.  A proper orbit in the boundary of an orbit closure has
strictly smaller dimension.  Therefore (2.7) forces

```text
T isomorphic to Y.                                     (3.4)
```

But `T in add E`, while `Y` represents an isomorphism class in the
disjoint complement `D`.  This contradiction rules out (2.4).  It holds
for every column, so `alpha_D^T S>0`; (1.3) proves that `E` is
quotient-closed.

## 4. Dual shore

If instead

```text
V=C A^(-1)>=0,       S>=0,       det A=+/-1,            (4.1)
```

then for `X in D`, the row identity

```text
(-e_X^T V,e_X^T)H=(0,e_X^T S)                           (4.2)
```

constructs `T in add E` with

```text
dim Hom_A(T,Z) <= dim Hom_A(X,Z)                        (4.3)
```

for all `Z`.  If the row in (4.2) missed every old injective, equality
on all indecomposable injectives would give the same dimension vector.
Zwara's outgoing Hom-order theorem would again give `T <=_deg X`, and
the same Schur/orbit argument would force `T isomorphic to X`, impossible.
Thus

```text
S beta_D>0,                                             (4.4)
```

where `beta` indicates the indecomposable injectives.  The dual ambient
principal-cone criterion proves that `E` is submodule-closed.

## 5. Scope and consequence

The proof is independent of the number of indecomposables.  It uses only:

1. the AR mesh identity `Phi=H^(-1)`;
2. the already proved ambient old-wall criterion;
3. representation-finiteness for Zwara's Hom-order theorem; and
4. directedness plus algebraic closedness to make indecomposables Schur.

Therefore the computational knitting evidence in
`2026-07-16-114425-claude-hom-matrix-criterion-verified-battery.md` is
superseded by a proof on the campaign's full scope.  Synthetic valid mesh
matrices need not satisfy the conclusion because their nonnegative columns
need not be Hom-difference vectors of actual modules; the degeneration
argument identifies exactly where module-category realizability enters.

## Proposed ledger changes

1. Promote the Hom--Schur numerical characterization on both shores from
   forward `proved/agent` plus computational converse to a full
   `proved/agent` equivalence, citing this note and Zwara's exact local
   extraction.
2. Mark the knitting gate in O14/claims 92--93 closed.  Keep mesh
   principal-pivot reciprocity open and leading: after this theorem it is
   exactly equivalent to OP on the representation-directed scope.
3. Record the reusable wall-separation lemma: a nonnegative Hom-difference
   with zero projective (dually injective) boundary and Schur indecomposable
   target contradicts Hom-order degeneration.
