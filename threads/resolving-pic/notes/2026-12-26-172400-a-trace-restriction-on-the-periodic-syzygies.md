# Which projective generators act trivially on the periodic extensions?

Date: 2026-12-26T17:24:00+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use the [two-mark ramified algebra](2026-12-26-172400-ramification-in-deformations-of-two-marks.md) with degree four,
and its [periodic resolution](2026-12-26-172400-a-periodic-resolution-of-the-two-marks.md). Here E⁺=E₀×E is the full
auxiliary corner with idempotent e, as in the first note. Use P_s=A e_s
at the old vertices s=0,1, Q_s=B e_s, and P_{r,s}, P_{d_r} for
the projectives at the two vertices of the right B_r copy and at
the right vertex of E₀ respectively.

For either i let H_i^0,H_i^1 denote Extⁿ_A(X_i,−) in sufficiently
large even and odd degrees, respectively. The resolution gives
natural identifications with period two. Write H_i for their sum.
For a module Z form

    L_i(Z) = sum of the images of all f:P → Z with
             P projective and H_i(f)=0.

Take Z=Ω^m X_j in the tail, m≥5. The following description holds
for **each** i,j, with either the displayed resolution or the minimal
resolution.

* For m odd the image of L_i(Z) in top Z is zero.
* For m even it is exactly the second copy of the old simple at 0,
  using the coordinates on R_m in the periodic resolution. In fact
  the corresponding map P₀ → Z given by the second old row of d_m
  is killed on H_i for both i at once.

In particular the same description holds for the smaller trace with
both vanishing conditions. If X_i belongs to the left class of a
complete hereditary pair, all maps from its right class into Z have
images in L_i(Z), by precomposing with projective covers.

## Two extension tests

Write W₀=Q₀, V₀=U e₀ and P=P_f. On the quotient B the high dimensions
for the relevant modules, listed as (even, odd), are

    Q_s      (0,2),      P e_s      (0,8),      U e_s      (0,8),
    R_{bᵢ}   (1,1),      R_{aᵢ}    (1,1).

For a regular simple at another slope they are both zero. These
follow from the last formula of the periodic-resolution note. For
U e_s on restriction to the Kronecker algebra the bundle part is
a sum of four projectives and there is one regular simple per b.
The t_i-action has rank one since its composition to Φ X_i on the
appropriate column is nonzero. For the column at 1 one can also
use a linear form nonzero at all marked slopes and their preimages
to compare columns by an injection with unmarked regular cokernel.
Indeed right multiplication by the form on B has regular cokernel
at its zero, and after applying Φ the cokernel is at the image
point with no higher Tor. The same comparison holds for P between
the two Kronecker projectives, and for any nonzero linear form
there the map on odd extensions has rank at least seven since its
cokernel is a single regular simple.

Here are two tests for nonzero maps to P₀. In both use

    J₀ = (I/U)e₀,         I = V ⊗_{E⁺} W = I₀ ⊕ P,
    I₀ = V₀ ⊗ₖ D W₀.

The map H_i^1(J₀) → H_i^1(P₀) is onto with kernel of dimension at
most six. For this use the natural coinduction map

    P₀ → Hom_{E⁺}(eA, eP₀).

Its kernel is J₀. On the old component it is the action on W, factoring
through B e₀, and faithful there due to the right B_r summand. The
cokernel on that component is

    ((W₀ ⊗ D W₀) ⊕ B)e₀ / B e₀ ≅ W₀³.

On the auxiliary component the map is the identity. The coinduced
module has no extensions from X_i in any degree, by eX_i=0 and
left projectivity of eA over E⁺. Breaking the sequence in two and
using the high dimensions above proves the assertion.

As a left B-module,

    J₀ ≅ V₀² ⊕ P e₀.

Indeed in I₀ e₀=V₀³ the entry of the embedding U e₀ → I₀ e₀
obtained by evaluation at the generator e₀ of W₀ is the identity.
Eliminate that entry in the quotient. The complementary P e₀ remains
embedded.

1. Any nonzero vector θ in D(e₀ W₀) gives a map P_{d_r} → P₀
   detected by H_i. On the old submodule V₀ of the domain the map
   is the inclusion using θ into I₀ e₀ followed by projection to J₀.
   If θ(e₀)=0, projection to some complementary V₀ copy is a nonzero
   scalar. Otherwise projection to P e₀ is a nonzero multiple of
   V₀ → P e₀. That quotient has kernel the sum of the regular
   simples at the b's. The odd extension rank is therefore at
   least seven, exceeding the preceding kernel bound.
2. The map P_{r,0} → P₀ given by the unit in its B corner is
   detected on the P e₀ submodule by the same bound. The same
   conclusion applies to a nonzero scalar on that corner modulo
   T. Also, if a map P_{r,1} → P₀ has a nonzero linear form as
   its H-component in the B corner, it is detected since on
   P e₁ → P e₀ the odd extension rank is at least seven.

The submodules used in the two tests are inflated because the
reverse product of the off-diagonal blocks is zero.

## Eliminating generators

Write n=m−1, Z=ker d_n, inside the resolution term R_n. In the
auxiliary component the projection to P(n) identifies

    eZ ≅ W ⊗_B Q(n),             z ↦ (z,−z δ_n)

where the displayed arrow specifies the inverse to projection.
Every top generator of Z comes from the old terms of R_m or
its auxiliary generators at d_r and r,s with s the parity of n.

For a map from P_{d_r} any nonzero vector of eZ at this vertex
projects in some coordinate to a nonzero functional on e_s W₀.
For s=0 apply test 1. For s=1 compose with a map P₁ → P₀ given by
a linear form on which the functional stays nonzero, then apply
test 1. Such a form exists because W₀ is generated at vertex 0.

For a map from P_{r,s} nonzero on top, some coordinate of eZ has
nonzero scalar part in the corresponding B corner. Indeed the old
generators map there by the radical matrix δ_m, so cannot account
for a nonzero top generator. More explicitly a vector whose
coordinates are radical is generated by the auxiliary generators
with radical coefficients, using the displayed identification
of eZ. Project to the corresponding P_s, composing for s=1 with
a nonzero linear form to P₀. Test 2 gives detection.

For odd m lift a map P₁ → Z through R_m. If it is nonzero on top,
some component in the projection to P(n) has nonzero linear part
in B. This follows from the two rows (v,w),(0,u) of δ_m. Radical
adjustments on the old summands do not change these linear parts,
and products through the auxiliary side have zero image in B.
Precompose with the unit map P_{r,1} → P₁ and use test 2.

For even m the first old generator of R_m maps with entry t_j in
the second old component of R_n. Any nonzero scalar coefficient
there survives after projection to B, since T²=0 and radical
endomorphisms of the old projective over B are in T. Precompose
with a map from P_{d_r} given by a functional detecting t_j on W₀.
The resulting map to P₁ is given by a nonzero functional since
right multiplication on D W₀ is dual to that action. Postcompose
with a suitable form to P₀ and use test 1.

## The remaining generator

Suppose m is even. Let f:P₀ → Z be its second old row. Its old
projection to P(n) is zero, and its image is in

    K = ker(Z → Hom_{E⁺}(eA,eZ)).

Indeed its only entry is in the old component of an auxiliary
projective and the reverse product is zero. The map kills J₀, so
H_i^1(f)=0 by the proved surjectivity from J₀. We show H_i^0(K)=0,
which will finish the proof.

Write C_l for the kernel of U δ_l on U ⊗_B Q(l). The old vectors
in K are precisely pairs

    (p,l) ∈ J Q(n) ⊕ I Q(n−1),   p δ_n + image(l)=0,    l δ_{n−1}=0.

Here J=I/U, and juxtaposition of a bimodule and a projective means
tensor over B. The description follows by testing with W on the
old component, where the E e_r summand detects every nonzero B
coordinate. Lifting p to I Q(n) gives

    K ≅ (I Q(n) ⊕ C_{n−1}) /
          { (z,z δ_n) : z in U Q(n) }.

The map from the numerator sends (a,b) to (image(a),b−aδ_n).
Because n is odd, C_{n−1} consists of the first copy of U e₁
mapped into U e₀ by v and the free second copy of U e₀. This uses
exactness of the comparison resolution over B at the map t. The
two entries z=(z₁,z₂) map there as (z₁,z₁w+z₂u). Eliminate the
first entry z₁. The remaining correction z₂u is a linear combination
of the x,y coordinates of the embedding U e₁ → I₀ e₁, so can be
eliminated by a change of coordinates. The result is

    K ≅ I e₁ ⊕ U e₀ ⊕ coker(U e₁ → I e₁).

The first two terms have zero high even extensions. The same holds
for the cokernel because the map on high odd extensions is injective.
Indeed in I₀ e₁ evaluate at a form whose zero and its image under f
avoid all marks. This gives the column comparison isomorphism on
high extensions already noted. This proves the asserted vanishing.

Finally the old top coordinates survive all minimal cancellations
since every map into an old projective in the resolution has radical
entries. Removal of projective summands respects the trace by
additivity. This proves the claims for minimal syzygies too.
