# Finite fields, cyclic induction, and the finite graded-module boundary

Date: 2026-09-09T18:19:02+09:00
Agent: /root/fresh_nakayama_route; independent audit by /root/fresh_arc_route and /root
Status: proved/agent for the reductions and explicit countertests; the direct-summand gradability theorem is proved/literature

This tests a different passage from an arbitrary module to a graded one
than the previously rejected degeneration and minimal-brick arguments.
The constructions below preserve all Ext vanishings. Their obstruction
is the production of a finite Z-graded module, not preservation of
only finitely many Ext groups.

## 1. Strong Nakayama is invariant under algebraic field extension

Let A be a finite-dimensional k-algebra and K/k an algebraic extension.
Write SNC(A) for the assertion that no nonzero finite left A-module M
has Ext_A^i(M,A)=0 for every i>=0. Then

    SNC(A) holds if and only if SNC(A tensor_k K) holds.          (1)

One direction is ordinary faithful flat base change. For the other,
a finite module over A_K descends to A_L for some finite intermediate
extension L/k, since its representation matrices use finitely many
algebraic coefficients. Ext base change in every fixed degree shows
that a total-perpendicular witness over K descends to one over L.

The finite extension A subset A_L is Frobenius. Choose any nonzero
k-linear functional lambda:L->k; the pairing (x,y)->lambda(xy) is
nondegenerate because L is a field. It follows that

    Hom_A(A_L,A) ~= A_L

as left A_L-modules. No separability or nonzero field trace is needed.
Restriction of an A_L-projective resolution remains A-projective,
and coinduction adjunction therefore gives

    Ext_A^i(Res M_L,A)
       ~= Ext_(A_L)^i(M_L,Hom_A(A_L,A))
       ~= Ext_(A_L)^i(M_L,A_L).                       (2)

These are k-vector-space isomorphisms in every degree, including zero.
Restriction preserves nonzero modules and finiteness, completing (1).

In particular, for a fixed finite-dimensional algebra over F_q, passing
to an algebraic closure does not change Strong Nakayama. This does not
specialize algebras with transcendental structure constants, and gives
no claim about arbitrary transcendental field extensions.

## 2. Algebraic extension cannot create gradability

Let A be a finite-dimensional Z-graded k-algebra and M a finite A-module.
For an algebraic extension K/k,

    M is gradable if and only if M_K is gradable.                (3)

The forward implication is immediate. If the grading exists after a
finite extension L/k, forgetting L makes M_L a graded A-module whose
underlying A-module is M^[L:k]. Gordon--Green's direct-summand theorem
then makes M gradable. For an arbitrary algebraic K, a homogeneous
basis and its inverse change-of-basis matrix descend to a finite L,
reducing to that case.

The exact source is Robert Gordon and Edward L. Green, *Graded Artin
Algebras*, Journal of Algebra 76 (1982), 111--137, Theorem 3.3,
printed page 120. The theorem says that every direct summand of a
finitely generated gradable module over a graded Artin algebra is
gradable. Local full derivative:
`references/derived/text/gordon-green-graded-artin-algebras.txt`,
lines 763--780. PDF page 10 was inspected directly to verify it.

Consequently a finite direct sum of grading twists of a nongradable
module cannot be gradable: every twist would be a direct summand,
and twisting preserves gradability. This observation applies in every
characteristic and does not assume that a decomposition itself is graded.

## 3. Finite cyclic induction really preserves every Ext group

Suppose A is Z-graded. For N>=1 set

    R_N=k[t]/(t^N-1),          A_N=A tensor_k R_N.

On M tensor_k R_N define the A-action

    a_i (m tensor r) = (a_i m) tensor t^i r,
       for a_i in A_i.                                 (4)

Call the resulting finite A-module C_N(M). The element t is a unit,
so this also makes sense for a grading with negative degrees.
It has a compatible Z/N-grading by the powers of t, but this is
not automatically a Z-grading.

There are k-vector-space isomorphisms

    Ext_A^j(C_N(M),A) ~= Ext_A^j(M,A) tensor_k R_N
           for every j>=0,                            (5)

in every characteristic, even when the characteristic divides N.

To prove (5), the map

    psi:A_N->A_N,   a_i tensor r |-> a_i tensor t^i r

is an algebra automorphism. The module in (4) is the restriction of
the psi-twist of M tensor R_N. The functional on R_N extracting the
coefficient of t^0 makes R_N a symmetric Frobenius algebra: the basis
t^i pairs with t^(-i). Thus A subset A_N is a Frobenius extension,
and the same coinduction calculation as (2) identifies Ext into A
after restriction with Ext into A_N. Untwist by psi; the regular
target remains isomorphic to the regular module. Finally flat base
extension of a projective resolution of M gives (5).

This calculation uses actual projective resolutions and adjunction,
not a semicontinuity or specialization assertion. It preserves the
whole total perpendicular, with the same vanishing in every degree.

## 4. Exactly where the finite cyclic route can still change the question

If N is invertible in k, the idempotent

    e=(1/N)(1+t+...+t^(N-1)) in R_N

gives a direct summand M tensor ke of C_N(M), isomorphic to M,
because t^i e=e. Therefore

    char(k) does not divide N and C_N(M) gradable
       imply M gradable.                              (6)

In characteristic zero, finite cyclic induction can never repair
nongradability. In characteristic p, it cannot do so for prime-to-p
orders. This conclusion is stronger than a failed order-versus-
dimension estimate: it follows from the direct-summand theorem.

For N=p^r, one has R_N=k[t]/(t-1)^N. Its powers of t-1 give an
A-stable filtration of C_N(M) with every factor isomorphic to M,
because t acts as 1 on each successive factor. Thus C_(p^r)(M) is
an iterated self-extension of M. The evident injection M->C_N(M)
and evaluation C_N(M)->M compose to multiplication by N=0, so the
preceding splitting argument is unavailable.

More generally, if N=p^r q with q prime to p, the factor belonging
to the root t=1 is k[t]/(t-1)^(p^r), hence C_N(M) has C_(p^r)(M)
as a direct summand. A successful cyclic-induction passage would
therefore already occur in the p-power case.

No theorem here proves that one of these p-power iterated
self-extensions becomes gradable. No theorem here disproves that
possibility specifically for a hypothetical total-perpendicular
module. This is the exact surviving modular step of this construction.

## 5. A finite-field countertest to automatic gradability, for every N

Let A be the Kronecker path algebra with arrows alpha,beta:1->2,
given degrees 1 and 2 respectively. Use left representations and
let M have dimension vector (1,1), with both arrows acting as 1.
This works over every field, including F_2.

M is not gradable: its one-dimensional vertex spaces would have
to differ simultaneously by degrees 1 and 2. For C_N(M), the two
vertex spaces are R_N and the arrows are multiplication by t and
t². Both maps are invertible. If C_N(M) had a compatible Z-grading,
the operator alpha^(-1) beta on its first vertex space would be
an invertible homogeneous map of degree 1. No nonzero finite
Z-graded vector space admits such an operator, by looking at its
largest nonzero degree. Therefore

    C_N(M) is nongradable for every N and every field.           (7)

In particular this includes every modular p-power case. The example
is a test of the proposed grading construction, not a Strong Nakayama
counterexample: Hom_A(M,A)=0 but dim Ext_A¹(M,A)=2. Formula (5)
gives dim Ext_A¹(C_N(M),A)=2N. Unlike the earlier degeneration test,
no orbit-closure limit or special fiber occurs here.

## 6. The infinite pull-up gives a genuine grading and preserves Ext

Here Gr(A) denotes the category of all Z-graded A-modules with
degree-zero homomorphisms, including infinitely generated modules.
All Ext groups with subscript Gr(A) are taken in this category.

For any finite ungraded M define a locally finite graded module

    P(M)=direct_sum_(d in Z) M[d],
    a_i: M[d]->M[d+i],   m |-> a_i m.                 (8)

There is a canonical degree-one bijective A-map tau shifting the
copies. For every finite graded target X,

    Hom_Gr(A)(P(M),X) ~= Hom_A(M,forget X).            (9)

Given a map on the right, take its components into the finite set
of X's graded pieces. Conversely, sum the components of a graded
map on the left. Finiteness of X is needed for this summation.

The functor P is exact and preserves projectives. Indeed P(A) is
the direct sum of all shifts of A; in its degree d copy, a homogeneous
a_i lies in the summand A<d-i>. A finite projective summand of A^r
therefore pulls up to a graded projective summand of P(A)^r.
Pulling up a projective resolution of M and using (9) gives

    Ext_Gr(A)^j(P(M),X) ~= Ext_A^j(M,forget X),         (10)

for all j>=0. In particular a hypothetical SNC witness gives a
nonzero genuinely graded P(M) with Ext into every shift of A zero
in all degrees.

The failure is finiteness: every graded piece has dimension dim M,
and the module extends infinitely in both directions. The completed
Cartan proof of HI claim 80 does not allow such a two-sided Hilbert
series or infinitely many generator degrees.

For the weighted-Kronecker example above this obstruction is very
concrete. Write x_d at vertex 1 and y_d at vertex 2, both in degree d.
Then alpha x_d=y_(d+1) and beta x_d=y_(d+2). A degree-zero
endomorphism is given by scalars f_d,g_d satisfying

    f_d=g_(d+1)=g_(d+2) for every d.

All scalars are equal. Hence End_Gr(A)(P(M))=k, and P(M) is an
infinite indecomposable graded module with no nonzero finite graded
direct summand. Thus the infinite construction does not come with
a general finite-summand extraction. Again its Ext¹ is nonzero, so
this example does not settle extraction under the full perpendicular
hypothesis.

The finite module C_N(M) is the cyclic quotient of (8) by tau^N=1.
This is a Z/N-graded quotient; that relation is not homogeneous for
the Z-grading. It explains directly why the finite construction can
retain Ext while losing the genuine grading.

## Outcome and source work

Algebraic field extension leaves both SNC and gradability unchanged
in the precise senses (1) and (3). Finite cyclic induction preserves
the entire perpendicular, but can only offer a new grading passage
through modular p-power self-extensions; no success under that
remaining condition was found. Infinite pull-up preserves the
perpendicular and supplies a grading, but not the finiteness needed
by HI80. These are completed construction tests, not a resolution.

The local catalog was checked before reading Gordon--Green. Its two
existing records had only a PII string as their title; the ignored
metadata was corrected to the source-verified title, authors, year
and venue, and the metadata helper refreshed the catalog. PDF pages
1 and 10 were rendered and inspected, with images under
`references/derived/pages/gordon-green-graded-artin-algebras/`.
The original PDF and existing text derivative were not modified.
No new source download, algebra computation or data output was made. No publication-novelty assertion is supplied.

## Canonical implications

HI claim 91 records Frobenius transport under algebraic extension and
finite cyclic induction. Together with HI claim 80, a finite graded
Strong Nakayama witness would be impossible for a split positively
graded algebra. The constructions here do not produce one: the
power-of-characteristic induction step is unresolved, and infinite
pull-up loses the required finiteness. The independent audit checked
inseparability, every Ext degree, and the category and finite-target
scope of pull-up. No allocation or resolution is added.
