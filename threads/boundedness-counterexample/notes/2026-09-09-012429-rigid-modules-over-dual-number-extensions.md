# Every rigid module over constant dual numbers descends

Date: 2026-09-09T01:24:29+09:00
Agent: /root/gsc_n2; independent audits by /root,
/root/gsc_n2/tau_orbit_transport_audit, and /root/boundedness_construction
Status: proved/agent; independently audited. No novelty assertion.

Let A be a finite-dimensional algebra over an arbitrary field k, put
R=k[t]/(t²), and set B=A⊗_kR. All modules are finite right modules.
A module is rigid when its first self-Ext vanishes, and self-orthogonal
when every positive self-Ext vanishes.

**Theorem.** Extension S↦S⊗R and reduction X↦X/Xt give inverse
bijections on isomorphism classes of rigid modules over A and B.
They also give inverse bijections on self-orthogonal modules. They
preserve projective dimension, including infinity, and the number
of isomorphism types of indecomposable direct summands.

In particular every rigid B-module is R-free. Neither finite
projective dimension nor initial R-freeness is assumed.

## 1. The sign twist of a rigid module

Let σ be the B-automorphism fixing A and sending t to −t. For a
B-module X, write X^σ for the same vector space with right action
x*b=xσ(b). Thus the t-action on X^σ is the negative of the original
t-action.

First suppose k is algebraically closed. The multiplicative group
G_m acts on the affine scheme of B-module structures on the vector
space underlying X, through the algebra automorphisms t↦λt fixing A.
This action commutes with change of basis.

We recall why rigidity makes the orbit of X open and gives a unique
irreducible component through X. The quotient of the tangent space
of the module scheme by the tangent space of the change-of-basis
orbit identifies with Ext_B^1(X,X): a tangent vector is a first-order
deformation, and infinitesimal basis changes give the split classes.
The stabilizer End_B(X)^× is an open subset of the vector space
End_B(X), hence smooth. Thus if Ext_B^1(X,X)=0, tangent dimension
equals orbit dimension. Local dimension lies between these two
equal numbers, so X is a smooth point, with a unique component.
The locally closed orbit has full dimension there and is open in
that component.

A connected algebraic group preserves each irreducible component
of an affine scheme: the closure of the image of G_m×C is an
irreducible subset containing C, so maximality of the component C
forces that closure to be C. Every scaling twist of X is rigid,
lies in this same component, and has an open change-of-basis orbit
in it. Two nonempty open subsets of an irreducible component meet.
Therefore all these twists are isomorphic, and in particular

```text
X^σ ≅ X.                                                  (1)
```

For arbitrary k, extend scalars to an algebraic closure k̄. Finite
projective resolutions in each degree and flatness of a field
extension give the usual Ext comparison. If X is rigid, so is X⊗k̄,
and (1) holds after this extension. It follows that

```text
Ext_B^1(X,X^σ)⊗_k k̄
  ≅ Ext_(B⊗k̄)^1(X⊗k̄,X^σ⊗k̄)=0.
```

Faithfulness gives Ext_B^1(X,X^σ)=0 over k. This argument does not
require descent of an isomorphism from k̄. In characteristic two,
σ is already the identity, and this vanishing follows directly
from rigidity over any field.

## 2. The relative extension splits

Write V=Res_A X and let T:V→V be right multiplication by t. Then T
is A-linear and T²=0. Identify V⊗R with V⊕V by v+wt↔(v,w). Its
t-action is (v,w)t=(0,v), while the counit is

```text
ε:V⊗R→X,       ε(v,w)=v+T(w).
```

Its kernel is the image of

```text
i:X^σ→V⊗R,     i(x)=(-T(x),x).
```

Indeed εi=0; every kernel vector has this form; and
i(x)t=(0,−T(x))=i(−T(x)), so i intertwines the t-actions.
All maps are A-linear. This proves the B-exact sequence

```text
0 → X^σ → V⊗R → X → 0.                                   (2)
```

If X is rigid, Section 1 gives Ext_B^1(X,X^σ)=0, so (2) splits.
Thus X is a direct summand of the induced module V⊗R.

Every such direct summand is induced. To see this without any
choice of lifted idempotents, decompose V into A-indecomposables.
For each indecomposable U,

```text
End_B(U⊗R) ≅ End_A(U)⊗R.                                  (3)
```

The right-hand side has nilpotent ideal End_A(U)⊗(t), with local
quotient End_A(U); hence it is local. Thus U⊗R is indecomposable.
Reduction modulo t distinguishes the extended isomorphism types.
Krull–Schmidt now shows that every summand of V⊗R is S⊗R for some
summand S of V. Therefore X≅S⊗R, and reduction recovers S uniquely.

## 3. Ext, projective dimension, and counts

For arbitrary finite A-modules S,T, tensoring an A-projective
resolution with R and taking Hom gives

```text
Ext_B^n(S⊗R,T⊗R) ≅ Ext_A^n(S,T)⊗R          (n≥0).          (4)
```

This is a tensor formula: dimensions double, and the groups are
not being identified with the original Ext groups. It proves both
directions of the rigidity and self-orthogonality statements.

Extension preserves an upper bound on projective dimension. In the
other direction an R-free B-module has an R-split projective
resolution, which reduces to an A-projective resolution. Equivalently,
a minimal A-resolution tensors to a minimal B-resolution. Hence
pd_B(S⊗R)=pd_A S, including infinity; projectivity is equivalent.

Equation (3) and reduction preserve the basic indecomposable types.
The nilpotent ideal Bt has quotient A, so |B|=|A| as well.

## 4. Fixed-algebra conjecture consequences

The full Boundedness assertion is equivalent for A and B:

```text
BC(A) ⇔ BC(A⊗k[t]/(t²)).                                  (5)
```

Indeed all self-orthogonal modules correspond, and both basic
summand counts and the number of simple modules are unchanged.

The fixed-algebra Auslander–Reiten assertion is also equivalent:

```text
ARC(A) ⇔ ARC(A⊗k[t]/(t²)).                                (6)
```

Here ARC(A) means that every M with
Ext_A^n(M,M⊕A)=0 for all n>0 is projective. An ARC candidate over B
is self-orthogonal and therefore equals S⊗R. Formula (4), with
T=S and T=A, gives

```text
Ext_B^n(S⊗R,(S⊕A)⊗R)
  ≅ Ext_A^n(S,S⊕A)⊗R.
```

Projectivity is equivalent by Section 3. Conversely every candidate
over A extends. This proves (6).

If A is self-injective, so is A⊗R: R is symmetric Frobenius and
D(A⊗R)≅D(A)⊗R is projective on each required side. Since Ext_A^n(M,A)
then vanishes for n>0, (6) is exactly the corresponding equivalence
for Tachikawa II, the assertion that every self-orthogonal module
over the self-injective algebra is projective.

These are invariance statements for a constant thickening, not
proofs of any of the unrestricted classical conjectures. The
argument uses the scaling automorphisms and the explicit relative
extension (2); neither has been asserted for a nonconstant algebra
deformation or for an arbitrary local coefficient algebra.

## Canonical implications

Claim 89 records the all-field rigidity correspondence and its full
Boundedness, Auslander–Reiten and self-injective Tachikawa II equivalences.
It removes both the finite-pd and R-freeness hypotheses for this constant
dual-number construction. The general classical targets remain open.
