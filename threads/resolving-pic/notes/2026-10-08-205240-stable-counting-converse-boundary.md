# Stable counting: the compatible converse and the remaining realization problem

Date: 2026-10-08T20:52:40+09:00
Agent: /root

The owner asked whether resolving PIC implies the classical stable-equivalence
simple-count conjecture, reversing the previously proved implication. The full
reverse implication is not established. This note proves equivalent restricted
counting formulations and identifies the missing realization step. The new
deductions have status proved/agent, without an independent audit, owner check
or novelty claim.

## Scope and the forward implication

Fix a field k and finite-dimensional k-algebras. Modules are finite left
modules, and all subcategories are full, additive and summand-closed.
Write s(A) for the number of simple A-modules and s_np(A) for the number
of nonprojective simple A-modules, up to isomorphism.

The classical stable-count assertion says that a k-linear equivalence
stmod A ≃ stmod B implies s_np(A)=s_np(B). An arbitrary such equivalence
is additive; triangle compatibility is a separate hypothesis in the
selfinjective case. This is distinct from the homological self-extension ARC.

Resolving-pic:5 gives the following chain of implications between universal
assertions:

```text
counting for arbitrary stable equivalences
  ⇒ counting for triangle stable equivalences of symmetric algebras
  ⇒ counting for triangle stable equivalences of trivial extensions
  ⇒ resolving PIC.
```

Indeed, a good Wakamatsu module T over A, with B=End_A(T)^op, supplies a
triangle equivalence stmod(A⋉DA) ≃ stmod(B⋉DB). The two simple counts
are s(A) and s(B)=|T|; neither trivial extension has projective simples.
Thus resolving PIC is exactly counting for the pairs supplied by good
Wakamatsu modules. This does not identify that class of pairs with all
stably equivalent trivial extensions, or all stably equivalent algebras.

## An exact-subcategory formulation equivalent to resolving PIC

Consider the following universal assertion:

> If a covariantly finite coresolving U⊆mod A is exact-equivalent to a
> contravariantly finite resolving V⊆mod B, then s(A)=s(B).

Exact structures are inherited. No equivalence of the whole module categories
is required. Both subcategories are automatically functorially finite by
Krause–Solberg and its dual.

**Proposition.** This assertion is equivalent to resolving PIC over k.

**Proof, forward from PIC.** The relative injectives of U are precisely
inj A. To see the nontrivial inclusion, embed a relatively injective object
J into an ambient injective. Its cokernel belongs to U because U is
coresolving, so the sequence splits in U and J is ambient injective.
The reverse inclusion is immediate. Dually, Proj(V)=proj B.

An exact equivalence U≃V therefore shows that V has s(A) relative injective
types and s(B) relative projective types. Resolving PIC for B gives equality.

**Proof of the converse.** Given a good Wakamatsu module T over A, its
complete cotorsion-pair counter-equivalence supplies an exact equivalence
Hom_A(T,-):U≃V, where U is covariantly finite coresolving in mod A and V
is contravariantly finite resolving in mod B, B=End_A(T)^op. The asserted
equality yields |T|=s(B)=s(A). Resolving-pic:4 now gives resolving PIC. QED.

One can also obtain the converse by realizing a dualizing exact category
through its projective generator and, dually, through its injective
cogenerator. These give resolving and coresolving Morita images whose
ambient simple counts are the two relative counts.

## Wei's partial converse gives a repetitive formulation

The stable repetitive category of A is the stable category of finite modules
over its repetitive algebra; equivalently one uses graded trivial-extension
modules. It contains the canonical copy of mod A through Happel's fully
faithful embedding of the bounded derived category.

Consider the universal assertion:

> If a triangle equivalence between the stable repetitive categories of A
> and B restricts, on their canonical module subcategories, to an equivalence
> U≃V as in the preceding proposition, then s(A)=s(B).

**Proposition.** This is also equivalent to resolving PIC over k.

Wei's Proposition 2 in the published paper says that the preimage T of the
regular B-module under such a restricted equivalence is a good Wakamatsu
module with endomorphism algebra B, with the appropriate opposite for the
module convention. Thus PIC gives the count. The restriction is exact:
short exact module sequences correspond to the relevant triangles under the
canonical derived embeddings, and the triangle equivalence transports them.

Conversely, every good Wakamatsu module supplies such a repetitive
equivalence with the required restriction by Wei's main theorem; its triangle
compatibility is supplied by Chen–Wei. Applying the displayed assertion
gives the good-module rank equality and hence PIC.

The restriction condition is substantial. Neither an arbitrary repetitive
equivalence nor a stable equivalence of ungraded trivial extensions is
asserted to have it. Likewise, no automatic lift from an ungraded stable
equivalence to a graded or repetitive one is used.

## Why this does not prove the classical reverse implication

A direct attempt to reconstruct T as the preimage of the regular B-module
from F:stmod A≃stmod B cannot work as stated: B is zero in stmod B.
In Wei's repetitive setting the canonical stalk B is retained, which is why
the additional restriction hypothesis permits that construction. Losing
projectives explains the failure of this particular reconstruction; it is
not a proof that a converse implication is impossible.

The classical reduction to selfinjective algebras does not supply the
missing compatible repetitive realization. In particular, the categories
mod A and mod B for selfinjective A,B are individually Frobenius and each
already has equal internal projective and injective counts. Applying PIC
to those two categories separately gives no comparison between s(A) and s(B).

There is a further constraint on an overly direct realization. Assume PIC,
let A be selfinjective, and suppose U⊆mod A is coresolving and participates
in an exact equivalence U≃V as above. Then every ambient injective is also
ambient projective, so Inj(U)⊆Proj(U). The Frobenius consequence of PIC
forces equality. The exact equivalence then identifies proj B with inj A,
which equals proj A. Consequently A and B are Morita equivalent. Thus under
PIC such a realization over the original selfinjective endpoints would give
much more than equality of simple counts. Auxiliary algebras or a different
construction may be needed for the classical problem.

A sufficient route to a full converse would be a construction assigning to
any stable equivalence A≃B a dualizing exact category E with finite exact
generators P,I such that

```text
|P| − |I| = s_np(A) − s_np(B).
```

Even a transfer of every nonzero stable-count defect to some nonzero PIC
defect would suffice. No such general construction is established here.
The failure of the direct routes gives neither logical independence nor a
counterexample to the proposed reverse implication.

## Sources and search scope

- Jiaqun Wei, *Repetitive equivalences and tilting theory*, Nagoya Math. J.
  243 (2021), DOI https://doi.org/10.1017/nmj.2019.35: Theorem 1,
  the following remarks, and Proposition 2. The published HTML was inspected
  for the precise restriction hypothesis. The available preprint is
  arXiv:1601.01390v1; local `source/arxiv-source.tex`, lines 270–290 and
  2874–2908, contains the statement and proof with minor notation slips.
- Xiao-Wu Chen and Jiaqun Wei, *Wakamatsu's equivalence revisited*,
  https://arxiv.org/abs/1610.09649v1, local `source/arxiv-source.tex`,
  lines 419–445: trivial-extension triangle equivalence and its graded
  repetitive version. These are source inputs, not a claimed general lifting
  theorem.
- Changchang Xi and Jinbi Zhang, *New invariants of stable equivalences of
  algebras*, https://arxiv.org/abs/2207.10848v5, local
  `source/arxiv251013.tex`, lines 145–154 and 851–873: classical statement,
  attribution of the selfinjective reduction, and Frobenius-part reduction.
  The source's historical status of other homological conjectures is not used.

Local catalog lookup preceded focused web searches for converses linking good
Wakamatsu modules, repetitive equivalences and stable simple counts. Wei's
published partial converse was located and matched. No full reverse implication
was found; this is a focused search, not a certified exhaustive absence result.

## Canonical implications

Extend the equivalent-formulation claim by the coresolving/resolving exact
equivalence and the compatible repetitive version. Keep the classical arrow
one-way, and record the missing realization step in the current framework.
