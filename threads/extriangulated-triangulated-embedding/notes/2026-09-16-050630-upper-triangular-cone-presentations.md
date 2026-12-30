# Upper-triangular maps of cone presentations

Date: 2026-09-16 05:06:30 JST
Agent: Codex (`/root`)
Status: proved/agent for the additive construction and obstruction
formulas below. Its identification with actual visible cone maps is
open. No extriangulated enlargement is claimed.

## 1. Presentations using only old conflations

Fix an extriangulated category C. Consider data U consisting of an
old conflation with a specified splitting of its middle object:

```
W_U --j_U=(α_U,b_U)→ I_U⊕P_U --n_U=(a_U,β_U)→ D_U --κ_U⇢,
```

where I_U is E-injective and P_U is E-projective. Define

```
H_U=coker[C(-,I_U) --a_U→ C(-,D_U)],
L_U=coker[C(P_U,-) --b_U*→ C(W_U,-)],
λ_U([x],[y])=y_*x*κ_U.
```

These are paired functors without assuming that C is realizable.
The pairing is well-defined because a_U*κ_U=0 and b_U*κ_U=0.
Both follow by taking components in the Hom–E identities for the
displayed conflation.

When C has enough injectives and projectives, the
[pasted-conflation construction](2026-09-16-042528-paired-cone-profiles.md#3-a-paired-finite-piece-model)
supplies such a presentation for every proposed cone. In any actual
realization, its paired object is the profile of a cone Z_U with
compatible triangles and maps

```
I_U --a_U→ D_U --q_U→ Z_U --h_U→ I_U[1],
W_U --b_U→ P_U --g_U→ Z_U --r_U→ W_U[1],
r_U q_U=κ_U,       g_U=q_U β_U,       h_U=−α_U[1]r_U.  (1.1)
```

For these signs, obtain Z_U as the cone of b_U, map the displayed
conflation to that triangle by (id_{W_U},projection_{P_U},q_U),
and use its octahedron. The minus sign in h_U is the backward
rotation sign. No compatible choice on morphisms is assumed here.

Retain the presentation labels as objects. Distinct labels with
isomorphic paired profiles are not automatically identified.

## 2. Every paired map has old representatives

Write Pair(U,V) for the full group of paired-functor morphisms.
Yoneda and the two cokernel presentations show that each such map
has representatives

```
d:D_U→D_V,           w:W_U→W_V,
```

satisfying

```
d a_U=a_V i      for some i:I_U→I_V,
b_V w=p b_U     for some p:P_U→P_V,
d*κ_V=w_*κ_U.                                          (2.1)
```

The representatives are unique modulo

```
d ↦ d+a_V l,        l:D_U→I_V,
w ↦ w+z b_U,        z:P_U→W_V.                         (2.2)
```

Indeed, the H-map is determined by its value at the class of
id_{D_U}; the L-map is determined by its value at the class of
id_{W_V}. The first two equations in (2.1) say that these maps
descend through the cokernels. Evaluating the pairing identity on
those two generators gives precisely the third equation. Conversely
that equation implies the full pairing identity by naturality.

The third equation in (2.1) is a morphism of extensions, so the
realization axiom supplies a middle map

```
m:I_U⊕P_U→I_V⊕P_V,
m j_U=j_V w,          n_V m=d n_U.                     (2.3)
```

Such a middle map need not preserve the specified summand I_U.

## 3. An intrinsic additive candidate

Call (w,m,d) upper triangular when it satisfies (2.3) and

```
π_{P_V} m ι_{I_U}=0.
```

These maps form an additive category of presentations: their sums
and composites are upper triangular, and they remain morphisms of
the displayed extensions. Their image in the paired-functor category
therefore gives an intrinsic additive subcategory B_up, with the
same presentation labels as objects. This construction supplies a
composition law on its selected visible maps.

It contains the full paired Hom groups in two important positions.
If I_U=0, or if P_V=0, every middle completion is automatically
upper triangular. Thus

```
B_up(U,V)=Pair(U,V)       if I_U=0 or P_V=0.             (3.1)
```

With enough projectives, an old object X is represented by any
projective conflation W→P→X, with I=0. Its profile is
JX=(C(-,X),E(X,-),composition). With enough injectives, a formal
successor of Y is represented by Y→I→D, with P=0. Its profile
is SY=(E(-,Y),C(Y,-),composition). Consequently

```
B_up(JX,U)=H_U(X),       B_up(U,SY)=L_U(Y),
B_up(JX,JY)=C(X,Y),      B_up(SX,SY)=C(X,Y),
B_up(JX,SY)=E(X,Y).                                    (3.2)
```

The old and successor embeddings are additive and fully faithful.
The notation S still does not denote an autoequivalence of B_up.
Neither (3.1) nor (3.2) establishes Hom-exactness against every
new object or provides an extriangulated structure.

## 4. The ambiguity in the lower-left component

For U,V define old-object groups

```
S(U,V)=b_V C(I_U,W_V) ∩ C(D_U,P_V)a_U,
D(U,V)=b_V C(D_U,W_V)a_U,
O(U,V)=S(U,V)/D(U,V).                                  (4.1)
```

This O is the nonfullness group of the
[cross-composite note, Section 4](2026-09-16-045109-intrinsic-cone-cross-composites.md#4-enough-projectives-and-injectives-make-the-quotient-visible),
for the source arrow a_U and the target arrow b_V.

**Lemma.** For any middle completion m in (2.3), its lower-left
component s=π_{P_V}mι_{I_U} belongs to S(U,V).

**Proof.** Write the diagonal blocks of m as m₁₁ and m₂₂.
The first equation in (2.1) and the second in (2.3) imply

```
n_V (m₁₁−i,s)^T=0.
```

The weak-kernel property of j_V factors this column through j_V,
so s=b_V c for some c:I_U→W_V. Similarly, the second equation
in (2.1) and the first in (2.3) give

```
(s,m₂₂−p) j_U=0.
```

The weak-cokernel property of n_U factors this row through n_U,
so s=t a_U for some t:D_U→P_V. ∎

Let A(U,V) be the following intrinsic subgroup of O(U,V):

```
A(U,V) = { [π_{P_V} k ι_{I_U}] :
           k:I_U⊕P_U→I_V⊕P_V,
           k j_U=0 and n_V k=0 }.                     (4.2)
```

The lemma with w=d=0 shows that these classes are defined, and
they form a subgroup by additivity. This is the ambiguity subgroup,
not an assumption that all such k are common-factor maps.

In particular A(U,V)=0 if n_U is an epimorphism or j_V is a
monomorphism in the underlying category. For example, if n_U
is epic, first factor k=t n_U. Then n_Vt n_U=0 implies
n_Vt=0, hence t=j_Vz and k=j_Vz n_U. Its lower-left block
belongs to D(U,V). The monomorphism case is dual. Thus A=0
for presentations in an exact category. The argument cannot be
applied to general extriangulated inflations and deflations.

## 5. Exact obstruction to the upper-triangular condition

**Theorem.** There is an intrinsic surjective homomorphism

```
ω_{U,V}:Pair(U,V)→O(U,V)/A(U,V),
```

with kernel B_up(U,V). It sends a paired map represented by (w,d)
to the class of the lower-left block of any middle completion m.
In particular

```
Pair(U,V)/B_up(U,V) ≅ O(U,V)/A(U,V).                  (5.1)
```

**Proof of well-definedness.** Changing m with w,d fixed changes
it by a k from (4.2). For the changes of representatives (2.2),
one can respectively replace m by

```
m+ι_{I_V} l n_U,           m+j_V z π_{P_U}.
```

These have the required new endpoints and do not change the
lower-left block. Sums of middle completions complete sums of
paired maps, which proves additivity.

**Proof of the kernel.** An upper-triangular completion has zero
obstruction. Conversely, if ω=0, subtract a k from (4.2) so that
the new lower-left block has the form b_V z a_U. Subtracting
j_V z n_U then removes that block without changing either endpoint.
The resulting completion is upper triangular.

**Proof of surjectivity.** Let s∈S(U,V), and write s=b_V c=t a_U.
The representatives

```
d=0,           w=−c α_U
```

give a paired map. Its H-condition is immediate; its L-condition
holds because

```
b_V w=−t a_U α_U=t β_U b_U,
```

and its pairing condition holds because α_U_*κ_U=0. A middle
completion is m=−j_V c π_{I_U}; its lower-left block is −s.
These maps therefore cover O/A. ∎

The construction is over Ab, with no splitting of abelian groups
required. When C is k-linear, these particular intrinsic groups and
maps are k-linear. This does not assert k-linearity of an arbitrary
ambient triangulated category.

## 6. Exact remaining comparison with actual visible maps

Assume now that a realization T exists, choose the compatible
profiles (1.1), and let B_T(U,V) be its actual visible image.
The earlier theorem gives

```
Pair(U,V)/B_T(U,V) ≅ O(U,V).                          (6.1)
```

These two cokernel formulas do not identify the subgroups B_up
and B_T. The remaining comparison can be isolated as follows.
Define the intrinsic cross-coordinate on paired maps by

```
χ(w,d)=d*κ_V=w_*κ_U ∈ E(D_U,W_V).
```

In T this is r_V t q_U on actual maps. Let K₀ be the kernel
of the old-conflation secondary obstruction θ_{a_U,b_V} of
the preceding note. Both Pair and B_T map onto K₀.
The restriction of ω to B_T factors through a homomorphism

```
γ_T:K₀→O(U,V)/A(U,V).                                (6.2)
```

To check this, a zero-cross actual visible map is represented by a
commutative square (c:I_U→W_V, b:D_U→P_V) satisfying
b_V c=b a_U. Its paired representatives can be chosen as
d=β_V b, w=−c α_U, using h_U=−α_U[1]r_U. The middle
completion

```
m=ι_{P_V} b n_U−j_V c π_{I_U}
```

has lower-left block b a_U−b_V c=0. Thus ω vanishes on the
kernel of χ in B_T, proving (6.2).

More generally the zero-cross paired maps are represented by the
same formulas, allowing c,b independently subject to

```
b_V c∈C(D_U,P_V)a_U,
b a_U∈b_V C(I_U,W_V).
```

Their class modulo actual visible maps is
[b a_U−b_V c]∈O, by the preceding note's nonfullness formula;
their upper-triangular obstruction is its reduction modulo A.
These classes cover O, as is also shown in the surjectivity proof
in Section 5.

It follows precisely that

```
B_T(U,V)⊆B_up(U,V)  iff  γ_T=0,

B_T(U,V)=B_up(U,V)  iff  A(U,V)=0 and γ_T=0.           (6.3)
```

For the reverse implication in the equality criterion, subtract
from an upper-triangular paired map an actual visible map with the
same cross-coordinate. When γ_T=0 the difference is still upper
triangular; when A=0 its zero-cross defect in O is zero, so it
is actual visible. Conversely, a nonzero class in A yields a
zero-cross paired map that is upper triangular but not actual
visible, and equality also forces γ_T=0.

When E=0, K₀=0 and the presentation conflations split. Hence
A=0 and γ_T=0, recovering the intrinsic visible arrow-category
quotient for split exact input. More generally O=0 suffices for
equality on a given Hom group. These are checks of the candidate,
not proofs of the comparison in arbitrary extriangulated input.

No example with nonzero A in these presentations has been
established here, and no proof that γ_T always vanishes has been
obtained. An arbitrary morphism of old conflations is not silently
assumed to extend to a morphism of their chosen octahedra.

## Canonical implications

There is now an intrinsic additive candidate for the visible cone
category, built from upper-triangular maps of old projective/injective
presentations. It has a genuine composition law and the correct old
source and successor target Hom groups. Its quotient in the full
paired category is explicitly O/A.

The live comparison problem is (6.3): understand the old ambiguity
subgroup A and the compatibility map γ_T. Merely observing that a
middle map exists by the realization axiom does not settle it. Even
identification with the visible image would still leave the invisible
square-zero extension and an extriangulated enlargement to construct.
This route construction is recorded here, not promoted to a general
realization or a new strongest-current-claim catalog entry.
