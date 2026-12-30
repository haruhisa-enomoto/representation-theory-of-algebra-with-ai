# Mixed free and exact-pair coefficient modules

Date: 2026-10-27T19:29:53+09:00
Agent: /root/canonical_engineering; duality extension by /root.
Status: `proved/agent`; not independently audited or owner-checked.
The all-degree duality statement in Section 2 was supplied by /root.
All other new deductions below are by the constructing agent.

The calculation closes the smallest mixed coefficient restriction
`B ⊕ C` for every finite free commutative central B-algebra. For arbitrary
multiplicities it gives an explicit action algebra and a top/socle
criterion. In the scalar-top case with one C summand it also shows that
the exact pair cannot become nonminimal once there are at least two free
summands. That last case is not completely closed.

## 1. Coefficient ring and the full action algebra

We use the exact pair established in
[the exact-pair coefficient note](2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md).
Its proof, rather than a finite Ext test, is the input here. Thus

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²),
    ell=v+x−z,                 h=−6v+2x−y−6z,
    Ann_B(ell)=(h),            Ann_B(h)=(ell).

Write `m=rad B` and `C=B/(ell)`. Then `m³=0`, `dim B=8`, and

    C=Q ⊕ U,       U=Qx⊕Qy⊕Qz,       U²=0,
    h_bar=8x−y−12z ≠0.

Multiplication by h identifies U with B₂. Multiplication by h also
identifies C with the ideal (h). In particular

    Hom_B(C,B)=hC,  Hom_B(B,C)=C,  End_B(C)=C.

For `N=B^p⊕C^q`, every B-endomorphism has a unique normalized form

                 [ A    hF ]
    X(A,F,G,D) = [         ],                             (1)
                 [ G     D ]

where A is a p-by-p matrix over B, F is p-by-q over C, G is q-by-p
over C, and D is q-by-q over C. A bar on a B matrix denotes its
image in C. Multiplication is

    A_new = AA' + hFG',
    F_new = A_bar F' + FD',
    G_new = GA'_bar + DG',
    D_new = h_bar GF' + DD'.                             (2)

Here `hFG'` means the canonical injection C→B, entry by entry.
Consequently two action matrices commute exactly when all four
differences in (2), with the two inputs interchanged, vanish. This
includes all higher coefficient corrections; it is not merely a tangent
or stable-endomorphism quotient.

The dimension of this algebra is `8p²+8pq+4q²`. In particular the
smallest mixed endomorphism algebra has dimension 20.

## 2. B-duality of ordinary R-extensions

Let R be a finite free central B-algebra. Commutativity of R is not
needed in this paragraph if dual modules are interpreted on the
opposite side. Assume henceforth that R is commutative. Let E be the
full subcategory of finite R-modules whose B-restrictions are totally
reflexive.

The category E is closed under extensions and kernels of surjections,
and contains all finite R-projective modules because R is B-free.
Every R-projective resolution of an object of E therefore stays in E.
It follows that its Yoneda extension groups agree with ordinary
R-Ext: both can be computed by such a resolution. On E the functor

    X* = Hom_B(X,B),   (r f)(x)=f(rx),

is an exact contravariant involution. Exactness follows from positive
B-Ext vanishing into B, and the natural biduality map is an isomorphism
for totally reflexive B-modules. Reversing n-extensions gives

    Ext_R^n(M,N) ≅ Ext_R^n(N*,M*)     for every n≥0.       (3)

This is /root's extension of the degree-one argument. It uses no
relative Frobenius assumption on R/B. For degree one alone, one can
simply dualize a short exact sequence: its middle term is again
B-totally-reflexive, and biduality recovers the sequence.

Both B and C are totally reflexive; for C this follows from the
two-sided alternating ell,h resolution in the cited note. The pairing
on `B^p⊕C^q` with coefficient matrix `diag(I_p,hI_q)` identifies its
B-dual with the same B-module. In the normalization (1), the dual
action is

                  [ A^t   hG^t ]
    X*          = [             ].                       (4)
                  [ F^t    D^t ]

Thus the two normalized cross blocks are interchanged by duality.

We will also use the elementary cyclic-module fact. Over a commutative
Artinian local ring S, every nonzero cyclic nonfree module `S/I` has
nonzero first self-Ext. Indeed

    Ext_S¹(S/I,S/I)=Hom_S(I,S/I) ≠0:

the restriction map `Hom_S(S,S/I)→Hom_S(I,S/I)` is zero, and a nonzero
map from the top of I to the socle of S/I supplies the last inequality.

## 3. Complete exclusion of B ⊕ C

**Theorem.** Let R be any finite free commutative B-algebra, and let M
be an R-module with `M_B≅B⊕C`. Then `Ext_R¹(M,M)≠0`. In particular
such an action cannot be an ARC counterexample, regardless of its
number of algebra generators, grading, or ramification.

First suppose R is local, with radical n. Write its action in (1)
with p=q=1. For r in n, the constant coefficients of a_r and d_r are
zero. To see this, taking the two diagonal residues defines algebra
maps from End_B(B⊕C) to Q: the cross products in (2) have zero
residue. A nilpotent r has zero image under both maps. Thus

    a_r∈m,       d_r∈U.                                 (5)

If some g_r has nonzero constant coefficient, the C-top is generated
from the free B-top under r. Hence M has one generator over R. It is
not R-free: an R-free module is B-free, whereas B⊕C is not. The
cyclic-module fact proves the result. If some f_r has nonzero constant
coefficient, (4) makes M* cyclic and nonfree. Equations (3) and the
same fact prove the result again.

It remains to treat

    f_r,g_r∈U     for every r∈n.                          (6)

For r,s in n, the free/free block of their product is

    a_ra_s+h f_rg_s ∈m²,

since `U²=0`. Every element of n² therefore acts on the free B-summand
with a free/free coefficient in m². The actions of ell and h have
the nonzero linear free/free coefficients ell and h themselves.
Neither element is in n². Flatness of R/B preserves the exact pair,
so ell,h form an exact pair of minimal radical generators in R.

Under (5)–(6), every element of n kills

    soc_B M = B₂ ⊕ U.

For example the reverse cross map is h f_r with f_r in U, so it kills
U; all other blocks vanish on the corresponding coefficient socles.
The reverse inclusion of socles follows from m⊂n, giving
`soc_R M=soc_B M`. Moreover `(0,1)` is outside nM and is annihilated
by ell. Finally

    (ell M+hM) ∩ soc_B M = B₂ ⊕ Q h_bar,

which is a proper subspace of `B₂⊕U`. Choose a Q-linear functional y
on M which vanishes on ell M+hM but not on a socle vector outside
that subspace. In the Q-linear dual DM, y is a minimal generator and
is killed by both ell and h. The exact-pair Tor lemma in Section 2 of
the cited note, applied to M and DM, gives

    Ext_R^i(M,M)≠0       for every i≥1                    (7)

in this remaining case. This proves the local theorem.

For a nonlocal R, decompose it into local factors and M accordingly.
Every ring factor is B-free, because it is a B-projective summand of
R and B is local. Krull–Schmidt over B shows that the coefficient
restrictions of the nonzero module factors partition the two
indecomposable summands B and C. A factor containing C has restriction
C or B⊕C. The latter is already treated. The former is cyclic even
as a B-module, hence cyclic and nonfree over that local ring factor.
It again has nonzero first self-Ext. This proves the theorem for R.

## 4. A criterion for arbitrary multiplicities

Let R now be local, finite free and commutative over B, and let
`M_B=B^p⊕C^q`, with q>0. Let `P=Q^p`, `Q_0=Q^q`, and retain only
constant coefficients A_0,F_0,G_0,D_0 in (1). On the coefficient top

    T=M/mM = P⊕Q_0,

the R-action is

    T_r=[A_0  0; G_0 D_0].                              (8)

On the coefficient top T* of M*, it is

    T*_r=[A_0^t 0; F_0^t D_0^t].                        (9)

Both factor through `R/mR`. The C-top subspace means `0⊕Q_0` in
these formulas. The image of `Ann_M(ell)` in T is exactly the C-top.
Consequently

    Ann_M(ell) not⊂nM
      iff the C-top has nonzero image in top_R M.        (10)

To obtain the dual socle condition, identify B₂ with U by h. Then

    soc_B M ≅ U⊗(P⊕Q_0),

and the R-action on the second factor W is

    W_r=[A_0 F_0; 0 D_0].                               (11)

Thus W is the Q-linear dual of T*, and

    soc_R M = U⊗soc_R W.                               (12)

The projection of `soc_R W` onto Q_0 is nonzero exactly when the
C-top has nonzero image in `top_R M*`; this follows by dualizing the
inclusion of that C-top into T*. On the other hand,

    (ell M+hM)∩soc_B M
      =(U⊗P) ⊕ (Q h_bar⊗Q_0).                         (13)

Since dim U=3, (12) is not contained in (13) whenever that projection
is nonzero. Therefore the exact-pair lemma proves:

**General criterion.** If ell and h remain minimal in R, and the
C-top survives both in `top_R M` and in `top_R M*`, then
`Ext_R^i(M,M)≠0` for every i≥1.

This statement retains the required annihilation by both ell and h
on the Q-dual witness. It does not rely merely on a comparison of the
ordinary socle with hM.

If the C-top does not survive in M, the p free coefficient generators
generate M over R; the corresponding assertion holds for M*. When
p=1 this makes the relevant module cyclic. Hence, if p=1 and the pair
remains minimal, every mixed multiplicity q>0 is nonrigid. For p>1,
generation by p elements alone is insufficient for that conclusion.

## 5. One C summand and scalar diagonal tops

Assume q=1 and require that for every r∈n,

    A_0(r)=0,                 D_0(r)=0.                  (14)

This is an explicit subcase, not automatic for p>1. Write
`f_r∈Q^p` for the constant normalized F column and
`g_r∈(Q^p)*` for the constant G row. The linear coefficient of the
free/free commutation relation is

    f_r g_s = f_s g_r.                                  (15)

If both directions occur, choose r with f_r≠0. Then g_r≠0: otherwise
an s with g_s≠0 contradicts (15). Fix such an r. The equality of
nonzero outer products shows, for every s,

    f_s=λ_s f_r,             g_s=λ_s g_r.                (16)

The zero case is included. Thus one common scalar functional λ
controls all lowest cross blocks. If one of the directions is absent
entirely, (15) places no corresponding one-dimensional restriction
on the remaining direction.

For p≥2, (14) also forces ell and h to remain minimal in R. The
linear free/free block of a product of two radical elements is

    h f_r g_s.

If one direction is absent, this is zero. Otherwise (16) puts all
such products in the one-dimensional span of `h f_r g_r`, whose
matrix rank is at most one. An equality ell∈n² would give an equality
of linear matrices `ell I_p=hK`, impossible because ell and h are
linearly independent in m/m². An equality h∈n² would force I_p into
the span of the rank-one matrix f_rg_r, also impossible for p≥2.

The general criterion completely excludes the subcase in which both
cross directions vanish: both C-tops survive. If a direction occurs,
the corresponding C-top may be generated from the free part, so
minimality of the pair by itself is not enough.

When both directions occur, a change of free coefficient basis and
rescaling of C gives two possible supports for the pair (f,g):

* If g(f)≠0, the low coupling is supported on one free coordinate and C.
* If g(f)=0, it has the form `f=e_1`, `g=e_2^t` after rescaling,
  and is supported on the chain `B_2 → C → B_1`; this requires p≥2.

The remaining operators have zero constant cross blocks after
subtracting a scalar multiple of a chosen operator. They can still
have m-valued free/free blocks which mix the displayed coordinates
with the other free summands. Neither an R-invariant direct-sum
splitting nor a finite free monogenic presentation follows from
(16). In particular the monogenic restriction theorem cannot simply
be applied at this point.

## 6. Precise remaining construction problem

The smallest unrestricted mixed action is closed. The next focused
input is `B²⊕C`, preferably the orthogonal low pair
`f=e_1, g=e_2^t`, together with a second commuting action having zero
constant cross blocks. Such a second action must use the full equations
(2); a construction would have to avoid an invariant coefficient
direct summand and establish regular-target orthogonality over the
final ring. The present argument supplies no rigid example and does
not assert that this remaining configuration is viable.

For this scalar-top input the exact pair stays minimal, so any further
obstruction must address the free-to-C generation which prevents (10),
rather than rely on ramification. Outside (14), nontrivial nilpotent
diagonal top actions remain another unresolved possibility.

No native module computation was needed for these results. The action
algebra, duality, and rank-one restrictions are exact symbolic
calculations over Q. This note is a new constructing proof, not an
independent audit of the cited canonical exact-pair input. No data output was produced.

## Canonical implications

Every finite-free commutative B-action on B⊕C is nonrigid. Arbitrary
multiplicities have the explicit two-top criterion above; the scalar-top
B²⊕C configuration remains open. The coefficient-duality comparison is
valid in every degree on the stated resolving subcategory, without a
relative Frobenius assumption. None of these results supplies an ARC
counterexample or a universal theorem.
