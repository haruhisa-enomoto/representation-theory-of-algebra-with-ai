# Two loop letters after a single spoke have bounded length

Date: 2026-11-27T17:47:44+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent for the reduction, with the two integral pencil obstructions and finite binary-language exhaustion verified computationally. Independent audit and owner check pending.

**Theorem.** In a split E-finite monomial algebra let x be a vertex carrying at most two loops. No surviving nonloop arrow entering x can be followed by fifteen loop arrows at x. The opposite statement holds for an arrow leaving x. Every pure loop word of length fifteen at x annihilates every brick. All these monomial cuts can be made simultaneously, at every such vertex.

Work first over an algebraically closed field of arbitrary characteristic. The [split base-change and monomial corner results](2026-11-26-003416-idempotent-corner-monomiality-cross-orthant-hooks-and-type-ii-top-block-reductions.md) give the field-uniform path assertions. The final argument showing annihilation uses ordinary division-ring bricks and works over any field.

## Heredity for a word with one framing arrow

Let F(w) be the factor algebra of the arrow word f w, where f:s→x and w=w₁…w_N consists of loops at x. Its old local corner R is the factor algebra of w, with one basis path for each nonempty distinct factor in addition to its identity. Its spoke M has basis e₀,…,e_N of framed prefixes. A word u of positive length d acts as the sum of the matrix shifts e_i↦e_{i+d} over the occurrences w_{i+1}…w_{i+d}=u; it is zero on all other basis vectors. This action is faithful. The source projective is a faithful uniserial brick, since the source corner is k and each successive radical layer is a single path prefix.

If F(w) is E-finite then F(v) is E-finite for EVERY contiguous factor v of w. For prefixes v this follows by the word-factor quotient. For suffixes use the [kernel duality of local framings](2026-10-17-110345-kernel-duality-and-commutant-obstructions.md), which preserves brick-finiteness between (R,M) and (Rᵒᵖ,DM). The latter pair is exactly the factor algebra and prefix module for the reversed word, by reversing the path basis and transposing the shift operators. For clarity, the duality sends each surjective source framing M⊗V→N to DM⊗DV→D(ker); every mixed brick is of the first kind because a nonzero old cokernel has a simple quotient and the old module has the same simple in its socle. Endomorphisms and brick cardinality transfer. In two vertices E-finiteness and brick-finiteness agree. Reverse, truncate a prefix, and reverse back to obtain suffixes; then take a prefix of the retained suffix. Label permutations preserve finiteness.

## An overlap obstructs a dense orbit

For m between 1 and N, signed multiplicities (−m,1) give m ordered vectors of M, acted on by GL_m(k) on the frame and R^× on M. Hence a dense orbit requires a dense R^×-orbit on Gr(m,M), by restricting to independent vectors. The affine chart of planes projecting isomorphically onto E=span(e₀,…,e_{m−1}) along the remaining coordinates is R^×-stable: all its matrices are lower triangular, with one common nonzero diagonal scalar. That scalar acts trivially. The group 1+rad R is unipotent, and all its orbits in this affine chart are closed by the [Kostant–Rosenlicht theorem, [Milne, Algebraic Groups, Theorem 17.64](https://www.jmilne.org/math/Books/iAG2022.pdf#page=385)](https://www.jmilne.org/math/Books/iAG2022.pdf). Thus a dense orbit must contain the coordinate plane E and must be the entire chart.

The differential there sends each radical path u to the lower-left rectangular block of its shift matrix (sources i<m, targets j≥m). Its support records exactly the contiguous occurrences of u crossing this cut. Different u have disjoint supports. The stabilizer in 1+rad R is 1 plus the linear subspace preserving E and is smooth, so the rank here equals the orbit dimension in every characteristic. It follows that this signed class has a dense orbit exactly when no two crossing intervals spell the same factor. An overlap in w is a length-(2d+1) factor of period d, equivalently cvcvc with |cv|=d≥1. Its equal length-(d+1) factors at the first and (d+1)-st positions cross the same cut, contradicting density. Conversely any two equal factors crossing the same cut have starting distance d smaller than their common length, and their union includes an overlap. Thus checking all one-local-copy signed classes detects precisely overlap-freeness.

## Two further exclusions and a finite replay

The following additional obstructions use two local copies. The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py) builds each two-vertex quotient through QPA and applies the integral pencil test. QPA Rust version 0.2.1 was used for the monomial structure constants; the pencil itself is over the integers, with NumPy seed 638292.

| Framed word after f | Weight (source,old) | Differential dimension | Transverse corank | Pencil degree | Grid size |
|---|---|---:|---:|---:|---:|
| abaaba | (−7,2) | 98 | 1 | 8 | 9 |
| abbaabba | (−9,2) | 162 | 1 | 10 | 11 |

In both cases a rational transverse pencil has no point of full tangent rank by the exact degree-plus-one grid. Dominance of its base-change saturation implies that every maximal minor of the generic action tangent matrix vanishes identically over the rationals, and therefore as an integer polynomial. Reduction in any characteristic preserves all the vanishing. By the factor heredity argument and by label permutation, w must avoid both listed words and their two label swaps.

Begin with the empty binary word. Append a or b if the result has neither a terminal overlap nor one of the four excluded terminal strings. Induction enumerates exactly the words avoiding all these factors. The numbers at lengths 0 through 15 are

    1, 2, 4, 6, 10, 14, 18, 20, 22, 24, 22, 20, 20, 8, 2, 0.

The terminating finite replay is included in the same script. Hence |w|≤14 in an E-finite framed-word algebra. Sharpness of 14 for E-finiteness is not asserted.

## Ambient monomial cuts

For an incoming nonloop arrow f:y→x followed by a pure loop word w at x, killing paths outside the factors of f w gives precisely F(w), other vertices being removed. Thus |w|≤14. Opposites give the outgoing assertion. The conclusion is independent of the number of loops at vertices other than x.

Let u be any pure loop word of length fifteen at x. For a finite module M, u annihilates A(1−e_x)M: a surviving product carrying another vertex into x and then acting by u would, after its last arrival at x, contain a nonloop arrow followed by at least fifteen loops. The submodule AuM is supported only at x by the corresponding outgoing assertion. If uM≠0, the nonzero quotient M/A(1−e_x)M and the nonzero submodule AuM give respectively a simple quotient and a simple submodule of the same type S_x. Their composition gives a nonzero endomorphism of M with simple image. For nonsimple M this contradicts brickness, and u already kills every simple. This proves the simultaneous brick-preserving monomial cuts.

In particular no binary one-spoke family of the proposed kind yields unbounded Loewy length visible to bricks. A two-vertex algebra with one simple source, one spoke and at most two loops at the old vertex has radical sixteenth power zero after the cuts: a pure old path has length at most fourteen and a framed path at most fifteen. More generally if every vertex has at most two loops and deleting the loops makes the quiver acyclic, any path visits at most n vertices, contributes at most fourteen loop arrows per visit, and has at most n−1 nonloop arrows. Its length is at most 15n−1.

The complete replay command is

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py two-loop-framing

The output is data/brick-semibrick-bicompact/two-loop-framing.json, SHA-256 2e00de0162a9a49c8b97a3139df83595cd273149f9598563b84d8d7d2b0a4886.
