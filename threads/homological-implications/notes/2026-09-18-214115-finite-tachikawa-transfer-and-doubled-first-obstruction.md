# Finite Tachikawa transfer and the doubled first obstruction

Date: 2026-09-18T21:41:15+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked; publication novelty uncertified
Scope: finite-dimensional algebras over an arbitrary fixed field k; finite right modules

## 1. Results and conventions

Write D=Hom_k(-,k), s(A) for the number of simple-module isomorphism
classes, and nu_A=D Hom_A(-,A). Endomorphism multiplication is
composition, ab=a after b. The infimum of an empty set is infinity.
The quantitative assertions below use fields only; this does not narrow
the Artin-base scope of Marczinzik's all-degree theorem.

Let r>=3, Gamma=T_r(A), X=M tensor_A e_1 Gamma, and
B=End_Gamma(Gamma direct_sum X). Here T_r(A) has A in its r diagonal
corners and DA in corners (i,i+1), cyclically; all products of two
off-diagonal terms are zero. Three conclusions hold.

1. If p>=q>=0 are integers and
   Ext_A^i(M,A)=0 for 1<=i<=p and Ext_A^i(M,M)=0 for 1<=i<=q, then

       domdim B>=q+2,
       Ext_B^i(DB,B)=0 for 1<=i<=min(p+1,2q+3).           (1)

2. Suppose M is indecomposable and nonprojective, and
   Ext_A^{>0}(M,A)=0. Put t=inf{i>=1:Ext_A^i(M,M)!=0}.
   For finite t,

       domdim B=t+1,
       inf{i>=1:Ext_B^i(DB,B)!=0}=2t+2.                 (2)

   If t=infinity, both quantities are infinity. In all cases B is
   non-self-injective and s(B)=r s(A)+1. In particular, using more than
   three corners does not further delay the first regular Ext obstruction
   in this construction.

3. Over the fixed field, a uniform finite-initial-range Tachikawa I test
   depending only on s(A) is equivalent to the non-self-injective version
   of Yamagata's conjecture, and hence to the existing uniform finite
   Tachikawa II and ARC assertions. Exact bound conversions appear below.

No ordinary conjecture is resolved. In particular, the equivalence in 3
does not show that ordinary all-degree TC1 implies a uniform finite test.

## 2. The cyclic transfer with a finite vanishing range

The cyclic algebra and its Nakayama automorphism are those in the
[Marczinzik audit](2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md).
The same pairing works for every r>=3: Gamma is self-injective,
D Gamma is Gamma with right action twisted by the one-step rotation rho,
and, for F_i=M tensor_A e_i Gamma,

    nu_Gamma(F_i M)=F_(i-1) M.

The only possible nonzero components of F_i M are M at i and
M tensor_A DA at i+1. Thus, with X=F_1 M,

    Xe_1=M,                  Xe_r=0.                   (3)

The second equality requires r>=3. For r=2 the preceding corner is
also the succeeding corner, and the mixed term returns.

For a projective resolution P_bullet of M, finite duality gives
D Tor_i^A(M,DA)=Ext_A^i(M,A). Under the regular Ext hypothesis through p,
F_i P_bullet is a complex of projectives with zero positive homology
through degree p. It can be retained through degree p+1 in a projective
resolution of F_i M, by replacing the following tail with a projective
resolution of the kernel at that degree. Adjunction therefore gives

    Ext_Gamma^j(F_i M,Z) = Ext_A^j(M,Ze_i),   0<=j<=p,
    Ext_Gamma^(p+1)(F_i M,Z) -> Ext_A^(p+1)(M,Ze_i)
        injective.                                     (4)

For the injection, at cochain degree p+1 the new cocycles vanish on the
entire kernel of the differential F_i P_(p+1)->F_i P_p. They consequently
vanish on the image of F_i P_(p+2), whereas the coboundaries are unchanged.
This explicitly checks the endpoint, including p=0.

Equations (3)--(4) imply self-Ext vanishing of X through q and

    Ext_Gamma^j(nu_Gamma X,X)=0,             0<=j<=p+1. (5)

Since Gamma is projective-injective, for V=Gamma direct_sum X this gives
Ext_Gamma^j(V,V)=0 for 1<=j<=q and
Ext_Gamma^j(nu V,V)=0 for 1<=j<=p+1. Muller's formula yields
domdim B>=q+2. If regular Ext vanishes in all degrees, the comparison
in (4) is an isomorphism in every degree, and (5) holds in every degree.

Induction F_1 is fully faithful without any Ext hypothesis: adjunction
and (F_1 N)e_1=N identify all Hom groups. It preserves projectives and
reflects projectivity, since a surjection P->M induces a surjection
F_1 P->F_1 M, whose section, if it exists, lifts by full faithfulness.
It preserves indecomposability for the same reason.

Finally, B is self-injective if and only if X is projective, equivalently
if and only if M is projective. One direction is Morita equivalence.
For the other, embed X in an injective Gamma-module I. Both X and I
belong to add(V), and Hom_Gamma(V,X) is projective over B. If B were
self-injective, its induced embedding in Hom_Gamma(V,I) would split;
full faithfulness on add(V) lifts the splitting. Then X is injective,
hence projective over Gamma. For indecomposable nonprojective M, the
summands of V comprise all r s(A) projective types and exactly one
additional type, giving s(B)=r s(A)+1.

## 3. The finite endomorphism comparison

This argument isolates what remains of the all-degree comparison when
V has some nonzero self-extensions. Let S be self-injective,
V=S direct_sum X, B=End_S(V), and e the idempotent selecting S.
Right B-actions on Hom and Ext are by precomposition in V. Set

    C=RHom_S(V,V),        E_j=Ext_S^j(V,V).

The unit B->C induces H^0(C)=B. Its cone C_+ is the positive truncation:
H^j(C_+)=E_j for j>=1 and is zero otherwise. There is a triangle

    B -> C -> C_+ -> B[1].                              (6)

The bimodule _B V_S is Be, so it is projective on the left. For an
injective S-module I, Hom_S(V,I) is injective over B: it is a summand
of sums of Hom_S(V,DS)=DV=D(Be). An injective resolution of V therefore
realizes C as a bounded-below complex of injective B-modules. Tensor--Hom
adjunction gives

    RHom_B(DB,C) = RHom_S(DB tensor_B V,V)
                = RHom_S(nu_S V,V).                    (7)

Indeed DB tensor_B V=(DB)e=D(eB)=D Hom_S(V,S).
These identities do not assume self-orthogonality of V.

For j>0, E_j e=Ext_S^j(S,V)=0. The projective-injective right B-modules
are precisely add(eB)=add(Hom_S(V,S)). For the reverse inclusion in this
description, a projective-injective H(Z), with Z in add(V), splits off
H(I(Z)); lift the splitting on add(V), and use self-injectivity of S
to conclude Z is projective. The forward inclusion follows from
S being both projective and injective and V containing S.

Let d=domdim B. Dominant dimension is invariant under passage to the
opposite algebra. Dualizing a minimal injective resolution of the left
regular B-module shows that the minimal projective resolution
P_bullet->DB has P_a in add(eB) for a<d. Consequently, for every N with
Ne=0,

    Ext_B^a(DB,N)=0                         for a<d.    (8)

For finite d this also says P_d has a non-projective-injective summand.

Suppose Ext_S^j(V,V)=0 for 1<=j<=q. Then d>=q+2. The first-quadrant
hyper-Ext spectral sequence for C_+ has terms

    E_2^(a,b)=Ext_B^a(DB,E_b)
        => H^(a+b) RHom_B(DB,C_+).                      (9)

Nonzero terms require b>=q+1 and a>=q+2 by (8). Hence the abutment
vanishes in degrees <=2q+2. From (6)--(7) one obtains

    Ext_B^n(DB,B) = Ext_S^n(nu V,V),        n<=2q+2,
    Ext_B^(2q+3)(DB,B) -> Ext_S^(2q+3)(nu V,V)
        injective.                                     (10)

There is no convergence issue from unbounded projective dimension:
both indices in (9) are nonnegative, with finitely many terms on each
total-degree diagonal. Applying (10) to section 2 proves (1).
In particular, when p=q, regular Ext over B vanishes through q+1;
when regular orthogonality over A holds in every degree, it vanishes
through 2q+3.

## 4. Nonvanishing in exactly twice the dominant dimension

Continue with S,V,B as in section 3. Assume X is indecomposable and
nonprojective, the first nonzero self-Ext of V occurs in degree t>=1,
and Ext_S^{>0}(nu V,V)=0. Put d=t+1=domdim B, by Muller's formula.
In (9), all nonzero terms satisfy a>=d and b>=d-1. The first possible
total degree is 2d-1, and its unique possible term is

    Ext_B^d(DB,E_(d-1)).                                (11)

This term is nonzero. Indeed B/BeB is the stable endomorphism algebra
of X. It is a nonzero local algebra: End_S(X) is local, and the ideal
of maps factoring through projectives is proper because X is not
projective. Thus B has exactly one simple-module type L annihilated
by e. The nonzero module E_(d-1), annihilated by e, has a copy of L
in its socle. The first non-projective-injective term P_d in the minimal
resolution of DB has an indecomposable summand with top L. The composite

    P_d -> L -> soc(E_(d-1)) -> E_(d-1)

is nonzero and vanishes on rad(P_d). It is a cocycle, since the next
differential has image in rad(P_d). There are no boundaries because
Hom_B(P_(d-1),E_(d-1))=0. This proves (11) is nonzero.

No spectral-sequence differential can hit (11), since its source would
have a<d; none can leave it, since its target would have b<d-1. Hence

    H^(2d-1) RHom_B(DB,C_+)
        = Ext_B^d(DB,E_(d-1)) != 0,

and all preceding cohomology is zero. Equation (7) has zero positive
cohomology by the mixed Ext assumption. The long exact sequence from
(6) therefore gives

    Ext_B^i(DB,B)=0                    for 1<=i<2d,
    Ext_B^(2d)(DB,B)=Ext_B^d(DB,E_(d-1)) != 0.           (12)

For the cyclic construction, full regular orthogonality over A gives
both the mixed Ext assumption and E_j=Ext_A^j(M,M) for j>0, by section 2.
Thus (12) proves (2). If t=infinity, C_+=0, so (7) directly proves
all-degree regular Ext vanishing and Muller's formula gives infinite
dominant dimension. The indecomposability hypothesis is used in the
nonvanishing argument; (1) does not require it.

An explicit family illustrates the degree formula over every field.
Let A be the radical-square-zero algebra of the oriented n-cycle
(n=1 means k[x]/(x^2)), and let M be a simple module. The algebra is
self-injective, its simple syzygies rotate around the cycle, and
Ext_A^i(M,M) first becomes nonzero at i=n. For r=3 the resulting B has

    s(B)=3n+1,      domdim B=n+1,
    first nonzero Ext_B^i(DB,B) at i=2n+2.

This follows from the proved formula and the simple projective
resolutions of the cycle algebra; no numerical computation is needed
as evidence. In particular it is not a family with a fixed number of
simples, so it does not refute a uniform finite test or Yamagata.

## 5. Uniform finite Tachikawa I joins the Yamagata class

Define UTC1_k to mean the existence of a nondecreasing integer-valued
function c(s)>=1 such that for every finite-dimensional k-algebra A
with at most s simples,

    Ext_A^i(DA,A)=0 for 1<=i<=c(s) implies A self-injective.

Use the definitions of UARC, UTC2, YamMorita and YamDom from the
[quantitative Yamagata note](2026-09-13-113804-yamagata-morita-reduction-and-uniform-finite-ext-tests.md).
In particular YamDom bounds all connected non-self-injective algebras,
including any hypothetical infinite-dominant-dimension ones. It is not
the weaker assertion restricted to already finite dominant dimension.

UARC implies UTC1 with c(s)=a(s): take M=DA. Its positive self-Ext is
zero because DA is injective, and projectivity of DA makes A
self-injective.

Conversely, given a UTC1 bound c, set

    a(s)=max{1,c(3s+1)-1}.                              (13)

If a nonprojective M satisfied the ARC vanishing range through a(s),
take a nonprojective indecomposable summand, and form B using r=3.
It is non-self-injective, has at most 3s+1 simples, and by (1) has
Ext_B^i(DB,B)=0 through a(s)+1>=c(3s+1). This contradicts UTC1.
Therefore (13) is a UARC bound. Together with the existing proof,

    UTC1_k <=> UARC_k <=> UTC2_k <=> YamMorita_k <=> YamDom_k.

There are useful direct conversions as well. For a connected
non-self-injective algebra C with n simples and d=domdim C>=2,
Morita--Tachikawa supplies C=End_A(G), up to opposite, with
s(A)<=n-1 and a nonprojective indecomposable summand M of G.
Its regular and self-Ext vanish through d-2. The three-fold construction
has at most 3n-2 simples and regular Ext vanishing through d-1. UTC1
therefore gives the Yamagata bound

    f(n)=c(3n-2).                                      (14)

Dominant dimensions zero and one are covered by c>=1. For n=1 a
non-self-injective C cannot have d>=2 by the same Morita--Tachikawa
count. Infinite d is also excluded: the same M and B work in every
finite range, so UTC1 would force this non-self-injective B to be
self-injective.

In the other direction, let f be a Yamagata bound. For connected
non-self-injective A with at most s simples, End_A(A direct_sum DA)
is connected, non-self-injective, and has at most 2s simples. Its
dominant dimension is at least q+2 when Ext_A^i(DA,A)=0 through q,
by Muller's formula. Non-self-injectivity follows by lifting a split
embedding of Hom(A direct_sum DA,A) into the image of an injective
envelope of A: a self-injective endomorphism algebra would make A
injective. Thus a UTC1 bound is

    c(s)=max{1,f(2s)-1}.                                (15)

For disconnected A choose a non-self-injective block; the Ext condition
passes to it. Connectedness of the endomorphism algebra follows because
its regular summands have a connected graph and every extra injective
summand receives a nonzero map from a regular summand.

Finally, on self-injective A the stronger range in (1) gives a UTC2
bound max{1,ceil((c(3s+1)-3)/2)} from a UTC1 bound c. These conversions
concern uniform conjectures. They give no implication from the ordinary
all-degree equivalence class C back to this uniform class, or between
the uniform class and FDC.

## 6. Attribution, checks and limits

The all-degree TC1-to-ARC construction, its direction of mixed Ext,
and the third zero corner are Marczinzik's, from the supplied September
18 draft, Theorem 4.1 and Proposition 2.3. Their exact source identity
and proof audit are linked in section 2. The present refinements are
the finite-range comparison, the exact first nonzero regular Ext degree,
and the resulting uniform-TC1 equivalence and numerical conversions.

The r-fold cover and its all-degree induced self-Ext identity were already
recorded in the [September 10 cyclic-cover note](2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md),
section 2. That note studied symmetric pushdown; its mixed-Tor obstruction
remains valid. Nothing here claims the cyclic cover itself as new.

Classical dominant-dimension inputs were checked in Chen--Fang--Kerner--
Koenig--Yamagata, *Rigidity dimension of algebras*,
[arXiv:1706.08301v1](https://arxiv.org/abs/1706.08301v1), local source
`source/arxiv-source.tex`, lines 330--370: opposite invariance,
Morita--Tachikawa, and the exact Muller formula. The quantitative Yamagata
note supplies the preceding four-way equivalence and its provenance.

Bohmler--Marczinzik, *Tor and Ext vanishing results for commutative
Artinian rings*, [arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1),
local source `source/Mainfilenew_revised_1_.tex`, lines 1122--1142,
already relates Yamagata to finite Tachikawa tests in the commutative
local case. Finite tests themselves are not claimed as a new idea.

Targeted title/topic searches did not establish a published antecedent
for (2) or the unrestricted UTC1 equivalence. A forward-citation lookup
for arXiv:2608.09701v1 found no OpenAlex citations, but Semantic Scholar
returned HTTP 429. The citation audit is therefore incomplete; these
are proved/agent results, without certified publication novelty.

Small exploratory QPA calculations motivated checks of the degree and
larger-cover boundary. They are disposable scratch work, not a durable
computational claim or a premise of these proofs. No data files were
produced. The proofs above were checked by the same agent only.

## Canonical implications

Strengthen claim 181 with the quantitative refinements over a fixed field,
retaining literature status and Artin-base scope for Marczinzik's original
all-degree theorem. Strengthen claim 65 by adjoining UTC1 and its bound
conversions. Update the ledger and uniform panel of the implication map.
No new conjecture is resolved and no manuscript is changed.
