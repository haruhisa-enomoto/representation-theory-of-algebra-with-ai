# Self-orthogonal modules under a flat Artinian algebra deformation

Date: 2026-09-09T01:24:29+09:00
Agent: /root/gsc_n2; extension to nonconstant flat algebras proposed by
/root and independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited by /root.

All algebras and modules are finite-dimensional over a field k; modules
are right modules. Let R be a commutative local k-algebra with radical
J and R/J=k. Let B be an R-algebra, finite free over R, with the image
of R central in B. Set A=B/BJ. No splitting A→B is assumed.
Write |X| for the number of isomorphism types of indecomposable direct
summands of X, and |A| for the number of simple A-module types.

## 1. Comparison for an R-free module

Suppose X is a B-module free over R, and set S=X/XJ. A projective
B-resolution P of X restricts to an R-projective resolution. Starting
with X_R, each short exact piece splits over R, so every syzygy is
R-projective. Consequently P/PJ is an exact projective A-resolution
of S. This works for infinite resolutions as well as finite ones.

Since S is annihilated by BJ, there are cochain identifications

```text
Hom_B(P,S) = Hom_A(P/PJ,S),
Ext_B^n(X,S) ≅ Ext_A^n(S,S)                 (n≥0).           (1)
```

Multiplication gives natural B-module isomorphisms

```text
S⊗_k(J^i/J^(i+1)) → XJ^i/XJ^(i+1),
[x]⊗[u] ↦ [xu].                                           (2)
```

They are isomorphisms because X_R is free. Centrality makes them
B-linear, and BJ annihilates each layer; hence every layer is a
finite direct sum of copies of S. In particular XJ is filtered by S.

Projective dimensions also agree, including infinity:

```text
pd_B X = pd_A S.                                           (3)
```

Indeed BJ is nilpotent, so rad(B)/BJ=rad(A). A minimal projective
B-resolution therefore reduces to a minimal projective A-resolution.
No nonzero projective term becomes zero after reduction, by Nakayama.
Its exactness is the R-splitting just proved.

## 2. Finite-pd self-orthogonal modules descend

**Theorem.** If pd_B X<∞ and Ext_B^n(X,X)=0 for every n>0, then S is
self-orthogonal over A, pd_A S=pd_B X, and reduction induces a
surjection

```text
End_B(X) → End_A(S)
```

with nilpotent kernel. In particular |X|=|S|.

**Proof.** First X_R has finite projective dimension, by restricting
a finite B-projective resolution. Every finite-pd module over an
Artinian commutative local ring is free: a positive-length minimal
finite free resolution would end with an injective matrix whose
entries lie in J, but multiplication of a last basis vector by a
nonzero socle element would give a nonzero kernel vector. Thus
Section 1 applies and pd_A S is finite.

If S has positive self-Ext, choose its highest nonzero degree d>0.
By (1), Ext_B^(d+1)(X,S)=0, and by (2) the same vanishing holds with
target XJ. The long exact sequence of 0→XJ→X→S→0 gives a surjection

```text
Ext_B^d(X,X) → Ext_B^d(X,S) ≅ Ext_A^d(S,S).
```

The source is zero and the target is nonzero, a contradiction.
Therefore S is self-orthogonal.

By (1), (2), and devissage, Ext_B^1(X,XJ)=0. Applying Hom_B(X,−)
to the same short exact sequence gives the claimed endomorphism
surjection, since Hom_B(X,S)=End_A(S). A map in its kernel has image
in XJ. A product of ℓ such maps has image in XJ^ℓ, so the kernel is
nilpotent. A finite-dimensional algebra and a quotient by a nilpotent
ideal have the same simple-module types. Applying this to the two
endomorphism rings gives |X|=|S|; this is the basic summand count,
not the total multiplicity of indecomposables. Equation (3) proves
the assertion about projective dimensions. QED.

Also |B|=|A|, because BJ is nilpotent. Thus if finite-pd Boundedness
holds for A, then it holds for B. This is a forward implication for
an arbitrary flat deformation. No converse existence or uniqueness
of lifts is needed or asserted. In particular, no expression S⊗R
as a B-module is being used when B is nonconstant.

For the constant algebra B=A⊗R, the stronger inverse correspondence
holds, even for noncommutative local R with residue k: see
[the separate coefficient-algebra proof](2026-09-09-012429-noncommutative-local-coefficients-and-self-orthogonality.md),
Section 1. Its A-linear splitting is unavailable in the present
nonconstant setting.

## 3. Square-zero bases without a finite-pd hypothesis

Now assume only that X_R is free and X is self-orthogonal over B.
Put E^n=Ext_A^n(S,S). The long exact sequence and (1) give

```text
E^n ≅ Ext_B^(n+1)(X,XJ)                    (n≥1).           (4)
```

The range n≥1 is essential: degree zero also contains endomorphisms
of X. For general nilpotent J, (2) and (4) imply

```text
E^(n+1)=0  ⇒  E^n=0                       (n≥1).           (5)
```

If J²=0 and d=dim_k J, (2) identifies XJ with S^d, so

```text
E^n ≅ (E^(n+1))^d                        (n≥1).           (6)
```

If d≥2, finiteness of each Ext dimension forces every E^n to vanish:
dim E^n=d^N dim E^(n+N) for every N, so the fixed nonnegative integer
dim E^n is divisible by arbitrarily large powers of d. Thus S is
self-orthogonal. The endomorphism-surjection and nilpotent-kernel
argument of Section 2 applies without finite pd whenever S is
self-orthogonal. It follows that |X|=|S| in this square-zero case.

Consequently, for d≥2, a central flat deformation over R cannot create
an R-free Boundedness witness if A satisfies full Boundedness. The
R-freeness restriction has not been removed. Equation (3) continues
to hold, but allows both projective dimensions to be infinite.

If d=1, (6) states only that all positive self-Ext groups of S have
the same finite dimension: either all vanish or all are nonzero.
It does not imply periodicity of S. For constant dual numbers a
different rigidity argument eliminates the nonzero branch and also
removes R-freeness; see
[the dual-number theorem](2026-09-09-012429-rigid-modules-over-dual-number-extensions.md).
No such conclusion for a nonconstant deformation is asserted here.

## 4. Audit and boundary

The resolution reduction uses actual R-freeness, not a formal
base-change assertion. The endomorphism argument counts basic types
through a nilpotent quotient and does not assume an A-action on X.
The independent proof audit was supplied by
/root/gsc_n2/tau_orbit_transport_audit and checked by /root.
No bounded Ext calculation or candidate counterexample is involved.

## Canonical implications

Claim 90 records the finite-pd descent and the square-zero-base result
with its explicit R-freeness hypothesis. These rule out the respective
flat-deformation constructions of a Boundedness witness from an algebra
already satisfying the applicable Boundedness assertion. They do not
resolve Boundedness or provide the missing Gorenstein-symmetry kernel.
