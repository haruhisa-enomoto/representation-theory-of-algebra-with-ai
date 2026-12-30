# Uniform convergence, two fixed points and all orbits avoiding the marked vertex

Date: 2026-12-24T13:55:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For the [operation of adding loops at one socle](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md)
we give a uniform version of the product formula and describe
which parts of the closed profile space can have recurrent
dynamics. We need uniformity in **both** modules since the
dimensions of either may be tending to infinity.

## 1. Statement

Use that note's notation: A is symmetric, T is a one-dimensional
simple at c, s its trace-dual socle element, C=A/(k s),
d=dim A, and Γ adjoins r≥100d² loops with x_i x_j=δ_{ij} s.
We assume s∈rad² A and dim Ext¹_C(T,T)≥2. Put λ>r+1 as
in the root formula there. All constants in estimates below
are allowed to depend on the fixed construction, never on
the modules. Use unnormalized outgoing profiles

    H_X(Y)=dim Hom_Γ(X,Y),       ‖h‖=sup_{Y≠0} |h(Y)| / dim Y.

For finite modules X the norm of H_X is at most |X|, where
|−| is k-dimension. Put μ(h)=h(DΓ), so μ(H_X)=|X|.
Let ℙ be the pointwise closed cone of nonnegative multiples
of H_X for modules X without projective summands. It is convex
by direct sums and rescaling, and its slice μ=1 is compact by
the preceding bound. Syzygy on the cone is denoted S. It is
a continuous linear automorphism by the cover formula and
the inverse formula by duality, since Γ is symmetric.
Write σh=Sh/μ(Sh) on the slice.

The functions a,b from the product formula extend to
continuous nonnegative linear functionals on ℙ. Thus
a(H_M) counts the asymptotic multiplicity at c in the
minimal resolution of M, and b does the same in the other
direction. There are profiles P₊,P₋ with a(P₊)=b(P₋)=1 and
constants K>0, 0<θ<1, such that

    ‖λ^{−n} S^n h − a(h) P₊‖ ≤ K θ^n μ(h),
    ‖λ^{−n} S^{−n} h − b(h) P₋‖ ≤ K θ^n μ(h)        (n≥0).              (1)

Here and below the finite-module notation a(M),b(M) drops
projective summands. For all finite modules M,N and n≥1,

    | λ^{−n} dim Extⁿ_Γ(M,N) − a(M)b(N)/a(T) |
        ≤ K θ^n |M| |N|.                                               (2)

The points h₊,h₋ obtained by normalizing P₊,P₋ are the fixed
points with size factors λ and 1/λ. On a≥δ>0 in the slice,
forward normalized convergence to h₊ is uniform exponential
in the displayed norm. The same holds backwards on b≥δ>0.

There is a residual closed invariant face

    ℱ={ h∈ℙ | a(h)=b(h)=0 }
      ={ h∈ℙ | (S^j h)(T)=0 for every integer j }.                     (3)

It has an exact description without the new loops: it is
the cone of **two-sided orbits** of syzygy on the closed
cone of all C-module profiles whose values at T are zero
at every step, with translation of the indices. In particular
the slice of ℱ can be nonempty even when no nonzero finite
projective-free module belongs to this face.

Outside the slice of ℱ, the only recurrent points of σ are
h₊ and h₋. More precisely if a(h)=0, b(h)>0 and h≠h₋,
every forward cluster point belongs to ℱ, and likewise
in the opposite direction. This is a statement about the
pointwise compact slice. The convergence estimates in (1)
hold in the stronger uniform norm.

## 2. Keeping track of the missing loop images

Use [§§2–4 of the common-limit proof](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#2-what-the-loops-do-to-a-projective-cover).
For a projective-free M we have X_n=Ωⁿ M with top multiplicity
t_n at c, its T-socle W_n of size t_{n−1}, and R_n=X_n/W_n
over C. The maps of the r loops on X_n form the row φ_n
and column ψ_n, with ker φ_n⊆im ψ_{n+1}. For n≥0 put

    e_n=dim coker φ_n,            z_n=r t_n−t_{n−1}.

The argument with functionals in §3 of that proof gives

    e_n ≤ K |M| (r−1)^{−n}.                                            (4)

Indeed start with a whole independent family of e_n functionals.
At n≥2 it produces r(r−1)^{n−2} e_n independent functionals
on the initial T-top. At n=0,1 the elementary bounds by the
initial socle and top suffice. The same estimate applies to
**any continuation** of the loop maps satisfying the kernel
inclusion.

Before φ_n is onto, the tops of X_n and R_n can differ by
l_n≤e_n copies of T since the loop images are in the radical.
The kernel of the map from the old projective part to R_n
in the proof of the recurrence is therefore

    J_n = Ω_C R_n ⊕ (Cc)^{l_n}.

The part of this kernel whose image in W_n is cancellable by
the loops is a submodule J'_n of codimension e_n. Indeed
the cover of X_n is onto, so mapping J_n to W_n modulo
the loop images is onto. Choosing a linear section over the
image of φ_n now gives, just as for the exact recurrence,

    R_{n+1} ≃ J'_n ⊕ T^{z_n+e_n}.                                     (5)

The exponent is dim ker φ_n, even when z_n is negative.

## 3. Uniform estimates on the old terms

We give details of the error estimates used to pass to limits.
For C-modules write H as above using C. For an inclusion
X'⊆X of codimension l the difference in Hom to any Y is
bounded by (d+1) l |Y| by Hom and first Ext from X/X'.
Consequently

    ‖H_{Ω_C^j X}−H_{Ω_C^j X'}‖ ≤ (2d+1)^j (d+1) l.                    (6)

In fact syzygy on outgoing profiles has norm at most 2d+1
on differences. The identity used is

    H_{ΩX}(Y)=H_{P_X}(Y)−H_X(I_Y)+H_X(Ω⁻¹Y),

where I_Y is an injective envelope, Ω⁻¹ denotes its cokernel
and P_X a cover. The sizes of both target terms are ≤d|Y|.
The cover term has norm at most one as a function of profiles:
the multiplicities are read on simples divided by their
endomorphism dimensions, and the corresponding weighted
sum of the projective Hom dimensions is |Y| by decomposing
the regular module. This proves (6) also in the nonsplit case.

Set L=2d+1. For any f=H_{(−)}(Y) with Y a C-target,
iteration of (5) and (6) yields

    f(R_n) = ∑_{i=0}^{n−1} z_i f(Ω_C^{n−1−i} T)
                  + O( L^n |M| |Y| ).                                 (7)

Indeed the initial term is bounded by d^n |M| |Y|. In the
term due to step i the error is at most a fixed constant
times L^{n−1−i} e_i |Y|, including the extra projectives
and the extra copies of T. Summing by (4) gives (7).

For Y=T we may replace the left side by t_n since their
difference is l_n. Thus the generating series of t_n for
n≥0 has denominator 1−(rz−z²)B(z) from the previous proof,
with B(z)=∑ dim Ext^j_C(T,T) z^j. Its numerator has coefficients
bounded by K L^n |M|: the extra term −t_{−1} z B(z) is
included here. The numerator is therefore bounded by K' |M|
on |z|≤2/r. Subtracting the one simple pole as in the
[proof of the root formula](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#4-an-exact-recursion-over-the-old-socle-quotient)
and bounding on that circle now gives

    t_n = a(M) λ^n + O( (r/2)^n |M| ),             0≤a(M)≤K |M|.        (8)

This includes a=0. The constants are uniform by the fixed
denominator and the numerator bound. Applying (7) again,
using d,L<r/2, gives

    H_{R_n}(Y) = λ^n a(M) F(Y) + O( (r/2)^n |M| |Y| ),                 (9)
    F(Y)=(r/λ−1/λ²) ∑_{j≥0} λ^{−j} H_{Ω_C^j T}(Y).

To see the truncation bound, sum the errors from (8) against
d^{n−1−i}|Y| and bound the omitted tail of the leading sum
geometrically. Formula (9) gives the same type of estimate
for H_{P_n}(Y) and H_{X_n}(I_Y) on arbitrary Γ-targets,
each with its own fixed leading function. Indeed the former
uses just the tops, with an l_n correction. The latter uses
only the ordinary class of X_n, which is that of R_n plus
t_{n−1} simples. These assertions use only finitely many
fixed tests and the bound by a constant times |Y| on the
coefficients.

## 4. Uniformity over all targets

We now control the terms omitted by passing from X_n to R_n.
Take a projective-free target Y and let Y_m=Ω^{−m}Y. Write
Z for its loop maps at time m, from the T-top to the T-socle.
Let Y'_m be the kernel of projection to its T-top. As in
[the calculation with commuting pairs](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#5-why-maps-involving-the-loops-give-a-smaller-error),
H_{X_k}(Y_m) differs from H_{R_k}(Y'_m) by at most the
dimension of the space of commuting pairs from the loop
maps R(k) of X_k to Z.

For a tuple Z=(V',W',L'_i) with column ψ_Z, put
GZ=(W',coker ψ_Z, the r inclusions followed by projection).
Without assuming surjectivity or injectivity one has

    hom(R(k),Z) ≤ t_k dim ker ψ_Z + hom(R(k−1),GZ)       (k≥1),         (10)

where hom counts commuting pairs. Indeed the first term
bounds the pairs with zero target component. The target
component g of any pair satisfies that g^r carries ker φ_{k−1}
into im ψ_Z by the kernel inclusion. Hence it is the source
component of a pair on the right. The induced map on
im φ_{k−1} can be extended linearly to the whole target.
This argument is valid without cutoff conditions on k or m.

By duality and the continuation assertion of (4),

    dim ker ψ_{G^j Z} ≤ K (r−1)^{−m−j} |Y|.

Indeed the dual of Z is the tuple at time m for DY and
the dual of G continues by taking the kernel of the row
and the coordinate projections. Put D₀=dim Γ. Each G raises
total dimension by a factor at most r+1, and |Y_m|≤D₀^m |Y|.
The bound (8) gives t_j≤K λ^j |M|. Thus iteration of (10)
gives

    hom(R(k),Z) ≤ K |M| |Y| ( λ^k (r−1)^{−m} + (r+1)^k D₀^m ).          (11)

All constants are uniform even before the row maps are onto.

Apply the cover identity from §3 to Γ now, shifting the
target m times. For n≥m,

    H_{X_n}(Y) =
        ∑_{j=0}^{m−1} ( H_{P_{n−1−j}}(Y_j) − H_{X_{n−1−j}}(I_{Y_j}) )
        + H_{X_{n−m}}(Y_m).

Use (9) with its stated variants on the sum, and (9) and
(11) on the last term. For each m this gives a function
F_m(Y) independent of M,n, namely the sum of the normalized
leading functions, with weights λ^{−1−j} on the first
terms and λ^{−m} on the last. The error satisfies

    |λ^{−n} H_{X_n}(Y) − a(M) F_m(Y)|
        ≤ K |M| |Y| [ (λ(r−1))^{−m}
              + (m+1) (D₀/λ)^m ((r+1)/λ)^{n−m} ].                     (12)

Here D₀≥r+1. The same bound holds on adding a projective
part to Y, using the dimension-vector estimate for that
part separately and defining its F_m by that estimate.

For fixed m, take M=T and let n tend to infinity. The
pointwise common limit from the previous note on division
by λ^n a(T) is a function P₊. Since a(T)>0, (12) gives

    ‖P₊−F_m‖ ≤ K' (λ(r−1))^{−m}.

Now take m=⌊δ n⌋ for sufficiently small fixed δ>0 that

    (D₀/λ)^δ ((r+1)/λ)^{1−δ}<1.

The error is uniformly exponentially small, absorbing the
linear factor by a slight increase of the base below one.
This proves the first estimate of (1) on finite modules.
On the right use the same estimates and duality. Converting
incoming to outgoing tests costs at most a fixed factor in
the norm: the two projectives of a minimal presentation of
a test of size m have sizes bounded by a fixed multiple of m,
as do the three injective and kernel tests in the
[conversion formula](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#6-all-targets-both-directions-and-ext).
This proves the second estimate for finite modules.
The same uniform estimates in the projective cover formula
for Extⁿ give (2), since the pointwise leading coefficient
is already known by the product formula.

## 5. The closed cone

Equation (8) makes a the uniform limit on μ=1 of the
continuous linear tests λ^{−n}(S^n h)(T). Likewise b is
the limit with inverse syzygies and the dual simple test.
These formulas extend continuously and linearly on ℙ.
All uniform inequalities extend coordinate by coordinate,
so remain true in the stated norm. We have

    aS=λa,             bS=λ^{−1}b,             SP₊=λP₊,     SP₋=λ^{−1}P₋.

The finite test T used to define the two limits gives
a(P₊)=1 and b(P₋)=1 by continuity. The opposite values
are zero by the different eigenvalues. This proves the
normalized convergence assertions since μ(P₊),μ(P₋)>0.

To verify (3) let t_j=(S^j h)(T) for all j∈ℤ. The
inclusion of §2 gives t_{j+1}+t_{j−1}≥r t_j by passage
to the limit. The dual count at time n equals t_{−n−1}
since the T-socle in degree −n is read on the preceding
cover. Thus if a(h)=b(h)=0, (8) bounds both outward
directions by O((r/2)^n μ(h)). Any positive t_j would
force at least r−1 as a growth factor in one of the two
directions after choosing a neighbor no larger than the
current term, or starting at a larger neighbor instead.
This contradiction gives (3). The converse is immediate.

For a point h of the slice with a(h)=0, b(h)>0 and h≠h₋,
one has b(σ^n h)→0. Otherwise take arbitrarily large n
with b(σ^n h)≥δ>0. Applying the uniform backward assertion
at those points forces h=h₋. Hence all forward cluster
points lie in the slice of ℱ. The reverse statement follows
in the same way. This proves the assertions about recurrence.

## 6. Identifying the residual face

Inflate C-modules by the quotient Γ→C killing s and the
new loops. On profiles the map is continuous and injective,
with inverse on its image by testing inflated targets.
Indeed every map from an inflation has image killed by
that kernel and this submodule of the target is a fixed
C-target. If a C-module X has no T in its top, its cover
over Γ and over C is identical. For a top containing t
copies of T the Γ-cover maps onto the C-cover with kernel
of size (r+1)t, and the same is true of the syzygies.
The rank error on Hom to Y is bounded by a constant times
t |Y| using the quotient estimate of §3. Thus whenever
the T-test is zero in a C-profile, the two syzygies agree
after inflation on that profile.

Conversely, for h∈ℱ all shifts S^j h are inflated profiles:
approximate by scaled finite projective-free modules and
factor out their T-socles. The scaled dimensions removed
tend to zero by (3), using the preceding cover, and the
quotients are C-modules by §2. The same Hom error estimate
applies. Consequently one obtains a two-sided orbit over
C with zero T-test throughout. Starting with such an orbit
over C, inflate all its points. Their successive syzygies
agree by the preceding paragraph. Each point belongs to
ℙ since it is the syzygy of another profile and syzygies
over Γ have no projective summands. Thus the orbit lies
in ℱ and is determined by any one term since S is invertible
on ℙ. The constructions are inverse continuous linear maps
with the pointwise topologies. This proves the description
in §1.
