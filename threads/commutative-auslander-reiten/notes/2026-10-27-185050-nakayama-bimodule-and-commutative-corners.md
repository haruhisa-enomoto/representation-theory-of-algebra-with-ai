# A derived-quotient interface without a Gorenstein corner

Date: 2026-10-27T18:50:50+09:00
Agent: /root/dg_realization, with /root contributing the injective-generation test.

Status: `proved/agent` for the constructing arguments below, not
independently audited or owner-checked. `/root/dg_realization` developed
the dualized quotient triangle and the corner-replacement constraints.
Root proposed extending the finite-injective-dimension obstruction to
injective generation and requested the explicit non-Gorenstein scope.
The exact source inputs are identified at the end.

The earlier four- and five-dimensional examples cannot be repaired
merely by prescribing their abstract dg quotient. A different complex
simultaneously detects ordinary double centralizers, self-Ext, and
regular-target Ext. It works over a non-Gorenstein commutative corner:

    C(A,e)=(A /^L AeA) tensor_A^L DA.                    (1)

An ordinary finite-dimensional pair (A,e) with commutative corner
R=eAe gives an ARC counterexample precisely when H^0(A /^L AeA) is
nonzero and C(A,e) is acyclic. This is an equivalent-strength
engineering interface, not a resolution or a weaker substitute for
ARC. It removes the need to identify R-dual and k-dual modules.

It also imposes stronger restrictions on the ordinary intermediate
than failure of smoothness: its dual regular module must fail to
generate the derived category on the specified side, and it must have
infinite self-injective dimension on that side. Finally, changing the
generator of the existing corner subcategory by derived mutation
cannot turn a genuinely noncommutative Artinian corner into a
commutative one. A successful construction must change that embedded
subcategory or use a replacement satisfying the concrete transfer
conditions below.

## 1. Conventions and the ordinary map detected by C

All algebras are finite-dimensional over a field k; D=Hom_k(-,k).
Fix an ordinary algebra A and an idempotent e. Put

    R=eAe, N=Ae as a right R-module,
    Q=A /^L AeA.

Then N=R direct_sum M, with M=(1-e)Ae. Left multiplication defines

    lambda:A -> End_R(N).                              (2)

In this note, D(R) for a noncommutative algebra will be specified as
left or right when a side matters. The bimodule DA has its usual
A--A actions. In Q tensor_A^L DA, Q is used as a right A-module and
DA as a left A-module. In particular the injective-generation
condition below is a condition on left A-modules.

The source derived-quotient triangle is

    Ae tensor_R^L eA -> A -> Q -> .                     (3)

Tensor (3) on the right over A with DA. Since eA is projective as a
right A-module, eA tensor_A^L DA=eDA=D(Ae)=DN. This gives a triangle
of A-bimodules

    N tensor_R^L DN --mu--> DA -> C(A,e) -> .           (4)

The map on degree-zero tensors is explicit:

    mu(n tensor f)(a)=f(an),
      n in N, f in DN, a in A.                         (5)

Finite k-duality identifies D(N tensor_R DN) with End_R(N). Under
this identification the dual of (5) is exactly lambda. Thus the
long exact cohomology sequence of (4) gives

    H^0(C)=D ker(lambda),
    H^-1(C)=D coker(lambda),
    H^(-n-1)(C)=D Ext_R^n(N,N), n>=1,                  (6)
    H^j(C)=0 for j>0.

For the last identity, the intermediate group is
Tor_n^R(N,DN), whose k-dual is Ext_R^n(N,D DN)=Ext_R^n(N,N).
This uses k-duality; no replacement of DN by Hom_R(N,R) is made.

In particular, if A is already End_R(R direct_sum M), then the first
two groups in (6) vanish, and

    H^(-n-1)(C)=D Ext_R^n(M,M direct_sum R), n>=1.      (7)

The direct summand R in the source contributes no positive Ext.

## 2. The exact non-Gorenstein reverse-construction criterion

Suppose R=eAe is commutative Artinian. The following two conditions
on an ordinary finite-dimensional pair (A,e) suffice for a witness:

    H^0(Q)=A/AeA is nonzero,
    C(A,e) is acyclic.                                (8)

Indeed, (6) first forces lambda to be an isomorphism, so A really is
End_R(R direct_sum M), not merely an algebra acting on that module.
The same formula then forces both positive Ext vanishings in ARC.
Under the double-centralizer identification, A/AeA is the stable
endomorphism algebra of M modulo maps factoring through finite
projectives. Its nonvanishing implies that M is not projective.

Conversely, every finite-dimensional commutative ARC counterexample
M gives (8) by taking A=End_R(R direct_sum M). Thus this is explicitly
equivalent-strength. It does not require R to be Gorenstein or M to
be totally reflexive. A one-sided regular-Ext-orthogonal input is
allowed, provided its self-Ext is also killed in (7).

The earlier condition that Q itself have no cohomology below degree
-1 is suited to a Gorenstein corner, where the usual quotient's Tor
leg Hom_R(N,R) agrees with DN. It is not imposed here. For a general
corner, Q may have an unbounded negative tail even when (8) holds.
The new object to control is its tensor with the dual regular
bimodule. This depends on the structure map A->Q and the A-bimodule
DA; the abstract quasi-isomorphism type of Q alone does not specify it.

One can also dualize (4). Up to the indicated shift, D C is the cone
of the natural map

    A -> RHom_R(N,N).

More precisely, D C is that cone shifted by [-1]. Thus (8) asks for
a derived, not merely ordinary, double-centralizer identification.

## 3. The old small examples in the new discriminator

The recorded four-dimensional algebra A0 has corner k and map lambda
with one-dimensional kernel and one-dimensional cokernel. Its corner
module is free, so its positive Ext vanishes. Formula (6) gives

    H^0(C(A0,e))=k, H^-1(C(A0,e))=k,
    H^j(C(A0,e))=0 otherwise.                          (9)

The recorded five-dimensional repair A1=End_R(R direct_sum k), with
R=k[x]/x^2, has an exact ordinary double centralizer and
Ext_R^n(k,k)=k for every n>0. Hence

    H^0(C(A1,e))=H^-1(C(A1,e))=0,
    H^(-n-1)(C(A1,e))=k for every n>=1.                (10)

These are consequences of the existing constructing proofs in
[the previous small corner realizations](2026-10-27-131447-two-term-dg-input-and-corner-calibration.md), not
new audits of those examples. They show the repair moves the defect
from the two ordinary centralizer degrees into infinitely many
derived degrees. The complex C records both failures uniformly.

## 4. The ordinary intermediate cannot have injectives generating

Assume (8), so Q is nonzero and Q tensor_A^L DA=0. The exact functor

    Q tensor_A^L - : D(A-Mod) -> D(k)

preserves arbitrary coproducts. Its kernel is therefore a localizing
subcategory containing the left A-module DA. If

    Loc_(A-Mod)(DA)=D(A-Mod),                           (11)

the kernel would contain the regular left module A. But its image
is Q, which is nonzero. This contradiction proves that (11) fails.

For a finite-dimensional algebra, DA is an injective cogenerator and
generates the same localizing subcategory as all injectives. Thus a
successful intermediate fails injective generation on the left.
Nothing here infers injective generation for A from commutativity of
its corner R. Those are different rings and different derived
categories.

In particular

    injdim(_A A)=infinity.                             (12)

Indeed a finite injective resolution of the regular left module A
would place A in thick_(A-Mod)(DA), contradicting the same tensor
argument. This excludes all Iwanaga--Gorenstein intermediates as
well as the previously excluded finite-global-dimension ones.
Only the left-sided conclusion is claimed in general; no
Gorenstein-symmetry conjecture is being used.

A second useful restriction is that Q cannot be perfect as a right
A-module. On bounded complexes of finitely generated projectives,
tensoring with DA is the Nakayama equivalence onto bounded complexes
of finitely generated injectives. An acyclic bounded complex of
injectives is contractible, and this equivalence detects zero objects.
Equivalently, finite projective duality and biduality show that a
perfect Q with Q tensor_A^L DA=0 is zero. Thus a localization or cell
construction that makes Q perfect over A cannot meet (8), even if
A itself is singular.

### The precise Rickard consequence

There is a stronger sourced consequence, recorded only as a restriction
on a successful intermediate, not as a new campaign target. Derived
tensor--Hom adjunction and k-duality give

    RHom_A(DA,DQ)=D(Q tensor_A^L DA)=0                  (13)

in the left-module convention. The derived quotient Q is connective,
so DQ has cohomology bounded below, and H^0(DQ) is nonzero by (8).

Rickard proves for a finite-dimensional algebra C, in the right-module
convention, that

    DC^perp intersect D^+(Mod-C)={0}

is equivalent to finiteness of its big finitistic dimension. Apply
this exact statement to C=A^op. Then D(C) as a right C-module is DA
as a left A-module, and DQ in (13) is a nonzero object of the indicated
intersection. Consequently the big finitistic dimension of left
A-modules is infinite, equivalently that of right A^op-modules is
infinite. The theorem includes arbitrary, not just finitely generated,
modules in this dimension invariant; no claim about the little
finitistic dimension is made here.

Source: J. Rickard, [arXiv:1804.09801v1](https://arxiv.org/abs/1804.09801v1), local
`references/items/arxiv/1804.09801v1/source/injgen.tex`, lines 561--578.
This source dependency has `proved/literature` status in precisely
the stated finite-dimensional, right-module formulation. The
application and orientation conversion in (13) are constructing
arguments here.

The same source proves that injectives generate for commutative
Noetherian rings, lines 316--337. That applies to R, but it supplies
no implication of (11) for End_R(R direct_sum M). Such an implication
is not assumed.

## 5. Tensor enlargement cannot erase the defect

Let S be any nonzero finite-dimensional k-algebra. Put

    A'=A tensor_k S, e'=e tensor 1,
    Q'=A' /^L A'e'A'.

The quotient triangles identify Q', as an A'-bimodule, with Q tensor S:
the corner is R tensor S and its cellularization is the tensor product
of the old cellularization with S. Therefore

    C(A',e') = C(A,e) tensor_k DS                       (14)

in the derived category. This follows by tensoring the two factors
over A tensor S and using D(A tensor S)=DA tensor DS.

Because DS is a nonzero vector space over the field k, (14) is acyclic
if and only if C(A,e) is acyclic. Hence tensoring with a new ordinary
factor cannot repair a nonzero defect. This includes singular and
non-Gorenstein factors. When S is commutative, the corner remains
commutative if the original one was; that extra freedom does not alter
the obstruction.

## 6. Corner mutation inside the old subcategory

Here is a separate obstruction to a common multistage replacement.
Suppose an ordinary corner object Ae is replaced, possibly after a
derived Morita equivalence of the ambient algebra, by an object P
such that

    thick(P)=thick(Ae),
    Hom(P,P[i])=0 for all i not equal to zero.

If End(P) is an ordinary commutative Artinian algebra, then the old
corner R=eAe is Morita equivalent to a commutative Artinian algebra.
Thus this operation cannot change a corner that is genuinely
noncommutative up to Morita equivalence into a commutative one.

To prove the assertion, thick(Ae) identifies with the perfect left
R-complexes, and P is a tilting generator of this category. The usual
opposite in the endomorphism convention has no effect on a commutative
target. Therefore R is derived Morita equivalent to the commutative
Artinian algebra S=End(P). Every such equivalence
is represented by a tilting complex over S. Decompose S into its
commutative local Artinian factors. Over a local factor, choose a
minimal bounded complex T of finite free modules representing the
corresponding summand of this tilting complex. If its nonzero terms
range from degree a to b with a<b, the degree b-a term of Hom(T,T)
is the nonzero free module Hom(T^a,T^b). Its outgoing differential is
zero, and its incoming image is contained in the maximal ideal times
this module because T is minimal. Its cohomology is therefore
nonzero. This contradicts the tilting self-Hom vanishing.

Thus each local factor contributes a finite free module in a single
degree. The endomorphism algebra of the whole tilting complex is a
product of matrix algebras over the local factors of S, hence Morita
equivalent to S. This proves the assertion.

The restriction is preservation of the embedded thick corner
subcategory. It does not exclude changing that subcategory by a
non-Morita operation. Nor does the abstract dg isomorphism type of
Q determine which corner subcategory has been used.

## 7. A concrete conditional transfer interface

The preceding obstructions leave the following precise replacement
test. Start with a finite-dimensional pair (A,e) for which C(A,e)=0.
Let f:A->A' be a homological epimorphism to another ordinary
finite-dimensional algebra, put e'=f(e), and assume that the induced
corner map R=eAe->R'=e'A'e' is also a homological epimorphism. Here
homological epimorphism means that the derived multiplication from
the target tensor itself over the source is a quasi-isomorphism.

Base-changing (3), using these two multiplication isomorphisms, gives
an identification of bimodules

    Q' = A' tensor_A^L Q tensor_A^L A'.                 (15)

If in addition the left A-module DA' belongs to Loc_(A-Mod)(DA), then

    C(A',e')
       = A' tensor_A^L Q tensor_A^L DA' = 0.           (16)

Indeed the same localizing-kernel argument used in section 4 shows
that Q tensor_A^L DA'=0. One sufficient finite condition for this
membership is finite projective dimension of A' as a right A-module:
dualizing a finite projective resolution places DA' in thick(DA).

If R' is commutative and A'/A'e'A' is nonzero, equations (15)--(16)
then give the desired commutative witness by section 2. This is a
genuine transfer criterion with separately checkable conditions; it
does not assert that such an f is available. In particular, finding
an ordinary localization that changes the corner, preserves a
nonzero quotient, and satisfies the dualizing-module condition is
the missing engineering datum.

The existing noncommutative ARC witness supplies an actual starting
pair with C=0 by its endomorphism construction. The abstract formal
input B0 alone does not: it does not carry the map A->Q or the
dualizing-module compatibility required by (15)--(16). This explains
why realizing the same two-term dg algebra by another ordinary algebra
does not by itself advance the commutative realization.

## Sources, provenance, and remaining gap

The earlier canonical notes
[the stable realization constraints](2026-10-27-130220-stable-dg-realization-constraints.md) and
[the previous small corner realizations](2026-10-27-131447-two-term-dg-input-and-corner-calibration.md) supply
the stable input, the old corner examples, and their recorded
constructing provenance. They were consulted to choose this new
interface, not independently audited.

The sole structural source used for the derived quotient is M. Booth,
*Singularity categories via the derived quotient*, [arXiv:2003.05439v3](https://arxiv.org/abs/2003.05439v3),
`references/items/arxiv/2003.05439v3/source/singcats.tex`, lines 422--452
for the bimodule triangle (3) and its explicit ordinary-algebra proof,
and lines 454--464 for connectivity and the cohomology formula.
The exact statement applies to ordinary algebras over any field and
an idempotent; no Gorenstein assumption enters (3).

The Rickard dependency and exact side conventions are stated in
section 4. Local catalog lookup preceded consultation of both primary
sources. No new external paper was fetched.

No map f satisfying section 7 with a new commutative corner has been
constructed. The result is an equivalent-strength non-Gorenstein
interface and several structural restrictions on allowed multistage
replacements, not a new ARC witness or universal theorem. No native computation is used.

## Canonical implications

The reverse-realization task can be formulated without a Gorenstein corner:
the derived quotient must have nonzero degree-zero cohomology and become
acyclic after tensoring with the dual regular bimodule. This is equivalent
in strength to the finite-dimensional commutative ARC counterexample task.
The additional structural restrictions and conditional transfer criterion
constrain multistage replacements, but no replacement satisfying all the
conditions is constructed. Mixed-characteristic Artinian rings lie outside
this k-duality formulation and remain in the full campaign scope.
