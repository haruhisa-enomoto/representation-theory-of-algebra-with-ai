# Successor cones and second-extension faithfulness

Date: 2026-09-16 04:00:04 JST
Agent: Codex (`/root`)
Status: proved/agent for the propositions and examples below; the
one-object enlargement and the general realization question remain open.

## 1. Scope and positive-extension conventions

Work with essentially small extriangulated categories. Write E²(C,A)
for the coend of E(B,A)⊗E(C,B) over B, and η·δ for the class of
η⊗δ. Finite sums can be represented by a single such pair, by taking
direct sums of the intermediate objects. Higher Eⁿ are the iterated
coends. In an exact category they agree with Yoneda extensions.

The positive-extension long exact sequences used here are those of
Gorsky–Nakaoka–Palu, [arXiv:2103.12482v1](https://arxiv.org/abs/2103.12482v1),
Section 3. The local source is
`references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`:
lines 918–1050 contain the definition, theorem `ThmPositiveExtension`,
and the single-pair description; lines 1214 onward prove exactness.
No enough-projective or enough-injective assumption is imposed in that
theorem. Ordinary additive categories are covered by taking R=ℤ.

## 2. Second extensions cannot be killed by an E-isomorphism

**Proposition.** Let F:C→D be an extriangulated functor between
essentially small extriangulated categories. Suppose its specified
natural maps E_C(C,A)→E_D(FC,FA) are isomorphisms for every old pair.
Then the induced maps E_C²(C,A)→E_D²(FC,FA) are injective.
Full faithfulness on Hom is not needed for this proposition.

**Proof.** Represent an element of E_C²(C,A) by η·δ, with
η∈E_C(B,A) and δ∈E_C(C,B). Choose a conflation

```
A → M --p→ B --η⇢.
```

If its image is zero, the positive-extension exact sequence in D gives
θ'∈E_D(FC,FM) such that (Fp)_*θ'=Fδ. Lift θ' uniquely to
θ∈E_C(C,M). Naturality and injectivity of the map on E_C(C,B)
give p_*θ=δ. The coend relation now gives

```
η·δ = η·(p_*θ) = (p*η)·θ = 0,
```

since p*η=0 for the chosen conflation. This proves injectivity. ∎

In particular, every realization F:C→T induces an injection

```
E_C²(C,A) ↪ T(FC,FA[2]),   η·δ ↦ (Fη)[1] ∘ Fδ.
```

This assertion does not require forming a coend over a possibly large
T: if the displayed composite vanishes, exactness of Hom_T applied to
the shifted triangle FA→FM→FB→FA[1] gives precisely the lift θ'
used above. The image consists exactly of sums of composites through
objects FB[1], with both factors given by old first extensions.

Now suppose C is fully embedded with unchanged old E groups into C',
and A has a successor there:

```
A → 0 → SA --ω_A⇢.
```

Dimension shifting in C' gives an isomorphism
E_C'(X,SA)→E_C'²(X,A), θ↦ω_A·θ. Consequently there is a
canonical injection

```
E_C²(X,A) ↪ E_C'(X,SA)                         (2.1)
```

relative to the chosen successor conflation. Explicitly, represent
η∈E_C(B,A) uniquely by h:B→SA with h*ω_A=η. Then (2.1) sends
η·δ to h_*δ. This supplies a compulsory subfunctor of the new
extension groups, not a proof that these groups may be chosen equal
to that subfunctor.

## 3. Degree three is genuinely different

The analogue of Section 2 for E³ is false, even for a realization of
an abelian category inside an algebraic triangulated category.
The following example is a paper proof, not a computational certificate.

Let k be any field, R=k[t]/(t³), R_i=R/(t^i),
V=R_1⊕R_2⊕R_3, and Λ=End_R(V). Use finite-dimensional right
Λ-modules, so Hom_R(V,W) is projective when W∈add V. Let e be
the idempotent for R_3 and set B=Λ/ΛeΛ.

Every finite R-module belongs to add V. Given a finite Λ-module N,
take a projective presentation

```
Hom_R(V,V_1) --Hom(V,f)→ Hom_R(V,V_0) → N → 0.
```

Such an f:V_1→V_0 exists by the additive Yoneda equivalence on add V.
Left exactness of Hom_R(V,-) extends this to a projective resolution

```
0 → Hom_R(V,ker f) → Hom_R(V,V_1)
  → Hom_R(V,V_0) → N → 0.
```

Thus Ext_Λ³ vanishes on finite modules.

The quotient B has two vertices and one arrow in each direction,
with both length-two paths zero. Indeed, the surviving cross maps are
the inclusion R_1→R_2, 1↦t, and the projection R_2→R_1. Their
composites are zero and multiplication by t on R_2; the latter factors
through R_3 and hence vanishes in B. No surviving cross map or identity
factors through R_3. These four surviving basis maps describe B completely.

If S_1,S_2 are its two simples, their minimal projective resolutions
alternate the two indecomposable projectives. In particular

```
Ext_B³(S_1,S_2) ≅ k,     Ext_Λ³(S_1,S_2) = 0.
```

For the first equality, apply Hom_B(-,S_2) to the alternating minimal
resolution: the differentials induce zero maps, and its third
projective has top S_2.

Inflation along Λ→B identifies mod B with the full subcategory of
mod Λ consisting of modules M with Me=0. It is extension-closed:
the functor M↦Me is exact. Hence inclusion into Dᵇ(mod Λ) is a
realization of the usual exact structure on mod B, including all its
first extensions. Nevertheless its degree-three comparison kills the
displayed nonzero class. Inclusion into Dᵇ(mod B), by contrast,
retains that class.

This example does not obstruct realizing mod B. It refutes only the
claim that every realization must preserve all intrinsic positive
extensions faithfully. Nor does it exclude seeking a specially chosen
realization that preserves them.

## 4. The Hom functor of a new cone is an extension, not a direct sum

Suppose a one-object enlargement C⊂C' as above has been constructed.
For every old map f:A→B, the presence of A→0 as an inflation forces
f to be an inflation in C'. For example, factor f as

```
A --(1,f)→ A⊕B --(0,1)→ B.
```

The first factor is split, and the second is the direct sum of the
inflation A→0 and the identity of B. Composition of inflations
therefore supplies a conflation

```
A --f→ B → Z_f.
```

Its local rotation is B→Z_f→SA, realizing f_*ω_A. Restricting
the Hom–E exact sequence to test objects Y∈C gives a short exact
sequence of additive functors Cᵒᵖ→Ab:

```
0 → Q_f → C'(-,Z_f)|_C → K_f → 0,             (4.1)

Q_f = coker[C(-,A) --f_*→ C(-,B)],
K_f = ker[E_C(-,A) --f_*→ E_C(-,B)].
```

Thus constructing Z_f requires, at a minimum, an extension of K_f
by Q_f, together with the remaining morphisms, compositions, and
extriangulated realizations. Equation (4.1) is necessary, not sufficient.
For an old inflation with old cone C_f, (ET3) and the Hom–E exact
sequence show Z_f≅C_f: a morphism of conflations extending the two
identity maps induces isomorphisms on all representable Hom functors.
Accordingly (4.1) must recover the already specified old sequence.

The extension in (4.1) need not split. Let C=mod k[t]/(t²), let P be
the regular module, S its simple module, and f:S→P its socle inclusion.
The specified conflation is S→P→S. Since P is injective, (4.1) is

```
0 → Q_f → C(-,S) → E_C(-,S) → 0.
```

Both end functors are nonzero: Q_f(P)≅k and E_C(S,S)≅k.
But End(C(-,S))≅End_C(S)≅k, by Yoneda, so C(-,S) has no
nontrivial direct-sum decomposition. The sequence is therefore nonsplit.
Even this exact example rules out the prescription
C'(-,Z_f)|_C=Q_f⊕K_f for all f.

## 5. What remains to construct

The [one-object reduction](2026-09-16-034231-internal-shifts-and-triangulated-core.md#7-reduction-to-a-one-object-enlargement)
is still equivalent-strength and unproved. Formal graded composition
alone does not construct the objects Z_f or the functor extensions (4.1).
An enlargement must simultaneously provide these cones, recover the
nonsplit sequences already present for old inflations, and satisfy the
extriangulated axioms on further new objects. The injection (2.1) is
another constraint that cannot be removed by quotienting old twofold
extension classes.

The examples above diagnose two proposed simplifications; neither is
a counterexample to the campaign question. No general construction or
intrinsic contradiction has been obtained in this attack.

## Canonical implications

- Add second-extension faithfulness to the reusable constraints on any
  E-full enlargement or realization.
- Record the nonsplit cone-functor requirement at the one-object
  construction gap, without presenting it as a new realization theorem.
- Keep higher-degree faithfulness separate from the required preservation
  of Hom and E; Section 3 shows that it is not automatic.
