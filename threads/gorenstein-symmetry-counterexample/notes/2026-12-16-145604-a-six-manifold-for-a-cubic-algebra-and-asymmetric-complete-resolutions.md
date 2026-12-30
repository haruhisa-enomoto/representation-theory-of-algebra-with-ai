# A six-manifold for a cubic algebra and the two directions of a complete resolution

Date: 2026-12-16T14:56:04+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Work over k=ℚ. Write C for a finite-dimensional connected standard
graded commutative Frobenius algebra of socle degree three. Commutative
here is in the ordinary sense. Let E be the dg algebra with C_j
placed in degree 2j, zero differential. All modules are left modules,
with derived operations unless specified. Use D for k-duality.

**Theorem.** There is a closed simply connected smooth spin
six-manifold Y with H^*(Y;k)=E as a graded algebra. For B=C_*(ΩY;k),
the category 𝒬_B=per B / D_fd(B) occurring as coefficients for the
[Gorenstein-projectives](2026-12-16-144903-all-gorenstein-projectives-as-representations-with-loop-space-coefficients.md) is the opposite of
D_fd(E)/per E. To each finite graded C-module N there corresponds
an object X_N of 𝒬_B, and one has

    Hom_{𝒬_B}(X_M,X_N[q])
        ≃ ⊕_{i+2r=q} TateExt^{i,r}_C(N,M).                           (1)

Here i is homological degree and r is the change in internal degree
of the homogeneous map. This describes composition with the reversal
from duality. Each sum is finite. Indecomposable nonprojectives in the
graded stable category stay indecomposable and nonzero. Thus the
topological coefficient includes an identifiable part of the stable
representation theory of every such cubic algebra.

**Application.** Use the cubic algebra and modules of
[Jorgensen–Şega](https://arxiv.org/abs/math/0510644v1) below. A
single connected finite-dimensional rational algebra R_Y with
finite left and infinite right regular dimensions has
indecomposable nonprojective finite Gorenstein-projectives P,Q with

* uniformly bounded dimensions of the positive syzygies of P but
  exponential growth of the negative syzygies of P,
* zero Ext^n(P,Q) for every n≥1 and dim Ext^n(Q,P)≥C₀ φⁿ for all
  sufficiently large n, where φ=(1+√5)/2 and C₀>0.

There is also an indecomposable with the two growth directions
reversed. More strongly, let τ be relative Auslander–Reiten
translation in the Gorenstein-projectives, and c=d+6 as in the
[growth theorem](2026-12-16-145252-separating-ordinary-growth-into-the-matrix-and-the-loop-space-coefficients.md). Let λ be the expanding eigenvalue
of the initial one-step embedding. For each fixed j≥1 and all m
sufficiently large,

    Ext^j(P,τᵐ Q)=0,
    dim Ext^j(Q,τᵐ P) ≥ C_j (λ φ^{c−2})ᵐ                           (2)

for a positive constant C_j. These are ordinary extension spaces.
The exponential lower bound in (2) uses the linear part of the
graded resolution. The asymmetry of the input resolution and of the
ungraded Ext pair is due to Jorgensen–Şega. The six-manifold and the
transfer to an entire category with the expanding translation explain
how that example interacts with the self-embedding.

## 1. Realizing the coefficients

A choice of functional on C₃ gives the trilinear form on C₁ from
triple products. The perfect pairings identify C₂ with the dual of
C₁, and all products are thereby specified. Choose a full lattice
in C₁ and scale the functional so that its integral trilinear form
takes values divisible by six. This only changes the identification
of the one-dimensional top with k.

Use Wall's realization theorem as stated in
[Schreieder–Tasin](https://arxiv.org/abs/1606.09237v3), local
arxiv-source.tex lines 336–351. Set the third Betti number and the
Pontryagin functional to zero. The congruence 4x³≡0 mod 24 holds by
the scaling, and any mod-two polarization condition holds as well.
This gives the required smooth spin manifold with torsion-free
integral cohomology. By Poincaré duality its rational cohomology
has the specified product. The manifold is formal by Miller's
dimension bound, recalled in [Crowley–Nordström](https://arxiv.org/abs/1505.04184v3),
massey-final.tex lines 315–318 with n=2. For the comparison of
Sullivan forms with associative rational singular cochains see
Félix–Halperin–Thomas, Theorem 10.9, recalled in
[Saleh](https://arxiv.org/abs/1609.02540v2), formality.tex line 129.

By the [based path bar calculation](2026-12-16-123608-changing-the-topology-while-keeping-the-self-embedding-fixed.md#3-splitting-off-a-based-loop-algebra-and-its-trace)
REnd_B(k) is therefore E up to equivalence. The functor
RHom_B(−,k) is a duality from per B onto D_fd(E), carrying D_fd(B)
onto per E, by the [Koszul duality argument](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md#1-the-dual-category-has-a-connective-presentation).
Indeed B is connective locally finite with one simple k, E is
finite positive with E⁰=k, and RHom_B(B,k) has just k in degree
zero and hence is the augmentation object over E. Equivalently
the double centralizer on B is the cobar of the based path bar,
complete degree by degree since the loop model has strictly negative
letters. Define a perfect lift L_N of X_N by taking the inverse
image of N regraded in degrees 2j. In particular

    H^q L_N ≃ Hom_{D(E)}(N,k[q]),
    H^q RHom_B(L_N,B) ≃ Hom_{D(E)}(k,N[q]).                         (3)

These formulas are before quotienting.

## 2. Combining the two gradings

Use a minimal graded free resolution of N over C, with step i in
homological degree i. Place a generator of internal degree u in
cochain degree 2u−i. The resulting semifree dg module resolves the
regraded N, since at every fixed internal degree it is the original
resolution in that degree. For finite graded targets M one obtains

    Hom_{D(E)}(N,M[q]) ≃ ⊕_{i+2r=q, i≥0} Ext^{i,r}_C(N,M).          (4)

Indeed the differential of the Hom complex preserves the internal
degree change, and at any fixed total degree there are only finitely
many relevant groups of cochains. Generator degrees at step i are
at least i plus a constant by minimality, whereas M is bounded in
internal degree.

Write N_l=Ω^l N for the graded syzygies, and similarly M_l.
Use right fractions M→M_l[l] in D_fd(E)/per E. Their cones are
perfect by the resolution sequences and they are cofinal since
M_l[l] has lower cohomological bound tending to infinity. Hence maps
from a fixed perfect and its shifts eventually vanish. Apply (4) to
these fractions and relabel the homological index by subtracting l.
The connecting maps preserve r. For fixed i,r the resulting groups
Ext^{i+l,r}_C(N,M_l) stabilize to TateExt^{i,r}_C(N,M) since C is
graded Frobenius. This last formula can itself be taken as the
definition of graded Tate Ext. It agrees with stable graded maps
out of Ω^i N by dimension shifting. Filtered colimits commute with
the direct sums. This proves (1), using reversal by the above duality.
The composition respects the internal grading, since shifts of
internal degree by r become cochain shifts by 2r and compositions
of the graded fractions add the two changes. Finiteness follows
from Hom-finiteness of 𝒬_B.

At q=0 this gives a finite ℤ-graded endomorphism algebra with
degree-zero part the opposite of the ordinary degree-preserving
stable endomorphism algebra. If this part is local, so is the total
algebra. Here are details. A homogeneous element of nonzero degree
is nilpotent by finite support. Products of opposite nonzero degrees
cannot be units in degree zero, since then a homogeneous factor
would have a one-sided inverse and hence be invertible. Thus the
radical of the degree-zero part together with all the other degrees
forms an ideal. This ideal is nilpotent: in a long nonzero homogeneous
product the partial sums of degrees must remain in the finite support,
so one repeats a degree enough times to produce a product of arbitrarily
many consecutive degree-zero radical blocks, impossible. This proves
the indecomposability assertion.

## 3. The graded contribution of the asymmetric resolution

Take the fourteen-dimensional graded algebra C in
[Jorgensen–Şega, §2](https://arxiv.org/abs/math/0510644v1),
local arxiv-source.tex lines 469–548, with parameter 2. Write
d_i for their differentials, using columns, and put

    L = coker d₁,        M = coker d₀*,        N=C/(t,u,v−x,y−x,z−x).

Here the star is ordinary C-duality, with free bases chosen so that
L,M are generated in internal degree zero. The columns of d₁ have
degrees 1,1,2, and

    d₀* = [ v   2x ] .
          [ y    z ]

This M is also the module used for the [rational example of weak
Gorenstein asymmetry](../../weak-gorenstein-symmetry-counterexample/notes/2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md)
(proved/agent). We use the original resolution directly. The three
modules are indecomposable and nonprojective. For L and M an
endomorphism of degree zero acts by a constant matrix on two generators.
It must preserve the span of the two linear relation columns.
For L these columns are (v,x) and (y,z), for M they are (v,y) and
(2x,z). Independence of the variables forces the matrix to be
scalar in each case. Both have genuine minimal relations, and N
is cyclic of length two over a local algebra.

The minimal free resolution of M has two generators of internal
degree i at each step i≥0 by the dual of the displayed complete
resolution in the source. Also D M is im d₁ with internal degrees
decreased by three, since D C is C with precisely that change and
ker d₀=im d₁. The resolution of D L comes from the other half of
the dual complete resolution, again of constant rank two and linear
up to a fixed degree shift.

For the exponential part we need the *degrees* of the injected
classes. In the notation of lines 618–641 and 718–787 of the source,
use A₀=k[t,u,v,x,y,z]/(u²,uy), D₀=(u,y) in A₀ and K=ker d₁ over C.
The homomorphism taking u,y to the third coordinate of the domain
of d₁ gives the injections on Tor with k there. Their domain in
step i has dimension b_i, with series

    Σ b_i zⁱ = (2+z)/(1−z−z²),

and internal degree i+1 by linearity. The injection increases internal
degree by two from the shift of the third generator. Thus Tor_i^C(k,K)
has at least b_i dimensions in degree i+3. For the same reason
Tor_i^C(N,K) has at least b_i−b_{i−1} dimensions in degree i+3
for i≥1. Indeed in the exact sequence for the length-two N, its
simple submodule lies in degree one and its quotient in degree zero.
The connecting map from Tor_i(k,D₀) to Tor_{i−1}(k,D₀) with that
internal shift has kernel of dimension at least b_i−b_{i−1}.
Carry it into the sequence for K by the injection and naturality,
then lift through the preceding Tor with N. This keeps the internal
degree. This refines the nonvanishing argument in lines 856–904.

It follows by dimension shifting that Tor_{i+2}^C(k,L) has at least
b_i dimensions in internal degree i+3. Moreover

    dim Tor_{i+1}^C(N,D M)_i  ≥ b_i−b_{i−1},

and the same estimate with b_i holds with N replaced by k. The
subscript i on the left is the internal degree, using the decrease
by three for D M. Graded k-duality yields

    dim Ext_C^{i+1,−i}(N,M) ≥ b_i−b_{i−1}.                         (5)

These dimensions have lower bounds by a positive constant times φⁱ
for i large. All the regraded groups in a fixed tail considered here
have at most exponential growth: the ordinary Betti numbers are at
most exponential by taking covers and in (4) the index i is bounded
by a constant minus q for q negative, by the degree estimate there.

## 4. Translating back to modules

Equations (3), (4) show that the negative cohomology of L_M has
bounded dimensions, while its B-dual has an exponential lower bound
in **every** sufficiently negative degree by the k-version of (5).
For L_L the roles are reversed by the calculation of Tor with L
and the linear resolution on the dual side. Hence the [two window
estimates](2026-12-16-145252-separating-ordinary-growth-into-the-matrix-and-the-loop-space-coefficients.md#2-shifts-complete-resolutions-and-the-two-ends)
give the stated growth on taking the representations S_t⊗X_M and
S_t⊗X_L, where S_t is the sink simple of T. In particular the
bounded direction is nonperiodic, since the other direction is
unbounded.

For the pair, (5) and (1) give

    dim Hom_{𝒬_B}(X_M,X_N[1−i]) ≥ b_i−b_{i−1}.

Conversely Hom_{𝒬_B}(X_N,X_M[q]) vanishes for q sufficiently
negative. Indeed ordinary positive Ext_C(M,N) is zero by
Jorgensen–Şega, lines 830–851 and 907–922. In (1) the nonpositive
Tate indices cannot contribute for q sufficiently negative: negative
syzygies of a finite graded module have generator degrees at most
i plus a constant for i≤0, by dualizing a minimal graded resolution
of its dual. Thus the possible r for a nonzero stable map satisfy
r≥−i minus a constant. Now use the 5-Calabi–Yau pairing of 𝒬_B.
It gives eventual positive vanishing from X_M to X_N, and a lower
bound by a positive constant times φⁿ from X_N to X_M in degree n
for all n sufficiently large.

For exterior products of finite T-modules with the coefficient objects
the graded maps in (1) of the [representation theorem](2026-12-16-144903-all-gorenstein-projectives-as-representations-with-loop-space-coefficients.md)
are the tensor of the two graded Hom spaces. This follows from the
diagonal formula there and perfection of the T-modules. Tensoring
an indecomposable coefficient with S_t preserves indecomposability,
since positive T-degrees in the degree-zero endomorphism algebra
give a nilpotent ideal and the quotient is the local endomorphism
algebra of the coefficient. Set P=G(S_t⊗X_M), Q=G(S_t⊗X_N[l])
for a sufficiently large fixed l. The graded endomorphisms of S_t
are concentrated in a fixed finite range of nonnegative degrees
with a copy of k in degree zero. Thus l can arrange all the stated
positive vanishing, and the lower bound in the other direction just
changes by a constant factor. Positive maps are ordinary Ext by
Gorenstein-projectivity.

Finally τᵐ replaces S_t by FᵐS_t and adds shift m(c−2). The degrees
of maps from S_t to FᵐS_t still range over a fixed finite interval
by the composition series and finite-total maps between simples.
In degree zero their dimension is dim(Fᵐ S_t)_t, of order λᵐ by
positivity of the matrix and the sink condition. Apply the preceding
estimates at the shifted degrees to obtain (2).
