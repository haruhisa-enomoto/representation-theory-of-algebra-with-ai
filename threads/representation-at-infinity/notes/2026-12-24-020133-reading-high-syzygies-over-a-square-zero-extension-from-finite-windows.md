# Reading high syzygies over a square-zero extension from finite windows

Date: 2026-12-24T02:01:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let R=Γ⋉J be finite-dimensional over k, with J²=0 and g=gldim Γ
finite. Use finite left modules, homological indices, and [1] raising
the homology degree. Put

    F=J⊗ᴸ_Γ−,       p=pd J_Γ (use 0 for J=0),         b=p+1,
    C=Γ⊗ᴸ_R X,     T_i=H_i C,                        t_i=dim_k T_i.

Take any finite module X, even of infinite projective dimension.
Write d_X(M)=dim_k Hom_R(X,M) and S d_X=d_{ΩX} using minimal covers.
We want to know what determines the high syzygies of X. The complex C
has forgotten the entries in J of every differential of a resolution.
These entries need not be negligible in rank.

## 1. A bound independent of the number of copies

Use smart truncation and put

    w=g+bℓ,          W=τ_{[n−w,n+1]} C [−n]     (truncate before shifting)

for an integer ℓ≥1 and n≥w+1. For each finite R-module M there is a
function B_ℓ(W,M), independent of n, which is a finite linear combination
of dimensions of Hom from W to **fixed bounded finite Γ-complexes**.

Here is one hypothesis for recovering the ordinary syzygy. Assume that
for some fixed h the tail τ_{≥h} C is a finite sum of complexes C_j
with integer labels. Let D_j=τ_{≥h+b} C_j. Require

    Hom_{D(Γ)}(D_i,F C_j[1])=0          unless j=i+1.                 (1)

Zero summands are allowed. One can instead require just that the lifted
map in Section 4 below have this form. Then for n>h+b+g,

    | ℓ d_{ΩⁿX}(M) − B_ℓ(W,M) | ≤ K_M Σ_{i=0}^g t_{n+1−i}.           (2)

The constant depends only on R,Γ,M. In particular it is independent
of ℓ,n,X and the number or sizes of the labels. The estimate compares
ordinary Hom dimensions, including contributions of projective summands.

Even without (1), if ℓ is invertible in k the same bound holds upon
replacing ℓ times the Hom value by the sum over all ℓ-th roots of
unity of the corresponding Hom values for twists of X, over a
splitting field. A twist scales J by that root and fixes Γ.

## 2. The comparison complex

Use a minimal projective resolution P of X and take C=Γ⊗_R P as
projective model over Γ. Thus C is minimal. As in the
[square-zero criterion](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md), the graded terms of P identify
with R⊗_Γ C, with differential the induced one plus the extension
by R-linearity of a chain map

    a:C→J⊗_Γ C[1].

Multiplication identifies JP with J⊗_Γ C. The cone of a has homology
only in degree 1, by the triangle FC→X|_Γ→C→FC[1]. This controls a
as a map in high degrees.

For a bounded-below complex of finite projectives Q let μ_n Q denote
coker(Q_{n+1}→Q_n) **after** passing to a minimal projective model.
Here are two elementary facts we will use.

* A map inducing isomorphisms on derived Hom into every simple in
  shifts n and n+1 induces an isomorphism of the two μ_n. On
  minimal models these Hom spaces are the maps out of the individual
  terms into the simple, so the two term maps are isomorphisms by
  the tops. For R this can be tested on the reductions over Γ,
  since the simples are inflated.
* For a Γ-complex with homology in degrees ≤u the Hom into a module
  in shift i is zero for i>u+g. With homology in degrees ≥v it is
  zero for i<v. Both follow by a length-g injective resolution of
  the module. Consequently, in testing a map it suffices for the
  Hom **of the cone** into simples to vanish in shifts n,n+1,n+2.
  In particular the terms C_i of the minimal reduction satisfy

      dim C_i ≤ K Σ_{j=0}^g t_{i−j}                                   (3)

  by the same Hom test and truncation. One may take a constant K
  using the finitely many simple targets and their injective terms.

Take ℓ copies of R⊗C in layers r=0,…,ℓ−1, with induced differentials
and with a going from layer r to layer r−1 whenever r≥1. Call this
complex L. The off-diagonal entries land in the ideal, so L is
minimal. We first express d_{μ_n L}(M) by the fixed tests in Section 1.

Choose a bounded bimodule resolution K• of J in nonnegative
homological degrees by terms projective on each side. For example
truncate a finite-termwise bimodule-free resolution by a syzygy
at or beyond g. Form the R-Γ-bimodule complex

    A_ℓ = ⊕_{r=0}^{ℓ−1} (R⊗_Γ (K•)^{⊗_Γ r})[r]

with the usual shifted differentials and extra differential from
layer r to r−1 given by augmenting the first K• to J and multiplying
it into R on the right. The augmentation is a chain map, consecutive
shifts give anticommutation and J²=0 kills the two-step composite.
All terms are finite projective over R on the left. We tensor this
complex on the right with projective representatives.

After reduction, A_ℓ⊗_Γ C has layers E_r=(K•)^{⊗ r}⊗_Γ C[r]
representing F^r C[r]. Its off-diagonal map from E_r is the canonical
quasi-isomorphism

    a_r:E_r→J⊗_Γ E_{r−1}[1]       (r≥1).

Indeed the remaining factors form a bounded-below projective complex
on the left. Recursively set u₀=1 and

    u_r=a_r⁻¹ (F u_{r−1})[1] a : C→E_r.

The cone of u_r has homology in degrees ≤1+(r−1)b for r≥1.
This follows from the cone of a, the composition triangle and the
upper amplitude b of F[1].

These maps lift to a comparison L→A_ℓ⊗_Γ C. Choose chain representatives
of the u_r. The squares commute up to homotopy because the sources
are bounded below projective. Extend the u_r by R-linearity and
correct the map from r to r−1 by an R-linear extension of the
homotopy into J⊗E_{r−1}. Indeed the discrepancy in the chain map
equation is a_r u_r−(J⊗u_{r−1})[1] a, the differential of that
homotopy up to sign. All further products with off-diagonal terms
vanish by J²=0. The reduction is the direct sum of the u_r. By the
two facts above,

    μ_n L ≅ μ_n (A_ℓ⊗_Γ C)             for n≥w+1.                     (4)

## 3. Fixed tests in a window

Replace C first by τ_{≥n−w} C, then project to τ_{[n−w,n+1]} C.
The first comparison has cone supported in degrees ≤n−w−1. On applying
the reduced sum of F^r[r] the upper bound increases by at most
(ℓ−1)b. The second comparison has cone supported in degrees ≥n+3,
a bound unchanged by these functors. The tests of Section 2 apply to
both comparisons. Thus the right side of (4) is isomorphic to
μ₀(A_ℓ⊗_Γ P_W) for a projective model P_W of W.

Define B_ℓ(W,M) as the dimension of Hom from this last module to M.
To see the test assertion directly, put

    h_i(V)=dim Hom_{D(Γ)}(W,Hom_R(A_ℓ,V)[i]).

By adjunction these are the derived Hom values from A_ℓ⊗_Γ P_W.
On a minimal R-projective representative Q, the multiplicity of
the cover of a simple U in Q_i is h_i(U)/dim End(U). Thus
c_i=dim Hom_R(Q_i,M) is given by such tests too. Starting at the
lowest degree, the ranks of the Hom differentials give

    B_ℓ(W,M) = h₀(M) + Σ_{i<0} (−1)^{−1−i} (c_i−h_i(M)).

Indeed the required kernel at zero contains the degree-zero
cohomology and the preceding image in its dimension count.
One can start the sum at −w since W is supported in degrees ≥−w
and the bimodule complex uses nonnegative degrees.

These tests on W are continuous linear functions of d_X for fixed n,ℓ.
For detail, compute C with the functorial free resolution beginning
with R⊗_k X→X and iterating on kernels. In a fixed range only finitely
many terms are used. Smart truncation and Hom into a bounded finite
injective Γ-complex use just finite sums, kernels and cokernels of
natural maps, including the final cohomology. On finite R-modules
the resulting dimensions are finite linear combinations of Hom
coordinates. Indeed these are coherent functors, starting with
copies of the underlying vector space or its dual. Finitely presented
functors on the finite module category are closed under kernels
and cokernels and admit finite representable resolutions by taking
the kernel or cokernel of a presenting module map. Equivalently
dualize to use contravariant functors throughout when the final
test is contravariant. This is the same argument as for
[syzygy in coordinates](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).

## 4. Closing and cutting the line

Complete L to a cyclic array L° by adding a from 0 to ℓ−1, using it
on the diagonal for ℓ=1. This is still minimal. Its degree n+1
differential differs from that of L on only one copy of R⊗ C_{n+1}.
The two Hom kernels in degree n therefore differ in dimension by at
most dim Hom_Γ(C_{n+1},M|_Γ). Apply (3). If ℓ is invertible in k,
diagonalizing the cyclic permutation over a splitting field makes
L° a sum of resolutions with a multiplied by the ℓ-th roots. These
give exactly the twists up to permutation, by applying the twisting
automorphism or its inverse to entries. Extension of scalars preserves
the tops of the resolutions since their radical entries stay in a
nilpotent ideal. This proves the averaging assertion.

Under (1), in arbitrary characteristic, we now show

    μ_n L° ≅ (Ωⁿ X)^{⊕ℓ}.

We give the details because C by itself does not specify a.
Use minimal Γ-projective representatives for
D=τ_{≥h+b} C and E=τ_{≥h} C, split according to the labels. The
canonical inclusion i:D→E is diagonal by truncation. Use a diagonal
chain representative. Write v:E→C for the other inclusion. The maps
i,v are isomorphisms on terms in degrees n,n+1 by minimality and
the upper bounds on their cones. The map a v i lifts to

    a':D→J⊗_Γ E[1]

in the derived category. Indeed the cone of Fv[1] is supported in
degrees ≤h+b−1 and D is supported in degrees ≥h+b. By (1) take a
chain representative of a' with only entries from i-th label to
(i+1)-st label. We use here the subscript i as an integer, independent
of the inclusion map i.

In the presentation in degrees n+1,n, one can now use the differential
of D and this a' in place of C and a. More explicitly identify the
terms by v i. The transported additional entry in degree n+1 is
the one from a' with its target identified by i_n⁻¹, up to a sum of
the form

    (J⊗d_{n+1}) H_{n+1} + H_n d_{n+1}

with either sign on the terms, where d is the differential of D.
This follows by taking a homotopy between a v i and (J⊗v)[1]a'
and transporting its adjacent components by the term isomorphisms.
Either error can be removed by invertible row or column operations
over R, adding a map with image in J times the term. Products with
other added entries are zero. The same operations work with copies
and a permutation on the additional entry.

Thus the diagonal part preserves labels and the extra part increases
the label by one. A cyclic permutation on the extra part is removed
by changing the bases of the copies by successive powers of that
permutation, one power for each label on both sides. Explicitly if
Π is the permutation, use Π^j at label j, so Π Π^j=Π^{j+1}.
This identifies the presentation with ℓ copies of the original one.
Together with (4), the calculation of B_ℓ and the rank bound for the
removed entry this proves (2).

## 5. A consequence for two-sided sequences

Let a syzygy-closed class of modules satisfy the hypothesis of (1)
with uniform h. Work in the closed cone generated by their d_X.
For an orbit (d_t) indexed by t∈ℤ with S d_t=d_{t+1}, apply (2)
at d_{t−n}. The term t_{n+1−i} there is just the evaluation of
t₁ on d_{t−i} for n≥g, by dimension shifting. These finitely many
quantities are independent of ℓ and n. The evaluations make sense
by continuity, as in Section 3. Consequently the values of d_t(M)
are recovered as

    lim_{ℓ→∞} ℓ⁻¹ B_ℓ(W,M) evaluated on d_{t−n},

taking any sufficiently large n=n(ℓ). For each ℓ this uses only
fixed derived tests on a finite window, at a cost in accuracy bounded
by a constant times 1/ℓ. The same holds for any orbit in a cone on
which the averaged tests in Section 1 agree with the untwisted ones,
using ℓ prime to the characteristic.
