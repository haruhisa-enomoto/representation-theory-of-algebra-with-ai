# Acyclic extension support and a finite universal coextension

Date: 2026-09-09T23:48:17+09:00
Agent: /root/fresh_arc_route; integrated by /root
Audit: /root and /root/fresh_gsc_route independently checked the complete construction and its Wakamatsu/GSC application. /root also checked the higher-cone example in Section 8.
Status: proved/agent construction and Wakamatsu/GSC class consequences; no full classical resolution
Conventions: finite LEFT modules over a finite-dimensional k-algebra, with arbitrary k. An arrow a->b means Ext_A^1(X_a,X_b)!=0. Loops count as directed cycles.

## 1. The actual replacement theorem

Let T be Wakamatsu tilting of finite projective dimension over A. Suppose its minimal regular add(T)-coresolution does not terminate, and let K_i be a sufficiently late cokernel with

    Ext_A^q(K_i,K_i)=0 for all q>=2.

Thus the surviving positive-offset case is c=1; the c=0 case is already handled by HI104. Write K_i=X direct_sum T_prime with T_prime in add(T) and X having no add(T) summands, and write X_a for the finitely many indecomposable types of X. For a minimal core and i>=pd(T)+1, already T_prime=0, but the argument does not require this extra simplification. Suppose the FULL Ext_A^1 support graph on these types is acyclic. This is not a graph only on the top of the Ext bimodule modulo its radical.

Then finite universal coextensions construct a module Y filtered by the X_a, such that

    Ext_A^{>0}(Y,Y)=0,
    thick(Y)=thick(X).

All modules and filtrations are finite. The module Y has finite projective dimension, belongs to both positive T-perpendiculars, and has an actual Hom_A(-,T)-exact add(T)-coresolution. Consequently

    V=T direct_sum Y

is a classical tilting module. Its coresolution transports to a projective Wakamatsu module over Gamma=End_A(V)^op which is not a generator; as a right S=End_A(T)^op-module it is a nonprojective ARC witness.

If T already has as many indecomposable types as A has simple modules, the nonterminating case is impossible. In particular, in the canonical GSC situation with n=id(_A A)<infinity and C_n the n-th right regular cosyzygy, the conditions

    Ext_(Aop)^q(C_n,C_n)=0 for q>=2,
    the full Ext_(Aop)^1 graph of its noninjective types is acyclic

imply id(A_A)<infinity. For n<=2, the higher vanishing is automatic. No semisimplicity of the relative endomorphism ring is required.

## 2. Higher vanishing is preserved throughout the construction

For a finite set X_1,...,X_r, let Filt(X_1,...,X_r) mean the finite modules with a finite filtration whose factors are among those modules. Finite direct sums belong to this category.

If Ext_A^q(X_a,X_b)=0 for all a,b and q>=2, then

    Ext_A^q(M,N)=0 for M,N in Filt(X_1,...,X_r), q>=2.       (1)

Induct on the two filtration lengths and use the long exact sequence in each variable. For example, the Ext^q group of an extension in the second variable is between the corresponding two endpoint groups. Both are zero for q>=2. The source induction is identical. The same argument preserves any given Ext^1 vanishing from all factors on one side to a fixed module on the other side.

Every module in this filtration category has projective dimension at most max_a pd(X_a), if the latter is finite. This follows from the elementary projective-dimension inequality for a short exact sequence. Both positive T-perpendiculars are extension closed as well. Thus neither finite projective dimension nor the two perpendicularities is lost in the following steps.

## 3. The universal coextension of one ordered pair

Suppose S and Z are fully self-orthogonal, Ext_A^{>0}(Z,S)=0, and Ext_A^q(S,Z)=0 for q>=2. Choose a k-basis xi_1,...,xi_d of Ext_A^1(S,Z). Let

    0 -> Z -> E -> S^d -> 0                              (2)

represent the tuple of these basis classes in Ext_A^1(S^d,Z). If d=0, set E=Z. The boundary map

    Hom_A(S,S^d) -> Ext_A^1(S,Z)

is surjective, since the coordinate inclusions send identities to the chosen basis. No assumption on End_A(S), and no Hom_A(Z,S)=0 assumption, is used.

The four relevant long exact sequences give

    Ext_A^1(S,E)=0,
    Ext_A^1(E,S)=0,
    Ext_A^1(Z,E)=0,
    Ext_A^1(E,E)=0.                                    (3)

For the first use the boundary surjectivity and Ext_A^1(S,S^d)=0. For the second, the endpoint groups Ext_A^1(S^d,S) and Ext_A^1(Z,S) vanish. For the third, the endpoint groups Ext_A^1(Z,Z) and Ext_A^1(Z,S^d) vanish. For the fourth, apply Hom_A(-,E) to (2); its adjacent groups Ext_A^1(S^d,E) and Ext_A^1(Z,E) vanish. All higher Ext groups of S direct_sum E vanish by (1). Thus S direct_sum E is fully self-orthogonal, and (2) gives

    thick(S direct_sum E)=thick(S direct_sum Z).        (4)

This standard pair construction is source-matched in Hille--Perling, *Tilting Bundles on Rational Surfaces and Quasi-Hereditary Algebras*, Annales de l’Institut Fourier 64(2) (2014), 625–644; [arXiv:1110.5843v1](https://arxiv.org/abs/1110.5843v1), local primary source `references/items/arxiv/1110.5843v1/source/arxiv-source.tex`, lines 940–1048. The official arXiv history was checked; this is its sole version. The definition there calls (2) a universal coextension; its pair lemma has exactly the positive-Ext hypotheses above and explicitly applies in any abelian category with finite-dimensional Ext^1. Their statement does not require a Hom-vanishing or division-ring hypothesis. The proof above was obtained in this attack and then checked against that source after a local catalog search. The elementary pair step is not claimed as a new literature result.

## 4. Finite induction on the entire acyclic support graph

We prove the replacement statement for any finite family with (1) and an acyclic full Ext^1 graph. Multiplicities do not affect thick generation, so it is enough to use one representative of each type.

For one type, acyclicity removes its loop, so that module is already fully self-orthogonal. For more than one type, choose a source a in the acyclic directed graph, and put S=X_a. By definition

    Ext_A^1(X_b,S)=0 for every b,
    Ext_A^1(S,S)=0.

Apply the induction hypothesis to the remaining types. It gives a fully self-orthogonal module Z in their filtration category, generating exactly their thick category. The preserved source vanishing and (1) give

    Ext_A^{>0}(Z,S)=0,
    Ext_A^q(S,Z)=0 for q>=2.

The construction (2) now applies. Define Y=S direct_sum E. Equations (3)--(4) prove that Y is fully self-orthogonal and generates the same thick category as all original types. Its factors are still original X_a: both Z and S^d have such filtrations, so E does too. The induction has finitely many stages, one for each type; every stage uses a finite-dimensional extension space and a finite module.

This construction uses the actual full Ext^1 groups. It is not a rephrasing of the weighted-shift condition. Degree-zero morphisms in either direction may be nonzero throughout. They do not enter the four vanishing arguments in (3).

## 5. Extension closure of the complete add(T)-coresolution

Each original X_a has a complete Hom_A(-,T)-exact add(T)-coresolution by additivity of minimal left approximations, as proved in HI106--107. We now check that the filtration construction retains such a coresolution, rather than presuming closure of an infinite limit under extensions.

Suppose 0->L->M->N->0 is a short exact sequence and both L,N have the required coresolutions. Write their first steps as L->I_L and N->I_N, with I_L,I_N in add(T). Since Ext_A^1(N,I_L)=0, the map L->I_L extends to a map h:M->I_L. Combine it with M->N->I_N to obtain

    M -> I_L direct_sum I_N.

This map is injective: a kernel element first maps to zero in N, and on L the first component is the original embedding. The snake lemma gives an exact sequence of cokernels

    0 -> L_1 -> M_1 -> N_1 -> 0.

Both L_1,N_1 belong to the left Ext-perpendicular of T, and so does M_1. The resulting short exact sequence for M is therefore Hom_A(-,T)-exact. The same construction applies to the next pair of cokernels, since Ext_A^1(N_1,add(T))=0. Iteration produces an actual coresolution with finite add(T) terms at every stage. Both T-perpendicularities and finite projective dimension remain valid for each constructed module by extension closure. Minimality is unnecessary here; no inverse-limit comparison is used.

Finite sums and the finite induction of section 4 now give such a coresolution of Y, and adjoining the split T summand gives one of V=T direct_sum Y.

## 6. Tilting, the entire transported core and the full-rank consequence

The original finite regular coresolution segment puts A in thick(T direct_sum X). Equations (4) and the induction preserve thick(X), so V generates per(A). It is a finite-pd module and is fully self-orthogonal, including its cross terms with T. Negative derived morphisms between these modules vanish automatically. Thus V is an actual classical tilting module.

Let 0->V_j->J_j->V_(j+1)->0, V_0=V, be the add(T)-coresolution just constructed. For q>0, target dimension shifting gives

    Ext_A^q(V,V_j)=Ext_A^(q+j)(V,V)=0,

since Ext_A^{>0}(V,J_j)=0. Hence every cokernel belongs to V^perp. The tilting equivalence RHom_A(V,-) sends the whole coresolution to an exact sequence of actual modules beginning at Gamma=End_A(V)^op, with terms in add(P), where P=Hom_A(V,T). It remains Hom_Gamma(-,P)-exact. Therefore _Gamma P is projective Wakamatsu.

It is not a generator in the nonterminating case: otherwise V belongs to add(T), forcing per(A)=thick(T). The quotient generated by the image of X would then be zero, contrary to HI104. As in HI104 and HI107, End_Gamma(P)=End_A(T), and as a right S=End_A(T)^op-module P contains the regular S summand. Balanced Wakamatsu duality gives Ext_(Sop)^{>0}(P,P)=0, hence also Ext_(Sop)^{>0}(P,S)=0. If P were right S-projective, Morita theory would make it a left Gamma-generator. Thus it is the asserted nonprojective ARC witness.

If T already has as many indecomposable types as A has simples, the ACTUAL tilting module V cannot add another type: per(A) and per(End_A(V)^op) have equal K0 rank, the number of simple types of A on one side and the number of indecomposable types of V on the other. This forces Y in add(T), a contradiction. No independence assertion for arbitrary presilting Grothendieck classes is used.

For the GSC specialization, use left base A^op and the right injective cogenerator T=DA. It has exactly the full number of indecomposable types. Its regular add(T)-coresolution is the right injective coresolution, and its finite-pd and amplitude properties are the established canonical GSC properties. The full-rank contradiction proves the stated GSC criterion. If n<=2, a nonzero localization can only have c=1, so only the acyclicity condition is additional.

## 7. Relation to the semisimple result and the remaining gap

The earlier semisimple c=1 result is a special case at the level of conclusions. There, the actual top tensor-square vanishing forces no composable pair in the Ext^1 support graph, hence acyclicity. The present universal coextensions allow an arbitrary nonsemisimple relative endomorphism ring and remove the backwards degree-zero Hom obstruction left by unequal shifts. They do not assume that the degree-zero ring is directed.

The full canonical unit and trace conditions have not been proved to force acyclicity of the full Ext^1 support graph. If there is a directed cycle, this finite source-removal induction has no starting source on that strongly connected part. Selecting a top-radical support graph instead would silently omit actual Ext groups and is not justified. No resolution of that remaining canonical cyclic case is asserted. The separate actual partial-exceptional localization countertest produced in this session shows that even the actual localization-unit self-Tor return, together with its trace identities, does not force acyclicity; it lacks the full regular Wakamatsu core and the canonical DA coupling. Thus acyclicity cannot be inferred merely from those already isolated unit and trace constraints.

This extends the previous class theorem and its ARC reduction. Full WTC, GSC and ARC remain open.


## 8. Higher universal cones need an additional argument

Work over any field k, with finite LEFT modules. Let A have quiver

    a:1->2, b:2->3, c:1->3,

and relation ba=0. Products are composed right to left. Put P_j=Ae_j,
S=S_1 and Z=P_1. Then

    P_1 has basis e_1,a,c and radical S_2 direct_sum S_3,
    P_2 has basis e_2,b and radical S_3,
    P_3=S_3.

The projective resolution of S is

    0 -> P_3 --(b,0)--> P_2 direct_sum P_3
      --(a,c)--> P_1 -> S -> 0.                       (1)

The displayed maps between left projectives are right multiplication.
Their composite is zero because ba=0. Exactness follows from the displayed
path bases. In particular gl.dim A=2.

Applying Hom_A(-,Z) to (1) gives the complex

    k --lambda |-> (lambda,lambda)--> k^2 --0--> k

in degrees zero, one and two. The second differential is zero since b
annihilates the vertex-two part ka of P_1. Therefore

    Hom_A(S,Z)=0,
    Ext_A^1(S,Z)=k=Ext_A^2(S,Z).                       (2)

Every positive self-Ext of S vanishes: Hom(P_2,S)=Hom(P_3,S)=0.
Every positive self-Ext of Z vanishes because Z is projective, and
Ext_A^{>0}(Z,S)=0. Also End(S)=End(Z)=k and Hom_A(Z,S)=k.
Consequently the FULL positive-Ext support graph of the two types S,Z is
the acyclic graph with the single arrow S->Z.

These objects generate the whole perfect category. The sequence
0->rad P_1->P_1->S->0 puts S_2 direct_sum S_3 in thick(S direct_sum Z).
Taking summands gives both S_2 and S_3, then their short projective sequence
gives P_2; thus every projective lies in that thick category.

Choose a nonzero class f in Ext_A^2(S,Z), viewed as S[-2]->Z in D^b(A-mod),
and form its universal top-degree cone

    S[-2] --f--> Z -> E -> S[-1].                     (3)

For q>=2, applying Hom(S,-) shows Hom(S,E[q])=0: at q=2 the preceding map
Hom(S,S)->Hom(S,Z[2]) is the isomorphism sending the identity to f, and
the following Hom(S,S[1]) vanishes; higher groups vanish by (1) and the
self-orthogonality of S. Thus the intended highest cross group is indeed
killed.

Nevertheless applying Hom(Z,-) to (3), shifted by one, gives

    Hom(Z,E[1]) = Hom(Z,S)=k,                         (4)

because Hom(Z,Z[1])=Hom(Z,Z[2])=0. Rotate (3) as
Z->E->S[-1]->Z[1] and apply Hom(-,E[1]). The adjacent terms are
Hom(S,E[2]) and Hom(S,E[3]), both zero. Hence

    Hom(E,E[1]) = Hom(Z,E[1]) = k.                    (5)

The first higher universal cone therefore creates a positive self-map
even though the original full positive-Ext graph is acyclic and its
objects are individually exceptional and generate per(A). The reverse
degree-zero map Z->S is the exact source of this new degree-one group.
Equation (5) concerns E as an object; no assertion that E is indecomposable
is needed or made.

This disproves the direct extension of the degree-one pair lemma using
that top-cone step. It does NOT disprove existence of a silting replacement:
A itself is one here. Nor is this a Wakamatsu or GSC counterexample. The
additional claim that arbitrary acyclic full positive-Ext support provides
a finite silting completion containing the given Wakamatsu module remains
unproved. This fixture is a sharp scope guard, not a new classical target.


## Canonical implications

This strengthens homological-implications claim 107 from the semisimple
degree-one case to acyclic full Ext¹ support. The finite universal
coextension step is identified literature; the Wakamatsu transport and
GSC application are proved/agent, with independent audits. Publication
novelty of these applications has not been checked.

The [actual localization example](../../gorenstein-symmetry-proof/notes/2026-09-09-234817-a-unital-localization-with-every-diagonal-nonzero.md)
shows that the unit and the isolated trace constraints do not imply the
needed acyclicity. Section 8 excludes only the displayed higher-cone
construction, and does not exclude another tilting replacement. No new
target allocation or full classical resolution follows.
