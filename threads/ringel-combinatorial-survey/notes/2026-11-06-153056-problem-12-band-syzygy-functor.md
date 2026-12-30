# Exact Kronecker functors realizing syzygies of winding bands

Date: 2026-11-06T15:30:56+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. This constructs an exact functor realizing all first
syzygies of a winding-band family. In the selfinjective situation specified
below it is faithful on the whole Kronecker module category. Control of
morphisms remains unproved; this does not resolve Problem 12.

## 1. Statement

Use the hypotheses and right-module conventions of
[the syzygy-annihilator theorem](2026-11-06-151523-problem-12-band-syzygy-annihilators.md).
Thus A=kQ/I is a finite-dimensional basic bound-quiver algebra, and
M_n(λ) is the push-down of a cyclic winding with identities on all
arrows except one block J_n(λ), for every n≥1 and λ∈k×. All these
representations are assumed to satisfy I. No monomial, tame, or
selfinjective assumption on A is needed initially.

**Theorem.** There are fixed finite-dimensional right A-modules C,D and
a k-linear exact functor H:mod K(2)→mod A, with natural exact sequences

```text
0 → W⊗_k C → H(V,W;α,β) → V⊗_k D → 0,
```

such that

```text
H(kⁿ,kⁿ;I_n,J_n(λ)) ≅ Ω_A M_n(λ)       (λ≠0, n≥1).
```

The functor is faithful on the whole Kronecker category if C and D are
both nonzero. Its restriction to L is faithful whenever C⊕D≠0.

In particular, suppose k is algebraically closed, A is selfinjective,
and the M_1(λ) are pairwise nonisomorphic indecomposable nonprojective
modules as λ varies in an infinite subset of k×. Then C and D are both
nonzero, so H is faithful on mod K(2). If, further, a chosen family
M_n(λ) and its syzygies are whole homogeneous tubes with quasi-length n,
the latter tube lies in the essential image of H|L.

No assertion of control or preservation of indecomposability outside
these specified regular families is part of the theorem.

## 2. Fixed and varying kernel coordinates

The preceding note constructs a fixed projective module

```text
P = ⊕_{p a peak of the winding} e_{w(p)}A
```

and projective covers kⁿ⊗P→M_n(λ). In a fixed path basis E of P,
each basis vector either maps to zero or maps by I_n or J_n(λ) into
one specified winding position s. Write E_0 for the zero-image basis
vectors and E_{s,0}, E_{s,1} for the two sorts at s. These sets are
independent of λ,n, and E_{s,0}∪E_{s,1} is nonempty for every s.

For each nonempty E_{s,i}, choose a reference x_{s,i}. Let C be the
following vector subspace of P:

* include every x∈E_0;
* for every nonempty E_{s,i}, include all differences x−x_{s,i},
  where x∈E_{s,i}\{x_{s,i}}.

Let T be the set of positions s where both E_{s,0} and E_{s,1} are
nonempty. Let D initially be the vector space with basis d_s, s∈T.
Modulo C, the remaining basis of P consists of one reference at each
unmixed position and two references x_{s,0},x_{s,1} at each s∈T.

Introduce an indeterminate z. The same winding with z on the marked
arrow defines an A⊗k(z)-module. To justify this from the hypotheses,
the matrix of a Q-path on the winding has degree at most one in z:
each lift passes the marked arrow at most once. Hence each relation
has matrix entries of degree at most one. Substituting J_2(1) gives
zero by hypothesis, and independence of I_2,J_2(1) forces both
coefficients to vanish. This argument works over a finite field too.

The kernel K_z of the resulting projective cover is

```text
K_z = (C⊗k(z)) ⊕ ⊕_{s∈T} k(z)(x_{s,1}−z x_{s,0}).
```

The displayed sum is a vector-space decomposition. Comparing reference
coordinates shows K_z∩P=C. Since K_z is an A⊗k(z)-submodule, C is
an A-submodule of P.

## 3. The induced action has degree one

For r∈A, stability of K_z gives expressions

```text
(x_{s,1}−z x_{s,0})r
  = c_s(r,z) + Σ_{t∈T} h_{st}(r,z)(x_{t,1}−z x_{t,0}).
```

Compare coordinates in the fixed decomposition of P into C and the
reference vectors. The coefficient of x_{t,1} on the left is a
polynomial of degree at most one in z, so h_{st}(r,z) has that form.
The coefficient of x_{t,0} on the right is −z h_{st}(r,z), whereas
the left still has degree at most one. Thus the linear term of h_{st}
is zero. The coefficients of references at unmixed positions vanish.
Consequently there are scalars a_{st}(r) and elements c_{s,0}(r),
c_{s,1}(r)∈C such that

```text
x_{s,i}r = Σ_{t∈T} a_{st}(r)x_{t,i} + c_{s,i}(r),       i=0,1.
```

In particular, d_s r=Σ_t a_{st}(r)d_t defines an A-module structure
on D. Associativity in P gives, for i=0,1,

```text
c_{s,i}(rr') = c_{s,i}(r)r' + Σ_t a_{st}(r)c_{t,i}(r').
```

The identity acts identically on C,D and satisfies c_{s,i}(1)=0.
These are exactly the identities needed for the extension construction
below. They follow from action on the fixed module P, not from an
assumption that a chosen basis of A is multiplicative.

## 4. The functor and its regular fibers

For X=(V,W;α,β), let H(X) have underlying vector space

```text
(W⊗C) ⊕ (V⊗D).
```

Give W⊗C its usual A-action, and define the action on the second
summand by

```text
(v⊗d_s)r = Σ_t a_{st}(r)(v⊗d_t)
             + (vα)⊗c_{s,1}(r) − (vβ)⊗c_{s,0}(r).
```

The identities in section 3 prove that this is a unital associative
A-action. A Kronecker map (f_V,f_W) acts by f_W⊗1_C and f_V⊗1_D
on the two summands. Its commutation with α,β proves A-linearity.
This defines a k-linear functor. It is exact because the two underlying
vector-space functors V and W are exact. The subspace W⊗C is an
A-submodule, giving the claimed natural exact sequence.

For α=I_n and β=J=J_n(λ), define a map H(X)→kⁿ⊗P by

```text
v⊗c   ↦ v⊗c,
v⊗d_s ↦ v⊗x_{s,1} − (vJ)⊗x_{s,0}.
```

The action formula proves A-linearity. The kernel-coordinate description
in section 2, or directly the generators in the preceding note, proves
that this is an isomorphism onto the kernel of the minimal projective
cover of M_n(λ). The direct sum is preserved as a vector-space sum
because every d_s has its own x_{s,1} coordinate.

If C,D are nonzero, H(f)=0 forces f_V=f_W=0. On L, either one of
these equalities already forces the other: joint injectivity of the
target's arrow maps applies when f_W=0, and joint surjectivity of the
source's arrow maps applies when f_V=0. This proves faithfulness as stated.

Finally, in the selfinjective situation, syzygy is an equivalence of
stable categories, and a minimal syzygy has no projective direct
summand. Distinct indecomposable nonprojective M_1(λ) therefore have
distinct syzygies. If C=0 or D=0, the displayed construction makes
H(k,k;1,λ) independent of λ as an A-module. This contradiction proves
that both C,D are nonzero under the theorem's additional hypotheses.

Applying the construction over Aᵒᵖ and taking k-duals gives the analogous
exact realization of cokernels of minimal injective envelopes. To make
the resulting functor covariant, precompose with Kronecker duality and
interchange its two vertices. On the regular fibers this replaces
(I,J_n(λ)) by (I,J_n(λ)ᵗ), which is isomorphic to the same regular
module. The same faithfulness argument applies.

## 5. Natural projective covers on L

There is more structure in the selfinjective case. For X∈L define
j_X:H(X)→W⊗P by

```text
j_X(w⊗c)   = w⊗c,
j_X(v⊗d_s) = (vα)⊗x_{s,1} − (vβ)⊗x_{s,0}.
```

The formulas in section 3 prove A-linearity and naturality. The
reference coordinates show injectivity: a vector in its kernel has
vα=vβ=0 in each D-coordinate, and joint injectivity gives v=0;
the remaining C-coordinate is then zero. Thus on L there is a natural
exact sequence

```text
0 → H(X) → W⊗P → T(X) → 0.
```

Both H and W⊗P are exact, so T is exact by the diagram lemma applied
to any conflation in L. Its regular fibers are T(R_{λ,n})≅M_n(λ).

Moreover, j_X(H(X))⊂W⊗rad P. To see this, include the trivial path
at each peak in the chosen path basis of its projective summand. Such
a path maps to its own peak position. No other lifted directed path
can end at that position, since it is a source of S. Its set E_s is
therefore an unmixed singleton. All vectors used for C and all mixed
references x_{s,i} are classes of positive-length paths. The formula
for j_X proves the assertion.

Hence W⊗P→T(X) is a minimal projective cover for every X∈L, not
only on the regular fibers. These covers form an exact functor. In
particular, top T(X)=W⊗top P, so T is faithful on L: T(f)=0 forces
f_W=0, and joint injectivity in the target then forces f_V=0.

Under the selfinjective hypotheses of the theorem, soc P⊂C. Indeed,
the component of a projective cover P→M_1(λ) on an indecomposable
projective summand must kill that summand's socle. Otherwise its
essential simple socle makes this component injective; selfinjectivity
then splits it, giving M_1(λ) a projective summand. This is impossible
for the infinitely many specified nonprojective indecomposable fibers.
Consequently the cover kills soc P at infinitely many λ, hence also
over k(z). Intersecting its generic kernel with P gives soc P⊂C.

In this selfinjective case j_X contains soc(W⊗P) in its image. Since A is
selfinjective, W⊗P is injective and j_X is an essential extension.
It is therefore a minimal injective envelope, naturally in X∈L.

This supplies a concrete route for the unresolved control step:
establish control for the modified winding realization T, with a
control class containing the projectives. The earlier
[syzygy transport argument](2026-11-06-121703-problem-12-syzygy-transport.md)
can then be applied to this natural sequence to recover control for H.
No such control class for T is asserted here. Its agreement with the
original band construction on regular fibers does not identify its
behavior on preprojective or preinjective objects.

## Canonical implications

Strengthen claim 12 by adding this exact realization. For selfinjective
targets and the specified winding-band tubes, finding an exact faithful
functor containing their syzygies is no longer the missing step. The
unresolved step is a control class and the required direct-sum
decomposition of every Hom space on L. Exactness, faithfulness, and
the regular-fiber identification do not supply that decomposition.
