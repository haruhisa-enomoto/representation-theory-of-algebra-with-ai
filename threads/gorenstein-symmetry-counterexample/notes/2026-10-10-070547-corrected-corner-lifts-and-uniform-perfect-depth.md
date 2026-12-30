# Corrected corner lifts also fail over finitely presented covers

Date: 2026-10-10T07:05:47+09:00
Agent: /root; constructing proof by /root/regular_ext_construction

Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No algebra-engine computation, data output, or expanded complex allocation.

## 1. Result and precise scope

Let R be the recursive coordinate algebra over any field k, with its
specified corner endomorphism α:R→R and scalar idempotent

    e=1−uv−vu,       α(1)=uv,
    α(u)=uvtv,       α(v)=utuv,       α(t)=uvtuv.

Write r_n=α^n(e). There is no finitely presented unital k-algebra C,
unital map π:C→R, nonunital k-algebra endomorphism φ:C→C, and
idempotent f∈C satisfying

    π(f)=e,          πφ=απ.                                (1)

In particular, arbitrary corrections in ker π to the formulas for φ
do not repair the finite-cover construction. Surjectivity of π is not
needed for this theorem. It applies a fortiori to a cover.

The proof establishes more. For every map π:C→R from a finitely
presented algebra there is a common finite N such that no projective
right R-module r_nR, n≥N, is the derived extension of a perfect right
C-complex, even after a shift. Adding a finite free R-summand does not
remove this obstruction. The same N works for every complex and every
finite matrix size.

This theorem concerns the fixed recursive R and an ordinary algebra map
to it. It does not exclude a different finitely presented reset source,
nor an encoding by complexes with cancelling Euler classes, including
the phantom-valued finite-set lifts already constructed.

## 2. Exact inherited source input

The constructing source is

`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-214120-recursive-compression-is-not-finitely-presented.md`,

by /root/adjoint_construction, proved/agent over every field. Its section
“Source and finite-depth kernels”, lines 12–54, specifies all maps
below. Its section “Every invisible polynomial loses degree under
sectioning”, lines 102–129, proves the direct-limit identification (2).
These are inherited inputs; this note does not independently audit them.

Put S=k⟨u,v,t⟩ and define

    β:S→k×M₂(S),
    β(u)=(0,E₁₂),        β(v)=(0,E₂₁),
    β(t)=(0,[[t,u],[v,uv]]),       β(1)=(1,I₂).

Define A₀=S and, for N≥1,

    A_N=(∏_(0≤i<N) M_(2^i)(k))×M_(2^N)(S).

The map π_N:S→A_N applies β successively N times to the free tail.
The transition A_N→A_(N+1) fixes the finite factors and applies
M_(2^N)(β) to the tail. With J_N=ker π_N and I=ker(S→R), the source gives

    I=⋃_N J_N,        R=S/I=colim_N A_N.                   (2)

Write ψ_N:A_N→R for the direct-limit map.

The coordinate representation is R⊂∏_(m≥0)M_(2^m)(k). Let Y_m=k^(2^m)
be the corresponding left module. The coordinates of the generators
start with u₀=v₀=t₀=0 and satisfy

    u_(m+1)=[[0,I],[0,0]],    v_(m+1)=[[0,0],[I,0]],
    t_(m+1)=[[t_m,u_m],[v_m,u_m v_m]].

At coordinate N+j, the tail of A_N is evaluated by substituting
u_j,v_j,t_j into the free variables, with its outer 2^N matrix indices
retained. In particular coordinate N is entrywise augmentation

    ε:S→k,        u,v,t↦0.

The source corner isomorphism R≅k×M₂(R) and α identify α(a) with
(0,E₁₁a). Consequently r_n is zero in every coordinate except n,
where it is a rank-one diagonal idempotent. Thus

    dim_k(r_nY_m)=δ_(nm).                                  (3)

These formulas follow directly from that corner insertion and retain
the distinct graded Fock witnesses P r_n from claim25. No ungraded
identification of their internal shifts is used.

## 3. Every finitely presented input factors at one common finite depth

Present C=k⟨z₁,…,z_s⟩/(q₁,…,q_t), and choose a free polynomial
g_i∈S representing π(z_i). All finitely many q_j(g₁,…,g_s) lie in I.
Equation (2) puts them all in one J_N. Therefore

    h:C→A_N,       z_i↦π_N(g_i)

is well defined and satisfies

    π=ψ_N h.                                               (4)

One N is chosen for the algebra map itself. It does not depend on an
idempotent, projective module, complex, or later iterate. This uniformity
is the step needed for corrected endomorphisms.

Unlike the literal-polynomial proof, no chosen lifts of u,v,t have to be
fixed at this finite stage. The extra generators and the values of φ
may be arbitrary; they already belong to the one algebra C in (4).

## 4. The elementary idempotent obstruction, including matrices

If E∈M_d(S) is idempotent and ε(E)=0, then E=0. Indeed, if E were
nonzero, choose its least nonzero word degree ℓ. The assumption gives
ℓ≥1. All entries of E² have word degree at least 2ℓ, whereas E has a
nonzero degree-ℓ part. This contradicts E²=E.

Let F∈M_d(C) be idempotent and suppose π(F) has zero coordinate N.
The tail matrix E of h(F) is an idempotent in M_(d2^N)(S), and its
augmentation is exactly that coordinate. Hence E=0. The image π(F)
therefore has zero coordinate at every m≥N.

In particular no idempotent matrix over C can map to an idempotent
whose associated projective is nonzero only at a coordinate n>N.
This argument alone gives the strict threshold n>N. Section5 proves
the sharp uniform threshold n≥N, including finite free stabilization
and arbitrary perfect complexes.

For the corrected-endomorphism theorem, this elementary version
already suffices. If (1) held, each f_n=φ^n(f) would be an idempotent
and π(f_n)=r_n. Choose n>N in the fixed factorization (4). Its
coordinate N vanishes, so the argument forces all its coordinates
m≥N to vanish, contradicting the nonzero n-th coordinate in (3).
This proves the first theorem without any literal formula for φ.

## 5. Exact eventual rank law and the n≥N threshold

Let E∈M_d(S) be any idempotent, and let ρ=rank_k ε(E). For any triple
of a×a matrices U,V,T over k,

    rank_k E(U,V,T)=aρ.                                    (5)

To prove (5), the matrix E(λU,λV,λT) is idempotent over k[λ]. Its
image and kernel are direct-summand submodules of a finite free
k[λ]-module. Since k[λ] is a PID, each is free; concatenating their
bases conjugates this idempotent to a fixed diagonal matrix with 1s
and 0s. The conjugating matrix is invertible over k[λ], so remains
invertible at λ=0 and λ=1. Its rank is therefore the same at those
two values. At λ=0 the matrix is ε(E)⊗I_a, of rank aρ. This proves
(5) over every field, including finite fields; no counting of k-points
or trace argument is used.

Now let Q be a finitely generated projective right C-module. Choose
an idempotent matrix representing Q, apply h, and take its free-tail
matrix E. The value at coordinate N+j uses a=2^j. Thus

    dim_k(Q⊗_C Y_(N+j))
       =2^j dim_k(Q⊗_C Y_N)       for every j≥0.             (6)

Here each Y_m is restricted to C through π. The finite matrix factors
of A_N do not contribute to any of these coordinates. Formula (6)
holds uniformly for every finite projective and every matrix size.

For a perfect right C-complex K, represented by a bounded complex of
finite projectives, alternating sums give

    χ(K⊗_C^L Y_(N+j))=2^j χ(K⊗_C^L Y_N).                  (7)

All complexes here are finite-dimensional after tensoring with Y_m,
so the Euler characteristics are defined. Termwise Euler sums equal
cohomological Euler sums, regardless of the differentials.

If K⊗_C^L R≅r_nR[s] for n≥N, then derived associativity and (3) make
the left side of (7) equal to (−1)^sδ_(N+j,n). No sequence supported
at one index n≥N has the form 2^j times a fixed integer. For n>N,
its j=0 value is zero while its j=n−N value is nonzero. For n=N,
its j=0 value is nonzero while its j=1 value vanishes. This proves
the exact n≥N threshold.

Likewise r_nR⊕R^a has coordinate dimensions δ_(nm)+a2^m. Subtracting
the Euler sequence of the lifted free C-module C^a leaves the same
contradiction. More generally, adding any projective already lifted
from C cannot cure the obstruction. The statement does not permit
adding an arbitrary unrelated R-projective with a compensating class.

## 6. Finite-set lifts remain consistent

For a chosen finite set of r_n, the earlier finite-set presentation
can impose their polynomial idempotent relations and then yield an
undoubled phantom-valued compact lift. Its factorization depth N
necessarily exceeds every selected n. Thus the present theorem does
not contradict that construction. It explains why a single ordinary
finitely presented cover cannot accommodate all stages by any choice
of idempotent lifts, literal or corrected.

The conclusion is stronger than non-finite-presentation of R itself.
It forbids a finitely presented larger algebra carrying an idempotent
orbit over the entire specified orbit in R. The covers need not have
three generators, and their kernels need not be finitely generated.

## 7. Exact boundary for dg and phantom replacements

Formula (7) is an Euler-characteristic obstruction. It does not imply
that every nonzero perfect complex has a nonzero Euler detector.
For example, the sequence for (r_nR)⊕(r_nR)[1] is identically zero;
this proof neither constructs nor prohibits a perfect C-lift of it.

More substantively, the available nonzero smooth proper universal
phantom coefficient E has K₀(Perf E)=0. The earlier undoubled lifts
of F_n⊗E therefore have no nonzero numerical rank sequence of the
form (3) for the whole coefficient. This proof does not upgrade their
existence to a compatible infinite family or a reset, and it does not
exclude such an encoding either. A return on a finite derived encoder
would have to use those actual complexes and coherent maps, rather
than strict idempotents in an ordinary cover C→R.

Nothing here proves that every finitely presented algebra with an
outer self-corner and a compact adjoint is impossible. The argument
uses the specific filtered presentation (2) and its free-tail rank
law. A genuinely different source, or a finite derived construction
with Euler-invisible outputs, remains a separate construction task.

## 8. Handoff

The requested corrected-action cover of the fixed R is excluded, even
without prescribing φ on the three source generators. The strengthened
matrix and perfect-complex result gives a uniform finite depth for
every ordinary finitely presented input map to R. No new reset source,
finite reset kernel, eventual counit, or GSC counterexample is claimed.
