# Extension defects, subspace-arrangement flats, and AR-only reconstruction

Date: 2026-09-16T08:37:57+09:00
Agent: /root
Status: proved/agent for the support and reconstruction theorems;
verified-computationally for the finite scopes in the linked report.

## Setting and conclusion

Let A be a representation-finite finite-dimensional algebra over a field k.
Assume that every indecomposable is absolutely split, meaning
End(T)/rad End(T)=k. In particular this holds over an algebraically closed
field. No standardness hypothesis is used. Let I be the finite set of
indecomposable vertices, retaining the projective marks and AR translation.
Fix indecomposable U,V. The same support argument works for arbitrary finite
end terms by extending τ⁻ additively and discarding injective summands.

The marked AR graph determines all zero sets of the contravariant defect
of extensions `0→U→E→V→0`. Over an infinite field these are exactly the
flats of an explicitly AR-computable subspace-arrangement rank function.
Over a finite field their occurrence, and the number of extension classes
with each zero set, are obtained by integer polynomial evaluation.

This does not yet determine every middle term. It does give an exact
reconstruction when a flat has a unique candidate, including a useful
condition forcing all its positive defect values to be one. The D₂ graph
passes the uniqueness test for every flat and pair. A verified E₇ example
shows that uniqueness is not automatic in general.

## 1. The factorization subspaces

Put D=(mod A)/[proj A] and C=τ⁻U, with C=0 if U is injective. Set
`W=D(C,V)` and d=dim W. AR duality identifies Ext¹(V,U) with the vector
space dual of W. For each T∈I define the subspace

```text
L_T = span{g∘h : h∈D(C,T), g∈D(T,V)} ⊆ W.
L_Z = Σ_(T∈Z) L_T,                 r(Z)=dim L_Z.
```

Equivalently L_Z consists of the morphisms C→V factoring through add Z.
Write

```text
Q_Z = (mod A)/[add(Z ∪ proj A)],
d_Z = dim Q_Z(C,V).
```

Then `r(Z)=d−d_Z`. All the numbers d_Z are computed by quotient
τ-ladders from the marked AR graph. Actual bases of W and L_T are used
only in the proof, not in the algorithm.

The function r is the rank function of a representable polymatroid:
it is integral, monotone, zero on the empty set and submodular. Its closure
operator and flats are

```text
cl(Z) = {T∈I : L_T⊆L_Z}
      = {T∈I : d_(Z∪{T})=d_Z},
Z is a flat ⇔ cl(Z)=Z.
```

Singleton ranks may exceed one, so an ordinary matroid is not asserted.
The flats form the closure lattice of this finite subspace arrangement.
They can be enumerated by NextClosure using only the displayed integer
dimension test. Every flat contains the projective vertices.

## 2. Exact support theorem

For an extension class ξ and its middle term E define

```text
δ_ξ(T) = dim Hom(T,U)+dim Hom(T,V)−dim Hom(T,E).
Z_ξ = {T∈I : δ_ξ(T)=0}.
```

Let λ∈W* correspond to ξ by AR duality. Applying Hom(T,−) identifies
δ_ξ(T) with the rank of the connecting map. Naturality of AR duality
identifies that map with the bilinear pairing

```text
D(T,V) × D(C,T) → k,       (g,h) ↦ λ(g∘h).                 (1)
```

Consequently `δ_ξ(T)=0 ⇔ λ(L_T)=0`. Thus
`Z_ξ={T:L_T⊆ker λ}`, which is a flat: if L_T is contained in the sum
of subspaces already annihilated by λ, it too is annihilated.

Conversely suppose k is infinite and Z is a proper flat. Since L_V=W
when W≠0, r(Z)<d. In the nonzero vector space L_Z^⊥ choose λ outside
the finitely many proper linear subspaces

```text
L_Z^⊥ ∩ L_T^⊥,                    T∉Z.
```

They are proper precisely because Z is closed. Such a λ exists over an
infinite field and its extension class has zero set exactly Z. The full
flat I is realized exactly by ξ=0, including the case W=0. This proves:

**Theorem.** Over an infinite split field, the possible defect zero sets
are exactly the flats of r. The nonsplit classes correspond to proper
flats. In particular, the marked AR graph determines all possible defect
supports without standardness.

The set of classes having a prescribed proper flat Z is a nonempty open
subset of the vector space L_Z^⊥, of dimension d_Z. This records more
than a necessary support test, but it is not a bijection with middle terms.

## 3. Finite-field counts

Let k=F_q. Write a_Z(q) for the number of extension classes with zero set
exactly Z. Since every zero set is a flat, the annihilator L_Z^⊥ gives

```text
q^(d_Z) = Σ_(Y flat, Y⊇Z) a_Y(q).
```

Descending induction on flats therefore gives integer polynomials

```text
p_Z(t) = t^(d_Z) − Σ_(Y flat, Y⊋Z) p_Y(t),
a_Z(q) = p_Z(q).                                           (2)
```

Equivalently this is Möbius inversion on the flat lattice. A flat occurs
over F_q iff p_Z(q)>0. These are counts of elements of Ext¹(V,U), with
fixed end identifications, not counts of middle isomorphism classes or
Aut(U)×Aut(V) orbits. Formula (2) uses the AR graph and q alone.

Thus the finite-field obstruction is handled exactly at the support level.
For instance three distinct lines in a two-dimensional W leave
`q²−3q+2=(q−1)(q−2)` functionals with none of those three vanishings.
This explains the familiar F₂/F₄ distinction in the D₄ configuration.

## 4. Recovering the middle term

Let H have entries `H_(T,X)=dim Hom(T,X)` and let m be the multiplicity
vector of a prospective middle term. Necessarily

```text
δ = h_U+h_V−Hm ≥ 0,
δ(P)=0 for projective P,            m∈N^I.                 (3)
```

There are finitely many such m: the projective equations fix the ordinary
dimension vector of E. One may further impose any proved necessary tests,
including the Hom/Ext and quotient-hammock bounds of claim 7's evidence.
Partition this complete candidate set by its defect zero sets.

**Unique-candidate criterion.** If a realized flat Z has exactly one
remaining candidate m, then m is an actual middle term. Indeed the support
theorem or positive finite-field count supplies an extension with zero set
Z, whose middle must be among those candidates. If every realized flat
has a singleton candidate set, this is a complete AR-only algorithm for
the prescribed pair. Non-flats and finite-field flats of count zero can
be discarded unconditionally.

This criterion has a checkable hypothesis. It is not the claim that every
flat always has a unique candidate.

There is also a direct sufficient condition avoiding candidate comparison.
For a realized proper flat Z and T∉Z put

```text
b_Z(T) = min{dim Q_Z(T,V), dim Q_Z(C,T)}.
```

For λ annihilating L_Z, the pairing (1) factors through these two
quotient Hom spaces. For example, a morphism T→V factoring through add Z
has its product with every C→T in L_Z; the other argument is identical.
Thus `1≤δ_ξ(T)≤b_Z(T)` for any ξ with zero set Z.

**Thin-quotient criterion.** If b_Z(T)≤1 for all T∉Z, every class with
zero set Z has δ_ξ=1_(I\Z). The middle is then uniquely computed by

```text
m = e_U+e_V−B 1_(I\Z),            B=H⁻¹.
```

Here B is the AR mesh matrix, with the projective radical columns included.
The support theorem guarantees nonnegative output. This applies to some
extensions missed by both approximation constructions; it does not require
the defect to vanish on middle summands.

## 5. Verified scope and remaining obstruction

The [computation report](../../../results/extension-closed-subcategories/ar-defect-flats.md)
records the complete calculation on the preserved D(2)' and nonstandard
D(2) marked graph, all 400 ordered pairs. The 805 candidates from the
previous necessary conditions reduce to 790 singleton flats. Hence:

- over any infinite split-field realization of this graph, all 790 middle
  entries are certified, including the split entries;
- over F₂, 30 proper flats have zero count, leaving 760 entries;
- over F₄, all 790 flats occur;
- the latter two tables match the full QPA extension-class enumeration for
  both forms, and their total class counts are 820 and 2,308;
- the construction certifies all 30 F₄ middle entries missed by the
  approximation constructions; 18 also satisfy the thin-quotient criterion.

These finite graph calculations do not establish completeness on arbitrary
AR graphs.

In fact defect support does not determine the middle even for indecomposable
ends in Dynkin type. Over the algebraic closure of F₅ take E₇ with arrows
`0→1→2`, `4→3→2`, `5→2`, `6→4`. Denote its unique indecomposable
of a positive-root dimension vector a by M(a). There are exact sequences
with the same ends

```text
U = M(0,0,1,0,0,0,0),
V = M(1,2,3,3,2,2,1),
```

and respective middles

```text
E₁ = M(1,2,4,3,2,2,1),
E₂ = M(1,1,2,1,1,1,0) ⊕ M(0,1,2,2,1,1,1).
```

The two defects agree at every vertex except
`T=M(0,1,2,2,1,1,1)`, where their values are 2 and 1. In particular
their zero sets agree. Saved matrices and explicit injections over F₅
verify both sequences and all 63 defect values. Each catalog module has
endomorphism ring F₅ and a distinct positive-root dimension vector, so
these modules remain an exhaustive indecomposable catalog after algebraic
closure. Base extension preserves the witnessed exactness, Hom dimensions
and the stated distinction. The report gives the certificate and verifier.

The rigid-endpoint theorem already reconstructs this E₇ example. Its role
here is to refute the proposed general support-uniqueness shortcut. The
unresolved step is distinguishing ranks ≥1 within a realized flat when
the known rigidity, approximation and unique-candidate tests do not decide
the candidate. The flat theorem is not a full solution to that step.

## Source audit

- Iyama, *The relationship between homological properties and representation
  theoretic realization of artin algebras*, arXiv:math/0307392v1, published
  Trans. Amer. Math. Soc. 357 (2005), 709–734. Local
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 396–418:
  ideal quotients remain τ-categories, module-category examples, and radical
  ladders. The existing quotient-reconstruction audit is in the evidence of
  claim 7. The completely graded/mesh-category equivalence at line 412 is
  not used.
- Xiao-Wu Chen, *The Auslander bijections and universal extensions*,
  arXiv:1312.6560v2, Arkiv för Matematik 55 (2017), 41–59. Local
  `references/items/arxiv/1312.6560v2/source/arxiv-source.tex`, lines
  407–450: stable categories, module examples and the natural isomorphism
  D Ext¹(X,Y)≅underline Hom(τ⁻Y,X). Lines 473–478 define the pullback
  connecting map; its naturality gives pairing (1). The flat and counting
  conclusions are the agent argument above, not statements attributed to
  Chen or Iyama.

## Canonical implications

Add the defect-support flat theorem and its realization/counting refinements
to the current claim catalog. The D₂/F₄ residual middle terms and its 15
extra candidates are no longer unresolved: the new algorithm settles them.
Retain the general AR-only middle-term question, with the higher-rank
ambiguity inside a flat as a precise remaining obstruction.
