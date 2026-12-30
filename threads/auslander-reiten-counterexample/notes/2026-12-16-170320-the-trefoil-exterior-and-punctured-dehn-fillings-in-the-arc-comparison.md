# The trefoil exterior and punctured Dehn fillings in the ARC comparison

Date: 2026-12-16T17:03:20+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Here are two families of words to which [the substitution theorem](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md) applies. In the original single-letter case the unpinned comparison gives the mapping torus of doubling and the pinned one is contractible. In this example the unpinned comparison is governed by a knot exterior. **The pin is an attaching curve on its boundary torus.**

## 1. A surgery diagram with two letters

For an integer p≥1 take

    w_a = b a^{p−1} b,            w_b = a b² a.

The lengths are p+1 and 4. They are also the two total occurrence counts. The leftmost letters interchange a,b. Use h on the output only at a, meaning o=a and ε=0. The presentation complex X has equations

    h a = b a^{p−1} b,            b = a b² a.                               (1)

The pinned complex Y_p adds a disk along h. The order of multiplication is important.

**Proposition.** X is homotopy equivalent to the exterior of the right-handed trefoil. Under this equivalence h is freely homotopic to the peripheral slope

    μ^{p−6} λ⁻¹

with μ a meridian and λ a zero-framed longitude. Thus Y_p is homotopy equivalent to the punctured manifold obtained by integral surgery with coefficient 6−p. These are assertions about the actual two-complexes, so also about all their local coefficient cochains.

**Proof.** Eliminate h and its relation. Make the free basis change

    y=b⁻¹,         x=b⁻¹ a,          a=y⁻¹ x.

The second relation in (1) becomes x²=y³. For example its form a⁻¹ b=b² a gives x⁻¹=b³ x. These relator changes only invert or conjugate the attaching loop after free reduction. Thus the presentation complex is the usual torus-knot complex for the trefoil. One can see the homotopy equivalence by putting the (2,3) curve on the torus splitting S³ into two solid tori. Removing an open tube leaves two solid tori up to collars, joined along the remaining annulus. Replacing them and the annulus by their cores gives the homotopy pushout of the two circle maps of degrees 2 and 3. Collapsing the edge between the basepoints gives precisely the presentation complex. Its universal cover is contractible, for instance by the tree of lines and strips for the amalgamation of the two infinite cyclic groups along the indicated subgroups.

In these coordinates a=y⁻¹ x is a meridian up to conjugacy, and the longitude in the same coordinates is x² a⁻⁶. For the peripheral conventions see [Cornwell, §5.1](https://arxiv.org/abs/1303.4943v5), local source `references/items/arxiv/1303.4943v5/source/R1AugmentationsandKCH.tex` lines 534–539, using x y⁻¹ and conjugating. The central element x²=y³ is unchanged. Now

    h = b a^{p−1} b a⁻¹ = (a x⁻¹)(a^p x⁻²)(a x⁻¹)⁻¹.

This proves the slope formula. A filling adds a two-handle along that curve and then a three-handle. Omitting a ball in the last handle leaves the homotopy type of adding just the disk. Reversing the unoriented slope gives the conventional integer surgery coefficient above. This proves the proposition.

The exponent matrix M in (1) has rows (p−1,2) and (2,2), giving

    det(I−M) = p−6.

The two choices p=5,7 are exactly the integral homology-sphere surgeries here. They give respectively the punctured Poincaré sphere with reversed orientation and the punctured Brieskorn sphere Σ(2,3,7), by [Ozsváth–Szabó](https://arxiv.org/abs/math/0110170v2), local `references/items/arxiv/math-0110170v2/source/samples.tex` lines 44–58. Both give the [integral ARC construction](2026-12-16-170050-inserting-one-delay-in-a-whole-word-and-the-integral-homology-criterion-for-arc.md). For example the pinned group at p=5 is nontrivial as seen by taking

    a=(1 3 2 4 5),       b=(3 4 5).

Here b⁻¹a has order two and a⁵=b⁻³=1, which verifies the two equations after pinning. Thus even ordinary acyclicity of the pinned space over every ring does not require it to be contractible.

## 2. The Alexander polynomial inside the comparison

A line system over a commutative ring on X has a unit parameter s, with

    a=s,        b=s⁻²,        h=s^{p−6}.

It extends over Y_p precisely if s^{p−6}=1. For two such systems use t=target parameter divided by source parameter. The equal-weight common derived maps in [the finite ordinary algebra](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md#1-the-topological-input-and-the-result) split as the sum of two intervals

    t−1  in degrees 0→1,               Δ(t)=t²−t+1  in degrees 1→2.          (2)

Indeed the meridian convention gives x=t³, y=t² in the coefficient system. The two differentials from the attaching word x²=y³ are, up to signs and changes of lifts,

    (t³−1,t²−1)ᵗ,            (1+t³,−1−t²−t⁴).

Put A=t²+t+1 and B=t+1. These are (t−1)(A,B)ᵗ and Δ(B,−A). Since A−tB=1 the indicated pair extends to a basis over ℤ[t,t⁻¹]. This proves the splitting before any specialization. It also computes the Alexander polynomial directly. Use the same matrices transposed for cellular chains over the Laurent polynomial ring of the infinite cyclic cover, up to inverting t. The first homology is cyclic with annihilator (Δ).

Over a field suppose both characters are pinned. For t≠1 the map H¹(X;k_t)→H¹(h;k_t)=k is zero. A crossed homomorphism evaluated on h is, up to transport and choice of conjugate, its value on the slope of §1. The meridian commutes with the slope and has monodromy t while the slope has monodromy one. The crossed homomorphism identity therefore forces that value to vanish. The disk pair and (2) give

                        dim H⁰(Y_p)      dim H¹(Y_p)     dim H²(Y_p)
    t≠1                     0                e               1+e
    t=1                     1                f                 f

where the coefficient in the first row is k_t, e is one exactly at a zero of Δ and otherwise zero, and f is one exactly when p−6 is zero in the field. For the last row use the matrix I−M. At unequal weights the common maps vanish and the pinned maps have just the degree-two line, irrespective of the characters.

The topology here occurs throughout the construction. For example there is a fully faithful copy of the bounded derived category with finite-dimensional cohomology of the trefoil group algebra in each weight of the common directed algebra, using the derived category of all modules. The copies for distinct weights are orthogonal. The pinned calculation uses cochains of the punctured filling itself. Replacing it by group cohomology would generally give a different answer.
