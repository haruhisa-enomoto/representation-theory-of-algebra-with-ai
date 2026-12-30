# Mesh--ray comparison and mesh standardness

Date: 2026-08-28T22:29:52+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `k` be algebraically closed, let `P` be a finite ray category, and assume
that its linearization `B=kP` is representation-finite.  Let `Γ_B` be the
Auslander--Reiten quiver with its polarization.  Then

```text
Pro(k(Γ_B)) ≃ B                                             (0.1)
```

as finite `k`-categories, and

```text
k(Γ_B) ≃ ind(mod-B).                                        (0.2)
```

Equivalently,

```text
add k(Γ_B) ≃ mod-B.                                         (0.3)
```

Here `Pro` is the full subcategory on the projective vertices.  We use right
modules and `P_x=e_xB`, so

```text
Hom_B(P_x,P_y)≅e_yBe_x≅B(x,y).                              (0.4)
```

No opposite category is hidden in `(0.1)`.

## Continuous proof

Let `C` be an additive skeleton of `mod-B`, let `J=rad C`, and put

```text
G=gr_J C.
```

### Step 1: the mesh category is the associated graded category

The finite radical-layer argument in
[A finite radical-layer proof of the graded mesh presentation](2026-08-28-221839-finite-radical-layers-and-graded-mesh.md)
proves an equivalence

```text
add k(Γ_B) ≃ G.                                             (1.1)
```

The proof is degreewise.  A finite ladder built from ordinary almost split
sequences gives exact radical-layer sequences in `G`.  Decomposition by the
last arrow gives the same sequences in the mesh category.  The arrow functor
is an isomorphism in degrees zero and one, so the common cokernel recursion
makes it an isomorphism in every degree.  Thus the kernel is exactly the mesh
ideal; no covering theorem is used.

### Step 2: the projective corner has the ray multiplication

For a nonzero ray `r:x→y`, let `b_r:P_x→P_y` be the corresponding standard
basis map in `B=kP` and define its categorical grade by

```text
g(r)=max{n:b_r∈Jⁿ(P_x,P_y)}.                                (2.1)
```

The proof in
[Finite layered mesh lifts force additive projective-ray grades](2026-08-28-221132-finite-layered-mesh-lift-and-grade-additivity.md)
shows that

```text
g(s∘r)=g(s)+g(r)                  whenever s∘r≠0.            (2.2)
```

The conceptual point is short.  Endpoint uniseriality makes every
projective-endpoint radical layer at most one-dimensional.  Hence a ray of
grade `p` is represented by a length-`p` path of irreducibles, and every
choice of representatives of the same arrows still has a nonzero composite
in that ray.

If `(2.2)` failed, the concatenated path would be zero in `G`, hence zero in
the mesh category by `(1.1)`.  For this one path, construct a quiver with only
finitely many time layers.  Starting with arbitrary representatives in layer
zero, complete each next layer to ordinary almost split sequences.  All mesh
relations then vanish literally, so the zero mesh path acquires a literal
zero composite.  Its two segments still represent `r` and `s`, contradicting
the nonzero ray product.  This finite construction is not a universal cover
and has no descent step.

The initial forms `in(b_r)` form a basis of the projective corner of `G`.
Equation `(2.2)` gives the correct product when `s∘r≠0`; when `s∘r=0`, the
product `b_s∘b_r` is already literally zero in the linearization `kP`.
Therefore

```text
B=kP ≅ G|_{ {P_x} }.                                       (2.3)
```

The standard identity `ray(kP)=P` is built into linearization: the nonzero
morphisms of `P` are its multiplicative basis rays.

### Step 3: realize the graded category from that corner

[Finite Auslander realization of the graded category](2026-08-28-222505-finite-auslander-realization-of-graded-category.md)
proves

```text
G ≃ mod-(G|_{ {P_x} }).                                    (3.1)
```

For clarity, its algebra argument is as follows.  The endomorphism algebra of
an additive generator of `G` has global dimension at most two by the graded
mesh resolutions of its simples.  Graded boundary extension shows that the
representables indexed by injective `B`-modules are injective as well as
projective.  Every simple of projective dimension at most one embeds into one
of them.  Hence the endomorphism algebra has dominant dimension at least two.
A two-term kernel proof of finite Auslander correspondence then makes `G` a
module category.  Its projective boundary is still the set `{P_x}`, so Yoneda
identifies it with the module category of the corner in `(2.3)`.

Combining `(2.3)` and `(3.1)` gives

```text
G ≃ mod-B.                                                  (3.2)
```

Together with `(1.1)`, this proves `(0.3)`.  Restriction to the chosen
indecomposable objects gives `(0.2)`, and restriction to the projective
vertices gives `(0.1)`.

## Corollary: standardness away from characteristic two

Let `A` be a basic finite-dimensional representation-finite `k`-algebra with
`char(k)≠2`.  Claim 9 gives an algebra isomorphism

```text
A≅k ray(A).                                                 (4.1)
```

Apply the theorem to `P=ray(A)` and `B=kP≅A`.  Algebra isomorphism preserves
the module category, Auslander--Reiten quiver, polarization up to the usual
basis change, and projective vertices.  Thus

```text
k(Γ_A)≃ind(mod-A),                 Pro(k(Γ_A))≃A.            (4.2)
```

This is mesh-category standardness in the familiar sense.

## Boundary checks

### A semisimple algebra

For `B=k`, the AR quiver has one projective vertex and no arrows.  All three
categories in `(0.1)`--`(0.3)` are visibly the corresponding one-object or
additive semisimple category.

### The dual numbers

Let `B=k[ε]/(ε²)`.  The indecomposables are the simple `S` and the projective
`P=B`, with almost split sequence

```text
0→S→P→S→0.
```

The mesh relation kills the path `S→P→S`.  The reverse length-two path
`P→S→P` survives and represents `ε` in the projective corner; its square
contains the killed mesh and is zero.  Hence

```text
Pro(k(Γ_B))≅k[ε]/(ε²).
```

This example checks the filtration convention: `ε` lies in categorical
grade two on `Hom(P,P)`, although it lies in the first ordinary algebra
radical.  The proof never identifies these two filtrations.

### Truncated polynomial algebras

For `B=k[t]/(t^m)`, the projective `B` is joined through the chain of shorter
uniserial modules.  The first return path through the module of length
`m-1` represents `t` and has categorical grade two; its `j`-fold product
represents `t^j` and has grade `2j`.  The mesh at the interior vertices gives
the familiar commutativity of the two neighboring length-two moves, while the
boundary mesh kills `t^m`.  Thus the projective corner is again
`k[t]/(t^m)`.  This checks both grade additivity and radical nilpotence in the
presence of an AR cycle.

## Excluded-input audit

The proof does not use:

- Bretscher--Gabriel's standard-form theorem or grade lemma;
- BGRS standardness or preservation of the AR quiver;
- Bongartz--Gabriel covering reconstruction;
- a universal cover, a well-behaved functor on a cover, covering descent, or
  equivariant cohomology; or
- an opaque radical-layer, mesh-reconstruction, or `τ`-realization theorem.

Iyama's local primary papers supplied the template and a regression check for
the finite ladder and realization interfaces; the exact arguments used are
written in the three linked notes.

## Canonical implications

- The mesh--ray campaign target is proved at `proved/agent` level.
- Claim 9 now implies familiar mesh-category standardness away from
  characteristic two.
- The characteristic-two normalization remains outside this theorem; the
  mesh--ray comparison itself is characteristic-independent once `B=kP` is
  representation-finite.
