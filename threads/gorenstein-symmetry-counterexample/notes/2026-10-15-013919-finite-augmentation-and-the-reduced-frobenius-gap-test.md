# Finite augmentation and the reduced Frobenius gap test

Date: 2026-10-15T01:39:19+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: exact projective-dimension criteria for scalar-left split extensions,
and an equivalent smaller-flag test for a Frobenius unitizer's strict finite
gap. A seven-dimensional illustration fails by a written infinite self-Ext
certificate. No GSC counterexample or qualifying finite regular side is proved.

The parallel [split-extension bar decomposition](2026-10-15-000832-projective-flag-additions-and-unbounded-augmentation-self-extensions.md)
is used at its recorded evidence level. Below it is extended to arbitrary
inflated coefficient modules. The original flag's nonsplit quotient is NOT
replaced by a split algebra.

## 1. The split extension and its coefficient bar complexes

Let B be a finite-dimensional k-algebra with augmentation ε:B→k. Choose a
primitive idempotent f with ε(f)=1 and put e=1-f. Thus fB covers the right
augmentation simple k_ε, whose endomorphism division algebra is k. Let V
be a finite right B-module and set

    A=B⋉Z,       Z={}_εk⊗_k V,
    (b,v)(b',v')=(bb', vb'+ε(b)v').                   (1)

Every simple A-module is inflated from B. Write B(U,B,L) for the normalized
bar complex of a right B-module U and a left B-module L, with homological
grading. When U,L are inflated to A, the bar complex over A decomposes by
the number of Z-letters. Its zero-letter part is B(U,B,L). The part with
r≥1 letters is

    B(U,B,k) ⊗ (ΣB(V,B,k))^(⊗(r-1)) ⊗ ΣB(V,B,L).   (2)

All tensor products displayed in (2) are over k; Σ raises degree by one.
The first block ends at a Z-letter, whose left action is ε. Each middle
Z-letter has right action V and the same scalar left action. The last
block ends at L. Products (ker ε)Z and Z² vanish, and Z acts trivially
on U,L. Thus the bar differential preserves the number of Z-letters and
has exactly the separate block differentials in (2), with tensor signs.

Künneth over k gives an isomorphism of graded vector spaces

    Tor_*^A(U,L) ≅ Tor_*^B(U,L)
      ⊕ ⨁_(r≥1) Tor_*^B(U,k)
          ⊗ (ΣTor_*^B(V,k))^(⊗(r-1))
          ⊗ ΣTor_*^B(V,L).                           (3)

Only finitely many summands contribute in a fixed degree. There is no
formality assumption and no claim about multiplicative structures.
For U=L=k, this is the parallel bar formula. In particular, any nonzero
Tor_d^B(V,k), of dimension t>0, gives

    dim Ext_A^(r(d+1))(k,k)≥t^r   for every r≥1,      (4)

on either side. This conclusion requires one actual nonzero Tor group,
not a nonterminating resolution prefix.

## 2. Exactly when the right augmentation has finite pd

The following are equivalent:

    (a) pd((k_ε)_A)<∞;
    (b) pd((k_ε)_B)<∞, pd(V_B)<∞, and Tor_*^B(V,k)=0;
    (c) pd((k_ε)_B)<∞ and V has a finite projective
        resolution all of whose terms belong to add(eB).             (5)

This includes V=0. To prove necessity, the r=0 part of (3) detects finite
pd of k over B. In the r=1 part, the degree-zero class of Tor^B(k,k)=k
shows that Tor_j^B(V,L) is a direct summand of Tor_(j+1)^A(k,L) for
every simple left B-module L. Thus finite right augmentation pd over A
forces finite pd V over B. Finally (4) forces every Tor_d^B(V,k) to
vanish. This proves (a)⇒(b).

In a minimal right B-projective resolution of V, tensoring with the left
augmentation simple kills the differentials and detects exactly the fB
summands. Therefore (b) and (c) are equivalent. This argument does not
assume the other simple modules are split over k.

For sufficiency, the vanishing in (b) kills all terms with r≥2 in (3).
The two remaining parts are bounded for every simple L, so k has finite
right A-pd. Alternatively, eA=eB as right A-modules, and the finite
old-projective resolution of V is still an A-projective resolution.
Then

    0→V→fA→fB→0                                      (6)

shows every inflated B-projective has finite A-pd. Inflate a finite
B-projective resolution of k. Both proofs retain (1)'s actual action.

The conditions are stronger than vanishing Tor_*^B(V,k) alone. A module
can have an infinite resolution using only old projectives; this would
still make the augmentation over A nonperfect by the r=1 summand of (3).

## 3. Exact dimensions for all inflated perfect modules

Assume (5), and first suppose V≠0. Put

    s=pd(k_B),          r=pd(V_B),
    δ_B(U)=max{ i≥0 : Ext_B^i(U,k_ε)≠0 },

where δ_B(U)=-∞ if all these groups vanish. Here Ext is for RIGHT
B-modules. For a finite right B-module U inflated to A,

    pd(U_A)<∞  iff  pd(U_B)<∞.                        (7)

When U_B has finite pd d, the exact value is

    pd(U_A)=max{ d, r+1+δ_B(U) }.                      (8)

Use pd(0)=-∞ and -∞+a=-∞ in these formulas. Formula (3), with its higher
word parts zero, bounds every Tor degree by the right-hand side of (8).
The zero-letter term detects d. If δ_B(U) is finite, choose a simple L
detecting pd V=r; the one-letter term using Tor_(δ_B(U))^B(U,k) and
Tor_r^B(V,L) detects
degree r+1+δ_B(U). This proves equality. If U_B is nonperfect, the
r=0 direct summand detects its infinite pd over A, proving (7).

In particular, if δ=δ_B(k), then δ≥0 and

    pd(k_A)=max{ s, r+1+δ }.                          (9)

For V=0, A=B and (8)--(9) reduce to the unchanged B-projective dimensions.
These formulas are finer than the coarse upper bound s+r+1.

### 3.1 Restriction of arbitrary modules and finitistic dimension

Assume just that V≠0 has a finite old-projective resolution, of length
r=pd(V_B). The finiteness of pd(k_B) is not needed in this subsection.
For ANY finite right A-module M, not necessarily inflated, one has

    pd(M_A)<∞ iff pd(M_B)<∞,
    pd(M_A)≤pd(M_B)+r+1 whenever these are finite.     (8a)

Restriction gives one implication since A_B=B⊕V has finite B-pd.
For the other, put d=pd(M_B)<∞ and use the counit

    M⊗_B A→M,       m⊗a↦ma.

As right B-modules, the domain is M⊕((M⊗_B k)⊗V). Its kernel is the
graph of minus the action map from the second summand to M. This kernel
is the inflated module (M⊗_B k)⊗V: the extra Z-action is zero because
MZ is a quotient of copies of V, and V⊗_B k=0 implies the image of
MZ in M⊗_B k is zero. Thus the kernel has A-pd at most r.

Tensor a length-d B-projective resolution of M with A. Its terms are
A-projective. In every positive degree its homology is the inflated
module Tor_i^B(M,k)⊗V. This follows as right A-modules from the exact
sequence of B--A bimodules 0→Z→A→B→0 and Tor_(>0)^B(M,B)=0.
Each such homology module has A-pd at most r. Starting at the last term
and using the exact sequences for cycles and boundaries gives pd_A of
the degree-zero homology M⊗_B A at most d+r+1. The counit kernel just
identified then gives the same bound for M. If d=0 the tensor module
is already projective. This proves (8a).

Let findim denote the little RIGHT finitistic dimension. Applying (8a)
to inflated modules and using split injection on Ext gives the lower
bound below, while the quantitative part of (8a) gives the upper bound:

    findim(B)≤findim(A)≤findim(B)+r+1.                (8b)

Thus finiteness of right little finitistic dimension is equivalent for
B and A. In particular, if gl.dim B=g<∞, then every A-simple is an
inflated B-simple and (8) gives gl.dim A≤g+r+1.

## 4. The actual smaller-flag interface for a Frobenius unitizer

Let R be Frobenius, fix τ(ab)=τ(bν(a)), and let X⊂R be a nonzero right
ideal. Split off its projective part:

    X=N⊕Q,       N nonzero projective-free, Q projective,
    R=P_0⊕Q,     N⊂P_0,
    P_0=E⊕J,     J=I_R(N), E=eR,
    T=P_0/N=E⊕J/N.

Define the smaller flag and its actual right modules

    B=F(R,N,e),
    H(Y)=Hom_R(T,Y),
    V=H(Q),       W=H(ν^(-1)(N)).                    (10)

The original unitizer A=k·1+Ann_left,R(X) is exactly (1), by its matrices

    [[b,0],[v,ε(b)1_Q]],        b∈B, v∈Hom_R(T,Q).    (11)

This is the source-projective addition splitting; the multiplication
inside B is retained. Both modules in (10) act by precomposition on T.
The A-action on W is inflation from B, since quotienting R by X kills
the Q-component and leaves precisely T.

Let Y_N=ν^(-1)(N), the actual twisted ideal, not an arbitrary isomorphic
untwisted substitute. Restriction of maps R→Y_N gives

    0→W_A→(Y_N)_A→(k_ε)^b→0,
    b=dim_k P_R(X,Y_N).                              (12)

Projective-factor maps extend across X⊂R because R-projectives are
injective, and A acts on X by ε. This proves both the image and its
scalar action. The other summand ν^(-1)(Q) of ν^(-1)(X) is R-projective.
The Frobenius trace sequence gives pd(R_A)≤pd(k_A) whenever the latter
is finite.

Consequently the TWO finiteness requirements

    p=pd(k_A)<∞,       q=pd(ν^(-1)(X)_A)<∞             (13)

are equivalent to ALL THREE smaller-flag requirements

    s=pd(k_B)<∞;
    V has a finite projective resolution in add(eB);
    d=pd(W_B)<∞.                                     (14)

Indeed (5) settles the first line of (13). Under it, (7) identifies
perfection of W over A and B. Equation (12) identifies that perfection
with perfection of Y_N. The projective R-summand ν^(-1)(Q) is already
perfect over A. This proves the equivalence without replacing an
A-projective dimension by a quotient-algebra projective dimension.

There is an exact strict-gap comparison as well. For V≠0 and (14), put

    r=pd(V_B),       δ=δ_B(k),       η=δ_B(W),
    p=max{s,r+1+δ},  h=max{d,r+1+η}.                  (15)

Then

    q>p  iff h>p,       and in that event q=h.         (16)

The projective R-summand has A-pd at most p. In (12), the quotient has
pd at most p, so pd(Y_N)>p iff pd(W_A)>p, with the same value. Formula
(8) gives h, proving (16). For V=0 use p=s and h=d instead. If W=0,
there is no strict gap.

Thus an actual source satisfying (14) and h>p would give, by the
[Frobenius trace theorem](2026-10-15-003150-symmetric-unitizer-exclusion-and-the-frobenius-trace-test.md),

    id(_A A)≤h+1,          id(A_A)=∞.                 (17)

No such source is constructed here. In particular V and W cannot be
chosen independently: they come from the same R, its actual Nakayama
automorphism, the same embedding N⊂P_0, and the actual quotient action.
Moreover a strict gap forces findim_R(B)=∞. The restricted R-cosyzygies
of ν^(-1)(X) have finite A-pds q,q+1,q+2,... by the finite-gap theorem;
(8b) therefore excludes any smaller flag B of finite right findim.
A finite-global-dimension smaller flag is especially excluded: finite
augmentation pd would already make A have finite global dimension.

## 5. A cut-orbit example where the augmentation repair fails

This illustration is proved directly, not inferred from its QPA prefix.
Work over k=F_2. Let R have vertices 1,2,3, arrows

    a:1→2, b:2→1, c:2→3, d:3→2,

and relations ab=0, ba=cd, dc=0. Its basis is

    e_1,e_2,e_3,a,b,c,d,ac,t=ba=cd,db.

The functional taking value one on ac,t,db and zero on the other basis
elements is Frobenius: its product pairing is a permutation matrix in
this basis. Its Nakayama automorphism exchanges vertices 1 and 3 and
exchanges a with d and b with c. In particular it has nontrivial
Nakayama permutation.

Put N=k·db=soc(e_3R), Q=e_1R, E=e_2R. Then X=N⊕Q is a right ideal,
P_0=e_2R⊕e_3R, and removal of Q cuts the Nakayama orbit. The smaller
flag is the five-dimensional algebra

    B=k( e --c→ f --d→ e )/(dc),                     (18)

with e corresponding to E. Indeed every map e_3R→e_2R kills N and
End_R(e_3R)=k, so the flag conditions give the full corner on vertices
2,3. Its right projectives are P_e=eB and P_f=fB. The augmentation has
minimal resolution

    0→P_f --c→ P_e --d→ P_f→k_ε→0.                  (19)

Maps labelled by paths mean left multiplication by that path. Thus
s=2 and δ_B(k)=2.

The coefficient V=Hom_R(E⊕(e_3R/N),Q) has one-dimensional components
at e and f; c acts as the identity and d as zero. Its minimal resolution
is

    0→P_f --c→ P_e --cd→ P_e→V→0.                   (20)

In particular pd(V_B)=2, but Ext_B^2(V,k_ε)=k. The old-projective
condition fails at the LAST term, not at the projective cover. Formula
(4) therefore gives

    dim Ext_A^(3r)(k_ε,k_ε)≥1    for every r≥1.       (21)

The actual unitizer is seven-dimensional. Explicitly it has vertices
e,f, arrows c:e→f and d,z:f→e, and relations

    dc=0,       cz=0,       zcd=0.                  (22)

Inside R, e=e_2, f=e_1+e_3 and z=a. Its basis e,f,c,d,z,cd,zc proves
both the presentation and the identification A=B⋉({}_εk⊗V), with
V spanned by z,zc. In particular no pairing was arbitrarily set to zero.

The right Cartan matrix is [[2,1],[2,2]]. Its row lattice consists of
integer rows with even first coordinate; the transpose row lattice
consists of those with even second coordinate. They differ. The
[integral Cartan obstruction](2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md)
therefore gives both regular dimensions infinite. The absence of an
augmentation loop and the finite augmentation dimension over B do not
suffice to survive the projective source addition.

## 6. Relation to the parallel finite-augmentation family

The parallel [orbit-cutting family](2026-10-15-010936-orbit-cutting-unitizers-with-finite-augmentation-and-two-infinite-regular-sides.md)
has a genuinely finite right augmentation resolution of length two,
but its twisted ideal and both regular dimensions are nonperfect.
Its smaller flag has s=1 and δ=0: the source envelope P_0 is retained,
so its augmentation kernel is an old projective. The added coefficient
H(P_1)^2 has a length-one old-projective resolution, so r=1. Formula
(9) gives p=max{1,1+1+0}=2, in agreement with its recorded actual
resolution. Its remaining obstruction is W, not failure of the
augmentation criterion. This is use of the recorded construction,
not an independent audit of it.

The smaller-flag reduction does not bypass the recorded Nakayama-support
or source-growth restrictions. It separates the three finite-module
requirements and the degree inequality needed after they hold. It also
shows that more projective source additions cannot repair a nonperfect
inflated W while the smaller flag and Nakayama-twisted source are fixed.

## Canonical implications

Claim112's bar obstruction now has an exact finite alternative: the
augmentation over a scalar-left split extension is perfect precisely
when the old augmentation is perfect and the coefficient has a finite
resolution using only old projectives. Equations (8)--(9) give exact
projective dimensions, not merely sufficient bounds.

For Frobenius unitizers this gives the actual smaller-flag test (14)--(16).
It also forces the smaller flag to have infinite right little finitistic
dimension; a finite-global-dimension or finite-findim smaller host cannot
provide the strict gap. No regular finiteness is inferred just from finite
augmentation pd; the
parallel family already disproves that shortcut. The seven-dimensional
illustration instead shows failure of the old-projective condition despite
a finite base augmentation and finite coefficient pd.

The proofs use no load-bearing computation and produce no data/ file.
Small GF(2) QPA runs were disposable diagnostics only. No counterexample
or finite regular side meeting the goal is established.
