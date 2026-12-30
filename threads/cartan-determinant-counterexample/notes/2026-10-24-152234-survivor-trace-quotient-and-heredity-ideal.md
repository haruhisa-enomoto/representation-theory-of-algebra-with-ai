# The survivor trace quotient is an explicit positive-determinant algebra

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

The actual tilting source and survivor N are inputs from
[`2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md`](2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md) and
[`2026-10-24-152234-ordinary-survivor-after-projective-mutation.md`](2026-10-24-152234-ordinary-survivor-after-projective-mutation.md). The Hom profiles and
Schur scalar are constructing inputs of `/root/graded_realization` in
[`2026-10-24-152234-module-flag-adjunctions-after-source-mutation.md`](2026-10-24-152234-module-flag-adjunctions-after-source-mutation.md). The parent proposed the
non-additive operation of quotienting by the new projective trace.

## 1. The actual quotient and its multiplication

Put A=End_Lambda(T), S=H(S2), and N=RHom_Lambda(T,S), the ordinary
two-vertex module previously constructed. Define

```text
Gamma=End_A(A direct_sum N),
e=the idempotent of the N summand,
B=Gamma/Gamma e Gamma.
```

The degree-zero tilting equivalence identifies every Hom space and
composition between T and S with the corresponding ones between A
and N. This applies here because both images are ordinary modules.
In particular there is an actual algebra identification

```text
Gamma = End_Lambda(T direct_sum S).
```

No claim about arbitrary ordinary endomorphism algebras is needed.
Deleting the e row and column after quotienting gives

```text
B = A/I,
I=[N](A,A) = [S](T,T),                               (1)
```

where brackets denote the ideal of maps factoring through the named
module. Thus B is specified by the already constructed finite map
algebra A, with the additional relations setting every composition
T_i->S->T_j to zero. Composition modulo this ideal is its actual
multiplication.

Let n_i=dim Hom(T_i,S) and d_j=dim Hom(S,T_j). Since S is a
one-dimensional simple Lambda-module, the composition maps

```text
Hom(T_i,S) tensor_k Hom(S,T_j) -> Hom(T_i,T_j)         (2)
```

are injective. Indeed the first factor consists of linear functionals
on the S-isotypic top of T_i, and the second consists of independent
copies of S in the socle of T_j. Their tensor gives the corresponding
independent maps from that top to that socle. This also directly
proves injectivity when n_i=0 or 1, as in the present example.

Furthermore every composition S->T_i->S is zero. A nonzero one
would be an invertible scalar and make S a direct summand of T_i.
The retained T_i are projectives, whereas S is nonprojective; the
remaining summand C is indecomposable and distinct from S. Therefore

```text
I^2=0,       dim e_i I e_j=n_i d_j                   (3)
```

in source-row Hom convention. This is an actual square-zero ideal,
not a proposed matrix correction. In particular I lies in rad A,
so A/I remains basic with the same ten simple labels.

## 2. Dimension and determinant

The supplied profiles, in retained order P0,P1,P2,E1,...,E6,C, are

```text
n=e_(P2)+e_C,
d=(5,5,3,13,25,36,42,48,54,15).
```

Thus dim I=2*246=492 and

```text
dim B=6475-492=5983.                                 (4)
```

If H is the actual source-row Hom-Cartan matrix of A, (2) gives
the actual quotient Cartan matrix

```text
C(B)=H-n d.                                         (5)
```

The constructing flag calculation gives det H=-1 and d H^(-1)n=2.
Consequently

```text
det C(B)=det H * (1-d H^(-1)n)=+1.                   (6)
```

Equivalently this equals the already constructed determinant of
End_A(A direct_sum N). This equality is explained by the injective
factorization maps (2): quotienting the new projective trace is a
Schur complement by its diagonal entry one. Thus this concrete
quotient does not retain the negative determinant.

## 3. The new idempotent ideal is genuinely homological

The multiplication map

```text
Gamma e tensor_k e Gamma -> Gamma e Gamma             (7)
```

is an isomorphism. At old-old blocks this is precisely (2). At any
block involving e it is the obvious identity composition, since
e Gamma e=End(N)=k. It is surjective by the definition of the ideal.
Both sides of (7) are therefore projective on the appropriate
Gamma side: as a right module the tensor product is a direct sum
of e Gamma, and as a left module it is a direct sum of Gamma e.
The ideal Gamma e Gamma is a heredity ideal.

The ordinary quotient Gamma->B is a homological epimorphism. This
can be seen without assuming a recollement: use the length-one
projective bimodule-side resolution

```text
0 -> Gamma e tensor_k e Gamma -> Gamma -> B -> 0.
```

Tensoring on either side with B kills the first term, since Be=eB=0.
Hence B tensor_Gamma^L B=B. In particular derived inflation from
B is fully faithful.

There is also an exact singularity-category equivalence

```text
D_sg(Gamma) = D_sg(B).                              (8)
```

Here is the relevant argument. For a bounded complex X of finite
right Gamma-modules the displayed ideal resolution supplies a triangle

```text
(X e) tensor_k e Gamma -> X -> X tensor_Gamma^L B.
```

The first term is perfect. The last term is bounded because B has
left Gamma-projective dimension at most one. Conversely inflation
takes perfect B-complexes to perfect Gamma-complexes because B has
right Gamma-projective dimension at most one. The homological
epimorphism identity then makes these functors inverse after taking
the singularity quotients. This proves (8) and shows that this
particular perpendicular reduction cannot remove a singularity of
Gamma.

For finite-dimensional algebras, it also follows that Gamma has
finite global dimension exactly when B does. In the finite case,
if gldim B=d, the triangle gives gldim Gamma at most d+2.
Neither finiteness nor singularity of B is asserted here.

## 4. Why this does not transfer the old source singularity

The two quotient maps have different homological properties. For the
old-corner map A->B=A/I, equation (3) gives

```text
Tor_1^A(B,B)=I/I^2=I != 0.                           (9)
```

Thus A->B is not a homological epimorphism. One cannot identify its
ordinary quotient with a derived perpendicular reduction of A.
Equally, restriction from Gamma to the old corner A takes the
new projective e Gamma to N, which has infinite A-projective
dimension by its explicit second-kernel recurrence. It therefore
does not preserve perfect complexes.

These are the exact limits of the available singularity comparison.
Equation (8) relates B to the enlarged Gamma, not to the original
singular A. The present construction could change that original
singularity, but its actual determinant is +1. The negative target
is already lost before any global-dimension question is decided.

No further quotient or module adjunction is inferred from this result.
