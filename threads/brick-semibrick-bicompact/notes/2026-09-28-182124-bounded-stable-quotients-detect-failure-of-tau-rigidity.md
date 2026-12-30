# Bounded stable quotients detect failure of tau-rigidity in rigid modules

Date: 2026-09-28T18:21:24+09:00
Agent: /root
Status: proved/agent, using the audited minimum-image stability theorem

## Statement

Let A be a nonzero finite-dimensional algebra over an algebraically closed field
k of arbitrary characteristic. All modules are finite-dimensional right
A-modules. Write J=rad A, S=soc(A_A)={a in A : aJ=0}, and

    b_A=max_I dim_k(I/soc I),

where I runs through the indecomposable right injectives. S is a
nonzero two-sided ideal when A is nonzero. It need not be contained in J.

For every module M which is not tau-rigid, the least dimension of a
quotient Q of M with Ext^1_A(M,Q)!=0 equals the least positive rank of
a map M->tau M. The isomorphism classes of quotients attaining this
minimum form a semibrick. Every such Q is stable for an integral weight.
In particular the brick-quotient test in Claim 126 can be restricted to
stable brick quotients.

If M is ordinarily rigid, meaning Ext^1_A(M,M)=0, these minimum
witnesses additionally satisfy

    dim_k Q <= b_A,          QS=0.                       (1)

The bound depends only on A, not on M. For a rigid brick B which is
not tau-rigid, Q is a proper quotient and Hom_A(Q,B)=0. The dual
statement detects failure of tau-inverse-rigidity by a stable submodule
R with Ext^1_A(R,B)!=0: it has dimension at most
max_P dim_k rad P and is annihilated by soc(_A A).

Consequently, if A is brick-discrete, one finite set of stable bricks
over A/S detects failure of tau-rigidity for every ordinarily rigid
module. The same conclusion holds if A/S is brick-finite, without
assuming that A is brick-discrete.

This is a detection theorem. It does not bound the number or dimensions
of source bricks having a fixed witness.

## Monomorphisms survive the costable quotient

Let N have no nonzero injective direct summand. No nonzero monomorphism
i:Q->N can factor through an injective. Indeed, suppose i=v u through
an injective I. Extend u along the essential embedding Q->E(Q) to
u':E(Q)->I. The map v u' is injective because its kernel meets the
essential submodule Q trivially. Thus E(Q) embeds into N; this
embedding splits because E(Q) is injective. This is a contradiction.

The Auslander--Reiten translate tau M has no injective direct summands.
The standard Auslander--Reiten duality therefore gives, for any nonzero
submodule Q of tau M,

    Ext^1_A(M,Q)!=0,

since its inclusion represents a nonzero element of
costable Hom_A(Q,tau M). Here costable means modulo maps factoring
through injectives. No projective-dimension assumption is being used.

## Identifying the minimum witnesses

Choose f:M->tau M of minimum positive rank r and put Q=im f.
The preceding paragraph shows that Q is an Ext witness, and Q is a
quotient of one copy of M. Conversely, any quotient Q' of M with
Ext^1(M,Q')!=0 has a nonzero map h:Q'->tau M representing a nonzero
costable class. Composing with the epimorphism M->Q' gives a nonzero
map M->tau M of rank at most dim Q'. Hence dim Q'>=r.

This also shows that every minimum-dimensional witness Q' is isomorphic
to an image of rank r: the map h above must be monic. Therefore the
minimum-image stability theorem applies to all the minimum witnesses,
not just to one chosen image.

For completeness, write sigma=[P_0]-[P_1] for the class of the minimal
projective presentation of M, and ell=[A], so ell(X)=dim_k X. The
audited theorem makes each minimum witness Q stable for

    theta_Q=(dim_k Q)sigma-sigma(Q)ell.                  (2)

Its proof uses Hom(M,L)=0 for every proper submodule L of Q and
Hom(Q/L,tau M)=0 for every nonzero proper quotient. The two strict
signs in the projective-presentation weight formula give stability in
the convention theta_Q(L)<0 for nonzero proper L.
The source assumes basicness, but this proof and the weight formula
hold without it; using ell=[A] retains the actual k-dimension in (2).
Thus no dimension estimate is transported through a Morita equivalence.

If Q and Q' are two minimum witnesses, realize both as quotient images
inside tau M. A nonzero h:Q->Q' composes with M->>Q and Q'->tau M
to a map of rank at least r. Since both modules have dimension r,
h is an isomorphism. Thus the distinct isomorphism classes form a
semibrick. The weights in (2) need not be the same for different Q.

There is also no costable ambiguity on Hom(Q,tau M): every nonzero
map in this space is monic, by the same minimum-rank argument. Hence

    dim Ext^1_A(M,Q)=dim Hom_A(Q,tau M),
    sigma(Q)=dim Hom_A(M,Q)-dim Ext^1_A(M,Q).           (3)

The equality (3) is restricted to these witnesses; it is not a general
Euler identity for modules of arbitrary projective dimension.

## The uniform bound and the socle quotient

Suppose Ext^1(M,M)=0. Auslander--Reiten duality says that every map
M->tau M factors through an injective. Choose a nonzero such map and
decompose the intermediate injective into indecomposable summands.
At least one resulting composition

    M -> I -> tau M

is nonzero. Every map v:I->tau M kills soc I. Indeed, soc I is simple
and essential in the indecomposable injective I. If v did not kill it,
v would be monic, exhibiting a split injective summand of tau M.
Thus the displayed composition has rank at most dim(I/soc I), proving
the bound r<=b_A.

More is true for every injective factorization, not just this component.
Write an indecomposable right injective as D(Ae). Then

    I/soc I is isomorphic to D(Je).

For a in S one has aJ=0. The right action on D(Je), given by
(phi a)(x)=phi(ax), is therefore zero for every a in S. Every image of
an injective in tau M is annihilated by S. Their sum is also
annihilated by S, and hence so is the image of every map M->tau M
when M is rigid. This proves QS=0 in (1).

For a rigid brick B, Q cannot equal B because Ext^1(B,B)=0. If a
nonzero map Q->B existed, composition with B->>Q would be a nonzero
endomorphism of B and hence invertible, contrary to properness. The
dual assertions follow by applying the proof to DB over A^op and
dualizing the witness quotient. Stability is preserved after changing
the sign of the transported weight.

## Finite detection and the unresolved induction

If A is brick-discrete, it has only finitely many brick isomorphism
classes of dimension at most b_A. Let F_A contain the stable ones in
that range annihilated by S. For every ordinarily rigid M,

    M is tau-rigid
    iff Ext^1_A(M,Q)=0 for each Q in F_A admitting M->>Q. (4)

The forward implication follows from the usual Ext/Fac criterion;
the reverse implication follows from (1). Alternatively, if A/S is
brick-finite, take the finite set of all stable A-bricks annihilated by
S. Stability uses the same submodules before and after inflation, so
there is no ambiguity about treating them as A-modules.

Cofinite ordinary rigidity implies brick-discreteness: for each
dimension vector there are only finitely many open rigid orbits, and
only finitely many nonrigid brick exceptions. Thus (4) applies under
the active campaign hypothesis. After passage to a minimal
brick-infinite quotient, its proper socle quotient is brick-finite
independently of this argument. The forward-citation check of the
ordinary-rigidity source was rerun at the campaign restart; both
enabled providers resolved and returned zero citing records. That
coverage does not exclude unindexed follow-ups; the September 2026
minimum-image theorem is independently known here.

The remaining induction is not automatic. In a hypothetical minimal
counterexample there must be infinitely many rigid non-tau-rigid
bricks, by the cofinite tau-rigidity theorem. A fixed Q in the finite
set would consequently occur as a proper quotient of infinitely many
of them, with Ext^1(B,Q)!=0. The theorem bounds Q, not these B.
It neither places the B in mod(A/S) nor asserts that they lie in one
smaller Jasso reduction. Such a passage or a separate bound on these
sources is still needed for a full proof.

## One fixed minimum witness can have unbounded rigid sources

The Omega_3 family in Claim 88 makes the remaining limitation explicit.
Use its notation

    R=k[alpha,beta]/(alpha,beta)^2,
    S_r=span(alpha e_i+beta e_(i+1) : 1<=i<r),
    B_r=(k^r -> R^r/S_r),
    I=(k -> k), with identity arrow and zero loops.

The B_r are faithful rigid bricks. Their rigidity is already proved
in the September 5 morphism-pencil note. For r>=2, the projective-cover
sequence has kernel S_2^(r-1). Applying Hom_A(-,I) gives

    dim Ext^1_A(B_r,I)=r-1,

because every map P_1^r->I kills that kernel: its displayed generators
are loop images, and both loops act as zero on I. There are epimorphisms
B_r->I, indeed every nonzero map in the r-dimensional Hom space is epic.
The only simple quotient of B_r is S_1, and Ext^1_A(B_r,S_1)=0 by the
same projective-cover sequence. Thus I is a minimum-dimensional Ext
witness for every r>=2. It is stable for the weight (1,-1).

Here soc(A_A) is spanned by alpha,beta,mu alpha,mu beta, and its quotient
is the representation-finite path algebra on 1->2. Consequently there
is a finite detecting set for every rigid module over this brick-infinite
algebra, and the single witness I already has unbounded faithful rigid
source bricks. Finiteness of the detecting set, even together with
minimal brick-infinitude of A, cannot establish the proposed source
bound without using the global cofinite-rigidity hypothesis.

This is consistent with the known infinite family of nonrigid bricks
of dimension vector (1,2) over Omega_3. It is not a counterexample to
the campaign target. The earlier inverse-translate calculations also
rule out obtaining a subquadratic Euler estimate from rigidity of the
selected source sequence alone.

## Source and provenance

The new literature input is Mousavand--Paquette, *A Proof of the Second
brick-Brauer-Thrall Conjecture for E-infinite algebras*,
[arXiv:2609.31417v1](https://arxiv.org/abs/2609.31417v1), local file
`references/items/arxiv/2609.31417v1/source/ArxiV_Sept2026_1_.tex`,
lines 326--353. The source is stated for left modules; apply it to
A^op. Its proof and conventions were checked in the
[September 28 source audit](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md).

Claim 126 and its September 9 proof supply the prior brick-quotient
criterion. The argument here identifies its dimension-minimal
witnesses with the new stable images and proves the additional uniform
bound and annihilator statement. These are constructing-agent proofs,
not independently audited or owner-checked. No computation or data
artifact is used as evidence.

## Canonical implications

Strengthen Claim 126 with stable minimum witnesses, the uniform bound
for rigid modules, and detection in the fixed socle quotient. Keep the
ordinary-rigidity campaign active and its full target open. The next
global question is control of source bricks with one fixed witness;
finiteness of the witness set alone is not campaign completion.
