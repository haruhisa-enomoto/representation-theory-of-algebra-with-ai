# An actual phantom projector, its Serre twists, and eventual-counit layers

Date: 2026-10-09T23:37:40+09:00
Agent: /root/cotilting_construction; /root (finite computation)
Status: proved/agent; not independently audited or owner-checked. The identified source inputs are proved/literature; the nine-pair rational calculation is verified-computationally.

the ordinary 25-dimensional source supplies an actual phantom
projector and a concrete nonzero seed. The lead's exact nine-pair computation
over Q fulfills the discriminator in section7: U_(-1) and U_2 are
conservative. Thus the tested inverse and second Serre twists cannot provide
unbounded finite lifetimes. The inverse twist fails every eventual-counit
bound. The separate ordinary transfer supplied by the adjoint agent for the
second twist is excluded as a GSC counterexample by the stabilization lemma,
conditional only on that agent's transfer theorem, whose proof this agent
has not independently audited. No claimed GSC refutation results.

## 1. Hypotheses and conventions

Work over k=Q. Let D=Perf(A) for left modules over the ordinary algebra A in
section 4. More generally, sections 2–3 hold in a k-linear smooth proper
idempotent-complete enhanced triangulated category. Functors and adjunctions
are enhanced and exact. Serre functors are denoted S_D and S_P. We use
cohomological suspension: k[-d] has cohomology in degree d.

An admissible subcategory means a full thick enhanced subcategory whose
inclusion has both adjoints. Its enhancement and the corresponding dg
quotients are used throughout. An admissible quotient is equivalent to an
orthogonal and is already idempotent complete; otherwise statements about
Verdier quotients below can also be idempotent completed. The phantom
invariant is Hochschild **homology** HH_*, not Hochschild cohomology HH^*.
Only HH_* is used in the semiorthogonal-decomposition additivity argument.

## 2. Eventual counits produce repeated quotient layers

Let F:D→D have right adjoint G, with actual counit ε:FG→Id. Assume
F^a ε is an isomorphism for some integer a≥0, and put K_n=ker(F^n).
For every n≥a there is an induced equivalence

    D/K_(n+1) ≃ D/K_n,

given by F and G. Indeed F takes K_(n+1) into K_n. The isomorphism
F^(n+1)G≃F^n shows that G takes K_n into K_(n+1). The cone of ε lies in
K_n. If η:Id→GF is the unit, the triangle identity
ε_(FX) ◦ Fη_X=Id_(FX), after applying F^n, shows that F^(n+1)η_X is an
isomorphism. Thus the unit cone belongs to K_(n+1), proving the assertion
for the actual adjunction maps, not merely objectwise isomorphisms.

The same argument restricts to equivalences

    K_(n+2)/K_(n+1) ≃ K_(n+1)/K_n.

Suppose, additionally, that K_a is admissible. All subsequent K_n are then
admissible. To see the induction step, let q_n:D→D/K_n and let i_n be its
fully faithful right adjoint. The functor q_n F has right adjoint G i_n.
Its counit is invertible because the cone of ε is in K_n. Hence it is a
localization with kernel K_(n+1). Its target is smooth proper and has a
Serre functor. Serre conjugation gives a fully faithful left adjoint from
the fully faithful right adjoint. This supplies both admissibilities.

Assume also K0(D) is finite free, as it is for an ordinary finite-dimensional
algebra of finite global dimension, and HH_*(D) is finite dimensional in
total. Every layer

    L_n = K_(n+1) ∩ K_n^⊥  (n≥a)

is admissible and satisfies

    K0(L_n)=0,   HH_*(L_n)=0.

For K0, use the semiorthogonal direct-sum decompositions and the preceding
quotient equivalence: K0(K_n) and K0(K_(n+1)) are free direct summands of
the same finite-free group, and the complementary quotient groups have
the same rank. The layer therefore has rank zero and is zero as a group.
For HH_*, use degreewise additivity of Hochschild homology for the enhanced
semiorthogonal decompositions and the equivalence of quotient enhancements.
The graded dimensions of the quotient homologies agree, so the layer
homology vanishes. No additivity assertion is made about HH^*.

Consequently a strict layer gives a genuine nonzero admissible phantom.
Conversely, a single X∈K_(a+1)\K_a already gives unbounded finite lifetimes:
G^n X lies in K_(a+n+1)\K_(a+n), since repeated use of
F^(p+1)G≃F^p, p≥a, gives

    F^(a+n)G^nX ≃ F^aX ≠ 0,
    F^(a+n+1)G^nX ≃ F^(a+1)X = 0.

For a=0, FG≃Id by the actual counit, G is fully faithful, K_0=0 is
admissible, and every nonzero kernel is a phantom. This identifies the
precise self-embedding mechanism needed; it does not construct one.
For a>0, admissibility of K_a is an additional hypothesis, not a consequence
claimed here.

There is also a direct symmetry consequence of stabilization, requiring no
admissibility or phantom hypothesis. Suppose K_n=K_(n+1) for some n≥a.
Then G preserves K_n, by F^(n+1)G≃F^n. For Y∈K_n, its image G^nY
also lies in K_n. For every X∈K_n, adjunction gives

    Hom(X,G^nY)=Hom(F^nX,Y)=0.

Taking X=G^nY proves G^nY=0. The unit cone lies in K_(n+1)=K_n by
the triangle-identity argument above. Therefore G^nη is an isomorphism.
Thus actual eventual counit plus a stabilized kernel filtration forces
the opposite eventual-unit condition. This is useful after an ordinary
transfer identifies the two regular dimensions with those exact tests.

## 3. Projector and Serre-twisted projector

Let B⊂D be admissible and set P=B^⊥. Write j:P→D, l=j^L, r=j^R.
Then ker(l)=B and ker(r)=S_D B. In particular exceptional objects of B
are not generally killed by r.

The right adjoint of r is

    k = S_D j S_P^(-1),

and rk≃Id_P because r S_D j=S_P. Put F_0=jr. Its right adjoint is kr,
and F_0 F_0^R≃jr. Under this identification the actual counit is the
projection counit jr→Id_D. Applying F_0 makes this counit invertible.
Thus this is an actual eventual counit with a=1. However F_0²≃F_0, so
every finite lifetime is at most one.

For any integer m define

    F_m=jr S_D^m,   F_m^R=S_D^(-m)kr,
    U_m=r S_D^m j:P→P.

Again F_m F_m^R≃jr and the actual counit is the same projection counit.
Also F_m^n=j U_m^(n−1) r S_D^m for n≥1. If B=thick(E_1,…,E_s),
the exact eventual-counit test is

    U_m^(a−1) r S_D^(m+1) E_i=0 for every i,

for some a≥1. Indeed the counit cones range over the subcategory ker(r),
and on any object of ker(r) the cone is that object itself. This tests the
whole actual counit, not selected witnesses.

For m=1, U_1=S_P is an equivalence, so ker(F_1^n)=ker(F_1) for n≥1.
Hence neither m=0 nor m=1 yields unbounded finite lifetimes. For m=−1,
the concrete seeds are rE_i and the return is U_(-1)=r S_D^(-1)j.
Their termination is settled negatively for this source in section7.

## 4. Ordinary 25-dimensional source and literature provenance

Yeqin Liu and Yu Shen, *Phantom categories on 3-vertex directed DG quivers*,
[arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1), submitted
2026-09-23. Local versioned source:
`references/items/arxiv/2609.27191v1/source/draft5.tex`.
The characteristic-zero convention is at line 87; algebra presentation at
lines 166–215; module matrices beginning at line 235; Ext table at
lines 550–575; m=0 regrading interpretation beginning at line 630;
inverse-Serre computations at lines 940–1015; phantom proof beginning at
line 1130. We use the m=0 ordinary algebra, not an internally regraded dg
algebra and not a finite-field specialization of an earlier experiment.

Take the quiver 1→2→3, with arrows a1,…,a4 from 1 to 2 and b1,…,b5 from
2 to 3. Write b_j a_i for first a_i and then b_j. Its seven relations are

    −b1a1+2b1a2+b2a1−2b2a2+2b3a3+2b4a3,
     2b1a2+b2a1−3b2a2−2b3a3,
    −b1a3+2b2a3,
    −2b1a4−2b3a1+b3a2+b4a2−2b5a3,
     b1a4−b2a4−2b3a1+b3a2−2b5a3,
     b1a4−2b3a1−2b4a1+b4a2,
     2b3a4−b4a4+b5a1+b5a2.

There are three idempotents, nine arrows, and thirteen independent paths
of length two, so dim A=25. The directed three-vertex presentation has
global dimension at most two. All matrices below are left-module matrices
with target rows and source columns.

E has dimension vector (3,2,1):

    a1=[[0,1,0],[-1,0,0]], a2=[[0,1,0],[-2,0,0]],
    a3=[[0,0,0],[0,0,0]], a4=[[-2,0,0],[0,0,2]],
    b1=b2=[[-1,0]], b3=[[0,-1]], b4=[[0,-2]], b5=[[0,0]].

F has dimension vector (1,1,1):

    a1=[[-2]], a2=[[-1]], a3=a4=[[0]],
    b1=[[-1]], b2=[[-2]], b3=b4=b5=[[0]].

G has dimension vector (1,2,4):

    a1=[[-2],[0]], a2=[[0],[0]], a3=[[0],[-1]], a4=[[0],[0]],
    b1=[[0,2],[1,0],[0,0],[0,0]],
    b2=[[0,1],[1,0],[1,0],[0,0]],
    b3=[[0,0],[0,1],[0,1],[1,0]],
    b4=[[0,0],[0,-1],[0,-2],[-1,0]],
    b5=[[0,0],[0,0],[0,0],[0,-2]].

The source proves that E,F,G form an exceptional triple: backward derived
Hom spaces vanish, and the only forward ones are

    Ext²(E,F)=k^5,  Ext²(E,G)=k^31,  Ext²(F,G)=k^7.

Thus they are Hom⁰-orthogonal but not mutually orthogonal in all degrees.
The source proves P=thick(E,F,G)^⊥ is nonzero with K0(P)=0 and
HH_*(P)=0. It is an admissible subcategory of this ordinary finite-global-
dimension derived category. In particular, blanket no-phantom arguments
for derived categories of finite-dimensional algebras cannot be used.

The source also gives RHom(X,S_D^(-1)Y) concentrated in degree four with
dimensions 100,67,76,23,4,13 for pairs (E,E),(F,F),(G,G),(F,E),(G,E),(G,F),
respectively. No value for the other three pairs is inferred from this table.

## 5. Explicit finite mutation kernel and nonzero m=−1 seed

For an exceptional Z define the right mutation

    R_Z(X)=Cone(X→D RHom(X,Z)⊗Z)[−1].

The map is the universal coevaluation. Here D on vector-space complexes
means k-duality. Because ker(r)=S_D B, the right projection is

    jr=R_(SG) R_(SF) R_(SE).

Successive mutations preserve the orthogonality already obtained because
Hom(SF,SE[*])=Hom(SG,SE[*])=Hom(SG,SF[*])=0.
This is also a concrete perfect-bimodule kernel: for left modules,

    K_Z=Cone(A→Z⊗_k DZ)[−1],
    Q_0=K_(SG) ⊗_A^L K_(SF) ⊗_A^L K_(SE).

The first map is the action/co-evaluation map. Since X is perfect,
DZ⊗_A^L X≃D RHom_A(X,Z), so Q_0⊗_A^L− is exactly jr, including its
natural counit. All kernels are perfect A-bimodule complexes. Multiplying
Q_0 by the m-th derived power of DA (its derived inverse for m<0) supplies
the kernel for F_m.

For the first m=−1 seed, define triangles

    X1 → E → SE,
    X2 → X1 → SF[1]^5,
    X_E → X2 → SG[1]^31 ⊕ SG[2]^35.

All maps are the preceding mutation coevaluations, and X_E=jrE.
For clarity, the multiplicities follow from exact Hom triangles:
RHom(X1,SF)=k[-1]^5, RHom(X1,SG)=k[-1]^31, and
RHom(SF[1]^5,SG)=k[-3]^35. The map from the last complex into
k[-1]^31 is zero in D(k) by degrees, so
RHom(X2,SG)=k[-1]^31⊕k[-2]^35.

Applying RHom(−,E) to the three triangles and using the six literature
inputs above gives

    H^d RHom(X_E,E) = k       for d=0,
                       k^100 for d=3,
                       k^239 for d=4,
                       k^140 for d=5,
                       0     otherwise.

Indeed the first triangle contributes degrees 0 and 3 with dimensions
1 and 100. The second contributes 5·23=115 in degree4. The third
contributes 31·4=124 in degree4 and 35·4=140 in degree5. At each stage
the potentially connecting maps have disjoint cohomological supports in
D(k), so these dimensions require no uncomputed rank assertion.
By the adjunction j⊣r, RHom_D(jrE,E)=RHom_P(rE,rE). Consequently rE
is a nonzero indecomposable phantom object with End⁰(rE)=k. Its self-Euler
characteristic is 1−100+239−140=0, as required.

This establishes a concrete nonzero seed. Section7 additionally proves that
none of its iterates under U_(-1) is zero.
Applying r S_D^(-1) to the same triangles supplies a finite recurrence:

    V1 → r S_D^(-1)E → rE,
    V2 → V1 → (rF)[1]^5,
    U_(-1)(rE) → V2 → (rG)[1]^31 ⊕ (rG)[2]^35.

This finite recurrence introduces r S_D^(-1)E rather than closing on the
three seeds. The conservative-functor argument in section7 avoids needing
to materialize further terms and proves nontermination of this seed orbit.

## 6. The exceptional component does not provide the needed self-embedding

The minimal strictly unital A∞ category on E,F,G is formal. Nonidentity
maps have degree two. A binary product of two such maps would have degree
four, which is absent; a composable chain of three nonidentity maps is
impossible in the directed three-object category. Thus its minimal model
is the radical-square-zero graded algebra B_dg with three idempotents and
degree-two arrow spaces of dimensions 5,31,7.

This category is not equivalent to D. To see a concrete invariant
difference, use normalized Hochschild cochains relative to k³. The length
zero term is k³ in total degree0. The length one term has dimension
5²+31²+7²=1035 in total degree1. The differential from the length zero
term has rank2. The length two term is

    Hom_k(k^5⊗k^7,k^31),

of dimension1085, with internal degree−2 and Hochschild length2, hence
total degree0. There are no longer terms; all differentials out of the
length one term are zero because products of arrows are zero. Therefore

    dim HH⁰(B_dg)=1+1085=1086.

But HH⁰(A)=Z(A)=k, since the quiver is connected and directed. Derived
Morita invariance excludes an equivalence B≃D. This cohomology calculation
is separate from the HH_* additivity argument in section2. The source
phantom decomposition therefore does not immediately produce an a=0
fully faithful self-embedding by identifying its exceptional component
with all of D.

## Present construction gap

There is an explicit perfect kernel with the actual eventual counit, but
the untwisted one has bounded lifetimes. The concrete m=−1 and m=2 twists
also have bounded finite lifetimes by section7. A new return functor or
different phantom coupling is needed. A successful new dg kernel must also
be paired with an ordinary finite-dimensional realization satisfying the
extra regular-resolution condition in the campaign's claim11. The adjoint-
construction agent owns that transfer and reports one for this m=2 test;
the present conservative-return result excludes asymmetry through it.

## 7. A finite discriminator for both inverse and second Serre twists

The nine-pair computation described below is complete. This is a new
construction discriminator, not an independent audit of the literature
input. Its categorical consequences are `proved/agent`; its finite
nine-pair hypothesis over Q is `verified-computationally` by `/root`.

Let T=E⊕F⊕G and let B_dg be its formal endomorphism algebra from section6.
Its augmentation ideal J consists of the degree-two arrows and has J²=0.
Set R=B_dg/J=k³. Consider the B_dg-bimodule

    N=RHom_A(T,S_D^(-1)T).

The left action is induced by S_D^(-1) on the target, and the right action
by precomposition on the source. Suppose that ALL nine matrix entries of
N are concentrated in cohomological degree4 and that each diagonal entry
is nonzero. Then N is quasi-isomorphic as an A∞ bimodule to its cohomology
with both J-actions zero. Indeed a strictly unital minimal model has no
differential, and an operation with n≥1 nonidentity algebra inputs has
degree 1−n. Since each such input has degree2 and the module element has
degree4, its output would have degree 4+2n+1−n=5+n, which is absent.
Thus no hidden higher action remains. N is a shifted finite direct sum
of R-bimodule simples, containing every vertex on each side.

It follows that both functors

    M ↦ M⊗_(B_dg)^L N,        M ↦ RHom_(B_dg)(M,N)

detect nonzero perfect right B_dg-modules. For tensor, vanishing forces
M⊗_(B_dg)^L R=0. Since J is inflated from an R-module, this also kills
M⊗_(B_dg)^L J; the triangle J→B_dg→R gives M=0. For Hom, vanishing
forces RHom(M,R)=0, hence RHom(M,J)=0 and then RHom(M,B_dg)=0; perfect
biduality again gives M=0.

Now if X∈B and S_D^(-1)X∈P, then

    RHom_A(T,S_D^(-1)X)
      ≃ RHom_A(T,X)⊗_(B_dg)^L N = 0,

so X=0. Consequently P∩S_D^(-1)B=0. If X∈B and S_D²X∈P, Serre
duality gives RHom_A(X,S_D^(-1)T)=0, and the Hom discriminator gives
X=0. Thus P∩S_D²B=0 as well.

For any m,

    ker(U_m)=P∩S_D^(1−m)B,

where the intersection is identified inside D by j. Therefore U_2 and
U_(-1) are conservative under the stated nine-pair hypothesis. Both F_2
and F_(-1) then have kernels stabilizing at the first power and cannot
provide unbounded finite lifetimes. Moreover F_(-1) fails every eventual-
counit bound, since its seed rE is nonzero by section5 and U_(-1) cannot
kill it.

The constructing lead has computed S_D^(-1)Y=N_Y[−2] over Q for
Y=E,F,G, with N_Y dimension vectors (2,5,12), (4,12,33), (21,66,187).
The same computation builds the actual N_Y using opposite Nakayama on
the final injective-resolution map. All nine Ext⁰(X,N_Y) and Ext¹(X,N_Y)
vanish. The projective-resolution Euler calculation gives Ext² dimensions
288,1647,384 for the three forward pairs, and supplies the full matrix

    [[100,288,1647],
     [ 23, 67, 384],
     [  4, 13,  76]].

Thus the full bimodule N is concentrated in total derived degree4 and
the discriminator applies unconditionally to this exact Q-source.

Computation provenance: `/root`, engine qpa-rust0.1.0 via Python `qpa`,
exact rational arithmetic; QPA right row representations of the opposite
of the paper's left algebra. Reproduction command from repository root:

    uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_inverse_serre.py

The [durable computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-inverse-serre.md) records the exact input,
engine, checked projective resolutions, output hash, and all nine Ext triples.
The constructing categorical agent performed no separate rerun or independent
mathematical audit. The ordinary transfer used here is proved in
[the cyclic construction](2026-10-09-233740-ordinary-cyclic-transfer-of-exceptional-projectors.md).

For the m=2 ordinary transfer reported by `/root/adjoint_construction`,
the right adjoint return is V_2=U_(-1)S_P^(-1), hence is conservative too.
Both F_2 and F_2^R have kernel filtrations stabilizing at their first powers.
If either eventual adjunction test holds, section2's stabilization lemma
forces the other. Consequently that transfer cannot have exactly one
finite regular injective dimension. This deduction does not assert that
either regular dimension is finite, nor supply a numerical value for it.
