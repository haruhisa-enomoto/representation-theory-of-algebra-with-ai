# A vanishing test for the two traces using tensor powers and a one-sided filtration

Date: 2026-12-26T13:16:24+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use a complete hereditary pair (C,V) over a split basic finite-dimensional
algebra A with basic core T, B=End_A(T)ᵒᵖ split, and the counterpart
(Y,Z) over B. Work with finite modules. Use the two bimodule classes
of the [trace pairing](2026-12-12-065537-trace-pairing-of-bimodules.md).
Thus W is A–B with left restriction in C and right restriction in DZ,
and U is B–A projective on the right and taking all modules into Y
and C into projectives by tensor. In particular U is also left projective.
Products below denote balanced tensor products over the intervening
algebra.

Write M=UW. If for some n≥1 the B–A bimodule

    Mⁿ U

has finite projective dimension over B⊗ₖAᵒᵖ, then

    d(W,U) = tr₀(WU) − trₚ(UW) = 0.                             (1)

Here tr₀ uses G₀(A) and trₚ uses projective classes over B.
In particular (1) holds when W is a summand of a bimodule filtered by
external products X⊗ₖL, with X in C and L an **arbitrary** right
B-module. In this case n=1 suffices. Neither L in DZ nor even the
right restriction of the whole filtered object in DZ is required.
There is a corresponding result with the sides reversed.

## The trace on a kernel and cokernel

All groups in this argument are tensored with ℚ. Put

    D₀=K₀(proj B),     D₁=K₀(Y),       j:D₀→D₁

with the map induced by inclusion. Both groups have finite rank by
the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
Tensor with W is exact from Y to mod A by

    D Tor_q^B(W,Y₀) = Ext^q_B(Y₀,DW) = 0     (q>0, Y₀ in Y).

Consequently M acts exactly on Y, and preserves projectives by the
left restriction of W. Write m₀ and m₁ for these two actions on
D₀ and D₁. The actions of WU on G₀(A) and of UW on D₁ are the two
orders of composition of the same two homomorphisms. Cancelling
the trace on im j gives

    d(W,U) = tr(m₁ on coker j) − tr(m₀ on ker j).               (2)

The bimodules Mⁿ U are right projective since their tensor functors
are exact. For X in Y there is a natural identification

    Mⁿ⁺¹ X = (Mⁿ U)(W X).

If Mⁿ U has finite bimodule projective dimension, the last object
has finite projective dimension over B. Indeed a finite projective
bimodule resolution splits on the right and gives a projective
resolution upon tensoring. A finite projective resolution of an
object in Y has its syzygies in Y. Thus taking projective Euler
classes of Mⁿ⁺¹ X gives a map a:D₁→D₀, additive by the horseshoe
lemma. It satisfies

    j a = m₁ⁿ⁺¹,        a j = m₀ⁿ⁺¹.

Both actions on the right of (2) are nilpotent. This proves (1).
The argument only needs finite projective dimension of Mⁿ⁺¹ X
for all X in Y, with no uniform bound.

## A cut in a filtered complex

Suppose a bimodule N contains W as a summand and has a filtration

    0=N₀⊂N₁⊂⋯⊂N_l=N,         N_a/N_(a−1)=X_a⊗ₖL_a

of the indicated kind. We can refine it so each L_a is simple.
For Y₀ in Y choose a minimal B-projective resolution P_•→Y₀, indexed
homologically from zero. Form the complex

    C_q = U N P_q.

For each q its filtration by U N_a P_q has projective B-modules
as subquotients, since U X_a is projective. The differential strictly
lowers filtration index, since all L_a kill its radical entries.
Consequently the terms U N_q P_q form a subcomplex, taking N_q=N
for q≥l. Its term in degree zero is zero. The quotient K is a complex
of projectives supported in degrees 0,…,l−1.

The analogous complex U W P_• augmented to U W Y₀ resolves that
module, by the Tor vanishing and exactness of U. Its augmentation
factors as

    U W P_• → C_• → K → U W Y₀.

For the last map, project the degree-zero term of C_• onto the W
summand and augment. It factors through K because the subcomplex
has zero term there. Hence U W Y₀ is a retract of K in the derived
category. It has projective dimension at most l−1, by testing positive
Ext into arbitrary modules beyond this bound.

This applies to Y₀=U S for every simple A-module S. Thus U W U has
bimodule projective dimension at most l−1. To see this take a minimal
bimodule projective resolution. It splits over the right A since U W U
is right projective. Tensoring with S gives a projective resolution over
B still minimal since the right radical of the matrix entries disappears
and the remaining entries lie in the left radical. Testing every S
detects every indecomposable projective bimodule, proving the bound.
In the zero case (1) is immediate.

The opposite version uses W with factors L⊗ₖX, L any left A-module
and X in DZ. The counterpart on right B-modules has classes (DZ,DY).
Tensor on the right with U takes all right B-modules into DV and
DZ into right A-projectives. Indeed, for a right B-module Q and
X in C, the higher Tor of Q U against X vanishes by using the
B-projective U X and left projectivity of U. For Q in DZ and arbitrary
X use U X in Y instead. Applying the proof in this orientation reverses
the signs in (1), since the projective and simple actions on opposite
sides are transposes under tensor dimension.

## Canonical implications

For the special preenvelope U in the trace pairing a count difference
therefore forces (UT)ⁿ U to have infinite projective dimension over
B⊗ₖAᵒᵖ for every n. More generally the pairing kills classes represented
by the one-sided filtrations above, even when only a direct summand
belongs to the required bimodule class. This is a sufficient vanishing
test. It does not assert that T has such a filtration.
