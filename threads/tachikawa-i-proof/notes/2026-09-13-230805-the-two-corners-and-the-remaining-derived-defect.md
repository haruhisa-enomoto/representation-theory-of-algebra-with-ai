# The two corners and the remaining derived defect

Date: 2026-09-13T23:08:05+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field, W=DA, and assume
Ext_A^{>0}(W,A)=0. Put

    E=Hom_A(W,A),   (a h b)(phi)=h(phi a)b,
    I=tr_(Aop)(W,A),   Q=A/I.

Throughout this note also assume pd(I_A)<infinity. The
[supported-resolution result](2026-09-13-224623-both-traces-and-the-supported-dual-resolution.md)
then gives I=AeA, tr_A(W,A)=AfA, and a minimal left resolution of
E with every term in add(Ae). Here e indexes the right
projective-injectives and f the left projective-injectives.
Neither e=f nor equality of the two trace ideals is assumed.

Write C=eAe, B=fAf, and P=W e=D(eA). The left module P is
projective-injective, add(P)=add(Af), and

    End_A(P)=C^op,
    eE=Hom_A(P,A).

The right module eE is projective, with add(eE)=add(fA).
These facts concern its right A-action; they do not assert that
the left C-module eE is projective.

## 1. Derived induction and the second supported resolution

The canonical multiplication map is a derived isomorphism of
A-bimodules:

    Ae tensor_C^L eE  ->  E.                       (1)

Indeed, let R be the minimal left resolution of E furnished by
the preceding result. Restriction by e is exact, eR is a
projective C-resolution of eE, and the counit

    Ae tensor_C eR^j -> R^j

is an isomorphism in every degree, since R^j belongs to add(Ae).
This verifies the natural derived counit after forgetting the
right action, which suffices to verify the bimodule isomorphism.
It does not require a right-action lift to the chosen minimal
left resolution.

In particular Tor_i^C(Ae,eE)=0 for i>0. Instead resolve the right
C-module Ae minimally and tensor this resolution with eE. Its
terms are projective right A-modules in add(fA), and (1) shows
that it resolves E. It is minimal: the functor

    - tensor_C eE : proj C^op -> add(eE)

is an equivalence, because eE is projective on the right and
End_(Aop)(eE)=C. An equivalence of these finite projective
categories preserves their categorical radicals. Consequently

    every term of the minimal right resolution of E
    belongs to add(fA).                            (2)

For E nonzero, the exact projective-dimension comparisons are

    pd_A E       = pd_C(eE) = pd_B(fA),
    pd_(Aop) E   = pd_(Cop)(Ae),                    (3)

allowing infinity. The first equality follows by applying e to
R, again using the equivalence on projective categories. For
the second equality on the first line, use the Morita bimodule

    H=Hom_A(P,Af)=eEf,

which identifies eE with H tensor_B fA. This Morita equivalence
comes from add(P)=add(Af); it does not make either corner
self-injective. If E=0, (1)--(2) hold with zero complexes; the
dimension comparisons need no convention for the zero module.

## 2. The two mixed products are derived corner ideals

There are natural derived bimodule isomorphisms

    E tensor_A^L W ~= Ae tensor_C^L eA,             (4)
    W tensor_A^L E ~= Af tensor_B^L fA.             (5)

To prove (4), use (1) and the projectivity of (eE)_A. Since P
is projective on the left, tensor evaluation gives

    eE tensor_A W
      ~= Hom_A(P,A) tensor_A W
      ~= Hom_A(P,W)
      ~= eA.

The last identification sends x in eA to the map p |-> p x;
it respects the left C- and right A-actions. Thus all tensors
in this argument compute the indicated derived tensor.

For (5), projectivity of Ae on the left gives

    W tensor_A^L E ~= P tensor_C^L eE.

The Morita equivalence above has the natural identifications
P tensor_C H=Af and H tensor_B fA=eE. They give (5).

Under (4)--(5), the two evaluation morphisms to A become the
corner multiplication morphisms in the derived category.
For precision about (4), identify E with Hom_(Aop)(W,A) by
k-duality. If h is in E, its right-linear dual h^vee satisfies

    psi(h^vee(phi))=phi(h(psi))   for phi,psi in W.

The evaluation on E tensor_A W is h tensor phi |-> h^vee(phi),
not h(phi). Evaluation on W tensor_A E is phi tensor h |-> h(phi).
These formulas verify the claimed comparison with multiplication.

In particular, for every i>0,

    Tor_i^A(E,W) ~= Tor_i^C(Ae,eA),
    Tor_i^A(W,E) ~= Tor_i^B(Af,fA).                (6)

The Tachikawa hypothesis is Tor_{>0}^A(W,W)=0. It is not either
vanishing in (6).

## 3. The ordinary bidual defect and the higher tail

Let epsilon:W->W** be ordinary regular bidual evaluation, with
E=W*, and let

    mu_e:Ae tensor_C eA -> A

be multiplication. Its image is I. Dualizing (4) in degree zero
identifies epsilon with D(mu_e), so

    ker epsilon    ~= DQ,
    coker epsilon ~= D(ker mu_e).                  (7)

For i>0, finite duality and (6) give

    Ext_(Aop)^i(E,A) ~= D Tor_i^C(Ae,eA).          (8)

Thus I is a stratifying ideal, meaning that mu_e is injective
onto I and all positive Tor_i^C(Ae,eA) vanish, if and only if
epsilon is surjective and E has all positive regular Ext zero
on the right. Even these conclusions leave ker epsilon=DQ.
In the notation of the
[Nakayama-unit analysis](2026-09-13-222653-the-nakayama-unit-and-the-finite-id-square-obstruction.md),
the unit defect would then be DQ[1], not necessarily zero.

There is a further consequence if stratification can be proved
in the present finite-pd branch. Resolve Ae minimally on the
right over C and tensor with eA. Stratification makes this a
minimal right A-projective resolution of I, with every term
projective-injective. It is minimal because tensoring with eA
is an equivalence from proj C^op onto add(eA). Since pd(I_A)
is finite, the resolution is bounded. Its last monomorphism
splits by injectivity of its source, so minimality forces the
resolution to have length zero. Hence

    I_A is projective-injective,
    Q_A is projective,
    (Ae)_C is projective,
    E_A is projective.                             (9)

The statement about Q follows by splitting I->A, and the one
about Ae follows from the same minimal-resolution equivalence.
The last assertion uses (3). If e=0, these statements hold
directly with I=E=0 and Q=A.

If A were not self-injective, Claim 3 would now give, for each
m>=1, a finite right module X_m=(Omega_A^(m+1)W)* with

    pd_(Aop) X_m=m.                               (10)

Indeed E is projective, so its finite-pd bound makes X_m have
finite projective dimension at most m+1. Equations (7)--(8)
and stratification leave K=DQ!=0 as its only positive regular
Ext group, in degree m. A finite-pd module has nonzero regular
Ext in its last projective degree, proving (10). Thus this
branch would force fin.dim(Aop)=infinity in a counterexample.

## 4. What is still missing

The comparison (3) transfers an unknown projective dimension;
it does not bound it. Morita equivalence of the two corners
alone does not establish their self-injectivity. Nor has finite
projective dimension of fA over B been established here.

More importantly, neither injectivity of mu_e nor the higher
vanishings in (6) have been established. Finite pd of I is the
standing extra assumption, not a consequence of Tachikawa I's
hypothesis. Even after adding stratification, the argument
above leaves either the kernel DQ or infinite finitistic
dimension; it does not exclude both possibilities universally.

## Canonical implications

Claim 4 gains both-sided resolution support, the corner
dimension comparisons, the two mixed-product identifications,
and the exact stratifying-branch consequence (10). These are
conditional proved/agent statements, not a universal proof,
an owner-checked proof, or a novelty certification. No computation
engine, manuscript edit, or new data file was involved.
