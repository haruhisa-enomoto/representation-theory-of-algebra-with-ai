# Finite Auslander realization of the graded category

Date: 2026-08-28T22:25:05+09:00
Agent: codex
Status: proved/agent

## Result

Let `A` be a representation-finite finite-dimensional algebra over an
algebraically closed field.  Let `C` be an additive skeleton of `mod-A`, let
`J=rad C`, and put `G=gr_J C`.  Let `D` be the full subcategory of `G` on the
objects which were projective in `C`.  Then

```text
G ≃ mod-D.                                                  (0.1)
```

Here `mod-D` denotes finite-dimensional right modules over the finite
`k`-category `D`.  Thus the associated graded category is the module category
of its projective corner.

This is the finite realization interface needed by the mesh--ray campaign.
The proof uses the radical-layer calculation already established in
[A finite radical-layer proof of the graded mesh presentation](2026-08-28-221839-finite-radical-layers-and-graded-mesh.md)
and an elementary proof of the finite Auslander correspondence.  Iyama's
realization criterion was used only as a regression guide.

## 1. The endomorphism algebra of the graded category

Let `M` be the direct sum of one representative of every indecomposable
object of `G`, and choose the module-side convention for which

```text
G ≃ proj Γ,                  Γ=End_G(M)ᵒᵖ.                  (1.1)
```

Write `H_X=G(-,X)` for the corresponding indecomposable projective
`Γ`-module and `S_X` for its simple top.

If `X` is nonprojective, the graded almost split sequence gives a minimal
projective resolution

```text
0→H_τX→H_θX→H_X→S_X→0.                                   (1.2)
```

If `P` is indecomposable projective, its boundary sequence gives

```text
0→H_radP→H_P→S_P→0.                                       (1.3)
```

Exactness is precisely the radical-layer statement `(2.3)` in the cited
note.  Every simple `Γ`-module has one of these two resolutions, so

```text
gl.dim Γ≤2.                                                 (1.4)
```

The maps in `(1.2)` are radical and `τX≠0`; hence `S_X` has projective
dimension two.  Therefore the simple modules of projective dimension at most
one are exactly the `S_P` indexed by projective `A`-modules.

## 2. The required projective-injective modules

Let `I` be an injective `A`-module.  We claim that `H_I` is injective as a
`Γ`-module.  Since `(1.4)` holds, it is enough to show

```text
Ext¹_Γ(S_X,H_I)=0                                           (2.1)
```

for every simple `S_X`.

Suppose first that `X` is nonprojective.  Apply `Hom_Γ(-,H_I)` to `(1.2)`.
By Yoneda, the part which computes `Ext¹` is

```text
G(X,I)→G(θX,I)→G(τX,I).                                   (2.2)
```

The dual radical-layer calculation says that `(2.2)` is exact.  More
concretely, it is the left graded mesh sequence starting at `τX`; and `τX`
is noninjective, so every map `τX→I` belongs to the categorical radical.
Thus `(2.1)` holds in this case.

Now let `X=P` be projective.  Applying `Hom_Γ(-,H_I)` to `(1.3)` reduces
`(2.1)` to the surjectivity of

```text
G(P,I)→G(radP,I).                                          (2.3)
```

This is exactly the depth-controlled boundary extension `(2.6)` in the
cited radical-layer note.  Hence `(2.1)` also holds for `S_P`, and `H_I` is
injective.  It is already projective by representability.  We have proved:

```text
I injective in mod-A  ⇒  H_I projective-injective over Γ.  (2.4)
```

Let `P` be indecomposable projective, let `T=top P`, and let `I(T)` be the
injective envelope of `T`.  The composite

```text
P→T→I(T)                                                    (2.5)
```

has kernel `rad P`.  Its nonzero initial form annihilates the image of
`H_radP→H_P`, so it induces a nonzero map

```text
S_P→H_I(T).                                                 (2.6)
```

The source is simple; hence `(2.6)` is an embedding.  By `(2.4)`, its target
is projective-injective.  Thus every simple `Γ`-module of projective dimension
at most one embeds into a projective-injective module.

## 3. A short dominant-dimension argument

We use the following elementary algebra lemma.

### Lemma 3.1

Let `Λ` be a finite-dimensional algebra with `gl.dim Λ≤2`.  If every simple
`Λ`-module of projective dimension at most one embeds into a
projective-injective module, then `domdim Λ≥2`.

### Proof

Every simple in `soc Λ` has projective dimension at most one: it is a
submodule of the projective module `Λ`, and the quotient has projective
dimension at most two.  Its injective envelope is therefore projective by the
hypothesis.  Hence the injective envelope `I⁰` of `Λ` is projective.

Put `L=I⁰/Λ`.  The sequence `0→Λ→I⁰→L→0` shows `pd L≤1`.  Every simple in
`soc L` again has projective dimension at most one, so the injective envelope
`I¹` of `L` is projective.  Thus the first two terms in the minimal injective
resolution of `Λ` are projective, which is `domdim Λ≥2`.

Apply the lemma to `Γ`.  Sections 1 and 2 give

```text
gl.dim Γ≤2,                 domdim Γ≥2.                     (3.1)
```

Thus `Γ` is an Auslander algebra.

## 4. Finite Auslander correspondence, included

For reference, we now prove the exact reconstruction statement used here.

### Lemma 4.1 (finite Auslander reconstruction)

If a finite-dimensional algebra `Λ` satisfies

```text
gl.dim Λ≤2,                 domdim Λ≥2,                     (4.1)
```

then `proj Λ` is equivalent, up to the harmless choice of module side, to the
module category of a finite-dimensional algebra.

### Proof

Let `Q` be the direct sum of the indecomposable projective-injective
`Λ`-modules.  Consider the category `K` of kernels of maps

```text
Q₀→Q₁,                     Q₀,Q₁∈add Q.                    (4.2)
```

Every projective `P` belongs to `K`: dominant dimension at least two gives
the beginning

```text
0→P→Q₀→Q₁
```

of its injective resolution, with `Q₀,Q₁` projective-injective.

Conversely, let `0→X→Q₀→Q₁` be exact and put `C=im(Q₀→Q₁)`.  Since `C` is a
submodule of the projective module `Q₁` and `gl.dim Λ≤2`, one has `pd C≤1`.
The sequence `0→X→Q₀→C→0`, with `Q₀` projective, then gives `pd X=0`.
Thus

```text
K=proj Λ.                                                   (4.3)
```

Put `E=End_Λ(Q)`.  The contravariant functor

```text
Hom_Λ(-,Q):K→mod-E
```

is exact on the kernel presentations `(4.2)`, because `Q` is injective.  More
explicitly, if

```text
0→X→Q₀ --d→ Q₁
```

is exact, then

```text
Hom_Λ(Q₁,Q) --Hom(d,Q)→ Hom_Λ(Q₀,Q) → Hom_Λ(X,Q) →0        (4.4)
```

is a projective presentation over `E`.  Exactness at the middle follows by
first extending a map `im d→Q` across `Q₁`, using injectivity of `Q`.

Every finite `E`-module has a presentation by the first two kinds of modules
in `(4.4)`.  Yoneda turns its differential into a map `d:Q₀→Q₁`; taking
`X=ker d` and using `(4.4)` identifies the given module with
`Hom_Λ(X,Q)`.  This proves density.

For fullness, let a homomorphism between two modules `Hom_Λ(Y,Q)` and
`Hom_Λ(X,Q)` be given.  Lift it to a chain map between presentations `(4.4)`,
which is possible because their first two terms are projective.  Yoneda turns
the lifted square into a square between `Q₀→Q₁` presentations in the opposite
direction.  The map on the `Q₀` terms carries `X=ker d_X` into
`Y=ker d_Y`, and its restriction is the required map `X→Y`.  A different
chain lift differs by a homotopy; its restriction to `ker d_X` is zero, so the
induced kernel map is independent of the lift.

Finally, the functor is faithful.  If `a:X→Y` is nonzero, embed `Y` into its
first term `Q₀^Y` in `(4.2)`.  Some component `h:Y→Q` of that embedding has
`h∘a≠0`, so precomposition by `a` is nonzero on `Hom_Λ(Y,Q)`.  Thus
`Hom_Λ(-,Q)` detects `a`.

Thus `Kᵒᵖ≃mod-E`.  Composing with ordinary `k`-duality gives a covariant
equivalence `K≃mod-Eᵒᵖ`.  Together with `(4.3)`, this proves the lemma.

Applying Lemma 4.1 to `Γ` and using `(1.1)`, the category `G` is therefore
equivalent to a finite module category.  In particular, `G` is abelian.

## 5. Identification with the projective corner

The right graded mesh sequences show that the projective boundary of `G` is
the same set of objects as in `C`, namely the indecomposable projective
`A`-modules.  Under any equivalence from `G` to a module category, these are
exactly the indecomposable projective objects.  Their sum is therefore a
projective generator of `G`.

The elementary Yoneda equivalence for a finite abelian category with a
projective generator now gives

```text
G ≃ mod-D,
```

where `D` is their full endomorphism category.  This is `(0.1)`.

## 6. Dependency audit

The only nontextbook input is the finite radical-layer calculation already
proved in this thread.  The rest consists of simple projective resolutions,
`Ext¹` against simples, the two-line dominant-dimension argument, and the
kernel form of Auslander reconstruction proved in Section 4.

No realization theorem, covering theorem, standard-form theorem, or BGRS
conclusion remains load-bearing.

## Canonical implications

- The final abstract interface in the mesh--ray comparison campaign is
  discharged.
- Combining this note with the graded-mesh presentation and the projective-ray
  grade theorem gives a continuous proof of
  `add k(Γ_(kP))≃mod-(kP)`.
