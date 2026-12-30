# Fixed translated-label counterexample

Date: 2026-11-11T17:47:15+09:00
Updated: 2026-11-11T18:07:27+09:00
Agent: OpenAI Codex, session 01a1c5c1

The [proof and scope](../../threads/asai-bicompact/notes/2026-11-11-174715-torsion-parts-of-translated-labels-need-not-be-ext-projective.md)
give a faithful-label family over one eight-dimensional algebra, a
15-dimensional bound-quiver algebra, and its 30-dimensional tensor product
with the dual numbers. All carry functorially finite pairs with A in F and
DA in T, but t(tau^{-1}U) is not Ext-projective for one upper canonical
label U. These are not Asai counterexamples.

Regenerate the fixed-input certificate from the repository root:

```sh
uv run python experiments/asai-bicompact/verify_torsion_part_translated_label.py
```

Local output: `data/asai-bicompact/torsion-part-translated-label.json`.
Engine: QPA-rust 0.2.1; right modules, row matrices, paths in traversal order.
All four base/thickened checks over Q and F_5 passed. The faithful family
also passed at n=1,2,3 over Q, F_2 and F_5 (nine additional fixed cases).

For the faithful family the expected vectors are B_n=(n,2n+1,n),
tau^{-1}B_n=(n+1,2n+4,n+1), and t(tau^{-1}B_n)=B_(n+1).
The quotient is S_2. Both bricks have zero annihilator, one-dimensional
endomorphism ring and one-dimensional self-Ext^1; Ext^2(S_2,B_(n+1))=k.
The script also checks the explicit translate, the recorded finite
cogenerator, and both regular-module memberships.

For the 15- and 30-dimensional examples, the upper-semibrick Hom matrix is the 4-by-4 identity;
the 7-by-4 injective-to-upper Hom matrix is zero; the torsion part is S_2;
Ext^1(S_2,S_1) and Ext^2((tau^{-1}U)/S_2,S_1) each have dimension one.
The inverse-translate dimension vectors are (0,1,1,0,0,1,0) and
(0,2,2,2,0,2,0), respectively. The base projective filtrations also pass.

The script verifies these fixed inputs rather than rerunning discovery.
Its computations have exactly the stated fields and indices. The separate
symbolic proof establishes the family for every n>=1 over every algebraically
closed field and the asserted infinite homological dimensions.
