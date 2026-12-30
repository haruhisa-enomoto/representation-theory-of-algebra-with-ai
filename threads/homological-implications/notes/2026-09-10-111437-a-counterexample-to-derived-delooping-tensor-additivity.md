# A counterexample to the derived-delooping tensor extension

Date: 2026-09-10T11:14:37+09:00
Agent: /root
Status: proved/agent, using an exact F_5 certificate and a scalar-extension argument; not owner-checked

## The question and its negative answer

Ruoyu Guo, *Symmetry of Derived Delooping Level*, Algebras and
Representation Theory 28 (2025), 1125–1137,
[DOI 10.1007/s10468-025-10355-4](https://doi.org/10.1007/s10468-025-10355-4),
asks in the final Question, part (2), whether the second-factor hypothesis
in his tensor theorem can be relaxed, including to
`ddell B=Findim B^op`. The exact versioned source is arXiv:2406.00253v2,
`Submission_v3.tex`, lines 590–596; the preceding tensor corollaries
are at lines 561–582. Union allocation 33 selected the assertion

    [q-dell A=Findim A^op=m<infinity for all q>=1,
     ddell B=Findim B^op=n<infinity]
        implies ddell(A tensor B)=Findim((A tensor B)^op)=m+n.

Here A,B are nonzero split finite-dimensional algebras over a field.
Delooping uses finite right modules; Findim A^op concerns arbitrary left
A-modules of finite projective dimension.

**Theorem.** Over every field k of characteristic five, there are split
basic algebras L,B of dimensions three and ten with

    q-dell L=Findim L^op=0 for every q>=1,
    ddell B=Findim B^op=1,
    ddell(L tensor_k B)=2 > 1=Findim((L tensor_k B)^op).

Thus the proposed replacement by the derived-delooping equality fails.
In particular the counterexample exists over an algebraically closed
field, as in the source's tensor section. This does not rule out more
restricted extensions or settle the variant requiring the second
factor's ordinary delooping level to equal its opposite Findim.

## The presentation

Paths concatenate from left to right. Put

    L = k<u,v>/(u,v)^2,
    R = k<x,y,z>/(x^2,y^2,z^2,zy,yx+2xy,zx-xz,yz-xz).

The algebra B has vertices s,o, arrow p:s->o and loops x,y,z at o.
Use the R-relations and add

    px-2py=0,       pab=0 for all a,b in {x,y,z}.

The old projective P_o=e_oB is R, with dimension six. The new projective
P_s=e_sB has dimension vector (1,3); its old radical M has basis p,py,pz.
Let S,T be the old and new B-simples respectively, and let U be the
unique L-simple. Write C=L tensor B and W=U tensor S. Its other simple
is X=U tensor T. The source corner of C is L; taking the component at
s is an exact functor from finite right C-modules to finite right
L-modules.

The earlier [module obstruction note](2026-09-10-104008-an-ordinary-module-tensor-obstruction.md)
establishes the factor invariants and `1<=ddell C<=2`. The new step
below excludes every value-one certificate, not only that earlier
note's unsuccessful tensor certificate.

## A universal obstruction to a value-one certificate

For an Artin algebra Gamma let Z_2 be the full subcategory of stable
summands of second syzygies, including projectives. A left Z_2
approximation f:M->D means D is in Z_2 and every map from M to an
object of Z_2 factors through f in the ordinary module category.

**Lemma 1.** If ddell_Gamma Y<=1, then Omega Y is a direct summand of
a module in an exact sequence

    0 -> A -> V -> B -> 0,        A,B in Z_2.

**Proof.** A value-one certificate may be written
`0->B->E->Y->0`, with B in Z_2 and Omega E in Z_2; a length-zero
certificate is included by taking B=0. Compose a projective cover
P->E with E->Y. Its kernel V fits into
`0->Omega E->V->B->0`. Since P->Y is an epimorphism from a projective,
V is isomorphic to Omega Y plus a projective summand. QED.

**Lemma 2.** Let M be finite, and suppose f:M->D is a monic left
Z_2 approximation. Put K=coker f and let g:Omega K->E be a left Z_2
approximation. There is a monomorphism i:M->V, universal for maps from
M to extensions of two objects of Z_2, with

    0 -> E -> V -> D -> 0.

**Proof.** Push out the projective-cover sequence
`0->Omega K->P_K->K->0` along g to obtain
`0->E->H->K->0`. Pull this sequence back along D->K. This gives V
and the displayed extension. The map i sends M to the pullback through
f:M->D and the zero map M->H.

Take any map h:M->Y and exact sequence `0->A->Y->B->0` with A,B in
Z_2. The composite M->B factors as M->D->B. Pull the extension back
to D. Its class in Ext^1(D,A) vanishes after pullback to M, because h
supplies a lift. The long exact sequence of `0->M->D->K->0` shows
that the class comes from Ext^1(K,A).

Every class in Ext^1(K,A) is represented by a map Omega K->A. That
map factors through g, so pushing out the universal extension H along
E->A and pulling back to D gives a map V->Y. Its restriction to M
may differ from h by a map M->A. This difference factors through f,
since A is in Z_2. The projection V->D therefore lets us correct the
map V->Y to agree with h on M. Thus every h factors through i. QED.

**Corollary.** In Lemma 2 take M=Omega Y. If an exact additive functor
F to a module category sends D and E to projectives but sends M to a
nonprojective module, then ddell Y>1.

**Proof.** If ddell Y<=1, Lemma 1 makes M a retract of an extension
of two objects of Z_2. Its inclusion factors through i by Lemma 2,
so i must be split monic. But F(V) is an extension of the projectives
F(D),F(E), hence projective. A splitting would make F(M) projective,
contrary to the hypothesis. QED.

The argument covers arbitrary finite modules in a proposed certificate.
It places no bound on their dimensions and assumes no closure of Z_2
under extensions or submodules.

## The finite certificate

We first work over F_5. For M_0=Omega_C X the verifier establishes two
monic left Z_2 approximations

    f:M_0 -> D,       g:Omega_C(coker f) -> E.

Their dimension vectors are

| Object | Dimension vector at (s,o) |
|---|---|
| M_0 | (2,9) |
| D | (3,11) |
| coker f | (1,2) |
| Omega_C(coker f) | (2,7) |
| E | (3,10) |

Both D and E are stable second-syzygy summands. Their restrictions to
the source corner L are free of rank one. In the certificate's bases,
the two source actions, for both D and E, are

    u = [[0,1,0], [0,0,0], [0,0,0]],
    v = [[0,0,1], [0,0,0], [0,0,0]].

By contrast, M_0 at s is J(L)=U^2: it has dimension two and both
loop actions are zero, so it is not L-projective. The corollary applied
to source restriction gives ddell_C X>1.

The data file stores the complete arrow matrices of the four modules
in f,g and the vertex matrices of both maps. The verifier checks these
as module representations and homomorphisms, checks the required
syzygy and cokernel isomorphisms, and verifies membership of D,E in Z_2.
Their certified membership and free source restrictions are the
properties needed for the lower bound.

### Why the universal properties are finitely checkable

Let Sigma=Tr Omega Tr. The adjunction (Sigma^2,Omega^2) gives a
canonical stable candidate

    Q(Z)=Omega^2 Sigma^2 Z = Omega^2 Tr Omega^2 Tr Z.

A map Z to any stable second-syzygy summand factors through the unit
Z->Q(Z) modulo maps through projectives. Therefore a monomorphism
a:Z->D with D in Z_2 is a left Z_2 approximation if every basis map
from Z to Q(Z) and to each indecomposable projective factors through a.
This checks an ordinary factorization property, including projective
errors, rather than only a condition in the stable category.

For a basis map h:Z->H, push out a along h. The induced map
H->D amalgamated_over_Z H is split monic exactly when h extends across
a. QPA performs these pushouts and splitting tests. The two checks are

| Approximation | Q(Z) | Hom(Z,Q(Z)) | Hom(Z,P_s^C) | Hom(Z,P_o^C) |
|---|---|---:|---:|---:|
| f | (4,24) | 24 | 7 | 6 |
| g | (4,28) | 24 | 5 | 4 |

All 70 basis maps factor. This proves the asserted universal properties
for all objects of Z_2, using the adjunction, not an enumeration of
possible certificate terms.

The adjunction and stable-retract criterion are source-checked in
Gélinas, *The depth, the delooping level and the finitistic dimension*,
arXiv:2004.04828v1, `source/depth.tex`, lines 439–480 and 606–634.
The arbitrary-positive-degree formulation also appears in Guo's source,
lines 151–185. The approximation construction uses projective
preapproximations and explicit comparison lifts. Verification reconstructs
the canonical candidates through transposes and checks the saved maps'
factorization properties independently of that construction. Both routes
use the same QPA engine; they are not independent software implementations.

## The remaining numerical equalities

Here are the ingredients for completeness. Omega_L U=U^2, so U is
infinitely deloopable. Every module of finite projective dimension over
the Artinian local algebra L is projective, including arbitrary modules;
hence q-dell L=Findim L^op=0 for every q>=1.

Over B take N of vector (1,1), with p acting as identity and all loops
zero. The finite verifier checks Omega_B N=S^2 in Z_2(B). N is not
torsionless: every map N into a projective has zero source component,
since its old generator is killed by y whereas py in P_s is nonzero.
Thus dell N=ddell N=1. The sequence `0->S->N->T->0` is a derived
certificate of value one, and the old simple S is torsionless.
Therefore ddell B<=1.

For arbitrary left B-modules of finite projective dimension, restriction
to the local old corner R is projective. Inducing that projective old
part and adding a source-supported projective gives a presentation whose
kernel is source-supported and projective. Thus every such module has
projective dimension at most one. The inflated old regular module R has
projective dimension exactly one. Hence Findim B^op=ddell B=1. The
full argument, including arbitrary-module scope, is in the earlier note.

The tensor theorem of Eilenberg–Rosenberg–Zelinsky, Theorem 16, with
the all-module convention checked in Claim 116, gives Findim C^op=1.
Finally rotate `0->S^2->M->S->0` through P_o and append M->P_s->T.
After tensoring with U this gives

    0 -> U tensor Omega_B S
      -> U tensor (S^2 direct_sum P_o)
      -> U tensor P_s -> X -> 0.

The terms at positions 2,1,0 belong respectively to Z_3,Z_2,Z_1,
by S in Z_2 and the tensor lemma of Claim 71. This is a value-two
certificate. W=U tensor S is torsionless. Hence ddell C<=2; the new
lower bound for X proves ddell C=2.

## Extension to every characteristic-five field

Let k be any extension of F_5. The algebras are split, so their
radicals, simple modules, projective covers and minimal syzygies commute
with scalar extension. Transposes commute with it as well. Hom spaces
between the finite modules are kernels of finite linear systems over
F_5, so their bases extend to bases over k.

The positive retract certificates for D,E and the old simple persist.
Every one of the 70 checked factorizations extends to k. The stable
adjunction over k then proves the same universal approximation properties
even for modules over k that do not descend to F_5: only the canonical
candidates and the projectives are needed for the test. The free source
restrictions of D,E and the nonprojective source restriction U^2 persist.
Lemmas 1–2 therefore give the same lower bound over k. The upper
certificates and the factor-invariant arguments also persist. This
proves the theorem for every field of characteristic five.

## Validation and campaign consequence

The [result manifest](../../../results/homological-implications/guo-tensor-counterexample.md)
gives the exact build and verification commands and the local certificate
path. The QPA preflight passed; the finite certificate was built and
then checked from its saved matrices by the separate transpose/Hom route.
Focused library tests include a periodic simple, a projective, a
hereditary source simple with zero approximation, and rejection of an
inadequate projective embedding. All pass.

The current forward-citation discovery for Guo's source found one
OpenAlex item, the serial-algebra follow-up already audited in this
campaign; Semantic Scholar returned HTTP 429. The record is
`data/homological-implications/nakayama-delooping-entry/guo-citations.json`.
The focused public search also located no matching resolution. This
limited discovery coverage does not certify publication priority.

This resolves existing allocation 33 negatively. It is a proof produced
in this campaign, with an exact finite certificate and a proof of its
full stated field scope. It is not a literature-only settlement, a
bounded search claim, or the earlier ordinary-module route obstruction.
The fresh broad-pool goal is achieved. Counts become 43 allocations and
33 resolutions, 16 positive and 17 negative. The parallel classical
campaign's pool, counts and goal are unchanged.
