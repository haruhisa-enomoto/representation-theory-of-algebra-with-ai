# The shared nonprojective summand creates an unavoidable cross-block loop

Date: 2026-10-25T02:06:07+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: /root identified the second-to-first identity
as the next radical-square test. Status: proved/agent over Q, not
independently audited or owner-checked. This proof uses the actual
general source and split-localness supplied by /root/geometric_orientation;
it does not independently recheck that theorem.

## 1. Exact scope

Fix the ordinary R-module T_z=P2/k z22(fy), with simple top S2,
and the inflated path carrier Z, for which Hom_R(Z,S2)=0. Retain

    V=P0+T_z+P2,       pi:V -> D,
    Kbar=ker pi subset rad V.

Let W be any finite R-module with no ordinary projective summand,
P_W -> W its minimal ordinary projective cover, and define

    U=P_W+T_z^zero,
    q:U -> W,       q|T_z^zero=0,
    K=ker q,
    M=Hom_k(D,K),       B=R semidirect M,
    E=U(first)+V(second),
    (u,v)theta=(theta pi(v),0),
    G=R+Z+E,       Lambda=End_B(G).

These are the actual asymmetric sources of
`2026-10-25-020607-an-arbitrary-first-quotient-has-a-split-local-asymmetric-evaluator.md`,
SHA256 `747259ff3d9ab68c037811322d91f4e8646a5a646a7b9eca0faf5352abd8e58d`.
That constructing proof gives a scalar operator, split-local End_B(E),
and the complete zero-operator radical

    N=Hom_R(W+V,U+Kbar).                                  (1)

In particular G is basic and has no additional unlisted intermediate
vertices. The conclusion below is independent of beta(W), the Cartan
sign, and the projective dimension of W.

## 2. The actual nilpotent endomorphism

Use the fixed direct summands T_z in V and T_z^zero in U. Define

    b:E -> E

to be their identity from SECOND to FIRST and zero on all other
components. This is an actual B-map: it kills the first action image,
lands in the first annihilator, and is the beta block of (1). Its
square is zero and its scalar operator is zero, so b is radical.

Let ell take the ordinary-top matrix entry from T_z(second) to
T_z^zero(first). Both tops are the same one-dimensional S2, so ell
is a k-linear functional and ell(b)=1.

## 3. Products of evaluator radicals have zero selected entry

Write a zero-operator map, in first/second block order, as

    [ alpha q     beta ]
    [ gamma q     delta],

where alpha:W -> U, beta:V -> U, gamma:W -> Kbar, and
delta:V -> Kbar. For two such maps, their second-to-first block is

    alpha_1 q beta_2 + beta_1 delta_2.                     (2)

Restrict the first term to the selected second T_z. The P_W component
of beta_2 has radical image: any map from the nonprojective indecomposable
T_z to an ordinary projective has radical image, since a nonzero top
image would split a projective summand off T_z. R-linearity then keeps
its further image in rad U. The remaining component of beta_2 lands in
T_z^zero, where q is identically zero. Thus the first term contributes
nothing to ell.

The second term in (2) has radical image because delta_2 lands in
Kbar subset rad V and beta_1 is R-linear. Consequently

    ell(N^2)=0.                                           (3)

This proof does not require Hom_R(W,T_z)=0, stable Hom vanishing,
or a splitting of W into simple extension factors.

## 4. The old intermediate vertices do not supply a factorization

For a product E -> P_i -> E through an old projective, restriction
of the first map to the selected second T_z is an R-map T_z -> P_i.
It has radical image by the preceding argument. The next map cannot
reach the T_z^zero top.

For a product E -> Z -> E, projection of the second map onto the
first T_z^zero top is a map Z -> S2 and is zero. Thus ell kills these
products as well. Together with (3), this exhausts every intermediate
object in the actual basic generator G. Therefore ell descends to

    e_E rad Lambda e_E / e_E(rad Lambda)^2 e_E

and is nonzero on the class of b. The evaluator vertex has an actual
Gabriel loop in the full algebra, not merely in a quotient algebra.

Its simple s_E is one-dimensional. Igusa--Liu--Paquette's strong
no-loop theorem (arXiv:1103.5361v1, Theorem 2.2) therefore gives

    pd_Lambda(s_E)=infinity,       gldim Lambda=infinity.

The exact local primary-source locator and arbitrary-field
one-dimensional-simple scope are recorded in
`2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md`.

## 5. What this rules out, and what it does not

The theorem closes every stated asymmetric source with W having no
ordinary projective summands, including changes that make all maps
W -> T_z top-zero. Such changes remove a first-to-first obstruction
but leave the independent map b above.

The mechanism is the same nonprojective module appearing as a direct
second input and an independent first-kernel target. A successor must
change that identity map or give it a genuine radical factorization
through a retained object. Modifying only the extension class of W
cannot do so within the stated source pattern.

The result does not assert basicness when W has projective summands,
does not apply automatically after adjoining new retained objects,
and makes no claim about a construction with different first and
second nonprojective modules. Those changes require their actual Hom
and radical-square calculations.

Source provenance: frozen scratch SHA256 `3016856ed95d6a5623a38da4961e2259b751556aba20da19bec06ea30ab2d4bf` before date, link, and record normalization.
