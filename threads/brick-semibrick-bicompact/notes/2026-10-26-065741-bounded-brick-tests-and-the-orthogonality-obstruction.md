# Bounded brick tests for projective embeddings and their orthogonality obstruction

Date: 2026-10-26T06:57:41+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Let A be a nonzero basic finite-dimensional algebra over an algebraically
closed field. Use finite left modules. Let C be the saturated injective
presentation cone of Claim 36, namely

```text
C={g : g dot dimvec Q>=0 for all quotients Q of D_k A}.
```

There is a finite collection of bricks B_1,...,B_s, each a quotient of
D_k A and each of dimension at most dim A, such that

```text
C={g : g dot dimvec B_l>=0 for every l}.                   (1)
```

One brick can be chosen for each facet of C. No E-finiteness assumption
is needed for this assertion. Under E-finiteness, Claim 162 therefore
becomes a finite brick test: for tau-rigid M with pd_A M<=1 and any
projective P,

```text
P embeds in M
  <=> dim Hom_A(P,B_l)<=dim Hom_A(M,B_l) for every l.       (2)
```

These test bricks do not supply members of a semibrick containing a
faithful brick X. In fact Hom_A(X,B_l) is always nonzero, for every l.
Thus the finite test is useful numerical control, but its bricks cannot
be adjoined directly to X as Hom-orthogonal witnesses.

## 1. A brick on each facet

Let F be a facet of C and choose a rational point theta in its relative
interior. The cone has a finite description by realized quotient
dimension vectors of D_k A. Hence one of its defining quotients Q
has nonzero dimension vector along an inward normal to F. In particular,

```text
theta dot dimvec Q=0.
```

Every quotient of Q is a quotient of D_k A, so theta is nonnegative
on its dimension vector. Among the nonzero quotients of Q of theta-value
zero choose one, B, of smallest vector-space dimension. All its proper
nonzero quotients have strictly positive theta-value.

The module B is a brick. If a nonzero endomorphism f of B were not
invertible, both its image and its cokernel would be proper nonzero
quotients of B. Their theta-values would be positive, whereas their
sum is theta dot dimvec B=0. This is impossible. Thus every nonzero
endomorphism is invertible.

Since B is a quotient of D_k A, its dimension vector belongs to the
dual cone C^*. It has zero pairing with theta. The dual face selected
by a relative-interior point of the facet F is its one-dimensional
normal ray. Consequently dimvec B is a positive multiple of the
primitive inward facet normal. Repeating this construction for the
finitely many facets proves (1). The size bound is immediate from the
surjection D_k A -> B.

This argument is the elementary stable-quotient construction at theta;
it does not require a finiteness assertion about all stable objects.
The chosen bricks need not be pairwise Hom-orthogonal.

## 2. Applying the test to embeddings

For any quotient Q of D_k A and any M of projective dimension at most
one, Ext^1_A(M,Q)=0. Apply Hom_A(M,-) to
0 -> L -> D_k A -> Q -> 0, using injectivity of D_k A and
Ext^2_A(M,L)=0. Hence a projective resolution of M gives

```text
g(M) dot dimvec Q=dim Hom_A(M,Q).
```

Apply this to the B_l and use (1). Under E-finiteness, Claim 162 realizes
g(M)-[P] in C as an actual embedding P -> M, proving (2).

For a nonbasic algebra the same assertion transports through a Morita
equivalence, with dimvec B_l replaced by the coordinates
(dim Hom_A(P_i,B_l))_i. The transported basic injective cogenerator is
a direct summand of D_k A, so the test bricks are still quotients of
D_k A and still have vector-space dimension at most dim A.

## 3. Why the test bricks cannot enlarge a semibrick containing a faithful brick

For every faithful finite A-module X there is an epimorphism

```text
X^r -> D_k A                                               (3)
```

for some r. Indeed D_k X is faithful as a right module, so evaluation
on a vector-space basis embeds the right regular module A into a
finite direct sum of D_k X. Dualizing gives (3).

Compose (3) with the nonzero epimorphism D_k A -> B_l. At least one
component X -> B_l is nonzero. Therefore

```text
Hom_A(X,B_l)!=0            for every faithful X and every l. (4)
```

In particular no B_l can be added as a distinct member to a semibrick
already containing a faithful brick. This obstruction holds independently
of U, E-finiteness, and the number of simples. It is a failure of this
specific proposed use of the finite tests, not a counterexample to
finite-size uniqueness.

The tests (2) constrain multiplicities through finite-dimensional Hom
spaces. Their finiteness alone does not bound those dimensions as M
varies. A proof of the target still needs a restriction on the possible
faithful indecomposable modules, or a replacement construction that
preserves the required Hom-orthogonality using other modules.

## Canonical implications

Strengthen Claim 162 with the bounded brick form (2). Retain the
orthogonality obstruction in the active route so the finite testing
set is not mistaken for a supply of semibrick replacements. The full
finite-size uniqueness goal remains open. No module computation, data
output, source download or manuscript edit is used here.
