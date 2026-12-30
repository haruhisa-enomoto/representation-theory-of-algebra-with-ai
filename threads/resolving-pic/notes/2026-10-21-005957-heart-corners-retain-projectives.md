# A heart-corner cut retains the old exact projective boundary

Date: 2026-10-21T00:59:57+09:00
Agent: /root/nakayama_extension; integrated by /root


Status: proved/agent; not independently audited or owner-checked.
This is a constructing obstruction to a proposed support reduction, not
a counterexample to resolving PIC.

## General setting

Let A be an Artin algebra. Let (C,V) be a complete hereditary cotorsion
pair in mod A, with core add U. Assume U is a generator, meaning that
add U contains every projective A-module.

Choose a summand U_e of U which is still a generator, and put

    B = End_A(U)^op,       B_e = End_A(U_e)^op.

The idempotent f of B corresponding to U_e identifies B_e with fBf.
Define

    F_e = Hom_A(U_e,-),       E_e = F_e(V) subset mod B_e.

Let p=s(A), m=|U| and r=|U_e|.

The good-Wakamatsu counter-equivalence identifies Hom_A(U,V) with a
contravariantly finite resolving subcategory of mod B. Restricting that
subcategory through the corner f gives exactly E_e. The following
argument describes what this corner image does and does not preserve.

## Proposition

1. F_e:V -> E_e is a full exact equivalence onto its image with the
   inherited exact structure.
2. E_e has exact projectives add F_e(U) and exact injectives
   add F_e(DA). Their counts are m and p, respectively.
3. E_e contains proj B_e. If add U_e is a proper subcategory of add U,
   then E_e is not resolving in mod B_e.
4. More explicitly, for each omitted indecomposable summand W of U,
   a right add U_e-approximation U_0 -> W produces an epimorphism
   F_e(U_0) -> F_e(W) between objects of E_e whose kernel does not
   belong to E_e.

Thus changing the ambient idempotent algebra does not delete the
corresponding exact projectives: the corner image retains the old
projective count m, even though B_e has only r simple modules.

### Full faithfulness and exactness

For any generator G, Hom_A(G,-):mod A -> mod End_A(G)^op is fully
faithful. One can see this by restricting a module homomorphism between
the Hom modules to a projective-generator summand of a finite sum of G.
It determines an A-linear map of the original modules. Compatibility
with the morphisms from that projective generator to G then determines
the map on the whole Hom module.

Apply this with G=U_e. For every V_0 in V, hereditary orthogonality
gives Ext_A^{>0}(U_e,V_0)=0. Consequently F_e takes all V-conflations
to short exact sequences of B_e-modules.

It also reflects short exact sequences whose three terms are in its
image: evaluate at a projective-generator summand of a finite sum of
U_e. This is an exact idempotent evaluation followed by the usual
Morita equivalence for that projective generator, and recovers the
original A-module sequence.

Thus the inherited sequences on E_e agree with the transported exact
structure from V, proving the full exact equivalence.

### The two exact boundaries

The exact projectives of V are add U. Completeness gives epimorphisms
from add U with kernels in V, and the cotorsion orthogonality makes U
projective in V. Conversely a relative projective splits off one of
these epimorphisms.

Since V is coresolving, its exact injectives are precisely the ambient
injective A-modules: an ambient injective envelope has cokernel in V,
and it splits whenever its source is relatively injective.

Transporting these facts through F_e gives assertion 2. Full
faithfulness and preservation of split idempotents preserve the
indecomposable counts.

Because U_e belongs to V, E_e contains add F_e(U_e)=proj B_e.

### An explicit missing kernel

Let W be an indecomposable summand of U not belonging to add U_e.
Choose a right add U_e-approximation

    a:U_0 -> W,       U_0 in add U_e.

It exists because U_e is finite. It is an epimorphism because U_e is
a generator. Let K be its kernel:

    0 -> K -> U_0 --a--> W -> 0.                                 (1)

The sequence is not split: splitting would put W in add U_e.
Therefore its class in Ext_A^1(W,K) is nonzero. Since W belongs to C,
this proves

    K not in V=C^perp.                                          (2)

On the other hand, the approximation property makes F_e(a)
surjective. Left exactness gives

    0 -> F_e(K) -> F_e(U_0) -> F_e(W) -> 0.                       (3)

The last two terms belong to E_e. If F_e(K) belonged to E_e, then
F_e(K) would be isomorphic to F_e(V') for some V' in V. Full
faithfulness on all of mod A would imply K is isomorphic to V',
contradicting (2). Thus E_e fails closure under kernels of
epimorphisms.

Equivalently, F_e(W) is an exact projective of E_e but is not a
projective B_e-module. Indeed, if it were projective over B_e, it
would be isomorphic to F_e(U') for U' in add U_e, and full
faithfulness would again put W in add U_e. Any resolving subcategory
containing proj B_e has only ambient projectives as exact projectives,
so this also detects the failure.

## What a repair must add

The missing kernel is already in the expected larger perpendicular:

    K belongs to U_e^perp.

For degree one this follows by applying Hom_A(U_e,-) to (1), using
surjectivity of Hom_A(U_e,a) and selforthogonality of U. Higher
vanishings follow by dimension shifting, since both U_0 and W belong
to add U.

Iterate right add U_e-approximations, choosing minimal ones if desired.
This gives a proper resolution

    ... -> U_2 -> U_1 -> U_0 -> W -> 0,

all U_a in add U_e, whose successive kernels lie in U_e^perp.
This resolution cannot terminate. More generally, W has no finite
resolution by add U_e. If such a resolution existed, dimension
shifting and Ext_A^{>0}(W,U_e)=0 would make its first short exact
sequence split, forcing W into add U_e.

Now suppose one tries to repair the corner construction by replacing V
with a summand-closed exact subcategory V~ containing V and having U_e
as an exact projective generator. Every minimal right add U_e-
approximation of an object of V~ must have its kernel in V~:
an admissible epimorphism from add U_e is automatically such an
approximation, and deleting redundant summands preserves membership.
Therefore V~ must contain the entire sequence of kernels above, for
every omitted W.

This is an actual enlargement requirement, not simply a change of
ambient notation. An infinite relative resolution by itself does not
prove failure of approximation finiteness: its kernels can repeat,
and no unbounded-length or distinctness assertion is made. What is
missing is a finite complete cotorsion pair whose right class contains
the necessary enlargement and whose full core is exactly add U_e.
Taking an uncontrolled closure, or taking U_e^perp, does not establish
finite completeness.

## Application to the finite-heart support question

Return to a finite-dimensional self-injective A and a contravariantly
finite resolving C with core

    U = A_0 direct-sum J,

where A_0 is a basic projective generator and J has no projective
summands. The associated finite heart has |J| simple classes.
The parity theorem says |J| is even.

Select one summand J_e and put U_e=A_0 direct-sum J_e. Then

    r=p+1,       m=p+|J|.

For a nonzero heart, |J| is at least two. The corner image E_e has
ambient algebra with p+1 simples, but its exact projective count is
still p+|J| and its exact injective count is p. It is not resolving.
Thus it has retained the original even discrepancy rather than
producing a discrepancy of one.

The missing-kernel construction shows exactly where the discarded
summands re-enter the problem. An odd-defect transfer would need a
new category after these kernels are added, with projective core
precisely U_e and with the required finite approximation property.
Neither the finite heart nor its one-simple Serre quotient supplies
that completion.

The proposition applies more generally to any good generator U over
an Artin algebra; self-injectivity is used only in the last paragraph
to identify the desired heart count.

## Canonical implications

The one-simple support reduction in claim 17 cannot be achieved by merely
restricting the existing counter-category through this corner. The
explicit missing kernels require a new completion argument; neither
approximation finiteness nor the selected core is supplied by restriction.
