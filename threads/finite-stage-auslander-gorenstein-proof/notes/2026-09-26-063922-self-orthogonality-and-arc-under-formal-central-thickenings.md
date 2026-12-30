# Self-orthogonality and ARC under formal central thickenings

Date: 2026-09-26T06:39:22+09:00
Agent: codex
Status: proved/agent, using the source-matched Auslander--Ding--Solberg lifting theorem
Audit: checked by the author; not independently or owner-checked
Scope: finite-dimensional algebras over any field k, obtained from the specified order

## The descent theorem

Put C=k[[t]]. Let Lambda be an associative unital C-algebra, finite
free over C, with C central. No symmetry, self-injectivity, or finite
global dimension is assumed for Lambda. For n>=1 put

```text
A_n=Lambda/t^n Lambda.
```

Use finite left modules. For q>=2, including q=infinity, reduction
M->M/tM gives a bijection on isomorphism classes between the modules
with self-Ext vanishing through degree q over A_n and A_1. This
bijection preserves and reflects indecomposability and projectivity.
It preserves the vanishing of regular Ext in every individual degree.
Consequently

```text
ARC_q(A_n) <=> ARC_q(A_1),  q>=2 or q=infinity.           (1)
```

Here ARC_q means that Ext^i(X,X direct_sum A)=0 for 1<=i<=q
forces X projective, and q=infinity uses all positive degrees.

In particular, any fully self-orthogonal nonprojective ARC witness
over A_n descends to one over A_1. Both algebra dimension and module
dimension decrease by a factor n. More generally, a module with
Ext_A_n^2(M,M)=0 is already free over k[t]/(t^n), whether or not
its first self-Ext vanishes.

The algebras A_n are self-injective simultaneously. When they are
self-injective, (1) also holds for the self-Ext-only projectivity
tests in the corresponding finite and all-degree Tachikawa-II
statements. If A_n is symmetric, then A_1 is symmetric as well.

The formal order is a substantive hypothesis. The theorem does not
assert that every finite free algebra over k[t]/(t^n) extends to such
a Lambda, nor that every finite-dimensional algebra has a nontrivial
presentation A_n with n>=2. Unlike a split polynomial extension,
the quotient A_n->A_1 need not have an algebra section.

## Lifting across a power of the parameter

We use Auslander--Ding--Solberg, Proposition 1.6: for a module-finite
algebra over a commutative complete local ring, quotient by a central
regular element x, and a finite quotient-module M with Ext^2(M,M)=0,
there is a finite module L over the original algebra with

```text
L/xL ~= M,   Tor_i(original quotient,L)=0 for all i>0.     (2)
```

The precise source and checked images are recorded below. The source
allows the algebra to be noncommutative and x to lie anywhere in the
maximal ideal; it need not be a minimal parameter.

Apply the theorem with x=t^n. The two-term free resolution of A_n
over Lambda identifies Tor_1^Lambda(A_n,L) with the elements of L
killed by t^n. Thus (2) makes multiplication by t regular on L.
The module L is finite over C, and C is a DVR, so L is C-free.
It follows that

```text
M=L/t^n L is free over C/(t^n).                          (3)
```

Write L_m=L/t^m L for every m>=1. If L has C-rank r, then
dim_k L_m=mr. In particular L_1=M/tM, an actual quotient of M,
not restriction along an assumed section.

## Exact Ext comparisons and the absence of degree loss

Let L and Y be any finite C-free Lambda-modules. Choose a resolution
of L by finite Lambda-projectives. Every term is C-free. Its
syzygies are C-free too: starting with L, each short exact sequence
splits over C. Reduction modulo t^m is therefore a projective
A_m-resolution of L_m.

Put H_i=Ext_Lambda^i(L,Y), a finite C-module. Applying Hom to
0->Y --t^m--> Y->Y_m->0 and using the reduced resolution gives
short exact sequences

```text
0 -> H_i/t^m H_i
  -> Ext_A_m^i(L_m,Y_m)
  -> H_(i+1)[t^m] -> 0,   i>=0,                          (4)
```

where H[t^m] denotes the kernel of multiplication by t^m. In particular

```text
Ext_A_m^i(L_m,Y_m)=0
  <=> H_i=0 and H_(i+1) is C-torsion-free.                (5)
```

Indeed H_i/t^m H_i=0 implies H_i=0 by Nakayama's lemma. A finite
C-module has no element killed by t^m exactly when it has no
t-torsion: any nonzero torsion summand has a nonzero element killed
by t. The right side of (5) is independent of m.

Thus vanishing in a fixed degree at one level implies vanishing in
that same degree at every level. It is unnecessary to discard the
last degree of a finite vanishing range. The t-torsion condition on
H_(i+1), supplied by (4), is what avoids that loss.

For a numerical version, write the elementary-divisor decomposition

```text
H_i ~= C^(r_i) direct_sum direct_sum_j C/(t^(a_ij)).
```

Then (4) gives

```text
dim_k Ext_A_m^i(L_m,Y_m)
 = m r_i + sum_j min(m,a_ij) + sum_j min(m,a_(i+1,j)).     (6)
```

For self-Ext use Y=L. For regular Ext use Y=Lambda, whose reduction
is A_m. Both choices meet all the hypotheses. Full positive vanishing
over one finite level also implies Ext_Lambda^{>0}(L,Y)=0, again
by (4) and Nakayama's lemma.

## Uniqueness and the module correspondence

Let N be a finite A_1-module with its first two self-Ext groups zero.
The lifting theorem gives a C-free lift L. Equation (5) shows that
every other self-Ext vanishing of N persists for L_m, in the same
degree, for every m.

We check that the lift is unique up to isomorphism. Suppose L and
L' are C-free lifts with L/tL~=N~=L'/tL'. Reduction of a resolution
gives

```text
Ext_Lambda^1(L,L'/tL') ~= Ext_A_1^1(N,N)=0.
```

The coefficient sequence then makes t surjective on the finite
C-module Ext_Lambda^1(L,L'), so that module is zero. The same
sequence gives a surjection

```text
Hom_Lambda(L,L') -> Hom_A_1(N,N).                         (7)
```

Lift the identity through (7). The resulting map L->L' is an
isomorphism: it is an isomorphism modulo t between finite free
C-modules of the same rank, so its matrix has unit determinant.
This also makes it an isomorphism of Lambda-modules.

Now start instead with a self-orthogonal module M through q>=2 over
A_n. It lifts by its second vanishing; (5) shows that N=M/tM has
the same q vanishings. Uniqueness identifies its lift with the one
constructed from N. Reduction at level n recovers M. This proves
the asserted bijection for every q>=2 and for q=infinity.

For indecomposability, first self-Ext vanishing and (4) give

```text
Ext_Lambda^1(L,L)=0,
End_A_m(L_m) ~= End_Lambda(L)/t^m End_Lambda(L).           (8)
```

The reduction from level m to level one has nilpotent kernel.
A finite-dimensional algebra is local if and only if its quotient
by a nilpotent ideal is local. Since a finite module is indecomposable
exactly when its endomorphism algebra is local, indecomposability
is preserved and reflected. The argument includes nonsplit fields.

## Projectivity and regular Ext

For any finite C-free Lambda-module L,

```text
L projective over Lambda
  <=> L_m projective over A_m for one m>=1
  <=> L_m projective over A_m for every m>=1.             (9)
```

Only the middle-to-first implication needs proof. Lambda is complete
for the central ideal (t), which lies in its Jacobson radical.
Idempotents lift modulo t^m, so a finite projective A_m-module L_m
lifts to a finite projective Lambda-module P. Lift its isomorphism
P/t^mP->L_m to a map P->L using projectivity. Its cokernel is zero
by Nakayama's lemma. The kernel has zero reduction modulo t^m:
the epimorphism splits over C because L is C-free. Nakayama's lemma
then kills the kernel. Hence P~=L.

Equation (5) with Y=Lambda transports each regular Ext vanishing
along the module bijection. Combined with (9), this proves (1).
No implication about projectivity of an arbitrary generic fibre
is used; projectivity is tested at actual finite quotients.

To compare self-injectivity, take the C-free Lambda-module
L=Hom_C(Lambda,C), with left action by precomposition with right
multiplication. Coefficient extraction in degree m-1 is a Frobenius
functional on C/(t^m). It identifies

```text
L/t^m L ~= D_k A_m
```

as left A_m-modules. By (9), the left modules D_k A_m are projective
simultaneously. For a finite-dimensional algebra this is equivalent
to self-injectivity. Thus every A_m is self-injective if one is, and
the self-Ext-only form of (1) follows.

For the asserted symmetric descent, suppose A_n has a symmetrizing
functional phi. Set

```text
phi_1(a+t A_n)=phi(t^(n-1)a).                             (10)
```

This is well-defined and symmetric on A_1. If a is not in t A_n,
then t^(n-1)a is nonzero because A_n is free over C/(t^n).
Nondegeneracy of phi supplies b with phi(t^(n-1)ab) nonzero.
Thus (10) is nondegenerate, proving that A_1 is symmetric. Symmetry
at level one alone is not asserted to extend to every level.

## Consequence for a minimal obstruction and the remaining gap

The campaign uses the audited universal equivalence of ARC with
Auslander--Gorenstein over each fixed field. If a nonprojective full
ARC witness M exists over A_n with n>=2, the theorem gives the
nonprojective full ARC witness M/tM over A_1, with

```text
dim_k A_1=(dim_k A_n)/n,
dim_k(M/tM)=(dim_k M)/n.                                 (11)
```

Consequently an algebra of least dimension admitting an ARC
obstruction has no such presentation with n>=2. This is an actual
strict descent when the order presentation is available. It does
not require a finite self-injective dimension of the order or an
embedding of the residue algebra into the thickening.

The trivial order A[[t]] always realizes A at level one; this alone
gives no smaller algebra. For a prescribed central nilpotent element
of A, a compatible lift to a finite free formal order has not been
constructed in general. Arbitrary quotients or radical degenerations
do not inherit the lifting hypothesis automatically. The full
Auslander--Gorenstein target therefore remains open.

## Literature ingredient and its checked scope

Maurice Auslander, Songqing Ding and Oyvind Solberg, *Liftings and
weak liftings of modules*, Journal of Algebra 156 (1993), 273--317:

- Page 276 defines lifting by the quotient isomorphism and vanishing
  of every positive Tor. It explicitly allows a module-finite
  noncommutative algebra over a commutative complete local base.
  Its DVR remark identifies a lifting with a lattice when the
  quotient is by any nonzero element of the maximal ideal.
- Proposition 1.6 on page 282 gives lifting from vanishing second
  self-Ext across one central regular element. Proposition 1.7 on
  pages 282--283 gives the regular-sequence version.

These hypotheses and displayed formulas were checked against the
existing rendered original pages, not inferred from OCR. The local
original is
`references/items/papers/benson-auslander-ding-solberg-liftings-and-weak-liftings-of-modules/original/liftings-and-weak-liftings-of-modules.pdf`;
the reused images are
`references/derived/pages/liftings-and-weak-liftings-of-modules_p4.png`,
`references/derived/pages/liftings-and-weak-liftings-of-modules_p10.png`,
and `references/derived/pages/liftings-and-weak-liftings-of-modules_p11.png`.
The finite-order lifting hypothesis includes x=t^n exactly.

The ingredient is also used in
[homological-implications:167](../../homological-implications/CLAIMS.md#167-codimension-one-detection-and-deformation-descent-for-symmetric-orders).
That claim concerns symmetric orders over regular local bases of
dimension at least two, with a codimension-one fibre hypothesis.
Here the base has dimension one, no symmetry is imposed, and the
comparison is between its finite thickenings. Neither result
subsumes the other. The present proof is an application of the
classical lifting theorem; no publication novelty is asserted.

## Canonical implications

Record the actual central-quotient descent and finite-q invariance
as a separate reusable claim, alongside the polynomial-extension
result. The order-lifting condition is part of its hypotheses and
of the remaining general obstruction. No universal resolution,
new field restriction, computation, or data output is asserted.
