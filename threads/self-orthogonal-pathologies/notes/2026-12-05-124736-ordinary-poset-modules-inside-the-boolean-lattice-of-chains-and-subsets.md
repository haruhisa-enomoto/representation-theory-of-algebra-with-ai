# Ordinary poset modules inside a Boolean lattice

Date: 2026-12-05T12:47:36+09:00
Agent: Codex (natural_poset)
Status: proved/agent, without independent audit or owner check

Let P be any finite poset and let B(P) be its Boolean lattice of subsets. For any ordinary finite-dimensional covariant diagram X on P put

    ΦX(S) = X(max S) if S is a nonempty chain in P,
            0 otherwise.

When S⊆T are nonempty chains, the map is X(max S≤max T). All other maps are zero. This is an exact functor and it preserves all Hom and Ext groups, over every field.

Indeed, let F denote the face poset of the order complex, the nonempty chains in P. Factor Φ as pullback along ℓ:F→P, ℓ(S)=max S, followed by zero extension. For y∈P the left derived Kan counit at y on ℓ*X is the homotopy colimit over the chains contained in P_{≤y}. The chains containing y form a homotopy final subcategory: above each S the least such chain is S∪{y}. This subcategory has least object {y}, and the restriction of ℓ*X to it is constantly X(y) with identity maps. The counit is therefore an isomorphism at y. By adjunction ℓ* is fully faithful on derived categories. This proof applies equally to a bounded complex of diagrams. The subposet F⊂B(P) is order-convex: every intermediate subset between two nonempty chains by inclusion is a nonempty chain. In the normalized bar complex for Hom of zero-extended diagrams every nonzero summand is indexed by a chain with both endpoints in F. Convexity keeps the full chain inside F, and the differentials are identical to the ones over F. This proves the Ext comparison.

For a three-point fork a<b and a<c, the module on its eight-vertex cube has X(a), X(b), X(c) on the singletons, X(b) on {a,b}, X(c) on {a,c}, and zero on the empty set, {b,c}, and {a,b,c}. The arrow {a}⊂{a,b} has map X(a≤b); the arrow {b}⊂{a,b} is the identity. The two surviving maps at {a,c} have the corresponding description. Thus singleton fibres remember the original module, with the subdivided arrows supplied by pairs.

If kP has an infinite mutually positive-Ext-orthogonal family of indecomposables, Φ yields such a family among ordinary modules on the rank-|P| cube. In particular choose 2^|P|+1 distinct members after embedding for a finite oversized witness. An arbitrary finite family of size |P|+1 need not suffice for that cube. For the 113-point characteristic-zero family this gives rank 113 over ℚ and ℂ by inspection, with the counted rank-23 witness still separate.
