# A hereditary cyclic-algebra limit and an unresolved Auslander depth question

Date: 2026-10-24T04:25:01+09:00
Agent: /root/field_reductions; recorded by /root
Status: proved/agent for the explicit seven-dimensional diagnostic;
open for a finite-global-dimension algebra with a singular ambient-radical
projective corner. No independent audit or owner check.

## Scope of this pass

The construction sought here is a finite-dimensional algebra A of finite
global dimension over a finite field for which

    B_infinity = direct_sum_(r>=0)
      rad_modA^r(P,P)/rad_modA^(r+1)(P,P),
    P = sum of the indecomposable A-projectives,

has infinite global dimension. Opposites are taken if needed to match the
left-module convention. No such example was established in this pass.

The explicit cyclic algebra below has global dimension two, but its limit
is hereditary. The next candidate is the Auslander algebra of k[t]/(t^4).
Its finite global dimension is elementary, but its ambient radical depths
were not determined. Nothing below treats a finite-category radical depth
or a representation-type statement as the missing ambient calculation.

## The seven-dimensional cyclic diagnostic

Over any field k, let A have quiver

    1 --a,b--> 2 --c--> 1

and relations ca=cb=0, with paths read in traversal order. Its path basis
is

    e_1,e_2,a,b,c,ac,bc.

Use representations in the displayed arrow direction. The projectives
P_1,P_2 have dimensions (3,2) and (1,1), respectively, and

    rad P_1=P_2 direct_sum P_2,
    rad P_2=S_1.

Consequently pd S_1=1, pd S_2=2 and gldim A=2.

Let H=A/(c), the Kronecker algebra. Extension by zero along this quotient
embeds mod H as a full subcategory of mod A and preserves
indecomposability and nonisomorphisms. The quotient

    U=P_1/rad^2 P_1

is the Kronecker preprojective of dimension (1,2). The top quotient
q:P_1->S_1 factors as P_1->U->S_1.

The map U->S_1 has infinite categorical radical depth already in mod H.
For a direct proof, write U_i for the Kronecker preprojective of dimension
(i,i+1), with U_1=U and the usual basis-preserving inclusions

    U_1 -> U_2 -> ... -> U_n.

Choose U_n->S_1 by projecting the vertex-1 space onto its first basis
coordinate and sending the vertex-2 space to zero. This is an H-map and
its composite with the displayed inclusions is the same fixed nonzero
map U->S_1 for every n. All maps in the chain are nonisomorphisms between
indecomposables. Thus q belongs to rad_modA^infinity(P_1,S_1).

The map P_1->P_2 represented by c factors through q and the socle
inclusion S_1->P_2. It therefore lies in the infinite radical. The two
endomorphisms ac,bc of P_1 are its composites with the inclusions
P_2->P_1, and also lie in the infinite radical.

In contrast, the two maps P_2->P_1 represented by a,b have depth exactly
one. The radical inclusion P_2^2=rad P_1->P_1 is right almost split.
For any X, factoring the last map in a radical composite yields

    rad^2(X,P_1)
      =i_a rad(X,P_2)+i_b rad(X,P_2).

Since End_A(P_2)=k, substituting X=P_2 gives

    rad^2(P_2,P_1)=0.

The full projective Hom table is

    End(P_1)=k plus k(ac) plus k(bc),
    End(P_2)=k,
    Hom(P_1,P_2)=kc,
    Hom(P_2,P_1)=ka plus kb.

It follows that the infinite-radical ideal on the projectives is exactly
the span of c,ac,bc. Its ambient associated graded corner has two vertex
identities and two degree-one arrows in one direction:

    B_infinity is the Kronecker path algebra.

In particular gldim B_infinity=1. This algebra is also the familiar ADR
algebra of the local radical-square-zero algebra with two generators, up
to the selected opposite convention; that identification is not needed
for the proof. The diagnostic shows why merely putting an oriented cycle
in a finite-global-dimension algebra does not supply the required
singular limit: the return map can disappear together with all its cyclic
products.

## The next candidate and the exact missing information

For a positive integer n let R=k[t]/(t^n), let R_i=k[t]/(t^i), and put

    A_n=End_R(R_1 direct_sum ... direct_sum R_n)^op.

These algebras are defined over every field. Write P_i for the
corresponding projectives. The projective morphisms induced by the
canonical maps

    j_i:R_i->R_(i+1),       1 |-> t,
    q_i:R_(i+1)->R_i,       1 |-> 1

generate the doubled-line quiver. Their composites satisfy

    q_1 j_1=0,
    q_i j_i=j_(i-1) q_(i-1)       for 2<=i<n.

Here products in the formulas are ordinary function composition. The
common endomorphism of R_i is multiplication by t; there is no additional
zero relation at vertex n. The algebra has dimension

    sum_(i,j=1)^n min(i,j)=n(n+1)(2n+1)/6.

Its simple modules have the projective resolutions

    0 -> P_i -> P_(i-1) direct_sum P_(i+1) -> P_i -> S_i -> 0
        for 1<=i<n, with P_0=0,

    0 -> P_(n-1) -> P_n -> S_n -> 0.

These are obtained by applying Hom_R(sum R_j,-) to the canonical almost
split sequences of R-modules, or directly from the displayed maps and
relations. Thus gldim A_n=2 for n>=2. In particular A_4 is a concrete
30-dimensional finite-global-dimension candidate over every finite field.

The original R-module category is finite; the relevant ambient radical
here is the radical of mod A_n, not the radical of mod R. Identifying
proj A_n with mod R does not compute it. Likewise, a standard grading on
A_n does not identify the grading induced by rad_mod A_n.

There is one exact boundary depth available without an ambient
classification. Since rad P_n=P_(n-1), the last inclusion
j_(n-1):P_(n-1)->P_n is irreducible. For every finite module X and r>=0,

    rad^(r+1)(X,P_n)=j_(n-1) rad^r(X,P_(n-1)).

Thus for the multiplication-by-t endomorphism t_n of P_n,

    depth(t_n)=1+depth(q_(n-1)),

with the equality interpreted to include infinite depth. In particular
one cannot independently discard t_n while retaining q_(n-1) at finite
depth. This is the same type of obstruction seen explicitly in the
seven-dimensional diagnostic.

For the remaining blocks there is a finite set of precise unknowns.
Each Hom(P_i,P_j) is a cyclic k[t]-module of length min(i,j), with its
standard basis given by a shortest monotone map followed by powers of t.
Every ambient radical power is invariant under this t-action. Its
filtration is therefore determined by the depths, in N union infinity,
of these standard basis elements. For n=4 there are thirty such elements,
including the four identities. No complete determination of these depths
was obtained. In particular, the finiteness or infiniteness of the
relevant return-map depths cannot be inferred from the algebra's
representation type.

An exact description of the projective-containing AR component together
with control of its infinite radical, or an explicit factorization and
upper-bound argument for these block filtrations, would settle this
candidate. The present literature pass did not find such a description
with the needed arbitrary/finite-field scope. There is no credible
completed finite proof for this candidate to promote at this checkpoint.

## Source routing and handoff

The local catalog was searched first for infinite radicals, standard
components, and Auslander algebras. Hubery's previously checked
Kronecker source was available, but the explicit chains above make its
classification unnecessary here. The local Malicki--Skowronski source
arXiv:1802.02773v1 gives broad generalized-standard-component structure;
it was not a source for the required A_4 projective radical depths.
Targeted primary-source searches located representation-type statements
for A_n, but those do not establish the missing ambient filtration and
were not used as evidence for a limit claim.

No computation, enumeration, or data output is used.
The low-degree stabilization theorem and the root's finite-field
global-dimension bound can be combined conditionally, but an actual
singular B_infinity remains unconstructed here.

## Canonical implications

The cyclic seven-dimensional example does not obstruct full dimension caps
via a singular ambient radical limit. The exact A_4 ambient-depth table
remains a possible discriminator, with no claimed outcome. This note is a
necessary handoff for the [finite-field limit criterion](2026-10-24-041844-singular-radical-limits-exclude-large-finite-field-caps.md),
not a new conjecture allocation or a counterexample to CDC.
