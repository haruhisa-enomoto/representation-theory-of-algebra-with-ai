# Keeping sums of paths together in the returning kernel

Date: 2026-12-12T15:32:18+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In the [two path lists for the finite adjunction](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md) one can keep a long polynomial as a sum. For example, a sequence of m binary choices can give 2ᵐ paths, but all the subexpressions needed for a cut may span a group of rank only O(m). **Only one differential of each subexpression is needed.** The products in the middle of an expression need no closure under independent differential replacements.

We use the hypotheses and notation A,B,T,W,ρ,M,N of [§1 there](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#1-two-presentations-of-the-same-category), including the optional disjoint vertex splits. Thus A and B are the finite directed diagrams. The left alphabet presents T over A. The right alphabet is W over B, with matrix entries after splitting giving a second presentation of T. Our aim is a finite A–B bimodule K such that

    K ⊗ᴸ_B N ≃ M,                 D M ⊗ᴸ_A K ≃ D N.

Here and below restriction to the corresponding finite diagram is understood. We give the construction on the integers. With field data the same proof works with vector spaces.

## 1. Finite groups of polynomials

For an alphabet and a letter a let the right residual of a polynomial at a keep precisely the words ending in a, remove that a and retain their coefficients. Use the corresponding left operation as well. Take homogeneous expressions with fixed endpoints. Include all identities. Close under the two residual operations by taking their integral span V. This terminates by length. There is no requirement to keep each monomial of a polynomial separately.

Use these initial expressions.

* For V on the left use the entries of the images ρ(a) of all right letters, written in the left alphabet.
* For V on the right take the lifts of single left letters in the right alphabet. At a split realize each row with just the specified input component by the [inclusions, projections and complementary projections](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#2-the-two-lists). Take the resulting polynomial as a whole.

For example an expression can be a sum of paths between two fixed nodes of a finite acyclic graph. Each edge contributes a linear combination of single letters, allowing scalar edges, with types and degrees fixed at the nodes. The sums of paths for all ordered pairs of nodes, together with vertex identities, span a group closed under both residuals. Indeed read up to the first letter from the chosen end, including any scalar edges before it. The rest is another path sum. A graph with h nodes therefore costs at most h² generators in addition to identities. The same bound holds for the rank of the smaller residual span. For nonhomogeneous intermediate expressions one can first separate degrees.

We need one finite list C on each side that depends just on the alphabet with its differential and stages. On the right start with all identities and single letters. At a split also include each short word, optionally preceded by one letter and optionally followed by one special letter. The short words are the identities, i,p,ip, and the specials are i,p,r with dr = pi−1. Close C by the original list rules, namely both end deletions, individual differential replacements, terminal row completion, pi cancellation, exchange of terminal pi and r, and right multiplication by B paths. On the left use the opposite rules without splits. These lists are finite by the [single-letter and stage argument](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#2-the-two-lists). Only these bounded initial words are used in their construction. C also denotes the free span of its list.

Our replacement for the right list span, and for the left list span in its own alphabet, is

    U = C (V + dV) C,                                                    (1)

where products mean spans of products. These are subcomplexes by the derivation rule and d² = 0. Call the results P on the left and Q on the right. Form K in T as the span of all products of a p ∈ P and a selected row of ρ(q) for q ∈ Q. It is a dg bimodule by the closure of the outer C factors under the finite diagram actions. For the two pairs Cₗ,Vₗ and Cᵣ,Vᵣ this gives

    rank K ≤ 8 |Cₗ|² |Cᵣ|² (rank Vₗ)(rank Vᵣ).                           (2)

Indeed each factor V + dV costs at most twice its rank and a selected row costs at most a factor of two. The inequality uses no bound for the number of terms of the polynomials.

## 2. Removing an end

We give the details that allow (1) in the tensor tests. For a word t on the right put

    C[t] = span of u with u t in C,            Q[t] = C (V + dV) C[t].

Use the corresponding product span K[t] in place of K. These are subcomplexes by the individual replacement rule in the last C. They are the whole appropriate components when t is a letter of B. For all letters of a single terminal row the spaces at its target agree. For a differential word l b r in da we have K[a] ρ(l) ⊂ K[b] by the same rule followed by deleting a suffix. Thus the [enlarged symbol complex](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#3-testing-from-the-right) exists unchanged. Its map to the vertex column is still

    u ⊗ a ⊗ n ↦ u ρ(a) ⊗ n − u ⊗ a n,         u ∈ K[a].

Modulo previous stages each added row is the common coefficient complex tensored with the cone of the prescribed matrix on the inputs. The enlarged complex still computes K ⊗ᴸ_B N.

Here is the elementary property of the middle factor that is needed. An element of C(V + dV), followed by any required short ending, can be read from the right up to its last nonspecial letter, leaving a coefficient in the required space. For v ∈ V write

    v = v₀ + Σ v_a a,          dv = Σ (d v_a) a + Σ (−1)^|v_a| v_a da.

The constant part is v₀. All v_a lie in V. Thus the final ordinary letter in the sums can be placed in the last C, as can every word of da. If needed each can be followed by the required short ending and a special letter, since the initial list contains a followed by these and is closed under differential replacements. A constant word of da leaves v_a, which can be processed again. When only the initial C and a short ending remain, read the C word from its end. Each shortened prefix stays in the initial C. Move just the last letter, the reduced short ending and any reserved symbol into the final C, using the identity in V.

To be explicit about splits, ignore a term with r in the actual word since its image is zero. If the term remaining at the right consists of i,p, reduce it and the current short ending by pi = 1. The result is short. Continue on the shorter polynomial or its differential. This terminates by length of the central polynomial, with the final C treated by its own list rules. In particular a formal special symbol following the short ending is just reserved room in C and is never evaluated in this process.

When reading Q from the left one merely needs each first letter with its remaining suffix in Q. The other residual expansion of v,dv proves this by the same reasoning, with no need to preserve a special ending. The opposite assertions hold for P. The proofs also work for coefficients in a single V rather than C(V+dV), with the reserved end letters provided by C.

## 3. Both tests

Without splits the preceding expansion gives the direct decomposition

    K = constants ⊕ ⨁_a K[a] ρ(a).

For spanning, first read the final C, then the middle as in §2. If the entire right coefficient is empty, remove the last left letter using the left version and expand its lift from V on the right. A constant continuation shortens the left word. For termination read each factor before multiplying. For a central v or dv first count the maximum length in v, which decreases on passing to v_a or d v_a. Any new end word coming from da is finite. Each expansion of a lift in the opposite alphabet follows removal of a letter from the original side, so a constant continuation cannot repeat indefinitely. Directness follows from independence of the last letters in the second alphabet.

With splits use t empty or a single special symbol. The same argument gives

    K[t] = constants ⊕ ⨁_(a,d) K[a d t] ρ(a) ρ(d),

where a runs through nonspecial letters and d through short words. In fact if a right coefficient is entirely reduced to a short word, expand the selected component of the last left letter using its lift, now retaining the short ending and reserving t. This is precisely the extra case of §2. The directness check is unchanged. At source B′ the endings 1, i, ip distinguish the complementary column, the separate input and the remaining root column. At source E the ends 1,p have different input labels. Each nonspecial a has independent entries at all output components. These checks apply to polynomial coefficients without choosing generators of their spans.

Now use the last-letter filtration of the [right tensor calculation](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#3-testing-from-the-right). Only these direct decompositions, the matching coefficient spaces of a row and the terminal pi,r rule enter its pivots. In particular one can filter the coefficient spaces by intersection with the weight filtration in the second alphabet. Removing the final independent entries preserves this filtration with the indicated decrease, regardless of the lengths occurring in a polynomial. The only remaining terms are evaluation at the vertices after splitting. In the left test remove first letters instead. If P contributes a constant, read the first nonscalar entry on the right, expand it in V on the left and retain the remaining right suffix. This is the [left tensor calculation](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#4-testing-from-the-left). All the integral direct decompositions and the filtrations with free successive quotients specialize as in that proof. This gives both tests and the actual returning adjunction.

## 4. Example and scope

Let B have four parallel arrows l,b,c,a from 0 to 1 in degree zero, and take A = B. Adjoin the four free inverse blocks for l on both sides, writing y for its inverse arrow. Use the polynomial change fixing all letters except

    a ↦ a + (b+c) (y (b+c))^(m−1),                   m ≥ 1.

Its inverse uses subtraction. The change respects all differentials since l is fixed and y is closed. Both C lists are fixed independently of m. The subexpressions needed in V are alternating intervals of b+c and y, specified by their first type and length, together with the fixed letters and identities. The ranks of the two V groups are O(m). Thus (2) gives rank O(m²) even though the original monomial list includes 2ᵐ distinct paths from this single image. The example uses actual diagrams and the assertion holds on every module where the inverse is realized.

For the signed square this applies separately to the two changes of coordinates of [the returning pair](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#7-using-1-twice-for-arc). One can use their direct sum on two copies and then [place the dual on a finite line](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md#4-two-copies-of-the-base-suffice-to-use-a-returning-kernel-directly). Thus (2) need only be added over the two steps for the contribution of the returning kernels. The differential words in an alphabet can themselves be large, and (2) gives no claim of a small numerical size for those particular changes of coordinates.
