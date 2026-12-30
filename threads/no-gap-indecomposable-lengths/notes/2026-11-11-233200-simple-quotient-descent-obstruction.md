# Arbitrarily large faithful bricks can lack indecomposable quotients of length one less

Date: 2026-11-11T23:32:00+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## The obstruction

Over any field k let A be the path algebra of the four-armed star, oriented
from the central vertex 0 to each leaf 1,2,3,4. For every n≥1 there is a
faithful indecomposable M_n with End_A(M_n)=k, dimension vector

    (2n+1,n,n,n,n),

and length 6n+1, such that M_n/L is decomposable for every simple submodule
L of M_n. In particular there is no indecomposable quotient of length 6n.

A is distributive and minimal representation-infinite. Thus the obstruction
already lies in the exact class left after the elementary reductions of the
independent-proof campaign. It persists at arbitrarily large lengths and
does not arise from nonfaithfulness or a nontrivial radical in End(M_n).

This refutes the proposed universal operation “enlarge the subspace by one
dimension and retain a local stabilizer” in the
[socle-ideal realization](2026-11-11-230925-socle-ideal-subspace-realization.md).
It does not refute the realization, no-gap, or a method allowed to replace
the module or to use submodules as well as quotients.

## 1. Construction by elementary reflection functors

Use ordinary kernel reflection at a sink. For an indecomposable other than
the simple at that sink, the sum of incoming maps is onto: a complement
of its image would split off a sink simple. Replacing the sink space by
the kernel and reversing the incident arrows is inverse to cokernel
reflection at the resulting source. These equivalences preserve
endomorphism rings and indecomposability. The needed argument is the same
elementary BGP construction recalled in the
[affine E₇ note](2026-11-11-230104-independent-affine-e7-bridge-no-gap.md),
Section 3.

Start with M_0=S_0. Reflect successively at leaves 1,2,3,4 and then at the
center. This returns to the original orientation. If the starting vector
is (2n+1,n,n,n,n), each reflected leaf has dimension n+1, and reflection
at the center gives

    4(n+1)−(2n+1)=2n+3.

At no step is the representation the simple at the current sink, including
the first cycle starting at S_0. The process therefore constructs M_(n+1)
from M_n, and all resulting endomorphism rings are k.

For n≥1 every vertex space is nonzero. Each arrow map is onto, since its
target is a sink and M_n is not its simple. Hence every arrow acts nontrivially.
Every primitive corner of A has dimension at most one, so a nonzero ideal
contains a vertex idempotent or an arrow. Neither can annihilate M_n.
Thus M_n is faithful.

## 2. No quotient by a simple submodule can be indecomposable

The common kernel of the four outgoing maps at the center is zero: any
nonzero such kernel would split off S_0. Therefore soc M_n is supported
entirely at the leaves. Quotienting by a simple at leaf j gives dimension
vector β with center c=2n+1, leaf j of dimension n−1, and the other three
leaves of dimension n.

We prove directly that no indecomposable has this vector. Put

    L=l₁+l₂+l₃+l₄,
    q(c,l₁,l₂,l₃,l₄)=c²+Σ l_i²−cL.

Each elementary reflection replaces one coordinate by the sum of its
neighbors minus that coordinate and preserves q by expansion. For β,
q(β)=3. A simple vector has q=1.

Suppose an indecomposable X of vector β existed. Apply source reflections
at the center and then at the four leaves, and repeat this cycle. At every
intermediate step q remains 3, so the representation cannot be the simple
at the next source. Consequently all reflections preserve a nonzero
indecomposable and give nonnegative dimension vectors indefinitely.

A full cycle changes the vector according to

    c'=L−c,       l_i'=c'−l_i,       L'=3L−4c.

It preserves Δ=L−2c, while total dimension changes by 3Δ. Initially
Δ=(4n−1)−2(2n+1)=−3. Thus each full cycle decreases total dimension by
nine. Starting from total dimension 6n, this is impossible indefinitely.
This contradiction proves the assertion, without using a classification
of affine roots or indecomposables.

## 3. Scope of the algebra and the missing length

The modules M_n have distinct lengths, so A is representation-infinite.
Any nonzero ideal contains an arrow or a vertex idempotent. A vertex ideal
also contains an incident arrow. Killing an arrow gives a three-armed
Dynkin D₄ quiver and an isolated vertex. This quotient is
representation-finite by the classical Dynkin reflection theorem, and
so are its quotients. Hence every proper quotient of A is finite type.
Its ideal lattice is distributive because each primitive corner is at most
one-dimensional and ideals are identified with their corner components.

The only external finite-type fact in this minimality assertion is the
Dynkin D₄ case of Gabriel's theorem, available from classical BGP reflection
functors. It does not use Bongartz's minimal-infinite or ray-cover results.
The actual obstruction in Section 2 does not even require that finite-type
fact.

For clarity, the length 6n itself is easily realized by a different module.
Take central space k^n⊕k^n, each leaf space k^n, and maps

    p,   q,   p+q,   p+J_n q,

where p,q are the projections and J_n is a single nilpotent Jordan block.
The first three maps force an endomorphism to act by the same matrix T on
both central summands and on the corresponding leaves. The fourth forces
T J_n=J_n T. The endomorphism ring is k[J_n], which is local. This is an
indecomposable of dimension (2n,n,n,n,n), hence length 6n.

It cannot be a quotient of M_n by Section 2. No-gap is an existence
statement; replacing the module is essential for this particular
one-sided method.

## 4. Consequence for the subspace attack

Every nonzero radical socle ideal of this star algebra is an arrow line
I=kα_j. Its action on M_n has image the entire n-dimensional leaf j.
For its canonical pair (Q,U) from Claim 33, every one-dimensional
enlargement U⊂U' corresponds to quotienting M_n by a simple contained
in IM_n. Section 2 says that every resulting stabilizer is nonlocal.
This holds for all four choices of I and every n≥1.

The exact two-step B-module presentation of the functor F in Claim 33
does not force a local stabilizer to have a neighboring local stabilizer.
Nor does faithfulness, large length, or the brick condition repair the
assertion. The campaign must seek existence at the target length while
allowing different quotient data Q, or combine constructions that use
submodules and quotients. Requiring one-step shortening of every module
would be a stronger objective than numerical no-gap and is not the
authorized completion condition.

## Canonical implications

Retain Claim 33 unchanged. Record the failure of universal simple-socle
quotient descent at its precise scope and continue the general campaign
with existential constructions. This is a route obstruction, not a
resolution of the no-gap goal. There was no computation or data output.
