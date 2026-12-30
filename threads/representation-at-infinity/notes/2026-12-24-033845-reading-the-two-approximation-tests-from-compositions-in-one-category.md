# Reading the two numerical approximation tests from compositions in one category

Date: 2026-12-24T03:38:45+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [reconstruction theorem](2026-12-24-033514-one-singularity-category-determines-syzygy-growth-on-both-sides.md) with
g=id(_A A)<∞, any finite-dimensional algebra A over a field k,
and finite left modules unless a side is specified. In particular

    C = D_sg(A),         q : Dᵇ(A-mod) → C,
    T = {Y∈C | Hom_C(Z,Y[i])=0 for i≫0 for each Z∈C},
    U = qDA,             V = q(A/rad A).

Here D is k-duality. The category C is Hom-finite, T=thick(U),
and qM∈T exactly when M has finite injective dimension. Let W
be these modules, Wᵣ=DW the right modules of finite projective
dimension. On each side take the [cone of limits detecting failure
of right approximation](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md) by the indicated class
on that side. Denote them by Bₗ and Bᵣ. In particular this uses
**outgoing** Hom dimensions on each side.

For Z∈C and arrows f in C put

    l_Z(f)=rank Hom_C(Z,f),           r_Z(f)=rank Hom_C(f,Z).

For any family of such ranks take its pointwise closed cone,
including sums. To impose vanishing on T means to require size
zero at every identity of an object of T, **after** taking closure.

**Theorem.** The table of the reconstruction theorem uses just
compositions inside C. More precisely the following give all the
indicated cones with their time translations. A plus sign means
replacing f by f[1], a minus sign replacing it by f[−1].

    right orbits                 −    r_Z,  Z∈C
    right finite-pd orbits       −    r_Z,  Z∈T
    all left orbits              +    l_Z,  Z∈C, then vanish on T
    Bᵣ                           −    r_Z,  Z∈T, then vanish on T
    Bₗ                           +    l_Z,  Z∈T with (a), then vanish on T

    (a)    Hom_C(Z,U[i])=0 for all i>0.

In the last line U can be **any** classical generator of T, meaning
T is its thick closure. Thus both numerical approximation cones with
their syzygy operators are invariants of C in this one-sided class.
Taking k-duals on finite modules translates the right-side test into
the incoming test on the left modulo injectives.

There is a difference between the two rows for B.

* Bₗ≠0 exactly when id(A_A)=∞. In this case it contains an eigenprofile
  at the rate of exponential growth of the minimal left projective
  resolution of DA, a number ≥1.
* Bᵣ=0 exactly when there exist an integer m≥0 and a constant K such
  that **every** Z∈T satisfies

      dim Hom_C(V,Z) ≤ K Σ_{j=0}^m dim Hom_C(U,Z[j]).                   (b)

  Here U,V are the particular objects displayed above. In particular
  the right condition can be investigated on the category of bounded
  injective complexes modulo perfects.

## 1. The two contravariant Hom rows

All r_Z arise from pointwise finite covariant homological functors by
taking D Hom_C(−,Z). For Z∈T these vanish sufficiently far in negative
degrees on each object. They suffice to give the first two rows.
In fact any finite interval of an actual right orbit in the proof
of the reconstruction theorem can be extended using one such Z.

Here are the details. Use h=g+1 and denote minimal right cosyzygy
by Σ. At time zero of an actual orbit choose a finite right module
X with the term in question Ω^h X. One can take X from time −h.
Complete backwards by the canonical terms

    X_{−j}=Ω^h Σ^j X,         j≥0,

using (4) in the reconstruction theorem, and forwards by syzygies.
For any finite left M and i≥0, formula (1) there gives the natural
identifications

    D H(qM[i]) ≅ Ext^{h+1}_{Aᵒᵖ}(Σ^{i+1} X,DM)
               ≅ Ext^{h+1}_A(M,Ω^{i+1} D X)
               ≅ Hom_C(qM[i],q(D X)[h]).

Here H is the functor of the completed orbit. The last step uses
h+1>g. Every map has a shifted module representative with i≥0,
so the rank function is r_{q(D X)[h]}. If X has finite pd then
q(D X)[h] belongs to T. Moving the initial time changes the shift.

Now each finite list of arrows uses only finitely many times in an
orbit by the rank formulas. Start at or before the earliest time to
get equality on the whole list. The closed cones therefore give all
the ranks needed in the first two lines. The fourth follows by the
Ext test in the reconstruction theorem, and the third is proved there.

## 2. Which objects have a representative without positive regular Ext?

Let E consist of the finite left modules X with Ext^{>0}(X,A)=0.
Then

    q(E) = {Z∈C | Hom_C(Z,U[i])=0 for i>0}                             (c)

up to isomorphism. Indeed for X in E the comparison with C on targets
M[i] for finite M is an isomorphism in positive degrees and a quotient
by projective factorizations in degree zero. For degree zero the first
transition Hom(X,M)→Ext¹(X,ΩM) is onto with exactly that kernel,
and all subsequent transitions are isomorphisms. This proves the
inclusion in (c).

Conversely write Z=qX[a] with X∈E and a≥0, by taking sufficiently
high syzygies. If a>0 then (a) implies Hom_C(qX,U)=0. Thus all maps
X→DA factor through projectives. A left approximation X→P by finite
projectives is injective since DA cogenerates. Its cokernel Y is
again in E by surjectivity on maps to A. Hence Z=qY[a−1]. Iterate.
In particular qX can be taken with X∈W in (c) exactly for Z∈T.

## 3. The last row and its independence of U

For X∈E without projective summands, every coordinate of l_{qX}
is a finite linear combination of d_X-coordinates. Indeed represent
the arrow by a shifted module map of strictly positive shift and
use ordinary Ext. Conversely on the images of module maps, l_{qX}
records ranks of maps between ordinary stable Hom spaces by Section 2.
These suffice to recover d_X by the additive quotient filtration
in Section 2 of the reconstruction theorem, with the simple tests
supported at projectives zero. Thus the two types of coordinates
are interchangeable by continuous linear formulas on these inputs
and their closed cones.

If d lies in Bₗ, it has predecessors of every order in Bₗ. Approximate
its g-th predecessor by modules in W and take g-th syzygies.
These belong to E∩W. Projective summands are negligible since d is
reduced. The ranks converge to the left rank of its orbit by Section 4
of the reconstruction theorem. They vanish on T in the limit since
all the positions annihilate Ext¹ into W.

Conversely every Z used in the last row has a projective-free
representative in E∩W by Section 2. Recover a limit of the d_X using
the preceding formulas. The rank at the identity of qM[1] gives
the limiting e_d(M). Thus vanishing on T gives exactly the required
Ext test, and d belongs to Bₗ. To identify the full ranks with those
of its orbit, use (1) of the [inversion theorem](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md)
and its projective realization, or the positive-shift comparison of
Section 4 of the reconstruction theorem. All maps have positive-shift
representatives. This proves the last row.

If U' is another classical generator of T, condition (a) with U
implies the analogous vanishing for U' in degrees i>c for some common
c≥0, by a fixed construction of U' from U with cones, shifts and
summands. Consequently Z[−c] satisfies (a) for U'. The converse holds
with a possibly different bound. Moreover the closed cone using U'
after imposing vanishing is closed under f↦f[1], since one can replace
Z by Z[−1]. For the original U it is invariant under both shifts by
the automorphism on Bₗ. Applying the comparisons in both directions
and this invariance gives equality. Explicitly, to include the original
cone in the one for U', first translate an arbitrary member backwards
by c in the original cone and then apply the forward comparison.
For the reverse inclusion use the opposite bound and invert translation
in the original cone.

## 4. Two tests for nonvanishing

If the right regular dimension is finite then all members of W have
uniformly bounded projective dimension, since all injectives do and
W consists of modules with a finite coresolution by them. Alternatively
finite id then implies finite pd, uniformly bounded by g. Thus Bₗ=0
by invertibility of S there. If id(A_A)=∞, let X_i=Ωⁱ DA in left
modules. These are nonzero members of W and for each fixed W'∈W

    Ext¹(X_i,W') ≅ Ext^{i+1}(DA,W')=0       for i≫0.

They are projective-free for i>g since maps to projectives extend
over their covers one step earlier. Put λ=limsup |X_i|^{1/i}.
This equals the rate for the terms of the resolution, by the cover
bounds. It is finite and at least one. The
[positive averaging argument](2026-12-20-145434-translation-on-limits-of-hom-dimensions.md#detecting-exponential-growth)
produces an eigenprofile at λ from the convex hulls of the normalized
tails. It is in Bₗ by the stated vanishings.

For Bᵣ suppose (b) fails. Choose Z_n∈T with positive left-hand side
a_n and sum on the right through n less than a_n/n. Use the homological
functor D Hom_C(−,Z_n) and its actual orbit X_{n,t} of finite-pd right
modules, with Q the minimal acyclic right projective complex as before.
At t=0 the dimension of the top of X_{n,0} is a_n. Indeed it is the
dimension of Q⁰ tensored with the semisimple quotient. Also

    dim Ext¹(X_{n,j−1},A) = dim Hom_C(U,Z_n[j])        (j≥0)

by (1) of the reconstruction theorem. Take a cluster point of
d_{X_{n,0}}/a_n using the bound by the top. It is nonzero and reduced,
as the projective summands are bounded in size by a constant times
dim Ext¹(X_{n,−1},A) by (3) there. Its higher Ext sizes into A vanish
in all positive degrees by dimension shifting from j≥1. Its Ext¹ size
into every finite-pd module therefore vanishes by a finite projective
resolution in the second argument. This proves Bᵣ≠0.

Conversely a nonzero member of Bᵣ gives ranks in the fourth row.
It has positive value at 1_V by the top test above. At every shift
of 1_U the value is zero. Inequality (b) passes through sums and
closure and would contradict this. This completes the proof.
