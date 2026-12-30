# The canonical first-Ext bimodule and its projective-indexed corners

Date: 2026-09-09T04:54:28+09:00
Agent: /root/gsc_n2; canonical integration by /root
Status: proved/agent
Provenance: /root/gsc_n2 developed the full action and target-grade proof.
/root/gsc_n2/tau_orbit_transport_audit independently checked the actions
and grade argument; /root checked the complete written proof.
No nonzero GSC defect is asserted.

All modules are finite right modules unless a side is specified. Assume
pd T=id(_A A)=2, where T=D(A), and put B=T^{perp>0}. Use the canonical
minimal data

```text
0 -> A -> I0 -> I1 -> Z2 -> 0,
0 -> W -> T0 --f--> Z2 -> 0,
```

with f a minimal right add(T)-approximation. Write

```text
S=End_A(W),      Sbar=S/(maps through injectives),
R=End_A(T),      Delta=Ext_A^2(T,A),
L=Delta tensor_R T=QW,      QY=Y/Tr_T(Y).
```

All endomorphism rings use ordinary composition. Delta is a right
R-module by precomposition on T, and a left A-module by left
multiplication on the target A. The tensor L is consequently an
(A,A)-bimodule. These two A-actions must not be exchanged.

The [canonical trace proof](2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md)
and [minimal-kernel completion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
establish the following identifications, natural in Y in B:

```text
Ext_A^1(W,Y)=QY,      Ext_A^{>=2}(W,Y)=0.
```

## 1. Both actions of the full endomorphism ring

Give Ext^1(W,W) its usual S-bimodule structure: pushout in the
target is the left action, and pullback in the source is the right
action. Both actions factor through Sbar. A target map through an
injective acts trivially by injectivity; a source map through T'
in add(T) acts trivially because Ext^1(T',W)=0.

Under L=QW, the full target action has the direct formula

```text
g dot [w]=[g(w)]                    (g in S).             (1)
```

For the full source action, let h in S and extend W->W->T0 to
h_hat:T0->T0, using injectivity of T0. This induces z:Z2->Z2.
Let theta_Y:QY->Ext^2(Z2,Y) denote the canonical composite of the
connecting isomorphisms from the regular-module injective prefix.
Then the complete source action is

```text
[w] dot h = theta_W^(-1)(Ext^2(z,W)(theta_W([w]))).        (2)
```

This does not depend on the chosen extension h_hat: their difference
factors through f, so the induced difference on Z2 factors through
T0 and acts trivially on Ext^2(Z2,Y) for Y in B. Formula (2) is
equally natural for all Y in B. Together with (1), it determines
the full S-bimodule structure without assuming that h comes from
an endomorphism of A.

## 2. Restriction along the canonical map from A

Ordinary cosyzygy Sigma is an additive functor modulo maps through
injectives. The kernel Omega_T of an epimorphic right add(T)-
approximation is a functor on the same quotient, on injectively
generated modules: maps lift by the approximation property, and
different lifts restrict to kernel maps differing through an
injective. Since Sigma^2 X is always injectively generated, this
defines a canonical additive functor F=Omega_T Sigma^2 and a ring map

```text
alpha:A=End_A(A) -> Sbar.                                (3)
```

Here a corresponds to left multiplication l_a. All choices are
compatible up to the natural isomorphisms of the minimal data.

The two restrictions of the action along alpha are exactly

```text
eta dot alpha(a) = eta a,
alpha(a) dot eta = (Ext_A^2(T,l_a) tensor_R 1_T)(eta).     (4)
```

For the first equation use naturality of
Ext^1(W,Y)=coker[Hom(I0,Y)->Hom(A,Y)]: precomposition by l_a
takes h(1) to h(a)=h(1)a. For the second use the canonical pullback
I1 times_(Z2) T0 and its two short exact sequences. A lift of l_a
acts compatibly on these sequences, and the connecting morphism
Hom(T,T0)->Ext^1(T,Z1)=Delta and evaluation are natural. Its action
on the cokernel is precisely the displayed target action on Delta.

Thus restricting the full S-bimodule along alpha on both sides
recovers the specified bimodule _A(Delta tensor_R T)_A. The trace
ideal Tr_T(A) is in ker alpha and annihilates L on both sides.

In particular arbitrary target actions are right A-linear and
arbitrary source actions are left A-linear. Arbitrary source actions
are not asserted to be right A-linear. Precisely, source action by
h is right A-linear if and only if

```text
L (alpha(a)h-h alpha(a))=0              for every a in A. (5)
```

There is no proof that alpha is onto. In (2), lifting z backwards
through I1->Z2 has an obstruction in
Ext^1(I1,Z1)=Ext^2(I1,A). Thus identifying every source action
with multiplication by an element of A would assume an unproved
lifting property.

## 3. The actual canonical block corners

Decompose A=direct-sum_i e_iA for primitive orthogonal idempotents.
Taking additive minimal coresolutions and approximations gives

```text
W=direct-sum_i W(i),       W(i)=F(e_iA),
alpha(e_i)=projection onto W(i) modulo injectives.
```

It follows from both actions in (4) that

```text
Ext_A^1(W(i),W(j)) = e_j L e_i,
Ext_A^{>=2}(W(i),W(j))=0.                               (6)
```

These are the full blocks indexed by the original projectives;
W(i) need not be indecomposable. Changing minimal presentations
transports both the block decomposition and alpha, so the corner
description is independent of a chosen matrix presentation.

If W(i) is nonzero and e_iLe_i=0, then the whole W(i) is
self-orthogonal. Any nonzero indecomposable summand C gives the
already established finite-pd witness T direct-sum C: W lies in B,
has pd at most two, and has no injective summands by minimality.
This is a conditional extraction criterion, not proof that such an
index or summand exists.

An idempotent further splitting W(i) need not come from alpha.
For such a primitive idempotent p, its self-Ext is the corner pLp
for the full actions (1)--(2); formula (6) alone does not describe
that corner in terms of a primitive idempotent of A.

## 4. A stronger target-side grade constraint

With its TARGET left-A action, Delta has grade at least two.
Indeed N=Omega_right T is torsionless and has pd one. Its minimal
presentation P2->P1->N identifies

```text
Delta=Tr N.
```

The map P2->P1 is injective, giving Hom_left(Delta,A)=0 by
dualizing the transpose presentation. The Auslander--Bridger
evaluation sequence gives

```text
Ext_left^1(Delta,A)=ker(N->N**)=0.
```

This grade bound passes to the evaluated tensor L, not merely its
degree-zero dual. Choose a finite LEFT R-presentation
R^a->R^b->T->0. Right exactness of tensor gives a presentation
of left A-modules

```text
Delta^a -> Delta^b -> L -> 0.
```

Its kernel K is a quotient of Delta^a, so Hom_left(K,A)=0.
Applying Hom_left(-,A) to 0->K->Delta^b->L->0 proves

```text
Hom_left(L,A)=Ext_left^1(L,A)=0.                         (7)
```

Since id(_A A)=2, all further groups above degree two also vanish.
The only possible target-left Ext into A is therefore Ext^2.
This applies to every full source-idempotent column Lp, not only
L e_i: source action commutes with the target alpha(A)-action, so
Lp is a left A-module direct summand. Equivalently, for every
summand C of W, Ext^1(C,W) with its specified left action has
grade at least two.

On the other side, every target-idempotent row pL is the right
module Q(C), and is a direct summand of L in B intersect Fac(T).
Thus the full bimodule has grade-two columns and injectively
generated, T-perpendicular rows. The diagonal pLp need not be a
left A-submodule of Lp: target multiplication by p need not commute
with the target alpha(A)-action. Consequently one cannot apply the
left grade assertion directly to a diagonal vector-space corner.

The finite presentation is essential to this particular deduction:
one must use that K is itself a quotient of copies of Delta.
An arbitrary quotient of a grade-two module need not inherit the
same grade.

This is entirely the target-left action in (4). It does not make
the source-right-R dual of Delta vanish, and it does not identify
e_iLe_i with a subspace of a vanishing module dual. In particular
neither a zero diagonal nor a noninjective rigid proper summand
has been forced.

## Canonical implications

The action formulas (1)--(4), canonical block corners (6), and
target grade-two constraint (7) are the proved additional package.
The two specific gaps are backward lifting of arbitrary source
endomorphisms and control of the diagonal corners, including
subprimitive idempotents of a canonical block. No GSC or classical
conjecture resolution is claimed.

Gorenstein-symmetry claim 91 now records the canonical bimodule
restrictions, projective-indexed corners and target-side grade bound.
The note supplements the source-bidual description; the source dual
and target dual remain different module constructions.
