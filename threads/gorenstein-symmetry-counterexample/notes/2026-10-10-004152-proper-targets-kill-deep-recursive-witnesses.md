# Every finite-Hom target kills sufficiently deep recursive witnesses

Date: 2026-10-10T00:41:52+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

## Statement

Use the graded reset source P of claim25. Let E be any unital dg
coefficient algebra, including the finite phantom model of claim29.
Put P_E=P tensor E and W_n=(Pe)⟨n⟩ tensor E. Write
V_n=P_E⟨n⟩. The internal shift ⟨n⟩ remains distinct from suspension.

Let U be any additive k-linear functor from the graded perfect source
into a k-linear category, and assume only that End(U(V_0)) is finite
dimensional. Then

```text
4^n > dim_k End(U(V_0))  =>  U(V_n)=0,
U(W_j)=0 for all sufficiently large j≥0.
```

In particular this holds for an exact enhanced functor into the perfect
category of any proper dg algebra, or into Db(mod B) for any ordinary
finite-dimensional algebra B. Smoothness, nonzero Euler classes and
Hochschild homology play no role in the obstruction.

If U intertwines the reset T with an additive endofunctor Q on its
target, namely UT≅QU on the relevant objects, then U(W_j)=0 for
every j≥0. It cannot retain even one of the reset witnesses.

## Proof from the actual split recursion

The source provides the degree-zero split decomposition

```text
P = Pe direct_sum P⟨1⟩².
```

Its maps are the idempotent e and the two pairs x_i,y_i. Their relations
y_i x_j=δ_ij and 1=e+x_1y_1+x_2y_2 prove the direct-sum identity.
Tensoring these maps with E and shifting gives actual isomorphisms

```text
V_n = W_n direct_sum V_(n+1)².
```

No equality merely of Euler classes is being used. Iterating yields

```text
V_0 = (direct_sum_(0≤j<n) W_j^(2^j)) direct_sum V_n^(2^n).
```

Apply U. If X=U(V_n) is nonzero, then its identity map is nonzero,
so End(X) has dimension at least one. The summand X^(2^n) supplies
an injective corner algebra

```text
M_(2^n)(End(X)) -> End(U(V_0)).
```

Explicitly, include this direct summand, apply a matrix endomorphism,
and project back; the resulting map is injective since the projection
and inclusion split. Hence

```text
dim End(U(V_0)) ≥ 4^n dim End(X) ≥ 4^n.
```

This proves the stated bound. Choose N with4^N greater than that finite
dimension. Then U(V_N)=0. Each W_j for j≥N is a direct summand of a
finite direct sum of copies of V_N by the same recursion, so U(W_j)=0.
Equivalently one can induct from U(V_N)=U(W_N)⊕U(V_(N+1))²=0.

Finally T(W_(j+1))=W_j. Fix j≥0 and take n≥max(N,j). If UT≅QU,
then

```text
U(W_j) ≅ U(T^(n-j)W_n) ≅ Q^(n-j)U(W_n)=0.
```

This proves the reset-compatible assertion. The argument needs only
additivity, the split recursion and finite-dimensional End(U(V_0));
no independent check of the inherited source construction is performed.

## Scope for the finite encoder

The source decompositions and compact adjunction are established in
[the graded reset note](2026-10-09-230958-graded-reset-has-a-compact-right-adjoint.md).
Their phantom extension is in
[the coefficient construction](2026-10-09-233740-phantom-coefficients-and-finite-euler-invisible-encoding.md).
The bound applies after tensoring with that phantom even though all the
relevant Euler classes vanish. The positive integer used here is an
endomorphism-space dimension, not an Euler characteristic.

The ordinary150-dimensional encoder L goes in the opposite direction,
from a proper category into the source. This theorem does not invalidate
that construction. It says that a return U defined on the entire source
cannot send all the witnesses back nontrivially; if it intertwines the
reset, it sends all of them to zero. Therefore a finite lift must be
constructed on the encoder's domain with its own kernel and defect maps,
without relying on such a source-to-proper return or section.

This is distinct from the earlier finite-diagram obstruction. That result
bounds the witness support of finite-endomorphism objects inside the
source; the present result bounds images under arbitrary outgoing additive
functors and includes dg phantom coefficients.

## Canonical implications

Claim28 now records both directions of the proper-realization boundary.
The finite encoder and the search for a kernel acting directly on its
ordinary domain remain open. This does not prove GSC or supply a refutation.
