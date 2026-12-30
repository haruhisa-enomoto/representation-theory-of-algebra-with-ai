# Equivariant parity and the wreath-square obstruction

Date: 2026-10-21T00:41:19+09:00
Agent: /root/nakayama_extension; integrated by /root

Status: proved/agent for the equivariant construction and numerical
consequences below; no independent audit or owner check.
Wreath-square goodness preservation is not proved.

## A construction that preserves the complete pair

Let A be an Artin algebra over a commutative artinian ring R, and let a
finite group G act on A by R-algebra automorphisms. Assume |G| is
invertible in R. Let (C,V) be a complete
hereditary cotorsion pair in mod A, with core add T. Suppose twisting by
every element of G preserves C. It then also preserves V=C^perp and
add T.

Write L=A skew-product G, Res:mod L -> mod A, and
Ind=L tensor_A -. Define

    C_G = {M : Res M belongs to C},
    V_G = {N : Res N belongs to V}.

Then (C_G,V_G) is a complete hereditary cotorsion pair in mod L, with
core add Ind(T). In particular Ind(T) is good.

Here the conclusion is about the specific G-invariant pair, not merely
about a G-invariant isomorphism class of an underlying good module.

### Proof

The restriction functor is exact and preserves projectives. Hence C_G
is resolving.

For an L-module M, choose a right C-approximation f:C_M -> Res M.
Then

    Ind(C_M) --Ind(f)--> Ind Res M --epsilon_M--> M                 (1)

is a right C_G-approximation. Its domain belongs to C_G because
Res Ind(C_M) is the direct sum of the G-twists of C_M.

Indeed, separability supplies an L-linear section

    s_N:N -> Ind Res N

of the counit for each L-module N, natural in N; it is given by
averaging over G. Given h:N -> M with N in C_G, factor Res h through f.
Inducing that factorization and composing with s_N gives a factorization
of h through (1). Thus C_G is contravariantly finite, and its resolving
property gives a complete hereditary cotorsion pair.

Its right class is exactly V_G. If N is right orthogonal to C_G, then
for C in C the induced module Ind C belongs to C_G and adjunction gives

    Ext_L^1(Ind C,N) ~= Ext_A^1(C,Res N)=0.

Thus Res N belongs to V. Conversely, if M belongs to C_G and N belongs
to V_G, an extension of M by N splits after restriction to A.
Averaging an A-linear splitting makes it L-linear. The same argument
with projective resolutions, or the usual invariants description of
Ext under an invertible-order action, gives the higher vanishings.

The core is therefore the class of L-modules whose restriction lies in
add T. Such a module N is a summand of Ind Res N, and hence belongs to
add Ind(T). Conversely Res Ind(T) is a sum of twists of T, so Ind(T)
belongs to the core.

One can also see enough relative injectives directly. Start with a
C-inflation Res M -> T_M with cokernel in C, induce it, and compose
with the split inflation M -> Ind Res M. The resulting inflation into
Ind(T_M) has cokernel in C_G. The induced core objects are relatively
injective by the Frobenius induction--restriction adjunction.

## Boundary counts for an involution

For this paragraph assume k is algebraically closed of characteristic
different from two, and G=C_2. Let

    p = s(A),       i = |T|.

The involution acts on the sets of indecomposable projectives and
indecomposable core summands. Let f_P and f_T be their respective numbers
of fixed isomorphism classes.

Each two-element orbit gives one indecomposable in the equivariant
category. Each fixed indecomposable gives two. The latter assertion uses
that its residue division algebra is k and that the twisted group
algebra of its C_2 stabilizer is isomorphic to k C_2: the possible scalar
twisting has a square root in k. Since char k is not two, k C_2 has two
simple modules. Equivalently, this is the orbit--stabilizer computation
in the semisimple quotient of the equivariant endomorphism algebra.

Consequently

    s(A skew-product C_2) = (p+3 f_P)/2,
    |Ind(T)|             = (i+3 f_T)/2.                            (2)

Applying the established parity theorem to the induced good module
gives the conditional equivariant congruence

    p-i + 3(f_P-f_T) = 0 modulo 4.                               (3)

In particular, if the involution acts freely on both boundaries, then

    p = i modulo 4.                                             (4)

This is a real strengthening under the stated symmetry. It does not
produce that symmetry for an arbitrary pair.

For example, replacing (C,V) by its product with itself and swapping
the two copies gives free boundary actions, but the initial counts are
2p and 2i. The equivariant category has counts p and i, so applying (4)
to that doubled construction only recovers the original parity theorem.
More generally, coordinate-permutation actions on finite products give
linear multiples, not the required division of an existing count defect.

## The numerical advantage of a wreath square

Still over algebraically closed k with char k not two, put

    A^[2] = (A tensor_k A) skew-product C_2,
    T^[2] = Ind(T tensor_k T),

where C_2 swaps the two tensor factors. The number of simple A^[2]-modules
is

    f(p) = binomial(p,2)+2p = p(p+3)/2.

The analogous indecomposable-summand count of T^[2] is f(i). One way to
compute it is to use the semisimple quotient of End_A(T): the swapped
unordered distinct pairs contribute binomial(i,2), and the diagonal
pairs each have the two stabilizer representations.

For integers m,n of the same parity,

    f(m)-f(n) = (m-n)(m+n+3)/2.

Since m+n+3 is odd, a nonzero even difference satisfies

    v_2(f(m)-f(n)) = v_2(m-n)-1.                                 (5)

Thus the following universal closure statement would imply resolving PIC
over algebraically closed fields of characteristic different from two:

> Whenever T is good, its wreath square T^[2] is good.

Indeed, iterate the operation. If i-p were nonzero and even, (5) would
lower its 2-adic valuation by one at each step. After finitely many steps
the two counts would have opposite parity, contradicting the established
parity theorem for that good module.

This is a conditional reduction, not evidence that goodness is preserved.
It is also not an all-Artin reduction as stated; the counting formula here
uses the split, invertible-order setting explicitly.

## Where the construction stops

The equivariant preservation proof starts with a complete cotorsion pair
over A tensor A that is invariant under factor interchange and has core
add(T tensor T). No such pair has been constructed from an arbitrary
complete pair over A.

Equivariantization therefore handles the separable skew-group step, but
does not supply the missing tensor-square step. In particular, the proof
cannot be started merely with ordinary Wakamatsu tilting of T tensor T.
Its finite-module completeness is essential.

Conversely, this note does not show that goodness of T^[2] would imply
goodness of T tensor T: descending a chosen pair can require invariance
under the dual character twist, and that invariance is not automatic.
Thus wreath-square goodness remains a potentially weaker closure target
than an arbitrary assertion of tensor-square goodness.

Deleting diagonal corners does not currently avoid this issue. The
diagonal idempotents on the A tensor A side are indexed by projectives
of A, whereas those on the End_A(T)^op tensor End_A(T)^op side are indexed
by summands of T. A compatible restriction of the bimodule and of both
complete pairs has not been supplied. Merely counting the remaining
idempotents as binomial(p,2) and binomial(i,2) does not establish any such
compatibility.

## Literature scope checked

The local catalog contains Aaron Chan, *Some Homological Properties of
Tensor and Wreath Products of Quasi-hereditary Algebras*,
arXiv:1212.2842v1. Source:

    references/items/arxiv/1212.2842v1/source/arxiv-source.tex

Lines 204--212 define wreath products and state the invertibility
restriction. Lines 269--284 give the multipartition indexing of structural
modules in the quasi-hereditary setting. Lines 289--293 explicitly note
that wreathing modules/complexes is polynomial and nonadditive, rather
than an exact additive functor. These results do not supply good
Wakamatsu closure in the present generality.

The equivariant construction above is an elementary argument for
G-invariant complete pairs. It does not invoke an unrestricted claim
that arbitrary separable equivalences preserve selforthogonality,
goodness, or chosen cotorsion pairs.

## Canonical implications

The equivariant closure theorem extends claim 23. Its involution congruence
refines [claim 22’s parity](2026-10-21-002432-cotorsion-grothendieck-groups-and-parity.md)
under the stated symmetry. The wreath-square reduction remains conditional
and does not replace the full Artin target.
