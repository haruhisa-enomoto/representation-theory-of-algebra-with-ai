# Zero radius and quadratic logarithmic cost over every field

Date: 2026-12-24T05:06:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix any field k and a prime ℓ≥7 different from its characteristic.
For a finite-dimensional algebra A on the left use

    b_n = sup |Ωⁿ X|/|X|,            D_n = min {|X| : pd X=n},

using nonzero finite modules X of finite pd and k-dimensions.

**Theorem.** For each sufficiently large integer a there are connected
split basic finite-dimensional algebras over k with

    −log b_n = (log ℓ) n²/(2a²) + O(n),
     log D_n = (log ℓ) n²/(2a²) + O(n).                                (1)

In particular finite projective dimensions are unbounded with
radius zero, and their maximum up to dimension N is

    a √(2 log N / log ℓ) + O(1).

One can independently select any of the following three cases for
the finite-pd cone.

* There is no nonzero two-sided orbit.
* There are numerical predecessors of a nonzero projective at
  every step, compatibly, but no such sequence of actual modules.
* There is such a sequence of actual finite modules.

All examples have radical eighth power zero, right little and big
finitistic dimensions zero and Δ_A=0. The leading terms (1) persist
under k-linear bounded derived equivalence. The presentations used
for this result are over the prime field.

## 1. Forcing a nonzero subspace with a bounded error

We use a construction of serre_proof, [partial injective tests](../../gorenstein-symmetry-proof/notes/2026-12-04-215638-partial-injective-tests-without-finite-matrix-representations.md)
(proved/agent), in the [version over all fields](2026-12-24-023847-three-undecidable-tests-on-periodic-bricks-over-one-fixed-self-injective-algebra.md#3-three-components-of-the-coefficient-algebra).
For units x,y and a further letter z put

    D₁=yx²y⁻¹−x³,          D₂=([x,yxy⁻¹]−1)z−1

with group commutator. On finite vector spaces D₁=D₂=0 forces
the space to be zero. Indeed the second equation makes the
commutator minus identity invertible. Reduce the matrix entries
and inverses over a finitely generated subring to a finite field
as in Section 2 of the all-fields version. The order n of x then
has gcd(n,2)=gcd(n,3)=1, so y normalizes the cyclic group of x,
a contradiction.

Conversely on every finite-dimensional space one can achieve
rank D₁, rank D₂≤32. To spell out the slight uniformity needed
here, on dimension 6m use the permutations U,V in the cited proof
for **any** m≥1. Their commutator acts on six copies of ℤ/m by
translations by ±1 or ±2, so has at most twelve cycles. Joining
the two cycles of U and three of V gives conjugate permutations
x and yxy⁻¹ with changes on at most two and three points. Thus
D₁ has rank ≤12 by U³=V². The change of the commutator has rank
≤10, giving nullity ≤22 after subtracting the identity. A partial
inverse gives rank D₂≤22. Pad by fewer than six dimensions with
the units acting by the identity and z by zero.

Let q be an operator commuting with the above letters and an
idempotent u. Add four letters r_i,l_i (i=1,2) commuting with q
and impose

    (q−1)D_i = r_i u l_i.                                               (2)

On a nonzero generalized q-eigenspace of eigenvalue different
from 1 these relations force u to have nonzero image. Conversely
on a space over any field where q is scalar and u has rank ≥32,
the preceding matrices work, factoring the two errors through u.
This is the reason to require just a nonzero image on the one
hand and to provide a fixed amount of room on the other.

## 2. Passing to the next layer

We give a finite presentation of a unital algebra and a substitution
σ. Use s,t with sts=s, tst=t, e=ts, u=st. Take q invertible, commuting
with u, and require

    q^ℓ s=s q,           t q^ℓ=q t.                                    (3)

Use (2) including the commutations just specified. Add a letter w
commuting with q with

    (q−1)w=w(q−1)=u,           wu=uw=w.

Thus u vanishes on the generalized weight 1. Add a unit A₀ and
a letter B₀ commuting with q, with

    B₀ A₀=q A₀ B₀,           B₀ u=u.                                  (4)

All units have inverse letters. To ensure that compression gives
a substitution, use the [encoding by blocks](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md#1-the-relations)
with b,c,d and the list z_i of u and all letters other than s,t,
including b,c,d. For completeness choose R with R² at least
the list length, take distinct pairs (α_i,β_i) in {0,…,R−1}²,
and impose

    w₀=c^{R−1}b^{R−1},       p_i=w₀ c^{α_i} d b^{β_i} w₀,
    s z_i=p_i s,              z_i t=t p_i.                             (5)

Here w₀,p_i are expressions. We can take R=5 in this presentation.
No commutation between b,c,d and q is needed. Then e commutes
with every z_i. By Section 2 of the encoding proof the assignments
1↦e and a↦eae on generators define σ. Indeed s'=e s, t'=t e
and s't'=e u e. Relations solely in the z_i compress as products,
(3) compresses since q commutes with e, and (5) compresses by
the same calculation. The presented algebra has a character with
e=0. Set q and all other units to 1 and the remaining letters to 0.

Write T(V)=eV with action via σ. On a finite module over an algebraic
closure let V_λ denote the generalized q-eigenspace. The maps s,t
identify eV with uV interchanging q on the former with q^ℓ on
the latter by (3). Thus

    dim (T V)_μ = Σ_{λ^ℓ=μ} dim uV_λ.                                  (6)

By (2), every nonempty weight λ≠1 forces the weight λ^ℓ on TV.
On a terminating V this means every weight has order ℓ^j for some
j≥0. For j≥1 and λ of order ℓ^j the translates

    A₀^i uV_λ,              0≤i<ℓ^j

are independent. Indeed (4) puts them in the distinct generalized
B₀-eigenspaces of eigenvalues λ^i. Let v_j denote the dimension
summed over all weights of order ℓ^j. Equation (6) gives

    v_j(TV)≤ℓ^{−j−1} v_{j+1}(V).                                       (7)

Since u vanishes at weight 1, there is no extra term at j=0.
Consequently the supremum c_m of |T^m V|/|V| on nonzero finite
terminating modules satisfies c_m≤ℓ^{−m(m+1)/2} over k as well.

## 3. Realizing the bound over k itself

Choose a tower of roots λ₀=1 and λ_j of order ℓ^j with
λ_j^ℓ=λ_{j−1} in an algebraic closure and put K_j=k(λ_j).
For j≥1 the degree [K_{j+1}:K_j] divides ℓ. Indeed K_j contains
the ℓ-th roots of unity and the splitting field obtained by one
ℓ-th root has Galois group a subgroup of those roots.

Use W₀=K₁^{32} as a k-space with q=1, u=0. At stage j≥1 take
W_j equal to ℓ^j copies of W_{j−1}, viewing W_{j−1} as a K_j-space
of dimension ≥32. The scalar action of K_j on W_j extends to a
K_{j+1}-space structure of dimension ≥32 by the degree observation.
We need the extension only to form the next level. No linearity
of all earlier operators over that extension is assumed.

Use V(m)=⊕_{j=0}^m W_j. Let q act on W_j by λ_j. Use first block
inclusion for s, projection back for t, zero where a level is
missing. Thus u projects onto the first block for j>0, and (3)
holds since the extension structures agree. Choose w by inversion
on u. On W_j, j>0, take A₀ cyclically permuting the blocks and
B₀ acting by λ_j^i on block i, starting at i=0. This gives (4).
Use (2) over K_j since the first block has dimension at least 32
there. On W₀ take the character values for the operators other
than s,t. On each W_j with j>0 take b,c the forward and backward
shifts on the first R blocks, zero elsewhere, and place z_i of
the preceding level in entry (α_i,β_i) of d, with zero-based
indices and other entries zero. As w₀ projects onto the first
block this is (5), even for merely k-linear entries.

Thus e keeps exactly the levels before the last and

    TV(m)≅V(m−1),       TV(0)=0,       |W_j|=|W₀| ℓ^{j(j+1)/2}.

In particular log c_m=−(log ℓ)m(m+1)/2+O(1), since V(m) realizes
the bound up to a constant factor.

## 4. Consequences for ordinary algebras

Use [identical actions](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) with a=d+1 for the
first case, and [two different actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md) with
a=d and p=2 or 1 for the second or third. In each case further
shifts allow every sufficiently large a. The [moment theorem](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md)
gives the absence of nonzero orbits in the first case. In the
others Section 2 of the two-action proof gives the compatible
predecessors with the asserted integrality distinction.

For b_n use the upper bounds there by an exponential times
c_{⌊n/a⌋−O(1)}. For the reverse use b_{am}≥C c_m with m=⌈n/a⌉
and b_{am}≤b_n b_{am−n}, the second factor bounded. For D_n use
D_n≥1/b_n and take the inflated modules N(V(m)) of pd between
am and am+O(1) down to n by a bounded number of syzygies. This
gives (1). Inverting the two quadratic bounds gives the stated
additive O(1) error. The [shift comparison](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md#invariance)
proves derived invariance. Apply the [extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
to obtain the remaining assertions, using the radical bound in
[the implication theorem](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md#3-all-assignments).
All comparisons here allow a bounded change of index.
