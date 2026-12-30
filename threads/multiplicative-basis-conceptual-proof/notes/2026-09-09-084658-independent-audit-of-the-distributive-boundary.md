Date: 2026-09-09T08:46:58+09:00
Agent: Codex, preserving the independent report by `/root/finite_no_gap_audit`

# Independent audit of the distributive brick-finite example

Date: 2026-09-09T08:43:35+09:00
Agent: Codex, independent audit agent `/root/finite_no_gap_audit`

The explicit algebra and the final extension-pair calculation in [the proof](2026-09-09-084658-a-distributive-minimal-infinite-algebra-with-finitely-many-bricks.md) pass this bounded correctness audit. The algebra has dimension 11, is distributive and minimal representation-infinite, and has only finitely many bricks. Its displayed Jordan families have dimension 6n and are pairwise nonisomorphic as the parameter varies. The additional pair U,V satisfies the stated Hom, endomorphism, and Ext assertions after the now-explicit choice λ=1.

No unresolved mathematical gap remains. The example excludes a full k-linear embedding of the Kronecker representation category into its module category, and therefore also excludes a full exact such embedding. It does not exclude ordinary representation embeddings with additional nilpotent endomorphisms in the target; the displayed construction supplies one from finite-dimensional k[t]-modules.

This is an agent correctness audit, not owner checking or a novelty claim. I checked the new candidate directly, including the elementary finite-path argument and the added extension pair, without using any preceding proof's status. No machine computation, classification result, or canonical mathematical record was used as evidence. Only this scratch report was written.

## 1. Separation: exactly the properties that are needed

For a split basic algebra with J²=0, put T_i=(M/MJ)e_i and R_i=(MJ)e_i. The arrow action factors from T_i to R_j because every arrow annihilates MJ. Conversely, putting M_i=T_i⊕R_i and declaring that arrows act only from the top summands to the radical summands gives a module. The condition that incoming images span each R_j makes its actual radical equal to the specified R.

Choose complements of R_i in M_i to reconstruct an arbitrary M. Given an endomorphism of its separated representation, the corresponding block-diagonal maps on T_i⊕R_i lift it to an A-endomorphism. Thus the endomorphism-ring map is surjective. Its kernel consists of the maps T_i→R_i, zero on all radical summands, and any two such maps compose to zero. This proves the square-zero kernel assertion.

A separated isomorphism lifts to an isomorphism by the same block-diagonal construction. Direct summands of a separated representation with incoming images spanning R retain that condition, so decompositions correspond. Equivalently, the endomorphism-ring surjection with nilpotent kernel is local exactly when its quotient is local. Therefore indecomposability is preserved and reflected in this object correspondence.

These assertions do not require the separation functor to be exact. The candidate neither claims nor uses that generally false strengthening.

## 2. The finite-path argument is sufficient and elementary

At a sink of a path quiver, the cokernel of the map from the sum of the neighboring spaces splits off as copies of the sink simple. Thus an object without that simple as a direct summand has a surjective incoming map. Replacing the sink space by its kernel and reversing the adjacent arrows produces an injective outgoing map at the new source. At a source, the dual construction takes the cokernel of the outgoing map.

On the full subcategories excluding the corresponding simple summand, these constructions are inverse up to their natural kernel/cokernel identifications. They therefore preserve indecomposable isomorphism classes, with just the one excluded simple on each side. Finiteness of the indecomposable set is consequently invariant under these reflections.

The orientation argument is valid. Encode each edge by its direction along the underlying ordered path. Opposite adjacent signs are precisely an internal sink or source, and reflecting there swaps them. Choose the leftmost minus sign, move it to the left endpoint across its preceding plus signs, and flip it by reflecting at that endpoint. Repetition yields a linear orientation after finitely many steps.

For a linearly oriented path, the direct sum of its spaces carries the homogeneous nilpotent operator formed from the successive arrow maps. It admits homogeneous Jordan chains. One explicit construction chooses homogeneous complements in

```text
(ker T) ∩ im T^(a−1) ⊇ (ker T) ∩ im T^a
```

and homogeneous preimages of each chosen chain endpoint under T^(a−1). The ordinary nilpotent-chain argument then gives a basis of chains, each supported on an interval of vertices. There are only finitely many intervals. This proves representation-finiteness of every orientation of a finite path over any field; no ADE classification is needed.

If a separated quiver is a union of finite paths and isolated vertices, it has only finitely many indecomposables. The module correspondence in §1 uses a subset of those isomorphism classes, so its original radical-square-zero algebra is representation-finite as asserted.

## 3. Dimension, distributivity, and every proper quotient

The quiver has five vertices and six arrows. Quotienting by all length-two paths kills every longer path as well, and leaves the five primitive identities and six arrows as a basis. Hence dim A=11 and J²=0.

There are no loops or parallel arrows. Every corner e_iAe_j is therefore either zero or one-dimensional. An ideal is determined by its corner subspaces, and both ideal sum and ideal intersection are computed componentwise. Its ideal lattice embeds as a sublattice of a product of two-element chains, proving distributivity.

Every nonzero ideal contains an arrow. A nonzero off-diagonal corner already supplies its unique arrow. If all nonzero corners are diagonal, the ideal contains a primitive idempotent. Multiplying that idempotent by any incident arrow, on the appropriate side, puts an arrow in the ideal. Every vertex is incident with at least one arrow, so there is no exception.

The separated arrows are exactly

```text
c⁺→b⁻, c⁺→x⁻, e⁺→x⁻, e⁺→f⁻, x⁺→b⁻, x⁺→f⁻.
```

They form the six-cycle in the candidate, with four other isolated separated vertices. Deleting any one arrow turns that cycle into a path. The corresponding arrow quotient is radical-square-zero with precisely this separated quiver, so it is representation-finite by §2.

Given any nonzero ideal I, choose an arrow α∈I. Then A/I is a quotient of A/(α). Inflation embeds its module category fully into that of A/(α), preserving indecomposables and isomorphism classes. It follows that **every** proper quotient is representation-finite, not merely the six arrow quotients. The explicit infinite families establish representation-infinity of A itself, completing the minimality proof.

## 4. The Jordan families and the ordinary representation embedding

The displayed arrow maps satisfy the relations. The only composable arrow pairs pass through x: an incoming arrow lands in its radical summand, and an outgoing arrow kills that summand. All products are zero.

The actual radical spaces are all of M_b and M_f and the second copy of V at x. The first follows from c→b being the identity, the second from x→f being surjective, and the third from the incoming inclusions. These statements remain true when T is singular, including λ=0. Thus the separated representation has precisely one V at each of the six hexagon vertices, with the five stated identities and the arrow T from e⁺ to f⁻.

Deleting the T-arrow leaves a connected tree. Endomorphism compatibility along its identity arrows forces the same matrix C at all six vertices. The last arrow imposes CT=TC. Consequently the separated endomorphism algebra is the centralizer of T.

One can also describe the full module endomorphism algebra explicitly. Its elements are pairs (C,L), where CT=TC and L is any endomorphism of V. They act by C at c,e,b,f and by

```text
[ C  0 ]
[ L  C ]
```

on the top/radical decomposition at x. Their multiplication is

```text
(C,L)(C',L')=(CC', LC'+CL').
```

The L-part is a square-zero ideal. For a single Jordan block, the quotient centralizer is k[u]/(u^n), so the whole endomorphism ring is local and the module is indecomposable. The nonzero L-part also shows that none of these modules is a brick, including the stated n=1 example.

For two operators T,S, the same calculation shows that a module isomorphism induces an invertible C satisfying CT=SC. Distinct λ therefore give nonisomorphic Jordan-family modules. Their dimension is n+n+2n+n+n=6n, and their action matrices are affine in λ. Since an algebraically closed field is infinite, there are infinitely many such modules for every n≥1.

The final assertion about an ordinary representation embedding is justified directly. Send an intertwiner C to C at c,e,b,f and C⊕C at x. This is a faithful k-linear functor and is exact vertexwise. The endomorphism calculation proves preservation of indecomposability, and the isomorphism calculation proves reflection of isomorphisms. No exactness property of separation is needed for this functor.

## 5. Brick finiteness and exclusion of a full Kronecker embedding

If a module M has a quotient S_x and a submodule S_x, choose a surjection p:M→S_x and an injection i:S_x→M. The composite ip is nonzero. If M is a brick, it is a nonzero scalar endomorphism and hence invertible; its factorization through S_x forces M≅S_x. Thus a nonsimple brick cannot have both occurrences.

For the particular quiver, a nonzero outgoing arrow at x forces a nonzero x-top coordinate, hence a quotient S_x. A nonzero incoming arrow at x forces a nonzero x-radical coordinate, hence a submodule S_x because J²=0. Therefore a nonsimple brick has either both incoming arrows at x zero or both outgoing arrows at x zero.

Such a brick is a module over one of the two fixed quotients killing those two incoming arrows or those two outgoing arrows. Both quotients are proper and hence representation-finite by §3. They contain only finitely many indecomposable isomorphism classes, and a brick is indecomposable. Their finite union, together with S_x if desired, contains every brick of A. This proves brick finiteness.

The Kronecker representations of vector (1,1) with arrow maps (1,λ) are pairwise nonisomorphic bricks as λ varies. A full faithful k-linear embedding preserves their endomorphism rings and reflects their isomorphism classes. It would therefore give infinitely many bricks of A, a contradiction. Exactness is unnecessary for this obstruction, so the stronger requested exclusion of a full exact embedding follows.

The candidate's consequence is correctly limited to approaches that need infinitely many bricks in the original algebra or a full Kronecker embedding. It does not forbid nonfull embeddings, separated constructions, or modules with additional nilpotent endomorphisms.

## 6. The added extension pair

The final text explicitly fixes the arrow e→f to the identity, namely λ=1. This choice matters: if instead λ=0 were inherited from the family, the separated path would break and V would be decomposable. The initial wording did not specify that parameter, and this was the one substantive clarification requested during the audit. The revised definition is unambiguous and supports every assertion below.

Let U=S_b and take V as now defined: zero at b, one-dimensional at c,e,f, and two-dimensional at x, with the stated two inclusions, identity, and projection. It has length five. Since V_b=0, both Hom(U,V) and Hom(V,U) vanish.

Its nonzero separated graph is the path

```text
c⁺ — x⁻ — e⁺ — f⁻ — x⁺,
```

with all maps the identity in the selected one-dimensional coordinates. Its separated endomorphism algebra is k. The only possible top-to-radical kernel map is the one-dimensional space at x. Thus End_A(V)=k[ε]/(ε²), with ε sending the top coordinate at x to its radical coordinate. In particular V is indecomposable.

The projective cover is P=P_c⊕P_e⊕P_x. Each summand has dimension three, so dim P=9. Denote the arrows c→b, c→x, e→x, e→f, x→b, x→f by α,β,γ,δ,η,ζ, respectively. With arrows regarded as elements in their corresponding projective summands, the kernel is spanned by

```text
α, η, β−γ, δ−ζ.
```

These are four independent radical vectors with endpoints b,b,x,f. Therefore ΩV≅S_b²⊕S_x⊕S_f. Since P has no top summand S_b, Hom(P,S_b)=0. Applying Hom(−,S_b) to the projective-cover sequence gives

```text
Ext¹(V,S_b) ≅ Hom(ΩV,S_b) ≅ k².
```

The radical endomorphism ε is zero on the top. Any projective lift a:P→P therefore has zero top map, since the cover identifies the tops. Thus a(P)⊆PJ and a(PJ)⊆PJ²=0. In particular a kills ΩV. The action of ε on Ext¹(V,S_b), calculated by precomposition on the displayed Hom space, is zero. Since rad End(V)=kε and End(U)=k, the claimed endpoint-radical annihilation follows exactly.

This is a valid particular extension pair with a non-brick endpoint. It does not establish a universal existence theorem or a general extension criterion, and the candidate appropriately makes neither claim.

## 7. Source scope and circularity

I checked the sole stated literature prompt in Mousavand–Paquette, *Biserial algebras and generic bricks*, arXiv:2209.05696v2, `references/items/arxiv/2209.05696v2/source/Biserial_algebras_and_Generic_Bricks--_Version_May_2025,_Accepted_in_MZ.tex`:

- Lines 450–514 distinguish minimal representation-infinite from minimal brick-infinite algebras, summarize examples of both brick behaviors, and discuss nodes.
- Lines 1217–1218 describe source/sink gluing that produces a node and brick-finite examples.

These passages justify the description of the paper as the investigation's prompt. Their classification statements and citations to other papers are not dependencies of this example's proof, so their external branches were not imported or recursively audited.

Every load-bearing assertion for this explicit algebra is proved by its arrow maps, idempotent corners, radical-square-zero separation, the elementary finite-path reflection argument, Fitting/local endomorphism rings, or the displayed projective cover. The proof uses no multiplicative-basis theorem, standardness, general covering theory, no-gap theorem, BT II theorem, or classification of representation-infinite algebras. It is characteristic-independent within the stated algebraically closed field scope. The explicit counterexample and extension pair are fully supported at the agent-proof level.
