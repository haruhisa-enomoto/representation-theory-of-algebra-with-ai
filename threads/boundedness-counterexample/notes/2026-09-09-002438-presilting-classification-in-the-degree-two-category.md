# Presilting objects in the formal complete off-diagonal degree-two category

Date: 2026-09-09T00:24:38+09:00
Agent: /root/gsc_n2, with independent proofs and audits by /root and
/root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited. No novelty claim.

## Statement

Let k be a field, let m≥1, and let E be the formal dg algebra with

```text
E⁰=k^m,       dim_k e_i E² e_j=1 for i≠j,
e_i E² e_i=0,       Eⁿ=0 for n∉{0,2},
d_E=0,       (E²)²=0.
```

Put P_i=e_iE, regarded as finite right dg modules. Every nonzero
presilting object of perf(E) is isomorphic to

```text
P_i[s]^r
```

for one vertex i, one integer s and one positive integer r. Consequently
every basic presilting object has exactly one indecomposable summand.
For m≥2, perf(E) has no silting object.

Here presilting means Hom(P,P[n])=0 for every integer n>0. The result
classifies arbitrary perfect objects, including all finite cones and
retracts; it is not a calculation restricted to shifted stalk sums.

## 1. Finite minimal models, including retracts

Let J=E², so J²=0. A finite twisted complex is a dg module whose
underlying graded module is a finite direct sum of shifted P_i. Scalar
invertible differential entries can be canceled in contractible pairs,
by ordinary dg Gaussian elimination. This strictly decreases the number
of generator summands. After finitely many cancellations the differential
has all entries in J. Call this a minimal model.

Every perfect object is a retract of a finite twisted complex. We check
explicitly that such a retract also has a finite minimal model. For a
minimal X, every degree-zero null-homotopy d_Xh+hd_X has arrow-valued
entries. The ideal B⁰End(X) of boundaries in Z⁰End(X) therefore has
square zero. Idempotents lift across a square-zero ideal, so an idempotent
of H⁰End(X) lifts to a strict closed idempotent f of End(X).

One can see its image concretely. Write f=e+r, with e the scalar part
and r arrow-valued. Since J²=0 and d_X is arrow-valued, we have

```text
e²=e,       [d_X,e]=0,       er+re=r,       ere=0.
```

The degree-zero element x=re−er is closed and satisfies x²=0. Direct
multiplication gives

```text
(1+x)e(1−x)=f.
```

Thus f is conjugate by a chain automorphism to the scalar idempotent e.
The image of e is a finite direct sum of shifted P_i with a radical
differential, since scalar idempotents simply split the finite coefficient
spaces at each vertex and shift. This proves the assertion for all
retracts without an infinite or unbounded projective replacement.

For completeness, idempotent lifting above is elementary: if z is any
closed lift and t=z²−z lies in a square-zero ideal, then
z+(1−2z)t is a strict idempotent with the same image in the quotient.
This formula works in every characteristic.

The category perf(E) is Hom-finite and idempotent complete, hence
Krull–Schmidt. It suffices to classify its indecomposable presilting
objects using the finite minimal models just obtained.

## 2. The Hom complex and the shift convention

Write a finite minimal model as

```text
X=⊕_(i,s) P_i[s]⊗_k V_(i,s),
```

where only finitely many finite-dimensional V_(i,s) are nonzero. We use

```text
Homⁿ(P_i[s],P_j[t])=Hom^(n+t−s)(P_i,P_j).
```

Thus a degree-one differential entry is an arrow from a coefficient
space at shift s to a different vertex at shift s+1. Its square is
automatically zero because J²=0. The reversal of arrow notation for
right representable modules is immaterial: the degree-two Hom space is
one-dimensional for every ordered pair of distinct vertices.

The degree-n endomorphism space splits into scalar and radical parts,

```text
Cⁿ=⊕_(i,s) Hom_k(V_(i,s),V_(i,s−n)),
Rⁿ=⊕_(i≠j,s) Hom_k(V_(i,s),V_(j,s+2−n)).
```

The Hom differential is d(u)=d_Xu−(−1)^n u d_X. It is zero on Rⁿ and
maps Cⁿ into R^(n+1). In particular, all radical maps are cocycles and
their only possible boundaries come from scalar maps one degree earlier.

## 3. The two extreme-degree obstructions

Let X be indecomposable, and suppose its minimum and maximum occupied
shifts are a≤b. Put w=b−a.

First consider degree w+2. Its radical cochains are precisely the maps
from shift b to shift a between distinct vertices. There are no scalar
cochains in degree w+1, so every such radical map survives in
Hom(X,X[w+2]). Presilting therefore forces both extreme shifts to be
supported on one and the same vertex v. Indeed, if either extreme had
another vertex, a distinct-vertex pair across the extremes would exist.

When w=0 this already says X is a sum of copies of P_v[a], with zero
differential. Indecomposability makes it one copy.

Suppose w>0. If w=1, both occupied shifts have only vertex v, so no
radical differential is possible; X is decomposable. Hence a non-stalk
indecomposable surviving the first obstruction must have w≥2.

Use the notation

```text
B=V_(v,a),             T=V_(v,b),
A=⊕_(j≠v) V_(j,a+1),  C=⊕_(j≠v) V_(j,b−1).
```

Let p:B→A be the bottom differential and r:C→T the top differential,
written as ordinary matrices of coefficient spaces. Both are nonzero.
If p=0, the entire bottom stalk is a direct summand; if r=0, the entire
top stalk is a direct summand. Either contradicts indecomposability and
w>0.

In degree w+1, the radical cochains are exactly

```text
R^(w+1)=Hom_k(T,A) ⊕ Hom_k(C,B).
```

The only possible boundaries come from
C^w=Hom_k(T,B). With ε=(−1)^(w+1), the boundary map is

```text
f ↦ (p f, ε f r).
```

Every boundary pair (g,h) satisfies

```text
g r − ε p h = 0.
```

This is a nontrivial linear condition on R^(w+1). For example, since
r≠0 and A≠0, choose g:T→A with gr≠0 and take h=0. Thus the map

```text
Hom(T,A)⊕Hom(C,B) → Hom(C,A),
(g,h) ↦ g r−ε p h
```

is nonzero and annihilates every boundary. It induces a nonzero quotient
of Hom(X,X[w+1]). Since w+1>0, X is not presilting.

Therefore every indecomposable presilting object is a shifted P_i.

## 4. Combining summands and excluding silting

Let P_i[s] and P_j[t] be two stalk summands of a presilting object.
If i≠j, their cross-Hom groups occur in degrees

```text
2+s−t      and      2+t−s.
```

Their sum is four, so at least one is positive. Thus distinct vertices
cannot occur together. If i=j but s≠t, the identity gives a cross-Hom in
the positive degree |s−t|. Hence all summands have one common vertex and
one common shift, proving the statement.

Finally, thick(P_i) contains only finite sums of shifts of P_i, because
its graded endomorphism algebra is k concentrated in degree zero. It
does not contain P_j for j≠i. No classified presilting object can
generate perf(E) when m≥2, so no silting object exists.

## 5. Relation to the existing highest-Hom theorem and the module host

Boundedness claim 65 assumes nonzero top-degree Hom for every ordered
pair, including each diagonal pair. It therefore does not apply here:
Hom(P_i,P_i[2])=0 and P_i itself is presilting. The first part of the
present argument is the same extremal-degree idea, while the second
part checks the surviving boundary relation one degree lower when both
ends have the same vertex. The square-zero formal model is used for
that additional calculation.

Suppose an algebraic enhanced category contains objects X₁,...,X_m with
exact graded Hom profile

```text
Hom(X_i,X_j)=k if i=j and 0 otherwise,
Hom(X_i,X_j[2])=k if i≠j and 0 otherwise,
all other graded Hom groups zero.
```

Over the split semisimple degree-zero algebra k^m, take a relative strictly
unital minimal A∞ model. Every normalized higher operation has only
degree-two inputs, so an operation of arity r≥3 would have output degree
2r+2−r=r+2≥5, where the graded algebra vanishes. All higher products
vanish. Thus the model is formal, and enhanced Morita theory identifies
thick(X₁,...,X_m) with perf(E), sending the vertex projectives to the X_i.
Every presilting object in this thick category is consequently a sum of
copies of one shift of one X_i.

For the quantum-exterior triangular host, the [exact Ext-profile proof](2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md) establishes these hypotheses. Arbitrary finite cones and retracts of the
chosen X_i cannot produce an oversized self-orthogonal collection.
This statement does not use finite projective dimension: the proposed
X_i have infinite projective dimension, and the host has infinite global
dimension. No automatic passage from an arbitrary object of D^b(mod Γ)
to the campaign's finite-projective-dimension reduction is asserted.

## Canonical implications

Claim 82 classifies all perfect presilting objects of E. Claim 83
applies it to the entire thick subcategory of the explicit pencil family.
The classical Boundedness goal remains unresolved.
