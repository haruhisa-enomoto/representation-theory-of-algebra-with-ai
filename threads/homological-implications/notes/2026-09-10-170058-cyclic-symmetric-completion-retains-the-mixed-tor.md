# Cyclic completion and the exact mixed Tor obstruction

Date: 2026-09-10T17:00:58+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: finite-dimensional algebras over an arbitrary field k, finite LEFT modules

## 1. The ordinary symmetric candidate

Let Gamma be a nonzero finite-dimensional algebra, W=D Gamma with
`(a phi b)(c)=phi(bca)`, and R=T(Gamma)=Gamma direct_sum W. For a finite left
Gamma-module X assume the full regular orthogonality condition

    Ext_Gamma^i(X,Gamma)=0 for every i>0.                 (1)

Set X*=Hom_Gamma(X,Gamma), a RIGHT Gamma-module, and take the actual ordinary
left R-module

    Y=R tensor_Gamma X=X direct_sum (W tensor_Gamma X).  (2)

The W-action sends x in the first component to w tensor x in the second
component and kills the second component. No derived object is substituted
for Y.

Termwise finite duality on a Gamma-projective resolution P_bullet of X gives

    D Tor_i^Gamma(W,X)=Ext_Gamma^i(X,Gamma).

Consequently R tensor P_bullet is an actual R-projective resolution of Y.
Induction--restriction adjunction, followed by the actual Gamma-module
decomposition in (2), gives for every n>=0

    Ext_R^n(Y,Y)
      = Ext_Gamma^n(X,X)
        direct_sum Ext_Gamma^n(X,W tensor_Gamma X).      (3)

There is a canonical right Gamma-module identification

    D(W tensor_Gamma X)=Hom_Gamma(X,DW)=X*.

Here the right action on the first member is dual to the outer LEFT action
on W; under DW=Gamma it becomes the target right multiplication action on
X*. Thus termwise duality gives the exact second form

    Ext_R^n(Y,Y)
      = Ext_Gamma^n(X,X)
        direct_sum D Tor_n^Gamma(X*,X).                 (4)

The equalities mean natural vector-space isomorphisms. No decomposition of
Yoneda rings, nor closure of Tor-acyclic modules under tensor products, is
asserted.

Nonprojectivity is retained. A minimal Gamma-projective resolution induces
to a minimal R-projective resolution: `rad R=rad Gamma direct_sum W`, so
every radical matrix entry remains radical. Every nonzero projective term
stays nonzero, since restriction of its induced module contains that term
as the Gamma direct summand. Hence

    pd_R Y=pd_Gamma X,

including infinity, under (1). In particular a nonprojective X satisfying
(1) yields a nonprojective Y.

For a hypothetical full ARC witness X, formula (4) says that this symmetric
realization is fully self-orthogonal if and only if

    Tor_n^Gamma(X*,X)=0 for every n>0.                   (5)

The original full ARC hypothesis has not been shown to imply (5).

## 2. Every cyclic cover has the same pushdown

For r>=2 write Lambda_r=T_r(Gamma), with diagonal copies Gamma_i and W in
position (i+1,i), indices modulo r. Every product of two off-diagonal W
terms is zero. Put e=e_0. The induced module

    F_r X=Lambda_r e tensor_Gamma X

has X at vertex 0 and W tensor X at vertex 1, with its sole nonzero
off-diagonal action the tensor multiplication map. The ordinary pushdown
from the Z/r-graded R-module to an ungraded R-module is exactly Y in (2).
Thus changing r does not alter any of the groups (3)--(5).

For clarity, the cover itself has the stronger identity
`Ext_Lambda_r^n(F_r X,F_r Z)=Ext_Gamma^n(X,Z)` for every finite target Z
and all n>=0 under (1), by the same actual resolution and `eF_rZ=Z`.
The loss occurs on passing to the symmetric algebra, not on inducing to
the self-injective cover. For nonzero Gamma these covers with r>=2 are not
symmetric: their Nakayama permutation cyclically exchanges the distinct
diagonal vertex blocks.

## 3. Making the cyclic shift inner gives the same corner

Let sigma shift the blocks of Lambda_r by one step. Form the skew group
algebra S_r=Lambda_r crossed C_r, with generator u satisfying

    u lambda u^-1=sigma(lambda),    u^r=1.

This is defined in every characteristic, including characteristics dividing
r. There is no use of semisimplicity of kC_r.

For e=e_0 the elements

    E_ij=u^i e u^-j,    0<=i,j<r,

are matrix units: `e u^m e=0` unless m=0 modulo r, and their diagonal sum
is one. In particular e is full. In an element `e lambda u^j e`, the
coefficient lambda belongs to `e Lambda_r e_j`. Only j=0 and j=r-1
can contribute. Hence

    e S_r e=Gamma direct_sum W u^-1 = T(Gamma).          (6)

The two Gamma actions on W u^-1 are its usual W actions, and its square is
zero because every product of two W terms in Lambda_r is zero. The matrix
units consequently give

    S_r is isomorphic to Mat_r(T(Gamma)).               (7)

In particular this completion is symmetric. Its induced ordinary module
has the exact corner identification

    e(S_r tensor_Lambda_r F_rX)
      =e S_r e tensor_Gamma X
      =Y.                                               (8)

Thus the Morita equivalence in (7) preserves precisely the self-Ext groups
(3), with their same nonprojectivity conclusion. Making the Nakayama shift
inner by this finite cyclic construction does not remove the mixed term.

Character twists do not change this conclusion. If zeta in k satisfies
zeta^r=1, the automorphism u->zeta u rescales the W component of (6) by
c=zeta^-1. On R this is the automorphism rho_c(a,w)=(a,cw). Pulling Y back
along rho_c gives a module isomorphic to Y: on the displayed components
of (2), the isomorphism from the twisted module to Y is

    (x,z) -> (x,c^-1 z).

This deals with every character twist that exists over k. It makes no
assertion about arbitrary different bimodules or deformations of the
cyclic multiplication.

## 4. A fully faithful projective-preserving symmetric extension is impossible

Every idempotent corner eSe of a finite-dimensional symmetric algebra S is
symmetric. Indeed let lambda:S->k be a symmetrizing trace. If
0!=x=exe in eSe, choose y in S with lambda(xy)!=0. Cyclicity gives
`lambda(xy)=lambda(xeye)`, so the restricted trace is nondegenerate.
It remains symmetric and associative. Matrix algebras over S and their
corners therefore give symmetric endomorphism algebras of finite
projective S-modules (taking an opposite does not change symmetry).

Suppose a k-linear additive fully faithful ordinary functor on a category
containing the regular Gamma-module takes that regular module to a finite
projective module over a symmetric algebra S. Full faithfulness gives

    Gamma^op=End_Gamma(Gamma)=End_S(F Gamma).

The last algebra is symmetric, and consequently Gamma is symmetric.

Thus for arbitrary nonsymmetric Gamma one cannot retain both ordinary
full faithfulness on the regular object and projectivity of its image
while replacing the two-fold self-injective host by a symmetric host.
This does not prohibit a construction for an individual witness which
does not have both functorial properties.

## 5. An actual all-degree test of the mixed summand

Let Gamma be the radical-square-zero algebra of the oriented two-cycle,
over any field. It has dimension four. Write S_0,S_1 for its simples, and
P_i for the projective with top S_i and socle S_(1-i). It is self-injective,
and its Nakayama functor nu=W tensor_Gamma - exchanges the simples.
For X=S_0 we have

    Omega X=S_1,    Omega^2 X=X,    nu X=S_1.

X is nonprojective and satisfies (1). The minimal projective resolution
alternates P_0 and P_1, and every induced differential after Hom into a
simple is zero. Therefore, for every n>=0,

    dim Ext_Gamma^n(X,X)  = 1 if n is even, 0 if odd;
    dim Ext_Gamma^n(X,nu X)= 0 if n is even, 1 if odd.

The actual two-dimensional module Y over the eight-dimensional symmetric
T(Gamma) therefore has

    dim Ext_T(Gamma)^n(Y,Y)=1 for every n>=0.             (9)

This is the same module after every cyclic pushdown or skew completion
in Sections 2--3. Its additional odd-degree groups include Ext^1.

The example satisfies full regular orthogonality, actual nonprojectivity,
and Ext^1(X,X)=0. It does NOT satisfy full self-orthogonality, since
Ext^2(X,X)!=0. Thus it is an exact all-degree countertest to suppression
by cycle length or character choice, not a counterexample to a theorem
which could use the remaining full ARC hypothesis to establish (5).

## 6. Source and remaining scope

The ordinary construction and source conventions were already checked
for the preceding two-fold transport. The durable reference is
`threads/homological-implications/notes/2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md`.
The matched primary definition is Chan--Darpo--Iyama--Marczinzik,
*Periodic trivial extension algebras and fractionally Calabi--Yau
algebras*, arXiv:2012.11927v4, local
`references/items/arxiv/2012.11927v4/source/arxiv-source.tex`, lines
438--470: ordinary T(Gamma), T_r(Gamma), cyclic Nakayama automorphism,
and the graded-module interpretation. These lines were independently
read again for this calculation. No new source acquisition or literature
novelty claim is made.

The exact remaining question is the mixed condition (5) for an actual
full ARC witness. Neither (9), the corner restriction, nor the cyclic
matrix-algebra identity decides that condition. No nonprojective fully
self-orthogonal symmetric module has been constructed or excluded here.
Stable Serre duality gives a negative mixed degree in this convention;
it has not been used to assert a forced positive mixed Ext.

The ARC agent independently audited Sections 1--6 in full: the outside
right action, all-degree Tor formula, minimal induced resolutions, matrix
units and corner multiplication in arbitrary characteristic, character
scaling, projective endomorphism obstruction, and both parity formulas.
No correction was requested. The mathematical text was frozen at
16:45:11; this final timestamp adds only that audit metadata.

All proofs above are symbolic and hold over every field. No algebra computation or data output is used.

## Canonical implications

Claim 128 records the symmetric induction formula and the exact cyclic-completion boundary. This computation preserves nonprojectivity but introduces the full mixed Tor family. Its vanishing under the full ARC hypothesis remains unproved; the classical goal is unresolved.
