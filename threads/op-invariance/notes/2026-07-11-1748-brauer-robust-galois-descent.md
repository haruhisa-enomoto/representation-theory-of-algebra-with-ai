Date: 2026-07-11 17:48 JST
Agent: codex
Type: proof

# Galois orbit descent is insensitive to Schur index

## Outcome

The finite-field descent theorem extends across the Brauer obstruction in the
form relevant to OP.  Let `K/k` be a finite Galois extension, let `B` be a
finite-dimensional representation-finite `K`-algebra with semilinear Galois
action, and put `A=B^G`.  Assume every indecomposable `B`-module is absolutely
indecomposable:

```text
End_B(X)/rad End_B(X) = K.                              (0.1)
```

Then scalar extension induces a rank-preserving bijection

```text
ind A  <->  G\ind B,                                    (0.2)
```

and exact lattice identifications

```text
L_Q(A) = L_Q(B)^G,       L_S(A) = L_S(B)^G.             (0.3)
```

Here rank downstairs is the number of selected indecomposables and rank
upstairs is the number of selected Galois orbits.

The new point is that no vanishing of a Brauer class is required.  If `M` is
the indecomposable corresponding to an orbit `O`, then

```text
K tensor_k M = (direct sum_(X in O) X)^m                 (0.4)
```

for a positive Schur index `m`.  A nontrivial crossed-product division algebra
can make `m>1`, but `add` ignores multiplicity.  Thus the quotient/submodule
closure systems and their orbit rank are unchanged.

This closes the proposed real/quaternionic counterexample loophole.  It does
not prove equivariant OP: the remaining issue is still equality between the
two **invariant** closed-set profiles for the given Galois action.

## 1. Statement

### Theorem 1 (Schur-index-robust orbit descent)

Let `K/k` be a finite Galois extension with group `G`.  Let `B` be a
finite-dimensional `K`-algebra with a semilinear `G`-action, and let
`A=B^G`, so canonical Galois descent gives

```text
K tensor_k A isomorphic to B.                           (1.1)
```

Assume:

1. `B` is representation-finite;
2. every `X in ind B` satisfies (0.1).

Then:

1. For every `M in ind A`, its scalar extension has the form (0.4) for one
   G-orbit `O` and one integer `m>=1`.
2. Every G-orbit `O subset ind B` occurs for a unique `M in ind A`.
3. The correspondence is an inclusion-preserving bijection between additive
   subcategories of `mod A` and G-stable additive subcategories of `mod B`.
4. Under that bijection, quotient closure and submodule closure are preserved
   in both directions, giving (0.3).

No assumption that `k` or `K` is finite, algebraically closed, or of
characteristic prime to `|G|` is used.

## 2. One orbit gives one downstairs indecomposable

Fix `X in ind B`, let `O=G X`, and let `H` be its stabilizer.  Restrict `X`
from `B` to `A` and call the resulting module `R`.  The standard Galois
tensor decomposition gives

```text
K tensor_k R isomorphic to direct sum_(g in G) (g X)
              isomorphic to (direct sum_(Y in O) Y)^|H|.    (2.1)
```

Let `E=End_A(R)`.  Hom base change identifies

```text
K tensor_k E isomorphic to End_B(K tensor_k R).         (2.2)
```

Modulo the radical, (0.1) and (2.1) give

```text
End_B(K tensor R)/rad
  isomorphic to product_(Y in O) M_|H|(K).              (2.3)
```

The Galois action is transitive on the simple factors in (2.3).  Therefore
`E/rad E` has only one simple Artinian factor.  Indeed, two factors downstairs
would give two nonzero G-stable central idempotent sums after scalar
extension, contradicting transitivity in (2.3).  Hence

```text
E/rad E isomorphic to M_r(D)                            (2.4)
```

for one finite-dimensional division algebra `D` over `k` and some `r>=1`.

Primitive idempotents lift modulo the radical.  Consequently the
Krull--Schmidt decomposition of `R` has only one isomorphism class:

```text
R isomorphic to M_O^r                                  (2.5)
```

for an indecomposable `A`-module `M_O`.  Comparing (2.1) and (2.5) yields

```text
K tensor M_O isomorphic to (direct sum_(Y in O)Y)^m    (2.6)
```

with `m=|H|/r`.  Equivalently, the semisimple algebra obtained from (2.4)
over a splitting field is the stabilizer crossed product; its one simple
module has Schur index `m`.  A nonzero Brauer class changes `m`, not the
number of simple blocks.

This constructs at least one downstairs indecomposable for every orbit.

## 3. There cannot be two indecomposables over one orbit

Let `M in ind A`.  Since `End_A(M)` is local, its semisimple quotient

```text
D_M=End_A(M)/rad                                      (3.1)
```

is a division algebra.  Write the Krull--Schmidt decomposition

```text
K tensor M = direct sum_i X_i^(m_i).                  (3.2)
```

The simple factors of the scalar-extended endomorphism algebra are

```text
product_i M_(m_i)(K),                                 (3.3)
```

using (0.1).  The Galois group permutes these factors.  They form a single
orbit: a proper G-stable union would descend to a nontrivial central
idempotent of the division algebra (3.1).  The multiplicities are constant
on the orbit.  Thus every indecomposable has the form asserted in Theorem
1(1).

Now fix an orbit `O`.  All modules whose scalar extensions lie in `add O`
belong to the descent block generated by the restriction module `R` in
Section 2.  That block is `add M_O` by (2.4)--(2.5), because its semisimple
endomorphism quotient has a single simple factor.  Hence any indecomposable
over `O` is isomorphic to `M_O`.  This proves uniqueness and (0.2).

The same argument shows why the finite-field proof was stronger than needed:
trivial Brauer group forces `D` to be a field and `m=1`, while OP rank only
needs the uniqueness of `M_O`, which holds for every simple Artinian crossed
product.

## 4. Fac and Sub descend exactly

For `C subset ind A`, let `C_K` be the union of the corresponding orbits in
`ind B`.  Equation (2.6) gives

```text
K tensor_k add(C) = add(C_K).                          (4.1)
```

Multiplicities disappear on both sides of `add`.

For an `A`-module `N`, let `Tr_C(N)` be the sum of the images of all maps from
objects of `add C` to `N`.  Finite-dimensional Hom base change gives

```text
K tensor Tr_C(N) = Tr_(C_K)(K tensor N).               (4.2)
```

Since `K/k` is faithfully flat,

```text
N in Fac_A(add C)
 <=> Tr_C(N)=N
 <=> Tr_(C_K)(K tensor N)=K tensor N
 <=> every X in the orbit of N lies in Fac_B(add C_K). (4.3)
```

This uses traces of arbitrary finite direct sums, not single-module
quotients.

Dually, choose bases of the finite Hom spaces from `N` to the modules in
`C` and form their joint evaluation.  Its kernel is the reject
`Rej_C(N)`.  Hom base change and flatness give

```text
K tensor Rej_C(N) = Rej_(C_K)(K tensor N).             (4.4)
```

Therefore

```text
N in Sub_A(add C)
 <=> Rej_C(N)=0
 <=> every X in the orbit of N lies in Sub_B(add C_K). (4.5)
```

Equations (4.3)--(4.5) prove the two lattice identifications (0.3).  The size
of `C` is the number of orbits in `C_K`, proving the rank statement.

## 5. Sanity checks with nontrivial multiplicity

The basic real/quaternionic example is

```text
A=H,          K=C,          B=C tensor_R H isomorphic to M_2(C).
```

There is one indecomposable on each side.  If `X` is the unique simple
`M_2(C)`-module, then the unique right `H`-module satisfies

```text
C tensor_R H isomorphic to X^2.                       (5.1)
```

Thus its Schur index is two, but both closure lattices are the two-element
lattice and rank one still corresponds to the single complex orbit.

For a nonfixed orbit, take `A=C` as an `R`-algebra.  Then

```text
C tensor_R C isomorphic to C times C,
```

whose two simple modules are exchanged by conjugation.  The unique simple
real `A`-module complexifies to their direct sum, illustrating orbit size two
and Schur index one.

These examples realize separately the two features in (0.4).

## 6. Campaign consequence and exact scope

Nontrivial `H^2` or Schur index cannot by itself create an OP mismatch.  It
only repeats every member of one Galois orbit by the common multiplicity `m`,
while quotient/submodule closure is defined in additive hulls and ignores
that repetition.

For a split representation-finite scalar extension satisfying (0.1), a
counterexample over `k` is therefore equivalent to a mismatch between the
orbit-weighted invariant Fac and Sub profiles upstairs.  The quadratic,
cubic, and relation-mixing finite-field probes are valid instances of this
general theorem; the finite-field absolute-split theorem in
`2026-07-11-1723-arrow-space-relation-mixing-no-go.md` is recovered with
`m=1`.

The theorem does not cover inseparable scalar extension, an infinite Galois
extension without a finite splitting subextension, or a chosen `K` over
which some indecomposable has residue division algebra larger than `K`.
It also does not prove that invariant Q/S profiles agree for every action.
Those are the remaining descent questions.

No OP theorem or counterexample is claimed.

## Proposed ledger changes

1. Upgrade finite-field orbit descent to the Schur-index-robust finite-Galois
   theorem (Theorem 1): under absolute indecomposability upstairs,
   `ind A <-> G\ind B` and the invariant Fac/Sub lattice formulas hold over
   arbitrary fields.
2. Record explicitly that a Brauer obstruction changes only the common
   scalar-extension multiplicity in (0.4), not the downstairs rank or the
   additive closure systems.
3. Remove real/quaternionic Schur index as a standalone counterexample route;
   only the invariant split closure systems can still distinguish the two
   sides.
4. Keep inseparable and non-splitting scopes open; do not extrapolate beyond
   the finite-Galois/absolute-split hypotheses.

## Audit addendum: radical base change and the descent block

Two standard algebra steps used above admit short internal checks.

First, because `K/k` is separable, scalar extension preserves the Jacobson
radical of every finite-dimensional `k`-algebra `E`:

```text
rad(K tensor_k E)=K tensor_k rad(E).                  (A.1)
```

Indeed `K tensor(E/rad E)` is semisimple.  Each simple factor of `E/rad E`
is central simple over its finite center; tensoring that center with the
separable extension `K` gives a finite product of fields, and the central
simple factor remains a product of simple Artinian algebras.  Thus the
quotient by `K tensor rad(E)` is semisimple, while the tensor of the nilpotent
ideal `rad(E)` is nilpotent, proving (A.1).  This justifies passing from (2.2)
to (2.3) and from (3.1) to (3.3), even when `k` is imperfect.

Second, suppose an `A`-module `N` has `K tensor N in add(K tensor R)`.  The
identity of `K tensor N` is then a finite sum of composites through copies of
`K tensor R`.  The subspace

```text
I_R(N)={finite sums N -> R -> N} subset End_A(N)
```

base-changes exactly to the corresponding factorization subspace upstairs,
by Hom base change.  Since `1_(K tensor N)` lies in `K tensor I_R(N)`, faithful
flatness gives `1_N in I_R(N)`.  Hence `N` is a direct summand of a finite sum
of copies of `R`.  This proves the descent-block assertion used in Section 3
without assuming that an arbitrary upstairs splitting idempotent is itself
Galois fixed.

## Terminology and additive-hull correction

The independent audit in
`2026-07-11-1753-brauer-robust-descent-independent-audit.md` found two wording
points which are now part of the theorem's conventions.

1. Throughout this note, the load-bearing hypothesis is literally

   ```text
   End_B(X)/rad=K.
   ```

   Call this the **split endomorphism-residue hypothesis**.  Over an imperfect
   field, some authors use “absolutely indecomposable” more broadly when the
   residue is a purely inseparable field extension.  No such broader case is
   claimed here; all proofs use the displayed split-residue equality.
2. Equation (4.1) is an equality after taking the additive/Karoubi hull
   upstairs:

   ```text
   add_B{K tensor_k M : M in C}=add_B(C_K).            (A.2)
   ```

   It is not an equality of literal essential images.  For `H/R`, scalar
   extensions of the quaternionic simple contain the complex simple with
   even multiplicity, so the individual complex summand is obtained only
   after taking `add_B`.  Trace and reject depend only on the additive hull,
   and the proof in (4.2)--(4.5) uses exactly (A.2), so the lattice theorem is
   unchanged.
