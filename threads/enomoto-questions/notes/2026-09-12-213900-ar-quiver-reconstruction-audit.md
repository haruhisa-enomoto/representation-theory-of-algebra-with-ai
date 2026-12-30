# Audit of the marked AR-quiver reconstruction counterexamples

Date: 2026-09-12T21:39:00.827528+09:00
Agent: /root

Status: proved/agent
Provenance: received AI-assisted collection, Q11–18, TeX lines 754–1211

The input is the ordinary valued Auslander–Reiten translation graph with
projective and injective marks, without dimension labels or a presentation
of the full morphism category. “Determine” means invariant under isomorphisms
of that input. Connectedness and representation finiteness are not assumed.
The proofs below were checked from the attachment; this is an agent audit,
not an owner check or a novelty claim.

**Subsequent scope correction:** The owner intended representation-finite
algebras in Q11–18. The unrestricted counterexamples below do not resolve
those questions, and the original 29-answer count is superseded by 21.
See the [remapping and scope correction](2026-09-12-222509-sibling-remap-and-representation-finite-ar-scope.md).

**Further correction after proof-level OP audit:** ENO-016–017 were already
settled by the general valued factor-ladder theorem, and ENO-012–015 are now
proved from its Hom data. The present count is 27/30. See the
[finite-AR audit](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md); this supersedes the
blanket unresolved finite-AR status in the earlier remapping.

## Q11, Q12, Q16–18: exchanging regular components

Use finite left representations of the three-arrow quiver 1→2 over C.
The source gives X=(1,1;0,0,1), Y=(1,2;e₁,e₂,0), Z=(1,1;1,0,0), and
T=(C²,C⁴;[I;0],[0;I],[J;0]) with J a nonzero nilpotent 2×2 Jordan block.
The arrow equations give End X=End Y=End Z=C and End T=C[J]. Thus all
four are indecomposable. The quadratic values are −1,−1,−1,−4, so all
are regular.

The regular-component and dimension-sum input is checked in Bo Chen,
*Dimension vectors in regular components over wild Kronecker quivers*,
[arXiv:1209.0612v1](https://arxiv.org/abs/1209.0612v1),
`source/arxiv-source.tex`, lines 101–111, 149–191, 214–226. Its displayed
half-plane graph is Z A∞ (the source writes A∞∞ for that displayed graph).
It has one quasi-simple translation orbit and valuations (1,1).

For the row-vector Coxeter matrix Φ=[[8,3],[-3,−1]], all nontrivial forward
iterates of (1,1) start with (5,2), then have u>v and increasing u;
the backward iterates start with (2,5), then have v>u and increasing u.
The first coordinate of any nonzero regular dimension vector is positive.
Thus X,Y,Z are quasi-simple, lie in distinct components, and T is also
quasi-simple: if T had quasi-length two, consecutive first coordinates
would both have to be one, but 8−3v cannot be one for integral v. Longer
quasi-lengths have first coordinate at least three. Φ preserves the
quadratic form, so T’s component is distinct too.

There is consequently a marked translation-graph automorphism σ exchanging
the X and Y components while fixing Z, T and all projectives/injectives.
The source’s consequences check as follows:

- The full category where the third arrow is invertible is extension- and
  summand-closed and contains X, but not T. Its image under σ contains Y
  and omits T. The invariant first Jordan line gives a nonsplit
  0→Y→T→Y→0. Hence that image is not extension-closed.
- The projective covers of X,Y have the same domain P₁. Their kernels are
  P₂² and P₂ respectively. σ fixes P₂ and cannot preserve syzygies.
- The map Y→Z with components 1 and (1,0) is onto; the first and third
  arrow equations give Hom(X,Z)=0. Thus Z∈Fac Y and Z∉Fac X.
- Duality over the opposite algebra gives the analogous Sub obstruction.
- Taking M=P₁⊕P₂ identifies the minimal right add M-approximations with
  those projective covers, so their kernels are not determined either.

All matrices and kernels here are checked directly from their displayed
representations; no finite-field or truncated-Ext inference is used.

## Q13–14: finite versus infinite homological dimension

Let k be the algebraic closure of F₂, H the three-arrow Kronecker algebra,
B=k[x,y,z]/(x²,y²,z²), and A=H×B. Then dim A=13. The coefficient-of-xyz
pairing makes B symmetric. Its module N=B/(x,y) has local endomorphism
ring k[z]/(z²). Tensoring the three dual-number resolutions gives
β_m(k)=binomial(m+2,2), and β_m(N)=m+1. Both resolutions are minimal.

The complexity of N is two; those of rad B=Ωk and B/soc B are three.
The horseshoe bound applied to an almost split sequence and its paired
arrow, with τ=Ω², makes complexity constant on a stable AR component.
Therefore N’s component contains neither of the two neighbors of B.
These neighbors are indecomposable, so this stable component is also a
whole ordinary component, with no projective or injective vertices.

Bergh–Erdmann, *The stable Auslander–Reiten quiver of a quantum complete
intersection*, [arXiv:0909.5568v1](https://arxiv.org/abs/0909.5568v1),
`source/arxiv-source.tex`, setup lines 265–278 and theorem lines 395–428,
applies with c=3, a=2, q=1 in characteristic two. The component has tree
class A∞. N is not τ-periodic because its Betti numbers are unbounded.
A translation automorphism of Z A∞ is determined by its shift on the
single boundary orbit; a nontrivial quotient would be periodic. Hence the
component is Z A∞ with unit valuations.

It can be exchanged with a regular component of H in the marked ordinary
graph of A. The hereditary regular vertex has pd=id=1, whereas N has
pd=id=∞ over selfinjective B. This proves both negative answers. The field
choice is part of the witness, not an assertion of this example over C.

## Q15: global dimension of two entire graphs

The source compares B×C and H×D over C, with right-to-left compositions:

```text
H: 1 ⇉ 2, arrows a,b, no relations.
C: 0 --γ--> 1 ⇉ 2, relation bγ=0.
B: 1 ⇉ 2 --δ--> 3, relations δa=δb=0.
D: 0 --γ--> 1 ⇉ 2 --δ--> 3, relations bγ=δa=δb=0.
```

Dimensions are respectively 4,7,6,9, so both products have dimension 13.
The two graph arguments were checked separately:

1. At any sink v, adjoining δ:v→w and killing all δα adds exactly two
   indecomposables U=(k→k) and V=S_w. Indeed, split off at v the span of
   old incoming images; δ kills it, and the remaining single-arrow
   representation splits by rank. For old Y, Hom(Y,U), Hom(Y,V), Hom(V,Y)
   vanish and Hom(U,Y)=Hom(S_v,Y). The new arrows are V→U→S_v and
   τS_v=V; old sequences and all other marks persist. S_v loses its
   projective mark, U,V are projective, and U is injective.
2. C=H[R] for the regular R=(1,1;1,0). For every preprojective
   P_n=(k^n,k^{n+1}; inclusion, shifted inclusion), Hom(R,P_n)=0, since
   the shifted inclusion is injective. Both left and right almost split
   factorizations into the old preprojective component remain valid in
   C: underlying sections/retractions are still sections/retractions,
   and maps to a preprojective kill the framing R⊗L. Thus this is an
   entire unchanged marked component, not merely an unchanged subgraph.

Writing Γ_H=P⊔K and Γ_C=P⊔L, the sink operation changes P to P⁺. The
complete marked graphs of B×C and H×D are both P⊔P⁺⊔K⊔L.
The simple projective dimensions, checked from the minimal covers, are
H:(1,0), C:(2,1,0), B:(2,1,0), D:(3,2,1,0). Specifically,
ΩS₁=S₂², ΩS₀=R, ΩR=S₂, and ΩS₂=S₃ whenever the indicated vertices
exist. Therefore the two global dimensions are 2 and 3.

## Canonical implications

Q11–18 are answered negatively at the stated unlabelled marked-graph scope.
None of these arguments refutes reconstruction from a richer category,
proves a statement about the representation-finite case, or changes a
separately allocated stable-equivalence target.
