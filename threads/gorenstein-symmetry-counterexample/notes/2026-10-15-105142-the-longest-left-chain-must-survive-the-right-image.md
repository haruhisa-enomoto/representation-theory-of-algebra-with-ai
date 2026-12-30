# The longest left chain must survive the right image

Date: 2026-10-15T10:51:42+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

## 1. A sharper condition on the finite LEFT side

Retain the regular-core data and conventions in
[the source-syzygy note](2026-10-15-104333-polynomial-right-actions-expose-a-regular-source-syzygy.md).
Thus J,N are commuting nilpotent operators on V, b sends the extra
left generator p to 0!=v_0 in ker J intersect ker N, and right a_1
acts by lambda+N on V,W and sends p to lambda p+w(beta).
The paired path is a_1b; right a_0 is invertible. Every primitive lift
xa_1=w(alpha) is allowed. Put e equal to the nilpotency index of J,
with e=1 when J=0.

**Theorem.** If N!=0 and

    J^(e-1) beta belongs to NV,                         (1)

then the infinite-pd module T_lambda=Omega_A R_lambda from the preceding
note splits from Omega_A^2 D(Ae_1). Consequently BOTH regular injective
dimensions of A are infinite. If N=0, both infinities already follow
from the largest-block theorem or the coupled projective-column case.
Therefore a finite LEFT regular side in this family requires

    N!=0 and J^(e-1) beta not in NV.                    (2)

Equivalently, beta must generate a longest J-chain that retains its
full length after passing to V/NV. These conclusions hold over every
field, in every dimension and for every compatible primitive lift.

This strengthens the polynomial-action theorem. In particular it
closes J=N^r!=0 for every r, not just the cases where N is a polynomial
in J. The earlier J=N^2,N=J_3(0) dimension36 family is now uniformly
excluded, with arbitrary alpha,beta,lambda.

## 2. The section problem is an elementary trace-dual problem

For N!=0, Section 4 of the preceding note supplies an actual source
section whenever C,D in End_k(V) and 0!=f in V^* satisfy

    tr C=0, NC-[J,D]=beta tensor f.                    (3)

Taking traces gives tr(NC)=f(beta), so this is exactly its full
section criterion. Define

    Z={Z in End_k(V): ZJ=JZ and ZN=0},
    U=span{Z beta : Z in Z} subset V.                 (4)

We claim that (3) has a solution with f!=0 precisely when U!=V.
Consider the linear map

    (C,D) |-> (NC-[J,D], tr C)

into End(V) direct_sum k. Use the nondegenerate trace pairing on End(V).
A functional (Z,s) annihilates this map exactly when

    ZN+s 1=0, [J,Z]=0.

Since N is singular, ZN cannot be a nonzero scalar identity. Thus s=0,
and the annihilator is exactly the space Z in (4). The target
(beta tensor f,0) belongs to the image if and only if

    f(Z beta)=0 for every Z in Z.

A nonzero such f exists exactly when U is proper. This uses only
finite-dimensional linear algebra. The trace pairing remains
nondegenerate in every characteristic; no division by dim V is used.

In particular, if a finite LEFT side exists, evaluation on beta must
be surjective:

    Hom_(k[J])(V/NV,V) -> V, Z |-> Z(beta mod NV).      (5)

Here a map from V/NV is identified with the corresponding endomorphism
of V killing NV. The image of this linear evaluation map is U.

## 3. Evaluation detects the longest J-chain

Let Q=V/NV, a k[J]-module since J and N commute. Its nilpotency index
is at most e. We prove

    U=V iff J^(e-1)(beta mod NV)!=0 in Q.              (6)

Suppose U=V. Choose a largest Jordan summand k[t]/(t^e) of V, with
t acting by J, and project V onto it. If every homomorphism Q->V sent
beta into the radical of this summand, their evaluations could not
span V. Hence some composite

    q:Q -> k[t]/(t^e)

sends beta mod NV to a unit. Its (e-1)-st t-multiple is nonzero, proving
the forward implication of (6).

Conversely, if J^(e-1)(beta mod NV)!=0, the Jordan decomposition of Q
has a size-e summand on whose top beta has a nonzero coordinate.
Projecting onto that summand and multiplying by an invertible
polynomial gives a k[t]-linear q with q(beta mod NV)=1. For any v in V,
the homomorphism k[t]/(t^e)->V sending 1 to v is well-defined. Its
composite with q sends beta to v. Thus evaluation is onto, proving (6).
Nilpotent Jordan decomposition is available over every field.

Combining (3)--(6) with the preceding actual section proves the theorem.
Claim131 supplies the opposite regular infinity. This is a necessary
finite-side condition, not an assertion that (2) constructs a finite side.

## 4. Consequences and a genuinely remaining coefficient

The condition is unchanged by replacing beta by beta+N gamma, since
J commutes with N. It therefore respects the allowed p-coordinate
change used to normalize the top correction.

If beta belongs to NV, (1) is immediate. If N is a nonzero polynomial
in J, write N=J^r U(J), where 1<=r<e and U(J) is invertible. Then
NV=J^r V contains J^(e-1)V, so (1) holds for every beta. If J!=0 and
JV is contained in NV, (1) again holds for every beta, because e>=2.
This includes every nonzero polynomial J in N, and hence all nonzero
powers of a single right Jordan block.

A coefficient passing both the new condition and the largest-N-block
condition is the following three-dimensional V:

    basis v_0,u,z;
    Nz=v_0, Nv_0=Nu=0;
    Jz=u, Jv_0=Ju=0;
    beta=z, reverse frame v_0.

The operators commute, J beta=u is not in NV=k v_0, and N has a unique
largest block whose last image is exactly k v_0. Neither operator is
a polynomial in the other. Evaluation (5) is onto: a J-linear map
killing v_0 may send z to any vector and then sends u to J of that
vector. Its ordinary algebra has dimension36 and its RIGHT regular
dimension is infinite by claim131. The LEFT side is not decided by
the two current structural criteria.

Eight disposable GF(5) points, lambda=0,1 and alpha=0 or a basis vector,
all displayed T_lambda as a summand of a third I_1 kernel. These are
exploratory observations, not a uniform exclusion or a durable
computational certificate. They suggest studying a later source return
before treating this coefficient as a finite-side candidate.

The J=0,N=J_2(0) family with beta outside NV also continues to pass
the two structural criteria. Its observed third-kernel returns remain
outside the theorem. No finite regular side or counterexample is obtained.

Scratch: 2026-10-15-single-jordan-returns/nonpolynomial_sources.py and
fork36.py. The all-field conclusions above have the stated mathematical
proofs; they do not depend on the scratch computations. No data/ file
was produced.

## Canonical implications

Strengthen the source-syzygy claim to (1) and retain (2) as the finite-
side boundary. Close the power-core families, including the former
dimension36 proposal, in every field and lift. Keep the J=0 cyclic
case and the displayed independent-operator coefficient unresolved
on the LEFT side. Preserve their observed later returns as scratch
diagnostics rather than unrestricted infinity claims.
