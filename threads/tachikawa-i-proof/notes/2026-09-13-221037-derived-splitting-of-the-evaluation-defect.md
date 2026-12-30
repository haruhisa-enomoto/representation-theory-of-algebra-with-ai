# Derived splitting of the evaluation defect

Date: 2026-09-13T22:10:37+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^i(W,A)=0 for every i>0. Put

    I=tr_(Aop)(W,A), Q=A/I, K=DQ, U=W/K, E=Hom_A(W,A).

The [canonical trace calculation](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md)
identifies K with the evaluation kernel of the left module W. In
particular every map W->A restricts to zero on K. All derived Hom
objects below use ordinary regular duality, not k-duality; they
are objects of the derived category of right A-modules. Cohomological
shifts satisfy H^j(X[r])=H^(j+r)(X).

## 1. Restriction is zero as a derived morphism

The hypothesis identifies RHom_A(W,A) with the ordinary right module
E in degree zero. Also RHom_A(K,A) has no negative cohomology.
For any ordinary module E and any complex Z with no negative
cohomology, the standard truncation triangle gives

    Hom_D(E,Z)=Hom_Aop(E,H^0 Z).

Indeed the other truncation lies in degrees at least one, and
orthogonality of the standard t-structure kills maps to it and to
its shift by -1. No boundedness above or convergence argument is
needed. The restriction morphism

    RHom_A(W,A) -> RHom_A(K,A)

is consequently zero in the derived category: its degree-zero map
is precisely the zero restriction Hom_A(W,A)->Hom_A(K,A).

Applying RHom_A(-,A) to 0->K->W->U->0 therefore gives a split
triangle and an isomorphism

    RHom_A(U,A)
       ~= E direct_sum RHom_A(K,A)[-1].             (1)

Thus the higher regular-dual information of K survives as an actual
direct summand, not only as a list of dimension-shifting isomorphisms.
This does not imply that the summand is zero.

## 2. The same splitting after projective approximation

Let g:W->P be any left add(A)-approximation into a finite projective
module, and put C=coker g. The approximation property gives
ker g=K, im g=U, and a surjection P*->E. Put T=[W->P] in degrees
-1,0. Its regular derived dual is the ordinary module C*, since
P*->E is onto and W has no positive regular Ext.

The truncation triangle K[1]->T->C->K[2] dualizes to

    RHom_A(C,A) -> C* -> RHom_A(K,A)[-1] -> .

The middle map is zero: its source is a module in degree zero and
its target has cohomology only in degrees at least one. Hence

    RHom_A(C,A)
       ~= C* direct_sum RHom_A(K,A)[-2].            (2)

In particular Ext_A^1(C,A)=0 and
Ext_A^(j+2)(C,A)=Ext_A^j(K,A) for every j>=0. These group
identifications were already recorded in the approximation audit;
(2) adds the derived splitting. The transgression description there
is compatible with (2): it records the isomorphism between those
groups, not their vanishing.

Finite k-duality gives an equivalent tensor description. With
N=W tensor_A W, the Tachikawa hypothesis makes W tensor_A^L W=N.
Equations (1)--(2) yield

    W tensor_A^L U
       ~= N direct_sum (W tensor_A^L K)[1],
    W tensor_A^L C
       ~= D(C*) direct_sum (W tensor_A^L K)[2].      (3)

These are statements in the derived category of left A-modules,
using the left action on the first W. In the first line, the map
W tensor_A^L K->N induced by K->W is zero: a map from a
nonpositive complex to an ordinary module is determined by its
H^0 map, which dualizes to the zero restriction on Hom. This also
checks the shift direction directly. The summands in (3) need
not be ordinary modules.

## 3. The trace criterion, including degree zero

Finite duality gives

    Ext_A^j(K,A)=Ext_(Aop)^j(W,Q)      (j>=0).

Apply Hom_(Aop)(W,-) to 0->I->A->Q->0. The map
Hom(W,A)->Hom(W,Q) is zero by the definition of I, and all
positive Ext with target A vanish by the opposite-side Tachikawa
hypothesis. Therefore, including j=0,

    Ext_A^j(K,A)=Ext_(Aop)^(j+1)(W,I)  (j>=0)       (4)

as k-vector spaces. Consequently K has all regular Ext zero,
including Hom, exactly when I belongs to W-perp on the right,
meaning Ext_(Aop)^{>0}(W,I)=0.

The fact that I is a quotient of a finite sum of W does not prove
this membership. The [finite-pd trace result](2026-09-13-213915-finite-projective-dimension-of-the-canonical-trace.md)
does establish it if pd(I_A)<infinity. Neither that finiteness nor
the weaker membership has been established in general here.
Even establishing (4)'s vanishing would not justify invoking
Strong Nakayama as an unconditional theorem. For left Kasch A,
Hom_A(K,A)=0 alone would force K=0; this is exactly why the
degree-zero part already carries substantial strength locally.

## Canonical implications

Equations (1)--(3) identify the entire derived evaluation defect as
a shifted summand. They do not eliminate it. Equation (4) locates
the unproved trace-orthogonality input exactly and extends the
finite-pd branch of Claim 4 without assuming finite pd in the
identity itself. No new vanishing theorem or universal proof has
been established. No computation engine was run or data produced.
