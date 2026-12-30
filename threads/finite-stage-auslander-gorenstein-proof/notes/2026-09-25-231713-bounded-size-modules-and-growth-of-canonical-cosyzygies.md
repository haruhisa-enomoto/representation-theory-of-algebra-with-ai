# Bounded-size modules and growth of canonical cosyzygies

Date: 2026-09-25T23:17:13+09:00
Agent: codex
Status: proved/agent for the argument and deductions below.

## 1. What changes in the current route

The [initial field note](2026-09-25-222215-field-descent-and-the-finite-field-counting-boundary.md)
used finite-field counting to show that a nonterminating regular
injective coresolution under the Auslander condition has cosyzygies
whose dimensions tend to infinity. The same conclusion holds over
every field. In fact it holds separately for every primitive projective
whose injective resolution does not terminate.

The proof uses the standard Noetherian argument for varieties of
modules, recorded explicitly here to check its scope. No novelty is
claimed for that argument. It rules out treating the earlier qualitative
growth conclusion as a special advantage of finite fields. It supplies
no upper bound on the dimensions of the canonical cosyzygies and no
proof of their termination.

## 2. A uniform finite-pd bound at each fixed module size

Let A be a finite-dimensional algebra over any field k. For every
integer D>=1 there is a finite integer b(A,D) such that

```text
dim_k M <= D and pd_A M < infinity
    imply pd_A M <= b(A,D)                           (1)
```

for every nonzero finite right A-module M. No Auslander condition is
needed. The bound depends on A and D; this is not finiteness of the
finitistic dimension, where D is allowed to grow without bound.

First suppose k is algebraically closed. For a fixed t>=1, let
Rep_t(A) be the affine variety of right A-actions on k^t. It is cut
out by the multiplication and unit equations for a fixed basis of A.
Put N=A/rad A and, for r>=0, define

```text
U_r = {M in Rep_t(A) : Ext_A^(r+1)(M,N)=0}.
```

Two facts identify the relevant topology.

**Detection of projective dimension.** The differentials in a minimal
projective resolution of M have radical image, so applying Hom_A(-,N)
makes all the differentials zero. Every nonzero finite projective has
a nonzero map to N. Therefore

```text
Ext_A^(r+1)(M,N)=0  iff  pd_A M<=r.                 (2)
```

In particular U_r is contained in U_(r+1).

**Openness.** Use the unnormalized bar resolution of the varying
right module M. Its degree-j projective term has underlying space

```text
M tensor_k A^(tensor j) tensor_k A,
```

with the right A-action on the last factor. In any fixed finite range
of degrees, applying Hom_A(-,N) gives vector spaces of fixed finite
dimensions and matrices whose entries are polynomial functions of the
action matrices of M. If delta denotes the resulting differential,

```text
dim Ext_A^(r+1)(M,N)
  = dim C^(r+1) - rank delta^r - rank delta^(r+1).
```

The two ranks are lower semicontinuous. Their sum never exceeds
dim C^(r+1), since consecutive differentials compose to zero.
Its attaining that maximal value is an open condition, expressible
by nonvanishing minors. Thus U_r is open.

The ascending sequence of open sets U_0,U_1,... stabilizes because
Rep_t(A) is Noetherian. Choose r_t with U_r=U_(r_t) for all r>=r_t.
By (2), every t-dimensional module of finite projective dimension
then has projective dimension at most r_t. Taking the maximum over
1<=t<=D proves (1).

For arbitrary k, extend to an algebraic closure K and apply the
algebraically closed case to K tensor_k A. Dimension over the scalar
field stays t, and finite or infinite projective dimension is preserved
by scalar extension, as proved in [Claim 1](../CLAIMS.md). The resulting
bound for the extended algebra also bounds the original modules.
This use of scalar extension requires no separability assumption.

This argument proves existence of b(A,D), not an explicit formula
or an algorithm to recognize the stabilization index. In particular,
one equality U_r=U_(r+1) is not a certificate that every later equality
holds: an ascending sequence may have a plateau before another increase.

## 3. Consequence for the actual Auslander coresolution

Assume the full Auslander condition on A. Let P be an indecomposable
right projective, and let C_n(P) be its n-th cosyzygy in its actual
minimal injective coresolution, with C_0(P)=P.

Whenever C_n(P) is nonzero, one has

```text
pd_A C_n(P)=n.                                      (3)
```

Here is the short proof, also contained in the existing canonical
cosyzygy calculation. The short exact sequences

```text
0 -> C_(j-1)(P) -> I^(j-1)(P) -> C_j(P) -> 0
```

and the Auslander bounds give pd C_n(P)<=n by induction. The last
short exact sequence is nonsplit when C_n(P) is nonzero, because
C_(n-1)(P) is essential in its injective envelope. Its nonzero class
in Ext_A^1(C_n(P),C_(n-1)(P)) shifts through the preceding injectives
to a nonzero element of Ext_A^n(C_n(P),P). This proves (3).

If id_A P is infinite, C_n(P) is nonzero for every n. Given D,
equations (1) and (3) imply

```text
n > b(A,D)  implies  dim_k C_n(P)>D.
```

Thus

```text
id_A P=infinity  implies  dim_k C_n(P) -> infinity.   (4)
```

This is divergence, not merely unboundedness. It holds over any field.
It also gives the corresponding divergence for C_n(A) whenever the
regular resolution does not terminate. Equivalently, under the
Auslander condition, a bounded subsequence of the dimensions of
C_n(A) would force finite right self-injective dimension. The known
symmetry on this stratum would then give the conjecture's conclusion
on both sides.

Equation (4) is compatible with the stronger existing information:
the surviving C_n(P) are indecomposable and the number of surviving
primitive sequences is eventually constant. See
[homological-implications:127](../../homological-implications/CLAIMS.md#127-primitive-cosyzygies-and-their-canonical-top-ext-quotients)
and its [proof](../../homological-implications/notes/2026-09-10-160814-canonical-cosyzygies-and-the-top-regular-ext-quotient.md).
That record uses left modules; apply it to A^op for the conventions
here. A bounded number of indecomposable summands does not bound their
individual dimensions.

## 4. Why this does not remove infinite grade

The increasing opens U_r encode eventual *termination* of a projective
resolution. By contrast, for a fixed module size, the conditions

```text
V_n = {M : Ext_A^i(M,A)=0 for 0<=i<n}
```

give a decreasing sequence of open sets, by the same bar-complex
argument. Noetherianity does not assert stabilization of a decreasing
sequence of opens or emptiness of its intersection.

In the present Auslander setting, the existing exact-grade theorem
gives more information than that topological observation: the finite
simple grades have a finite maximum d, every finite module's grade is
the minimum grade of its composition factors, and consequently
V_(d+1) already equals the full regular-orthogonal class. But that
class can only be identified here with mod(A/AeA), where e is the
finite-grade support. Its being zero is the missing conclusion.
See [homological-implications:125](../../homological-implications/CLAIMS.md#125-exact-grade-and-the-finite-homological-core-under-the-auslander-condition).

Likewise the fixed finite set of occurring injectives gives a bound
on their projective dimensions, but no bound on their multiplicities
in late terms. The existing tilting modules T direct_sum C_n retain
a fixed injective part while the complements have projective dimension
n. The earlier corner and complement reductions do not impose an
upper bound on those complements' sizes.

The useful next input would therefore have to bound the actual
cosyzygies along an infinite subsequence, or eliminate the missing
simple support by another argument. Neither bound is supplied here.
This note does not prove AGC over F_2 or over any other field.

## Canonical implications

The ledger now states the all-field, primitive-by-primitive growth
conclusion and directs the dimension route toward an upper bound on
the actual modules. This replaces the qualitative finite-field-only
form of that route; the earlier counting proof and its explicit finite
count remain valid. No new catalog entry is needed for this standard
finiteness argument and its route-specific consequence.
