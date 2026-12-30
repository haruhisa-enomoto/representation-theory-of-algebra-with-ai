# Two limits of the all-wide proof routes

Date: 2026-09-23T17:28:44+09:00
Agent: /root
Status: proved/agent for the derived statements; source-scope audit as specified below

The positive-proof campaign still has no full resolution. This note closes
two proposed shortcuts without changing that status: an unsupported
literature converse, and a false projectivity step in an endomorphism-growth
argument. Neither is a counterexample to a campaign conjecture.

## The perpendicular formulation does not supply the converse

Write P(A) for the assertion that every wide subcategory of mod A is
functorially finite. Under the algebraically closed field convention,
Claim 96 and Buan--Hanson give

```text
P(A)  <=>  every wide subcategory of mod A is tau-perpendicular.
```

Here a tau-perpendicular category has the form

```text
J(M,Q) = M^perp intersect ^perp(tau M) intersect Q^perp
```

for a support tau-rigid pair (M,Q). The reverse implication follows
from functorial finiteness of J(M,Q). For the forward implication,
Claim 96 makes every semibrick left finite. Thus every wide category
is left finite, and Buan--Hanson's lemma expresses it as J(M,Q).
This is another equivalent formulation of the all-wide hypothesis,
not a proof that it forces brick finiteness.

The exact literature inputs are:

- Buan--Hanson, *tau-perpendicular wide subcategories*,
  [arXiv:2107.01141v3](https://arxiv.org/abs/2107.01141v3), local source
  `references/items/arxiv/2107.01141v3/source/BuanHanson_final.tex`.
  Lines 338--349 define these categories and give their functorial
  finiteness. The lemma `lem:finiteIsJasso`, lines 464--470, states
  that every left-finite wide category is tau-perpendicular; the
  subsequent theorem `thm:mainA` gives the broader characterization
  by Serre subcategories of left-finite wide categories.
- Marks--Stovicek, *Torsion classes, wide subcategories and localisations*,
  [arXiv:1503.04639v2](https://arxiv.org/abs/1503.04639v2), local source
  `references/items/arxiv/1503.04639v2/source/arxiv-source.tex`,
  lines 295--318. The theorem retains a functorial-finiteness
  assumption on the generated torsion class. The following corollary
  assumes finitely many functorially finite torsion classes and
  concludes that all torsion and wide categories are functorially finite.

Schroll--Tattar--Treffinger--Williams, *A geometric perspective on the
tau-cluster morphism category*,
[arXiv:2302.12217v2](https://arxiv.org/abs/2302.12217v2), local source
`references/items/arxiv/2302.12217v2/source/arxiv-source.tex`, line 291,
states that all wide categories are tau-perpendicular if and only if
the algebra is tau-tilting finite, citing Marks--Stovicek Corollary 3.11.
The cited corollary does not establish that converse. Consequently this
sentence cannot be used as verified evidence for it. This audit does
not refute the converse; it leaves it open at the campaign's evidence
level. Asai's explicit conjecture that all semibricks left finite implies
brick finiteness remains the relevant unresolved statement:
`references/items/arxiv/2606.15537v1/source/mutation_smc2_arXiv1.tex`,
lines 2014--2025.

## A tau-rigid module need not be projective in its wide closure

One possible route to a subquadratic endomorphism bound was to place an
indecomposable tau-rigid module T inside the finite algebra model of
wide(T), and assert that T becomes projective there. The assertion is
false, even with pd_A T=1, P(A), and a faithful DIJ brick quotient.

Use the existing
[faithful nineteen-dimensional example](2026-09-05-125216-faithful-brick-finite-singular-contraction.md).
Its all-field module proof and projective presentation were checked
again for this deduction. It has

```text
dim T=13,   pd_A T=1,   Ext^1_A(T,T)=0,
E=End_A(T)=k id direct-sum J,   dim J=2,   J^2=0.
```

Every nonzero f in J has the same image I of dimension two. The
algebra is brick-finite over every algebraically closed field, so P(A)
holds. Both T and B=T/I are faithful. These are inherited agent-proved
properties of that example, not a new computation.

Fix nonzero f in J and factor it as

```text
T --p--> I --i--> T,
```

where p is epic and i is the inclusion. Put K=ker f=ker p. Since
wide(T) is closed under kernels and images, I and K lie in wide(T).
Composition with i identifies Hom_A(T,I) with the subspace of E
consisting of maps whose images lie in I. This subspace is exactly J:
every element of J has image in I, whereas every element outside J
is invertible. In particular dim Hom_A(T,I)=2.

Moreover pJ=0, because ipJ=fJ=0 and i is monic. Thus the image of

```text
End_A(T) --> Hom_A(T,I),   h |-> ph,
```

is precisely kp, of dimension one. Applying Hom_A(T,-) to
0 -> K -> T -> I -> 0 gives

```text
End_A(T) -> Hom_A(T,I) -> Ext^1_A(T,K) -> Ext^1_A(T,T)=0.
```

Consequently

```text
dim Ext^1_A(T,K)=1.
```

Extensions of objects of wide(T) remain in wide(T), and equivalence
of short extensions is computed by the same morphisms because the
subcategory is full. Its Ext^1 therefore agrees with ambient Ext^1
on these objects. Hence T is not projective in wide(T). Equivalently,
the epimorphism p onto its endomorphism image is a concrete failure
of the lifting property.

This does not disprove a linear or subquadratic bound for dim End(T):
the displayed module has endomorphism dimension only three. It rules
out obtaining that bound from projectivity in the finite wide model.
The global growth problem in Claims 32--33 remains unchanged.

## Canonical implications

- Extend Claim 96 by the equivalent tau-perpendicular formulation and
  retain the source-scope guard for the purported finiteness converse.
- Strengthen Claim 89 by the explicit failure of projectivity in
  wide(T), using the existing example and the exact sequence above.
- Keep the full campaign active and unresolved. Finite perpendicular
  intervals have not supplied a global cover, and the proposed
  projectivity shortcut does not establish the needed growth bound.

No computation was run and no data file was produced for this deduction.
