# Enough injectives and weak kernels force approximation finiteness

Date: 2026-10-08T21:15:49+09:00
Agent: /root

The owner asked whether enough injectives suffices in place of a finite
injective cogenerator in the coherence criterion, retaining a progenerator.
It does. In fact weak kernels alone suffice; weak cokernels and a finite
injective cogenerator follow. The following proofs have status proved/agent,
without independent audit or owner check. No novelty claim is made.

## The approximation lemma

Let A be an Artin algebra and X a full additive summand-closed resolving
subcategory of mod A. Assume X has enough injectives for its inherited
exact structure. Write ΩM for the kernel of a chosen projective epimorphism
P_M→M, and similarly for higher syzygies.

**Lemma.** If ΩM admits a right X-approximation, then M does too.

**Proof.** Write the projective sequence as

```text
0 → ΩM --j→ P_M --p→ M → 0.
```

Choose a right approximation a:U→ΩM and a conflation
0→U --i→ J→U'→0 in X with J relatively injective. Define

```text
V = (P_M ⊕ J) / {(ja(u),-i(u)) : u∈U}.
```

Because i is injective, the natural map P_M→V is injective and gives
an exact sequence 0→P_M→V→U'→0. Thus V belongs to X. The map (p,0)
induces b:V→M. We claim b is a right X-approximation.

Given g:T→M with T in X, choose 0→ΩT --s→ P_T --q→T→0.
Since X is resolving, ΩT is in X. Lift gq to t:P_T→P_M and write
ts=jv for v:ΩT→ΩM. Factor v=ac through the approximation a.
Relative injectivity of J extends ic:ΩT→J across s to h:P_T→J.
The map (t,-h):P_T→P_M⊕J sends s(z) to (jac(z),-ic(z)), so its
composite to V vanishes on ΩT. It induces a map d:T→V satisfying
bd=g, as can be checked after the epimorphism q. QED.

This construction only uses an injective for U; no finite additive
generator for the injective class is presupposed. Iterating the lemma
shows that a right approximation of Ω^n M suffices for one of M.

## Weak kernels give the starting approximations

**Theorem.** For X as above with enough relative injectives, the following
are equivalent:

1. X has weak kernels as an additive category.
2. X is contravariantly finite in mod A.
3. X is functorially finite in mod A.

**Proof of (1)⇒(2).** Given M, take a projective presentation

```text
P_1 --f→ P_0 → M → 0.
```

Both projectives are in X. A weak kernel w:U→P_1 of f inside X factors
through K=ker f=Ω²M. For each T in X, exactness of

```text
Hom(T,U) → Hom(T,P_1) → Hom(T,P_0)
```

means precisely that U→K is a right X-approximation. Apply the preceding
lemma twice to obtain a right X-approximation of M.

For (2)⇒(1), approximate the ambient kernel of each morphism in X and
compose with its inclusion. This is a weak kernel in X. Finally, (2)⇔(3)
is the Krause–Solberg result for resolving subcategories recorded in
resolving-pic:1. QED.

As a consequence X has a finite relative injective cogenerator, by
resolving-pic:2. Its proof takes right approximations of the finitely many
simple modules, uses their extension-generation theorem, and embeds those
finitely many objects into relative injectives. Thus there is no circular
use of finite injective generation in the theorem above.

## Intrinsic exact-category consequence

Let E be a skeletally small Hom-finite idempotent-complete k-linear exact
category over a field, with a finite exact projective generator P. Then

```text
E is dualizing
iff E has enough injectives and weak kernels.
```

Indeed, the exact Morita embedding identifies E with a resolving X in
mod End_E(P)^op. Enough injectives and weak kernels transfer under this
equivalence. The theorem gives contravariant finiteness, which is equivalent
to dualizingness by the earlier intrinsic criterion. Conversely dualizingness
gives weak kernels and contravariant finiteness, and the latter supplies
a finite injective cogenerator by resolving-pic:2.

Consequently, for E with P and enough injectives, the following coincide:
weak kernels; weak kernels and weak cokernels; dualizingness; contravariant
finiteness of its Morita image; functorial finiteness of that image.
Each condition implies a finite injective cogenerator I with Inj(E)=add I.

This strengthens the previous coherence criterion with both finite exact
generators. The Kronecker preprojective counterexample has weak kernels but
fails enough injectives, exactly the missing hypothesis. The theorem does
not assert dualizingness from P and enough injectives alone.

## Literature relationship and scope

The Morita and approximation inputs are matched in the
[intrinsic note](2026-10-08-201702-dualizing-exact-equivalences.md) and the
[finite-cogenerator construction](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md).

The syzygy argument is an elementary pushout/lifting construction of the
same type as Auslander–Buchweitz approximation theory. A related precise
source is Enomoto, *Classifying exact categories via Wakamatsu tilting*,
arXiv:1610.07589v3, Appendix A, Proposition labelled `ab`, local source
`references/items/arxiv/1610.07589v3/source/arxiv-source.tex`, lines
1572–1613, https://arxiv.org/abs/1610.07589v3. That proposition assumes a
finite resolution by X and constructs approximations using enough
injectives. Here the starting syzygy need only admit an approximation;
it need not belong to X. Therefore the present lemma is proved explicitly,
not attributed as the exact statement of that proposition. Local catalog
and source searches preceded focused public discovery; no exact literature
match or priority conclusion for the strengthening was established.

## Canonical implications

Strengthen the intrinsic characterization with enough injectives and weak
kernels, making both weak cokernels and finite injective generation
consequences. Resolving PIC is equivalently the assertion that, for every
such E, the number of indecomposable injectives equals |P|. Finiteness of
that number is now a theorem under these hypotheses; its equality to |P|
remains the counting conjecture. No computation or data/ artifact was used.
