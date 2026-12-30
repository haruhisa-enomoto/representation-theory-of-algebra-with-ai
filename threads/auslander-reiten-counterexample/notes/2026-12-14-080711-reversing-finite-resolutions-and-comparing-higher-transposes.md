# Reversing finite resolutions and computing all extensions between the truncations

Date: 2026-12-14T08:07:11+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent or owner check.

Let A be a finite-dimensional algebra over a field. Take finite right A-modules X, Y and finite left modules U, V. Write ∨ for the dual into A and stable Hom for the quotient by maps through finite projectives. Use grade including degree zero.

The [terminal regular Ext test](2026-12-05-041417-terminal-regular-ext-and-graded-detection.md) uses the last regular extension to pass between long finite resolutions and high grade. The [higher transpose note](2026-12-08-134049-higher-transposes-realize-the-cup-products-of-finite-projective-spaces.md) computes products on each higher transpose of a simple of infinite grade, and gives an unbounded converse. Here we classify modules at each finite length and use the two orders of computing Tor to compare different lengths. The application to the book is a sequence of self-orthogonal modules for which the regular target first detects failure in exactly the prescribed degree. No priority assertion is intended.

## Reversing the resolution

Let r≥1 and grade X≥r. Choose a minimal projective resolution P→X. Put

    Z_r(X) = coker(P_{r−1}^∨ → P_r^∨).

This is the transpose of Ω^{r−1}X. The dual sequence 0→P₀^∨→⋯→P_r^∨ resolves Z_r(X), by the grade condition. It is minimal since duality preserves nonisomorphisms between indecomposable projectives. Dualizing once more gives Extⁱ_{Aᵒᵖ}(Z_r(X),A)=0 for 0<i<r, and X in degree r. The module has no nonzero projective summand. A projection to one such summand Q would split from P_r^∨, giving a summand Q^∨ in ker(P_r→P_{r−1}), contained in rad P_r. A nonzero direct summand cannot lie in the radical.

Conversely suppose pd U≤r and Extⁱ_{Aᵒᵖ}(U,A)=0 for 0<i<r. With Q→U minimal of length at most r and X=Extʳ_{Aᵒᵖ}(U,A), put P_j=Q_{r−j}^∨ for 0≤j≤r. These terms give a partial projective resolution of X through P_r, exact through P_{r−1}. Dualizing back proves grade X≥r since the original Q is exact in positive positions. Delete any projective direct summand of U first. Then P_r→ker(P_{r−1}→P_{r−2}) is also a cover, using P_{−1}=X if r=1. Indeed a redundant projective summand in the source would split from Q₀ without meeting the image of Q₁ and so split from U. To see that a nonminimal surjection from a projective always has such a summand, lift to and from a projective cover. Their composite on the cover is invertible by minimality, and the kernel of the resulting retraction onto the cover is killed by the original surjection. Thus the reduced U is Z_r(X). This includes the zero case.

## The comparison

For any V, define E⁰ to be stable Hom and Eⁱ to be ordinary Ext for i>0. There is a natural vector space comparison

    Eⁱ_{Aᵒᵖ}(Z_r(X),V) ≅ Tor_{r−i}^A(X,V)       (0≤i≤r).          (1)

In positive degrees just apply Hom(−,V) to the finite resolution and identify Hom(P_j^∨,V)=P_j⊗_A V. The end at P_r⊗V computes ordinary Hom in degree zero. The next boundary from P_{r+1}⊗V, omitted by truncation, is exactly the subspace of projective factorizations. Its image consists of maps through P_{r+1}^∨ via the induced injection Z_r(X)→P_{r+1}^∨. Every map Z_r(X)→A has this factorization because the ordinary dual of the injection is the surjection P_{r+1}→ker(P_r→P_{r−1}). Sums and summands give all finite projective targets.

Now let grade Y≥s≥1 and take V=Z_s(Y). In the other argument compute Tor with the reversed dual resolution of Y. If R→Y is minimal the answer in (1) is the cohomology of

    Hom_A(R₀,X) → ⋯ → Hom_A(R_s,X)

at position j=s−r+i (zero outside [0,s]). Thus it is Extʲ_A(Y,X) at every position j<s, using zero for negative degrees. At j=s it is the cokernel of the last displayed differential. For semisimple X this is again Extˢ_A(Y,X), since all differentials of the full Hom complex vanish by minimality. No top-degree identification with ordinary Ext is assumed for arbitrary X.

In particular Extʳ(−,A) is an anti-equivalence from the indicated full subcategory of left modules, modulo projective factorizations, to right modules of grade at least r. Indeed at s=r, i=0 the stable Hom space has dimension dim Hom_A(Y,X) by (1). Extʳ kills projective factorizations and is onto on morphisms since any map Y→X lifts to a map of projective resolutions which can be truncated and dualized. Essential surjectivity was shown above. For simple X the module Z_r(X) is indecomposable, either by this duality or since any summand with zero top regular Ext must be projective by the last nonzero regular Ext test.

## A sequence of delayed tests and its products

Take a scalar simple S of infinite grade with positive self-Ext zero. For each r≥1 put Z_r=Z_r(S). Each Z_r has projective dimension r and its only positive regular extension is S in degree r. By (1), including the endpoint,

    Eⁱ(Z_r,Z_s) = k for r=s+i, and zero otherwise       (i≥0).

In particular every Z_r is self-orthogonal. In the full category on the Z_r with positive Ext and stable degree zero the compositions give precisely paths with arrows Z_{s+1}→Z_s in degree one. Indeed the exact sequence 0→Z_s→P_{s+1}^∨→Z_{s+1}→0 gives the arrow. Splicing from r to s gives the class of the identity of Ω^{r−s}Z_r=Z_s, which cannot extend across the projective at the next step, as this would make Z_s projective. Projective factorizations in degree zero act by zero also on the target side since every nonzero positive group has i=r−s<r. This proves the product assertion. In particular there is no uniform bound on how many degrees of the two ARC tests suffice for modules of finite projective dimension on this one fixed algebra.

Conversely suppose on one fixed algebra there are left modules of unbounded finite projective dimensions r with all positive regular Ext below r zero, scalar simple top regular Ext and self-Ext zero in degrees 1 through r−1. One top simple S recurs for unbounded r. Removing projectives gives exactly the Z_r(S), so grade S≥r for these r. The comparison at equal lengths gives Extⁱ(S,S)=0 for 0<i<r, proving the converse. This recovers the exceptional case of the previous unbounded test.

## Canonical implications

The finite anti-equivalence and the comparison between different lengths apply independently of characteristic. Claim 1 supplies the required S over every field. The [join and path construction](2026-12-14-075306-counting-the-projectives-through-joins-path-spaces-and-symmetric-algebras.md) of claim 153 gives such an S in characteristic zero with each prescribed order of polynomial growth s≥2. For these choices the number of indecomposable summands of the projective cover of Z_r is precisely b_r(S) since that cover is P_r^∨. Thus it grows like 2ˢ rˢ / ((2s−2)s!) as r tends to infinity.
