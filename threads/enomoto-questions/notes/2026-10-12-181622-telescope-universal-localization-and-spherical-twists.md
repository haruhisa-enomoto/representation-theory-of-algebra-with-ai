# Finite semibrick localizations are universal localizations; infinitely many commuting spherical twists

Date: 2026-10-12T18:16:22+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: proved/agent; constructing-agent proofs, not independently audited or owner-checked

## Scope and outcome

Serves: the owner's 2026-10-12 request to use or transfer the pathology of
the infinite self-orthogonal semibrick to obtain further pathologies,
inside the existing directed exploration of this thread. No new thread,
manuscript, independent audit or campaign is involved. No computation or
data output was produced.

Work over a field k of characteristic zero, with finite LEFT modules unless
stated, and the conventions of
[the construction note](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
Let g=sl_2(k) and U=U(g). B is the 56-dimensional four-vertex algebra,
M_n=M(V_n), and C is the 3249-dimensional algebra with old vertices
f_0,...,f_3, new vertex e and bricks L_n (Claim 19). For a finite S
contained in N, R_S=product_(n in S) End_k(L_n), and K_S is the smashing
kernel of [Claim 27](../CLAIMS.md#27-unbounded-semisimple-localizations-have-a-finiteinfinite-smashing-dichotomy).

Results:

1. **Theorem A (telescope for the finite kernels).** For finite S,
   C -> R_S is a stably flat universal localization of C at a FINITE set
   of maps between finitely generated projectives. Hence K_S is generated
   by a single compact object, and K_S intersect perf C = thick of that
   object. This settles positively the exact telescope test left open
   in Claim 27.
2. **Corollary B (negative K-theory and t-structures).** The thick
   subcategory K_S^c = K_S intersect perf C of perf C has
   K_{-1}(K_S^c) = Z^S / Z(n+1)_(n in S), which is Z^(|S|-1) + Z/g_S with
   g_S=gcd{n+1 : n in S}. Every group Z^r + Z/m occurs. Whenever this
   group is nonzero, K_S^c has no bounded t-structure.
3. **Corollary C (recollements).** D(Mod C) has a recollement with
   D(Mod R_S) on one side and D(E_S) on the other, where E_S is a proper
   dg algebra. Here R_S is semisimple with |S| simple modules, and |S|
   is arbitrary while C has five. If |S|>=2, or S={n} with n>=1, then E_S
   is not dg Morita equivalent to any ring with vanishing K_{-1}, in
   particular to no finite-dimensional algebra.
4. **Theorem D (twist group of the seed).** In D^b(mod B) the M_n are
   pairwise orthogonal 3-spherical objects. Their Seidel–Thomas twists
   generate a free abelian group of countably infinite rank inside the
   autoequivalence group. The subgroup acting trivially on K_0(B) is
   still free of infinite rank.
5. **Remark E (the opposite side does not help).** Ext^3 of D L_n into
   the regular right module is nonzero, so the dual family over C^op is
   not regular-orthogonal either.

## 1. Lie-theoretic reading of the seed

This section records the viewpoint used below. Only the stated facts are
used, and they come from the recorded constructions.

A B-module X on which all three arrows t_0,t_1,t_2 act bijectively is
isomorphic to M(W) for a U-module W. Identify the four layers along t.
The relation x_{i+1}t_i=t_{i+1}x_i makes the operators e,f,h independent
of the layer. The quadratic relations then become [e,f]=h, [h,e]=2e and
[h,f]=-2f on W. Conversely M(W) is a B-module, and Hom_B(M(W),M(W'))
=Hom_U(W,W'). A C-module annihilated by e is a module over
C/CeC=B. Indeed the square-zero ideal J of B_alpha lies in CeC, being
spanned by products fCe.eCf.

Thus B is the four-layer truncation of the homogenized enveloping
algebra of sl_2, and the bricks M_n are the finite-dimensional simple
sl_2-modules placed along the t-direction. The class eta that C cancels
is the fundamental class of H^3(sl_2,k). In the language of
noncommutative projective geometry B is a Beilinson-type algebra.
That identification is interpretive and not used below.

## 2. Theorem A: the finite kernels are universal localizations

### 2.1 The annihilator ideal is idempotent

Fix a finite nonempty S and put A_S=intersection_(n in S) ann_U(V_n),
a two-sided ideal. By density and the Chinese remainder theorem,
U/A_S = product_(n in S) End_k(V_n).

**Lemma 1.** A_S^2=A_S.

*Proof.* U is noetherian, so A_S is finitely generated and A_S/A_S^2 is
a finitely generated U/A_S-module. Hence U/A_S^2 is finite-dimensional.
A U/A_S^2-module M has the filtration A_S M contained in M, whose layers
are U/A_S-modules, that is finite sums of the V_n with n in S. By
Whitehead's first lemma, Ext_U^1(V_m,V_n)=H^1(g,Hom(V_m,V_n))=0 in
characteristic zero. Every such extension therefore splits, so M is
annihilated by A_S. Applied to M=U/A_S^2, this gives A_S contained in
A_S^2. ∎

Choose generators y_1,...,y_r of A_S as a RIGHT ideal. Then
A_S=A_S A_S=sum_i y_i A_S, so y_j=sum_i y_i n_ij with n_ij in A_S.
With y=(y_1,...,y_r) and N=(n_ij) this reads

    y (I - N) = 0.                                          (1)

Let rho:U^r -> U^r, u |-> u(I-N), be right multiplication on row
vectors, a map of free left modules. For a left U-module W, Hom_U(rho,W)
is the map W^r -> W^r, w |-> (I-N)w, on column vectors. On W=V_n with
n in S this map is the identity, since N acts by zero.

**Lemma 2.** Let W be a U-module on which w |-> (I-N)w is surjective on
W^r. Then A_S W=0.

*Proof.* The composite W^r -> W^r -> W, w |-> sum_i y_i((I-N)w)_i,
vanishes by (1). By surjectivity, sum_i y_i w_i=0 for all w in W^r, so
every y_i kills W. Hence A_S W=sum_i y_i U W=sum_i y_i W=0. ∎

### 2.2 Linearization and lift to C

Write B-arrows as elements of e_{j+1}Be_j=R_1=span(t,e,f,h). A matrix
over U whose entries lie in k+g is called linear. For matrices P,Q,M_0
over U of compatible sizes, the identity

    [[I,0],[P,I]] [[I,Q],[-P,M_0]] [[I,-Q],[0,I]] = [[I,0],[0,M_0+PQ]]

shows that the bordered matrix is associated to diag(I,M_0+PQ) by
invertible elementary matrices. Iterating it on monomials gives Higman's
linearization trick: I-N is stably associated to a linear matrix L,
that is P'((I-N) (+) I_m)Q'=L with P',Q' invertible over U. Invertible
matrices over U act bijectively on every W^s. Hence L acts bijectively
on W^s if and only if I-N acts bijectively on W^r. In particular L acts
bijectively on every V_n^s with n in S.

Write L=L_0+L_e e+L_f f+L_h h with scalar matrices. Its homogenization
tL_0+L_e e+L_f f+L_h h has entries in R_1. Choose lifts in f_1Cf_0, which
surjects onto e_1Be_0, and let sigma_S:(Cf_1)^s -> (Cf_0)^s be right
multiplication by the lifted matrix. For a C-module X=M(W), Hom_C(sigma_S,X)
is the action of L on W^s, because J acts by zero and t by the identity.

Let Sigma_S be the finite set consisting of

- sigma_e: 0 -> Ce;
- tau_j: Cf_{j+1} -> Cf_j, right multiplication by the arrow t_j
  (j=0,1,2), so that Hom_C(tau_j,X) is the action t:f_jX -> f_{j+1}X;
- sigma_S.

Each map becomes invertible after R_S tensor_C -. It suffices to check
bijectivity of Hom_C(-,L_n) for n in S, because R_S is semisimple with
simple modules L_n and the maps are between finitely generated
projectives. Indeed eL_n=0, t acts on L_n as the identity, and L acts
bijectively on V_n^s.

**Proposition 3.** A C-module X inverts Sigma_S, that is Hom_C(sigma,X)
is bijective for every sigma in Sigma_S, if and only if X is isomorphic
to a direct sum of copies of L_n with n in S.

*Proof.* Sums of L_n with n in S invert Sigma_S, by the previous
paragraph and finite generation of the sources. Conversely, sigma_e gives
eX=0, so X is a B-module as in Section 1. The tau_j make all t-arrows
bijective, so X=M(W). Then sigma_S makes L bijective on W^s, hence
I-N bijective on W^r. By Lemma 2, W is a U/A_S-module, that is a direct
sum of V_n with n in S. Thus X is a direct sum of the L_n. ∎

**Theorem A.** The universal localization C_{Sigma_S} is isomorphic to
R_S over C. It is stably flat in the sense of Neeman–Ranicki. Hence

    K_S = Loc(cone(sigma) : sigma in Sigma_S),
    K_S intersect perf C = thick(G_S),
    G_S = Ce (+) cone(tau_0) (+) cone(tau_1) (+) cone(tau_2) (+) cone(sigma_S).

In particular K_S is generated by the single compact object G_S, and
the classical telescope assertion holds for every finite-S kernel.

*Proof.* C -> C_{Sigma_S} is a ring epimorphism, and its restriction
identifies C_{Sigma_S}-modules with Sigma_S-inverting C-modules. By
Proposition 3 these form the essential image of Mod R_S under the ring
epimorphism C -> R_S of [Claim 21](../CLAIMS.md#21-unbounded-semisimple-targets-of-homological-ring-epimorphisms).
Two ring epimorphisms out of C with the same essential image are
isomorphic over C. So C_{Sigma_S} = R_S.

Claim 21 gives Tor_i^C(R_S,R_S)=0 for i>0, and multiplication
R_S tensor_C R_S -> R_S is an isomorphism for a ring epimorphism. This
is Neeman–Ranicki's stable flatness (arXiv:math/0109118, source lines
486–498). Their Theorem 0.1 (lines 641–652) shows that the induced functor
from the compact objects of D(C)/D(C,Sigma_S) to D^c(R_S) is an
equivalence. Here D(C,Sigma_S) is the localizing subcategory generated
by the cones (lines 612–628). Both categories are compactly generated
by the image of C, and the functor preserves coproducts. It is therefore
an equivalence D(C)/D(C,Sigma_S) -> D(R_S). Hence its kernel K_S, the
kernel of R_S tensor_C^L -, equals D(C,Sigma_S). By Neeman's theorem on
compactly generated localizing subcategories, the compact objects of
D(C) lying in it are thick(G_S). ∎

The cone of tau_j is the pd-one module Z_j of the earlier perpendicular
note, since tau_j is injective. So Theorem A confirms that the
"residual kernel" left open there is generated by one further compact
object, cone(sigma_S). Telescope for arbitrary smashing subcategories
of D(Mod C) is NOT asserted. The non-smashing kernels for infinite S
of Claim 27 are unaffected.

For S={0} the linearization is explicit. Since [g,g]=g,

    e = e(-h/2)+h(e/2),  f = f(h/2)+h(-f/2),  h = e f + f(-e),

so (e,f,h)(I-N)=0 with N=[[-h/2,0,f],[0,h/2,-e],[e/2,-f/2,0]]. Here
sigma_{0}=(t I - N):(Cf_1)^3 -> (Cf_0)^3 is already linear.

## 3. Corollary B: negative K-theory and bounded t-structures

The compact objects form a localization sequence, up to idempotent
completion,

    K_S^c -> perf C -> perf R_S.

Neeman–Ranicki Theorem 0.3 (lines 726–736) gives the K-theory long exact
sequence. With nonconnective K-theory, which is invariant under
idempotent completion and exact on Verdier localizations, we obtain

    K_0(C) -> K_0(R_S) -> K_{-1}(K_S^c) -> K_{-1}(C).

Here K_{-1}(C)=0. Bass's K_{-1} is defined from K_0 of polynomial and
Laurent rings, and K_0 is invariant under nilpotent ideals by idempotent
lifting. So K_{-1}(C)=K_{-1}(C/rad C), and C/rad C is semisimple, hence
regular, with vanishing K_{-1}.

Basis K_0(R_S)=Z^S by the simple modules L_n. Since R_S tensor_C Cf_j
contains each L_n with multiplicity dim f_jL_n=n+1 (j=0,...,3), and
R_S tensor_C Ce=0, the image of K_0(C) is Z w_S with w_S=(n+1)_(n in S).
The Smith normal form of one vector gives

    K_{-1}(K_S^c) = Z^S / Z w_S = Z^(|S|-1) (+) Z/g_S,
    g_S = gcd{n+1 : n in S}.                                  (2)

S={m-1} gives Z/m. Taking S={m-1,2m-1,...,(r+1)m-1} gives Z^r (+) Z/m.

Antieau–Gepner–Heller (arXiv:1610.07207, source lines 379–387) prove
that a small stable infinity-category with a bounded t-structure has
vanishing K_{-1}. K_S^c carries the dg enhancement inherited from
perf C. **Hence K_S^c has no bounded t-structure whenever (2) is
nonzero**, that is unless S={0}.

The phenomenon behind (2) is that a Verdier quotient of perf C becomes,
after idempotent completion, perf of a semisimple algebra with
arbitrarily many simples. Rank-one image and the resulting cokernel are
the K-theoretic shadow of the proportional dimension vectors (n+1)v.

## 4. Corollary C: recollements with unbounded semisimple sides

K_S is smashing and generated by the compact object G_S. Put
E_S=REnd_C(G_S), a dg algebra with finite-dimensional total cohomology
because G_S is perfect over the finite-dimensional C. Keller's theorem
gives K_S equivalent to D(E_S). The smashing pair gives the recollement

    D(Mod R_S) --i_*--> D(Mod C) --j^*--> D(E_S),

with i_* restriction, i^*=R_S tensor_C^L -, i^!=RHom_C(R_S,-), and
j_!=G_S tensor_{E_S}^L -. So the derived category of the fixed
five-simple algebra C has recollements whose semisimple side has any
prescribed number of simple modules.

If E_S were dg Morita equivalent to a ring T with K_{-1}(T)=0, then
K_{-1}(K_S^c)=K_{-1}(perf T)=0, contradicting (2). Finite-dimensional
algebras and regular noetherian rings have K_{-1}=0. So, outside S={0},
the complementary side of these recollements is not the derived
category of any finite-dimensional algebra. No novelty claim about
stratification lengths is made. In particular, whether D(E_S) admits
finite derived-simple stratifications is not addressed.

## 5. Theorem D: infinitely many commuting spherical twists on D^b(mod B)

B has global dimension three, so D^b(mod B)=perf B is Hom-finite, with
Serre functor nu=DB tensor_B^L -. By
[Claim 17](../CLAIMS.md#17-an-infinite-orthogonal-periodic-family-over-a-symmetric-algebra),
RHom_B(M_n,B) has its only cohomology D M_n in degree three. So
RHom_B(M_n,B)=D M_n[-3], and for the perfect M_n

    nu M_n = D RHom_B(M_n,B) = M_n[3].

Claim 16 gives Hom(M_m,M_n[i])=k exactly when m=n and i is 0 or 3,
and zero otherwise. Serre duality makes the composition pairings
Hom^j(F,M_n) x Hom^{3-j}(M_n,F) -> Hom^3(M_n,M_n)=k perfect. So every
M_n is 3-spherical in the sense of Seidel–Thomas (arXiv:math/0001043,
Definition at source lines 2650–2660). Its twist
T_n(F)=cone(RHom(M_n,F) tensor M_n -> F) is an exact autoequivalence
(Proposition, lines 2671–2676). For an algebra it is the derived tensor
with the two-sided complex cone(RHom_B(M_n,B) tensor_k M_n -> B).

Seidel–Thomas give T_{E_2}T_{E_1}=T_{T_{E_2}(E_1)}T_{E_2} (lines
2739–2744). Orthogonality gives T_m(M_n)=M_n for m!=n, so T_mT_n=T_nT_m.
Also T_n(M_n)=M_n[-2]. For a finitely supported family (a_n) of integers,

    (product_n T_n^{a_n}) (M_m) = M_m[-2a_m].

Since M_m is not isomorphic to a nonzero shift of itself, the
homomorphism Z^(N) -> Aut D^b(mod B) is injective.

On K_0(B)=Z^4 with Euler form <,>, the class of M_n is (n+1)w, where
w=(1,1,1,1) and <w,w>=0. The twist acts by x |-> x-<[M_n],x>[M_n], which
is tau^((n+1)^2) for the transvection tau(x)=x-<w,x>w. The Euler form
is nondegenerate, so tau is nontrivial. The kernel of Z^(N) -> Aut K_0(B),

    {(a_n) : sum_n a_n (n+1)^2 = 0},

is free abelian of infinite rank. Its elements are nontrivial
autoequivalences, standard in the sense of two-sided tilting complexes,
that act trivially on K_0. Whether the full derived Picard group of B
is finitely generated is not decided here. No novelty claim is made;
twists along infinitely many disjoint rigid curves on Calabi–Yau
threefolds are a familiar geometric analogue.

## 6. Remark E: the regular defect on the opposite side

One might hope that the dual family D L_n over C^op is regular-orthogonal,
which would give an ENO-004 counterexample through
[Claim 15](../CLAIMS.md#15-self-orthogonal-families-realize-prescribed-relative-injectives).
It is not.

The right projective eC has radical B_B, the inflated regular right
B-module, with top S'_e. This holds because eCf=B, and the pairing
eCf tensor fCe -> eCe is zero. The right injective D(Ce) has socle S'_e
with quotient B_B. Put Y=D L_n, inflated from D M_n. Then
Ext_{C^op}^*(Y,D(Ce))=0, since Ye=0. The coefficient spectral sequence
of the construction note (Section 4) has

    E_1 = Ext_{B^op}^*(D M_n,B) tensor k[u],   |u|=2.

It is supported in odd total degrees 3,5,7,..., because
Ext_{B^op}^a(D M_n,B)=Ext_B^a(DB,M_n) is nonzero only for a=3, by
nu^{-1}M_n=M_n[-3]. All differentials vanish for parity reasons. Hence
Ext_{C^op}^3(Y,B_B) is nonzero, and Ext^a_{C^op}(Y,S'_e) =
Ext^{a-1}_{C^op}(Y,B_B) vanishes for a=2,3. The long exact sequence of
0 -> B_B -> eC -> S'_e -> 0 then gives

    Ext_{C^op}^3(D L_n, eC) = Ext_{B^op}^3(D M_n,B) != 0.

So the opposite family also fails regular orthogonality, now in degree
three rather than two. No ENO-004 conclusion follows.

## 7. What remains open

The survey of repository questions made in this session identifies the
most consequential remaining test. For finite I with |I|>=6, is
E_I={}^perp(L_i : i in I) contravariantly finite in mod C? Its relative
injectives contain the |I| modules L_i. So contravariant finiteness of
E_I, or of any resolving X with the L_i in X contained in E_I, would
refute resolving PIC
([resolving-pic:6](../../resolving-pic/CLAIMS.md#6-resolving-pic-bounds-self-orthogonal-modules-admitting-resolving-approximations)).
Through resolving-pic:5 it would then refute stable invariance of the
number of simples for symmetric trivial extensions in characteristic
zero.

Claim 25's surjective-arrow obstruction still applies to relative
injectives of E_I, since the t-cokernels Z_j lie in E_I. It only bounds
Hom into L_n for n in I, which is finitely many, so it gives no
contradiction here.

A negative answer would follow from eventual symmetric vanishing:
Ext^{>>0}(X,L_n)=0 implies Ext^{>>0}(L_n,X)=0 for finite modules X.
By resolving-pic:14, a finite extension generator G of such an X would
need Ext^i(L_n,G)!=0 for arbitrarily large i, because pd L_n is
infinite. For B-modules X the two vanishing conditions agree. Both say
that Ext_B^*(M_n,X) is free on its degree-zero part over the exterior
algebra on eta, by Serre duality Ext_B^a(M_n,X)=D Ext_B^{3-a}(X,M_n).
The general case is reduced to finite-dimensional dg modules over the
derived quotient H, where it remains to be proved. This is recorded as
an open test, not a result.

## Canonical implications

Add claims for Theorem A with Corollaries B–C, and for Theorem D. Update
Claim 27's open boundary: the finite-S telescope test is now settled
positively. Record the PIC test of Section 7 as the leading open
opportunity. No change to ENO question counts.
