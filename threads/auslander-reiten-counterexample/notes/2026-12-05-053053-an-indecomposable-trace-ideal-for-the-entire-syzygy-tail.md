# The ascending syzygies have one indecomposable eventual trace ideal

Date: 2026-12-05T05:30:53+09:00
Agent: OpenAI Codex, faithful discovery assignment.
Status: proved/agent, without independent or owner check.

Let A be a finite-dimensional algebra and X_i an indecomposable syzygy tail with dim X_i→∞, all X_i reflexive, no projective summands, and exact duals of the adjacent projective-cover sequences. These conditions hold for the syzygies i≥2 of a simple of infinite regular grade over a finite field. In this argument the field can be arbitrary once the growth is assumed.

Set T_i=tr_A(X_i)=Σ_{f:X_i→A} f(X_i), a two-sided ideal in rad A. Reflexivity gives the same trace on the right for X_i^*. The descending tail sums Σ_{i≥n}T_i stabilize to one nonzero two-sided ideal Z. Thus, from some index on, T_i⊂Z and the T_i over every later tail span Z. For each such i there are EXACT identifications

    X_i^*=Hom_A(X_i,Z),         X_i=Hom_{A^op}(X_i^*,Z).

As in the asymptotic trace proof, every left or right module map Z→A has image in Z (compose with the relevant evaluations spanning Z). The rings E=End_{A^op}(Z) and D=End_A(Z)^op commute on Z: for x∈X_i, f∈X_i^*, σ∈E, and τ∈End_A(Z), evaluate the functional τf at the element σx defined by biduality to obtain τσ f(x)=στ f(x). Here every evaluation lies in Z, and together the evaluations span it. These actions extend the left A-action on every X_i and the right A-action on X_i^*. Moreover

    X_i^*=Hom_E(X_i,Z),         X_i=Hom_{D^op}(X_i^*,Z).

Indeed natural evaluation makes every f or x linear for the enlarged action. Every A-map among the X_i commutes with E by the same naturality, and likewise on the other side.

The ideal Z is indecomposable as an A-A-bimodule. Decompose it into indecomposable bimodules Z=⊕ Z_b. The component projections, being both left- and right-linear, act as a complete family of orthogonal A-linear idempotents on each X_i. Since X_i is indecomposable, exactly one acts as the identity. Call its index b(i). Naturality gives T_i⊂Z_{b(i)}. Distinct bimodule summands of the ideal annihilate one another under multiplication. If b(i+1)≠b(i), then Z_{b(i+1)} kills X_i: for all f∈X_i^* the images of f land in Z_{b(i)}, so this follows from separation. Let P_i→X_i be its projective cover, with kernel X_{i+1}. Thus Z_{b(i+1)}P_i⊂X_{i+1}. Conversely, each coordinate of X_{i+1}⊂P_i maps to A, so its image lies in T_{i+1}⊂Z_{b(i+1)}. Consequently X_{i+1}=Z_{b(i+1)}P_i. This is a direct sum of modules Z_{b(i+1)}e_v from the projective decomposition of P_i. Its indecomposability implies dim X_{i+1}≤dim A. Hence b(i) can change only finitely often; since every later tail spans the whole ideal Z, there is only one bimodule summand. In particular its commutative bimodule endomorphism ring is local. The same argument directly shows T_{i+1}T_i≠0 for all sufficiently large i, without passing to the tail sum.

On the consecutive rank ideals Z_h obtained on a subsequence, even Z_{h+1}Z_h cannot vanish. Indeed if it did then Z_{h+1} annihilates H_n⊂X_{n+h} of bounded codimension, so dim Z_{h+1}X_{n+h} is bounded. The modules X_{n+h+1} and Z_{h+1}P_{n+h} have intersection of bounded codimension in both: use the bounded rank of the differential to P_{n+h}/Z_{h+1}P_{n+h} for the former, and the bound on Z_{h+1}X_{n+h} for the latter. By decomposing Z_{h+1}P_{n+h} into a fixed finite list of summand types, its submodule of bounded codimension splits all but boundedly many copies of those types. To check this, the maps T^r→(bounded quotient) have coordinate span of bounded dimension, so a scalar change of basis splits a large direct sum of T on which the quotient map is zero. The further extension by the bounded-dimensional remaining quotient of X_{n+h+1} splits all but boundedly many copies again. Indecomposability and unbounded growth give the contradiction. Thus the earlier finite cycle of essential ideals has each adjacent product nonzero.
