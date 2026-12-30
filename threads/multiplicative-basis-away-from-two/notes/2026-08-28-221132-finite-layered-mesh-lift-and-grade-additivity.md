# Finite layered mesh lifts force additive projective-ray grades

Date: 2026-08-28T22:11:32+09:00
Agent: codex
Status: proved/agent

## Result and role

Let `k` be algebraically closed, let `P` be a finite ray category, and assume
that `B=kP` is representation-finite.  Let `C` be an additive skeleton of
`mod-B`, let `J=rad C`, and let `P_x=e_xB` be the indecomposable right
projective at `x`.  Thus

```text
Hom_B(P_x,P_y) ≅ e_yBe_x ≅ kP(x,y).
```

For a nonzero ray `r:x→y`, write `b_r:P_x→P_y` for its standard basis
map and put

```text
g(r)=max{n : b_r∈Jⁿ(P_x,P_y)}.                              (0.1)
```

Use the following graded-mesh interface, which is independent of ray
multiplication and is proved self-containedly in
[A finite radical-layer proof of the graded mesh presentation](2026-08-28-221839-finite-radical-layers-and-graded-mesh.md):

> The functor from the polarized mesh category of the Auslander--Reiten
> quiver of `B` to `gr_J C`, sending an arrow to its class in `J/J²`, is an
> equivalence.

Then every nonzero composite of rays has additive grade:

```text
g(s∘r)=g(s)+g(r).                                           (0.2)
```

Consequently the full subcategory of `gr_J C` on the projective objects is
canonically isomorphic to `kP`.

The new ingredient is a finite **layered mesh lift**.  It replaces the usual
use of an Auslander--Reiten universal cover in the only place where that cover
was still needed.  For a path of length `n`, the construction has only
`n+1` layers and asks for no covering, faithfulness, descent, or cohomology.

## 1. The finite layered mesh-lift lemma

We use the standard textbook fact that the Auslander--Reiten quiver of a
representation-finite algebra over an algebraically closed field has no
multiple arrows.  Equivalently, every irreducible space between two
indecomposables has dimension at most one.  In particular, the middle term of
an almost split sequence is square-free.

Fix a polarization of the Auslander--Reiten quiver `Γ`.  Thus, if `Y` is
nonprojective and `a:X→Y` is an arrow, there is a paired arrow
`σ(a):τY→X` and a nonzero scalar `c_a` such that the mesh relation ending at
`Y` is

```text
m_Y = Σ_(a:X→Y) c_a σ(a)a.                                 (1.1)
```

Here juxtaposition denotes categorical composition from left to right.

### Lemma 1.1 (finite layered mesh lift)

Let `w` be a path of length `n` in `Γ`.  If `w` is zero in the mesh category,
then one can choose an irreducible representative for every arrow occurrence
of `w` so that their literal composite in `mod-B` is zero.

The choices made at two different occurrences of the same arrow need not be
equal.

### Proof

Form a finite layered quiver `Γ[n]`.  Its vertices are `X[i]`, where `X` is a
vertex of `Γ` and `0≤i≤n`.  Each arrow `a:X→Y` of `Γ` gives an arrow

```text
a[i]:X[i]→Y[i+1]                  (0≤i<n).
```

For every nonprojective `Y` and `1≤i<n`, impose the lifted mesh relation

```text
m_Y[i]=Σ_(a:X→Y) c_a σ(a)[i-1]a[i].                        (1.2)
```

We construct a functor `F` from this finite mesh quotient to `ind B`, sending
`X[i]` to `X`.  Choose representatives of all level-zero arrows arbitrarily.
Suppose the arrows at levels below `i` have been chosen, where `i≥1`.

Fix a nonprojective `Y`.  The maps already chosen for the arrows
`σ(a)[i-1]:τY[i-1]→X[i]` form a map

```text
u:τY→E,                    E=⊕_(a:X→Y) X.                  (1.3)
```

This is a minimal left almost split map.  Indeed, compare it with the first
map `u₀:τY→E` in a fixed almost split sequence.  Because there are no
multiple arrows, after a diagonal rescaling of the summands of `E` the
components of `u-u₀` lie in `J²`.  Since `u₀` is left almost split, write

```text
u-u₀=u₀h                       with h∈End(E).               (1.4)
```

The diagonal entry of `h` at a summand `X` has zero residue scalar: otherwise
the corresponding component of `u₀h` would have a nonzero class in
`J/J²`.  Every off-diagonal entry is radical because the summands of `E` are
pairwise nonisomorphic.  Hence `h∈rad End(E)`, so `1+h` is invertible and

```text
u=u₀(1+h).                                                   (1.5)
```

Thus `u` is again a minimal left almost split monomorphism.

Take its cokernel `q:E→Y`.  Then

```text
0→τY --u→ E --q→ Y→0
```

is an almost split sequence.  Write `q_a:X→Y` for the component belonging to
the summand indexed by `a`, and define

```text
F(a[i])=c_a⁻¹q_a.                                           (1.6)
```

The maps in `(1.6)` are irreducible representatives of the indicated arrows,
and `(1.2)` is sent to

```text
Σ_a c_a F(σ(a)[i-1])F(a[i]) = uq = 0.                      (1.7)
```

If `Y` is projective, there is no mesh ending at `Y`; choose all level-`i`
arrows ending there arbitrarily.  Doing this independently for every target
defines all arrows at level `i`.  Induction constructs `F` on all `n` layers.

Lift `w` to the unique path `w[0]` starting in layer zero.  The degree-`n`
path space in `Γ` is naturally identical to the path space from layer zero to
layer `n` in `Γ[n]`.  Under this identification, the degree-`n` part of the
ordinary mesh ideal is exactly the ideal generated by the relations `(1.2)`:
each expression `p m_Y q` has a unique placement determined by the length of
`p`.  Therefore `w=0` in the ordinary mesh category implies `w[0]=0` in the
finite layered quotient.  Applying `F` gives a literal zero composite of
irreducible representatives of the arrow occurrences of `w`.  This proves
the lemma.

## 2. Rays and the categorical radical filtration

Put

```text
Fⁿ(x,y)=Jⁿ(P_x,P_y).                                        (2.1)
```

Pre- and postcomposition make `Fⁿ(x,y)` stable under the two endpoint
endomorphism rings.  Claim 1 says that their subbimodules form a chain and
that the ray basis gives its successive one-dimensional layers.  Hence

```text
Fⁿ(x,y)=span_k{b_r : g(r)≥n}.                               (2.2)
```

Moreover, grades strictly increase as one moves down the ray chain.  If a ray
`r'` lies properly below `r`, then a representative of `r'` lies in

```text
rad End(P_y)b_r + b_r rad End(P_x).
```

Both endpoint radicals consist of categorical radical morphisms.  Thus
`b_r∈Jⁿ` implies `b_r'∈Jⁿ⁺¹`, and therefore

```text
r'<r  ⇒  g(r')>g(r).                                        (2.3)
```

It follows in particular that every projective-endpoint component

```text
Jⁿ(P_x,P_y)/Jⁿ⁺¹(P_x,P_y)                                  (2.4)
```

has dimension at most one.

### Lemma 2.1 (a ray has a stable irreducible path)

If `g(r)=p>0`, there is a path of `p` irreducible maps whose composite belongs
to the ray `r`.  For every other choice of irreducible representatives of the
same AR arrows, the new composite is again a nonzero member of `r`.

### Proof

The layer `Jᵖ/Jᵖ⁺¹` is spanned by composites of `p` irreducible maps.  Since
the initial class of `b_r` is nonzero, at least one such path has a composite
`f` not in `Jᵖ⁺¹`.  By `(2.2)`--`(2.4)`, its highest ray is `r`; equivalently,
`f` itself belongs to `r`.

Replace the factors `f_i` by arbitrary irreducible representatives `f_i'` of
the same arrows.  The irreducible spaces are one-dimensional, so

```text
f_i'=λ_i f_i+h_i,                 λ_i∈k×, h_i∈J².
```

Expanding the composite gives

```text
f'=λf+d,                         λ=∏_i λ_i∈k×,
d∈Jᵖ⁺¹(P_x,P_y).                                         (2.5)
```

By `(2.2)` and `(2.3)`, `Jᵖ⁺¹(P_x,P_y)` is contained in the unique maximal
endpoint subbimodule below `r`.  Formula `(2.5)` therefore has the same
highest ray as `f`, so it is a nonzero member of `r`.

## 3. Additivity of grade

Let `r:x→y` and `s:y→z` have nonzero ray composite `s∘r`.  Put
`p=g(r)` and `q=g(s)`.  The inclusion

```text
Jᑫ(P_y,P_z)Jᵖ(P_x,P_y)⊆Jᵖ⁺ᑫ(P_x,P_z)
```

gives `g(s∘r)≥p+q`.

Choose the stable paths supplied by Lemma 2.1, of lengths `p` and `q`, and
concatenate them to a path `w` of length `p+q`.  If the same AR arrow occurs
more than once with different representatives, choose one representative for
that arrow and use it at every occurrence.  Lemma 2.1 shows that this change
does not alter either segment ray.  We may therefore choose one global arrow
section and its induced polarization before applying the graded-mesh
interface.

Suppose, for a contradiction, that `g(s∘r)>p+q`.  The image of `w` in the
degree-`p+q` part of `gr_J C` is then zero.  By the graded-mesh interface
stated at the start, `w` is zero in the mesh category.

Lemma 1.1 now chooses new representatives of the arrow occurrences of `w`
whose full composite is literally zero.  Lemma 2.1 says that the composite of
the first segment is still in `r`, and the composite of the second segment is
still in `s`.  But the intrinsic definition of ray multiplication in Claim 1
says that every product of representatives of two rays with nonzero ray
product is nonzero.  This contradicts the constructed zero composite.
Therefore

```text
g(s∘r)=p+q.
```

The cases in which one factor is an identity are immediate.

## 4. The projective corner

For every pair `x,y`, formula `(2.2)` says that the nonzero initial forms
`in(b_r)`, one for each `r∈P(x,y)`, form a basis of

```text
⊕_n Jⁿ(P_x,P_y)/Jⁿ⁺¹(P_x,P_y).                             (4.1)
```

If `s∘r≠0`, grade additivity gives

```text
in(b_s)∘in(b_r)=in(b_(s∘r)).                               (4.2)
```

If `s∘r=0` in `P`, then the product of the corresponding standard basis maps
in the linearization `B=kP` is literally zero, so the left side of `(4.2)` is
zero.  Thus `r↦in(b_r)` preserves exactly the multiplication table of `kP`
and gives an object-fixing category isomorphism

```text
kP ≅ (gr_J C)|_{ {P_x} }.                                  (4.3)
```

This proves the required projective-corner comparison.

## 5. Dependency audit

The proof uses only:

- standard almost split sequences and the absence of multiple AR arrows in
  finite representation type over an algebraically closed field;
- Claim 1's endpoint-uniserial ray calculus;
- the definition of the linearization `kP`; and
- the graded-mesh presentation of `gr_J(mod-B)`.

It does **not** use a universal cover, a well-behaved functor on a cover,
covering descent, equivariant cohomology, the Bretscher--Gabriel standard-form
theorem, or BGRS standardness.

The independent finite Auslander realization used after this comparison is
proved in
[Finite Auslander realization of the graded category](2026-08-28-222505-finite-auslander-realization-of-graded-category.md).

## Canonical implications

- The former Bretscher--Gabriel grade lemma can be replaced by the finite
  layered mesh-lift lemma plus the independent graded-mesh presentation.
- The projective-corner multiplication problem is no longer an open part of
  the campaign.
- Finite Auslander realization is logically separate from the ray-grade
  argument and does not involve ray multiplication.
