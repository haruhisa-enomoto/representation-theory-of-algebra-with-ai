# Three-degree separation obstructs every line realization; a shorter double survives

Date: 2026-10-07T10:15:09+09:00
Agent: /root
Status: proved/agent

The three-degree separation in the OpenAI selection formula forces the
higher terms of every right-projective representative to be a projective
generator. Thus changing the strict representative of that same functor
cannot repair its ordinary line simulator. A one-degree odd double still
realizes the exact selection depths, without needing a split truncation
triangle. Its ordinary realization remains the construction problem.

The source is the finitistic-dimension preprint at `openai/math` commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, Sections 2--6. We use
its directed three-vertex algebra B, with arrows 0->1->2 and quadratic
relations, and E_i=e_iB for the right projectives. All tensors over B
are derived unless termwise projectivity makes the ordinary tensor valid.

## A support lemma for right-projective complexes

Let P be a bounded complex of projective right B-modules supported in
[a,b]. Suppose the terms strictly above a omit at least one of E_0,E_1,E_2.
After forgetting any extra left action, P is homotopy equivalent to a
direct sum of complexes each supported in at most three consecutive
degrees.

To see this, replace P by its minimal complex C. Cancelling contractible
summands introduces no new projective types or degrees. Since
End(E_i)=k and Hom(E_i,E_j)=e_j B e_i is zero for j<i, every nonzero
component of a minimal differential goes from type i to type j>i.

There are only three cases to consider; fewer available higher types are
included in them.

- If higher terms use only types 1 and 2, take one block consisting of
  all of C^a, types 1 and 2 in degree a+1, and type 2 in degree a+2.
  Every remaining block is a two-term map from type 1 in degree n to
  type 2 in degree n+1, for n>=a+2.
- If higher terms use only types 0 and 1, take all of C^a together with
  type 1 in degree a+1 as the initial block. All remaining blocks are
  maps from type 0 in degree n to type 1 in degree n+1.
- If higher terms use only types 0 and 2, use all of C^a and type 2 in
  degree a+1 as the initial block. The remaining blocks are maps from
  type 0 in degree n to type 2 in degree n+1.

There are no differential components between these indicated blocks.
Isolated summands are allowed, and all blocks have support width at most
two. The decomposition is only asserted for right-module complexes; it
need not preserve a left B-action.

## The selection formula forces every higher projective type

For a finite-dimensional module Y over the source algebra, the associated
left B-module M(Y) has Y at every vertex. Consequently

```text
dim_k(E_i tensor_B M(Y)) = dim_k Y                  for every i.
```

Suppose a bounded B-bimodule complex P, termwise projective on the right,
has the source's selection formula

```text
P tensor_B M(Y) = M(H(Y)) direct_sum M(H(Y))[3]     for every Y.   (1)
```

The source supplies a nonzero Y_1 with H(Y_1)=0 and a Y_2 with
H(Y_2)!=0. Assume, for contradiction, that some right projective type
is missing from the terms P^n with n>a. Apply the support lemma to the
underlying right complex, writing its minimal form as a finite direct
sum of blocks C_t of support width at most two.

For each block write r_(t,n) for the total multiplicity of the right
projectives in degree n. Its tensor Euler characteristic is

```text
chi(C_t tensor_B M(Y)) = (sum_n (-1)^n r_(t,n)) dim_k Y.          (2)
```

The tensor with M(Y_1) is acyclic by (1), so every block is acyclic
after that tensor. Since Y_1!=0, (2) gives sum_n (-1)^n r_(t,n)=0
for every block.

For Y_2, the direct sum of the block tensors has cohomology only in
degrees -3 and 0. Each individual block tensor therefore has cohomology
only in those degrees. Its support has width at most two, so it can
meet at most one of them. Its Euler characteristic is zero by (2),
forcing that one possible cohomology group to vanish as well.
All block tensors are therefore acyclic, contrary to H(Y_2)!=0 in (1).

Thus, for every support interval [a,b], the sum of P^n over n>a
contains every E_i and is a right projective generator. This conclusion
uses only (1), and applies to every strict representative with that
formula, including a bimodule complex derived-equivalent to the source P.

The source has arbitrarily long terminating tensor orbits, so P is not
tensor nilpotent. The [higher-term evaluation obstruction](2026-10-07-095017-line-simulator-evaluation-cone.md)
now gives id(R_R)=infinity for every associated ordinary line simulator.
The original finite-projective-dimension argument still applies to any P
with (1), and makes id(_R R)=infinity as well.

This strengthens the [displayed-rectification exclusion](2026-10-07-100206-rectified-openai-simulator-has-two-infinite-sides.md):
changing the strict representative while retaining the three-degree
selection formula cannot supply the finite side.

## A one-degree odd double retains exact termination depths

Section 3 of the source's odd-double lemma also lifts U direct_sum U[1],
where U is the formal idempotent summand selecting eY. Use this shorter
double in its quotient diagram, clear denominators by the same finite
diagram lemma, and apply its rectification. This gives a bounded
right-projective bimodule complex P_1 and Phi=P_1 tensor_B - such that
Phi(M(Y)) has cohomology M(H(Y)) in degrees -1 and 0 only. In particular
there is a truncation triangle

```text
M(H(Y))[1] -> Phi(M(Y)) -> M(H(Y)) -> M(H(Y))[2].                 (3)
```

Its connecting map can lie in Ext_B^2 and need not vanish. Nevertheless,
for every j>=0,

```text
Phi^j(M(Y)) has cohomology in [-j,0],
H^0(Phi^j(M(Y))) = M(H^j(Y)),
Phi^j(M(Y))=0  iff  H^j(Y)=0.                                  (4)
```

These assertions follow together by induction. Apply Phi^(j-1) to (3).
The result is a triangle whose outer objects, before the final connecting
shift, are Z[1] and Z, where Z=Phi^(j-1)(M(H(Y))). By induction Z
has cohomology in [-(j-1),0]; the middle object has cohomology in [-j,0]
and its degree-zero cohomology is H^0(Z)=M(H^j(Y)). If H^j(Y)=0,
induction also gives Z=0, so the middle object is zero. The converse
follows from its degree-zero cohomology. The case j=0 is immediate.

For Y=Y_m, (4) gives precisely m nonzero orbit terms before termination.
After the support shift and ordinary line simulation, the same bar
argument as in the source therefore supplies arbitrarily large finite
left projective dimensions. No binomial direct-sum decomposition is
needed for this conclusion.

The specific rectification used to construct P_1 still has two infinite
regular dimensions: the preceding rectification proof uses only the
repeated terms, a terminating M(Y_1) nonzero at vertex 2, and
nonnilpotence of Q. All three properties hold for P_1 by (4).
However the support-width argument above does not exclude a different
strict representative of P_1, since its two cohomology degrees are now
adjacent. Finding a representative satisfying both the higher-term
extinction and the actual initial evaluation is still open.

## Canonical implications

The unchanged three-degree selection formula is excluded for every
ordinary line realization over this B. The shorter double retains the
termination mechanism and identifies a concrete modification to study;
its finite regular injective dimension has not been established. The
Gorenstein-symmetry refutation goal remains active and unresolved.
