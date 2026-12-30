# Homological selection bounds for faithful bricks

Date: 2026-10-04T19:44:50+09:00
Agent: Codex (GPT-6); constructing agents `/root/brick_nogap_structure`
(sections 1–7), `/root/brick_nogap_sources` (section 8), and `/root` (section 9).
Status: proved/agent for the new rank bounds and conditional consequences;
not independently audited or owner-checked. Faithfulness-implies-rigidity
and one-sided tau-rigidity remain open in this investigation. No new
computation is used as evidence.

Let k be algebraically closed, A finite dimensional and basic, and M a
nonsimple right A-module with End_A(M)=k. Finite representation type is
assumed precisely where stated. The question motivating the investigation
adds faithfulness and asks whether Ext^1_A(M,M)=0. None of the new rank
bounds below assumes faithfulness.

## 1. Self-extensions of a finite-type brick have dimension at most one

This is the elementary bound already used in the campaign. Its proof also
explains what is missing from a proposed rigidity argument.

For a nonzero self-extension xi,

    0 -> M --j--> E --q--> M -> 0,

applying Hom(M,-) shows Hom(M,E)=k j: the connecting map sends id_M to
xi and is injective. Thus j(M) is the unique submodule of E isomorphic to
M. Every endomorphism of E preserves it and induces scalars alpha and beta
on the submodule and quotient. Extension compatibility forces alpha=beta.
An endomorphism zero on both ends is a scalar multiple of j q. Therefore

    End(E)=k[epsilon]/(epsilon^2),

and E is indecomposable. If two such middle terms are isomorphic, uniqueness
of the submodule M makes their extension classes scalar multiples. Hence
the projective space P(Ext^1(M,M)) injects into the isomorphism classes of
indecomposable modules of dimension 2 dim M. Finite representation type
forces dim Ext^1(M,M)<=1.

Faithfulness of M merely makes E faithful as well: ann(E) is contained in
ann(M). The calculation supplies no contradiction to such an E existing.
In particular, a claim that the two middle terms must form a positive-
dimensional family is unavailable when the self-Ext space is one-dimensional.

## 2. Finite type bounds every socle pushout map

Fix a simple S with

    r = dim Hom_A(S,M)>0,
    e = dim Ext^1_A(M,S).

For each j:S->M define the linear pushout map

    P_j: Ext^1(M,S) -> Ext^1(M,M).

**Proposition.** If A is representation finite, then for every j,

    rank P_j <= e-r+1.                                  (1)

In particular r<=e+1. If r=e+1, every P_j is zero. If r=e and at least one
P_j is nonzero, a general simple quotient M/j(S) is a brick.

**Proof.** The detailed cut-stratum proof is in the constructing note
[generic-cut strata](2026-10-04-192927-generic-cut-strata-and-the-selection-gap.md), sections 1-3; its argument is repeated
here to make the rank conclusion self-contained.

Hom(M,S)=0: a nonzero map M->S followed by a nonzero embedding S->M would
be a nonzero nonscalar endomorphism of M. For N=M/j(S), the long exact
sequence obtained by applying Hom(M,-) consequently gives

    dim Hom(M,N)=1+e-rank P_j.                           (2)

Simple submodules of type S form P(Hom(S,M))=P^(r-1). For a fixed quotient
isomorphism class N, the morphism Surj_A(M,N)->P^(r-1) sending a surjection
to its kernel has fibres isomorphic to Aut(N). Surj_A(M,N) is open in
Hom(M,N), and Aut(N) is open in End(N). Therefore its image T_N has

    dim T_N=1+e-rank P_j-dim End(N).                    (3)

Finite representation type gives finitely many quotient classes. Their
constructible strata partition P^(r-1), so a unique one is dense and has
dimension r-1. The assignment j -> P_j is linear, hence its matrix entries
are linear functions of j and its maximal rank rho occurs on a nonempty
open cone. Intersect this open set with the dense quotient stratum. Formula
(3) gives

    dim End(N_gen)=e-r+2-rho.                           (4)

The quotient is nonzero, so its endomorphism dimension is at least one.
Thus rho<=e-r+1. Every P_j has rank at most rho, proving (1). If r=e+1,
the bound is zero. If r=e and some P_j is nonzero, then rho=1, and (4)
makes the general quotient a brick. QED.

More generally, (4) gives a refined local criterion: a general quotient is
a brick exactly when rho=e-r+1. The old strict local inequality r>e is
the case where this right side is zero. This criterion uses the actual
maps into self-Ext, not just the dimensions r and e.

## 3. The exact dual bound

Fix a simple S with

    t = dim Hom_A(M,S)>0,
    e' = dim Ext^1_A(S,M).

For q:M->S, let

    Q_q: Ext^1(S,M) -> Ext^1(M,M)

be pullback along q. If A is representation finite, then

    rank Q_q <= e'-t+1 for every q.                    (5)

If t=e'+1, all Q_q vanish. If t=e' and some Q_q is nonzero, a general
kernel of a simple quotient M->S is a brick.

**Proof.** Now Hom(S,M)=0. Applying Hom(-,M) to 0->N->M->S->0 gives

    dim Hom(N,M)=1+e'-rank Q_q.

The image map Inj_A(N,M)->P(Hom(M,S)) has fibres Aut(N). Thus its kernel
isomorphism stratum has dimension 1+e'-rank Q_q-dim End(N). Finite type
gives a dense stratum; maximal rank sigma occurs on an open cone. Hence

    dim End(N_gen)=e'-t+2-sigma >=1,

which proves the bound and both special cases. QED.

## 4. A conditional rigidity mechanism when self-Ext is socle detected

For a minimal projective presentation

    0 -> Omega M -> P -> M -> 0,

Ext^1(M,M) is Hom(Omega M,M) modulo restrictions of maps P->M. Define
the socle-detected subspace to be the image in Ext^1(M,M) of maps
Omega M->M whose images lie in soc M. It is the sum, over simples S_i
and embeddings j:S_i->M, of the images of P_j.

Indeed, a map to the semisimple module soc M is a sum of composites
Omega M->S_i->M. Every map Omega M->S_i represents a class in
Ext^1(M,S_i): minimality makes the restriction map Hom(P,S_i)->
Hom(Omega M,S_i) zero. Composing with j is precisely pushout on the
corresponding extension class. If Omega M is semisimple, every map from
it has semisimple image, so this subspace is all of Ext^1(M,M).

**Conditional theorem.** Suppose A is representation finite, M has no
brick simple-socle quotient, its self-Ext is socle detected, and for every
simple type occurring both in soc M and top(Omega M),

    dim Ext^1(M,S_i) <= dim Hom(S_i,M).                  (6)

Then M is rigid.

**Proof.** Write e_i,r_i for these two dimensions. If r_i>e_i, section 2
already gives a brick quotient, contrary to hypothesis. Thus every relevant
pair satisfies r_i=e_i. The final assertion of section 2 says that any
nonzero P_j would again give a brick quotient. All these pushout maps
therefore vanish. Their images span self-Ext by the detection hypothesis,
so Ext^1(M,M)=0. QED.

In particular this applies when Omega M is semisimple and (6) holds. It
explains rigidity of the inaccessible M7 example from its equalities
Omega M=soc M and the absence of brick quotients, without assuming an
independent self-rigidity theorem.

Dually, one may use a minimal injective copresentation and maps from M
to Omega^- M that factor through top M. If every self-extension is detected
there, there are no brick codimension-one submodules, and

    dim Ext^1(S_i,M) <= dim Hom(M,S_i)

for the relevant types, then M is rigid. A semisimple cosyzygy suffices for
the detection hypothesis. This follows by dualizing the argument or using
the pullback maps of section 3.

This is conditional: faithfulness alone has not been shown to imply the
detection hypothesis or inequality (6). For an inaccessible nonrigid brick
with semisimple syzygy, the result forces at least one contributing type
with e_i>=r_i+1. That is a precise numerical place where such a candidate
would have to evade the mechanism.

## 5. The existing faithful obstructed brick detects the finite-type step

Here consume the existing proved/agent construction in Claim 8, rather
than auditing it. Its evidence is

    threads/brick-conjectures/notes/
      2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md,

especially "The periodic resolution and Yoneda product". Its algebra has
arrows a:1->2, b:3->2, a loop x at 2, and relation x^2=0. Its faithful
brick B has dimension vector (1,3,1). At vertex 2 its basis is u,v,w,
with vx=u and ux=wx=0; the incoming arrows have images v and v+w.

The accepted calculation gives

    Omega B=S_2, soc B=S_2^2,
    Ext^1(B,S_2)=k,
    Ext^1(B,B)=k,

where the latter is represented by z->w, for a generator z of Omega B.
Maps z->u represent zero in self-Ext. Consequently, for an embedding
j:S_2->B with image k(alpha u+beta w),

    rank P_j = 1 if beta!=0, and 0 if beta=0.

Here e=1 and r=2, so the representation-finite bound (1) would require
rank P_j<=0. The example violates it exactly on the open set beta!=0.

This violation directly constructs the infinite quotient family, without
trying to integrate B's obstructed self-extension. Equation (2), which
does not require finite type, gives dim Hom(B,N_j)=1 for beta!=0. Since
precomposition with the quotient B->N_j injects End(N_j) into that Hom
space, N_j is a brick. If two such quotients were isomorphic, their two
quotient maps to a common representative would belong to a one-dimensional
Hom space and hence have the same kernel. Distinct lines therefore give
nonisomorphic bricks. The algebra is representation infinite.

Thus the finite-type rank bound sees information absent from the local
deformation ring of B itself. Claim 8 shows that an open faithful brick
with an obstructed self-extension and even Filt(B) equivalent to the
finite category mod k[t]/(t^2) need not be rigid. Finite type of the whole
ambient algebra, not merely that one-simple extension category, is the
essential hypothesis to exploit.

## 6. Ring-epimorphism perspective, only a reformulation

A categorical ring epimorphism f:A->B means that any two ring homomorphisms
from B to a common ring which agree on f(A) are equal. It need not be a
surjective linear map or a surjective ring homomorphism.

For a d-dimensional brick M, its action gives

    rho:A -> Mat_d(k).

This is a categorical ring epimorphism. Indeed every right Mat_d(k)-module
is a direct sum of copies of its simple row module M. The equality
End_A(M)=k makes every A-linear map between these sums Mat_d(k)-linear,
so restriction is fully faithful. This implies the ring-epimorphism
property: if two ring maps agree on A, the identity map between the two
resulting module structures on their common target is A-linear, hence
linear for Mat_d(k), forcing the ring maps to agree. Finite-dimensional
M also gives the asserted fullness for arbitrary direct sums, since the
image of each copy of M lies in a finite subsum.

Faithfulness is exactly injectivity of rho. Rigidity of M is exactly
extension-closure of the restriction image add(M): a nonzero self-extension
cannot have semisimple middle term in add(M), and extensions of sums of M
split when Ext^1(M,M)=0.

Thus the target asks whether these injective categorical ring epimorphisms
from representation-finite A to a simple matrix algebra always have
extension-closed restriction image. This is a reformulation, not a proof.
Claim 8 gives a counterexample if representation-finiteness is omitted.
Allowing a product of matrix algebras is also too broad: the [faithful Hom-orthogonal D5 pair](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md) has a nonzero cross-extension over a finite-
type algebra. No unproved implication about ring epimorphisms is used in
sections 1-5.

## 7. Stopping boundary

No faithful representation-finite nonrigid brick was constructed, and no
proof that all such bricks are rigid was found. The stronger assertion
that at least one of Hom(M,tau M), Hom(tau^- M,M) vanishes is likewise
unproved here. The exact progress is the finite-type pushout/pullback rank
restriction, its refined brick-cut criterion, the conditional detection
theorem, and the way it explains the existing representation-infinite
obstructed-brick example.

## 8. Reduction to faithful Auslander–Reiten neighbours

### Exact primary source
R. Bautista and S. Brenner, On the number of terms in the middle of an
almost split sequence, in Representations of Algebras, Lecture Notes in
Mathematics 903 (1981), pp.1--8.

Local primary-source derivative:
  references/derived/text/bautista-brenner-number-middle-terms.txt
Opening Theorem, printed p.1, derivative lines8--25; proof begins at
derivative line447. Metadata and original provenance:
  references/derived/text/bautista-brenner-number-middle-terms.metadata.json
  [local literature archive: ba/bautista-brenner/]
    on-the-number-of-terms-in-the-middle-of-an-almost-split-sequence.pdf

Exact scope: an Artin algebra of finite representation type. If
0->L->direct-sum_{r=1}^n E_r->N->0 is almost split and every E_r is
nonzero indecomposable, then n<=4; if n=4, at least one E_r is
projective-injective. The count includes multiplicities.
The derivative renders the <= sign poorly; the theorem's explicit n=4
clause and the later primary formulation below disambiguate it.

S. Liu, Almost split sequences for non-regular modules, Fundamenta
Mathematicae143 (1993), 183--190, Theorem7, printed p.186, gives the
same conclusion under the broader predecessor/successor hypotheses.
Local derivative:
  references/derived/text/liu-almost-split-nonregular-1993.txt
The theorem and following remark are at derivative lines145--166.
The remark explicitly says every indecomposable in finite type has a
projective predecessor and an injective successor, so it applies here.
This is corroboration of scope, not an independent proof audit.

### A faithful brick excludes four-term middle sequences globally
Let A be finite-dimensional and let M be a faithful brick. Suppose P is
an indecomposable projective-injective module. Faithfulness gives an
embedding A->M^r: choose a k-basis m_1,...,m_r of M and send a to
(m_1 a,...,m_r a). Its kernel is ann(M)=0. Restrict to the projective
summand P of A. The resulting injection P->M^r splits because P is
injective. Krull--Schmidt, together with indecomposability of M, gives
P isomorphic to M. Thus M itself is projective-injective.

Consequently either M is projective-injective, in which case both tau
defects vanish, or A has no indecomposable projective-injective modules.
In the latter case, if A is representation-finite, the Bautista--Brenner
theorem gives:

  EVERY almost split sequence over A has at most three indecomposable
  middle summands, counted with multiplicity.

This is a global property of A, not just of the two sequences adjacent
to M. It also follows from the [established Hom(DA,A)=0 obstruction](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md); the displayed direct proof isolates exactly
the projective-injective case needed here.

### Exact defect formulas using only faithful epi/mono neighbors
Set a=dim Hom(M,tau M), b=dim Hom(tau^- M,M), taking tau M=0 when M is
projective and tau^- M=0 when M is injective. No rigidity is assumed.
Suppose first M is nonprojective and write the almost split sequence

  0 -> tau M --f--> E --g--> M -> 0,
  E = direct-sum E_r,       g_r:E_r->M.

Every composite M->E->M is zero. Otherwise it is a nonzero scalar
endomorphism of the brick M, and rescaling supplies a section of g,
contrary to the nonsplit almost split sequence. Left exactness therefore
gives an isomorphism

  Hom(M,tau M) -> Hom(M,E).

Every component g_r is irreducible, hence either monic or epic: factoring
through its image would otherwise factor it as a nonsplit epimorphism
followed by a nonsplit monomorphism. If g_r is monic, a map h:M->E_r
has g_r h=0 by the preceding brick argument, so h=0. Hence

  a = sum over EPIC g_r of dim Hom(M,E_r)
    = sum over EPIC g_r of dim Hom(M,ker g_r).

The second equality is the factorization through ker g_r of each h.
Each epimorphic predecessor E_r is faithful: ann(E_r) annihilates its
quotient M, and ann(M)=0.

Dually, for M noninjective write

  0 -> M --j--> F -> tau^- M -> 0,
  F = direct-sum F_s,       j_s:M->F_s.

Every composite M->F->M is zero, as a nonzero scalar would split j.
Applying Hom(-,M) identifies Hom(tau^- M,M) with Hom(F,M). If j_s
is epic, a return map h:F_s->M satisfying h j_s=0 must vanish.
Therefore

  b = sum over MONIC j_s of dim Hom(F_s,M)
    = sum over MONIC j_s of dim Hom(coker j_s,M).

Every monomorphic successor F_s is faithful, since it contains M.
These statements hold over every field with the convention End(M)=k.
Combined with the preceding bound, there are at most three terms in each sum in
the nontrivial finite-type setting.

### Why this does not give a+b<=2 or one-sided vanishing
The bound on the number of summands is not a bound on any of the Hom
spaces in these neighbour formulas. Also, the terms in those sums count all module
maps, not just irreducible maps. Faithful predecessors and successors
need not be bricks. Neither the source theorem nor the elementary
formulas compare the incoming and outgoing sums so as to exclude both
from being positive.


## 9. What a total defect bound of two would imply

This is a conditional consequence, not a proof of the bound. Assume that
A is basic representation finite, M is a faithful nonsimple brick with no
brick simple cut, and

    a=dim Hom(M,tau M), b=dim Hom(tau^- M,M), a+b<=2.

Write d_i=dim M_i, s_i=dim Hom(S_i,M), t_i=dim Hom(M,S_i),
e_i=dim Ext^1(M,S_i), f_i=dim Ext^1(S_i,M), and
delta=sum_i d_i(s_i-t_i). The [weighted presentation identities](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md)
give

    U=sum_i d_i(s_i-e_i)=delta+1-a,
    V=sum_i d_i(t_i-f_i)=-delta+1-b.

Absence of a brick simple cut makes every local margin nonpositive by
the local inequality. Thus U<=0 and V<=0, whereas their sum is
2-a-b>=0. Necessarily

    a+b=2, U=V=0, delta=a-1.

Faithfulness implies d_i>0 at every primitive vertex. The vanishing
weighted sums of nonpositive terms therefore force, for every i,

    e_i=s_i, f_i=t_i.

The minimal projective presentation identifies e_i with the multiplicity
of S_i in top(Omega M), since restriction of maps from the projective
cover to a simple vanishes on its radical. Dually f_i is the multiplicity
of S_i in soc(Omega^- M). Hence

    top(Omega M) ~= soc M, soc(Omega^- M) ~= top M.

For every active simple type, the exact equality case in the
[cut-stratum formula](2026-10-04-192927-generic-cut-strata-and-the-selection-gap.md)
now applies: every generic cut has endomorphism dimension two, every
pushout or pullback map into self-Ext is zero, and the endomorphism
dimension of any cut equals two plus the codimension of its isomorphism
stratum. Section 4 gives rigidity if the syzygy or cosyzygy is semisimple.
Without that extra condition, these identities do not prove rigidity.

The remaining possibilities for (a,b) are (2,0),(1,1),(0,2). If one of
a,b vanishes, faithful tau-rigidity or its dual gives projective or
injective dimension at most one, and in particular rigidity. The source
is Adachi–Iyama–Reiten, [tau-tilting theory, arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4),
`source/TAUTILTING5.tex`, proposition `faithful`, lines 487–493; it credits
Assem–Simson–Skowronski, VIII.5.1. This does not establish that one side
always vanishes.

Neither the bound a+b<=2 nor the stronger a*b=0 is proved here. The
conditional reduction separates that missing global estimate from the
further need to choose a cut with semisimple two-dimensional endomorphism
ring and a nonzero cross-extension.

## Canonical implications

The maximal pushout/pullback rank gives an exact generic brick-cut
criterion, refining the dimension-only inequality. Socle or top detection
of self-extensions gives a conditional rigidity mechanism. A faithful
brick also restricts all almost split middle terms to at most three
summands unless it is projective-injective; only faithful neighbours of
the specified epi/mono types contribute to its tau defects. Neither
these facts nor the current graded-companion reduction proves the
required global defect bound or cut selection. The full no-gap question
remains open.
