# A finite radical-layer proof of the graded mesh presentation

Date: 2026-08-28T22:18:39+09:00
Agent: codex
Status: proved/agent

## Result

Let `A` be a representation-finite finite-dimensional algebra over an
algebraically closed field, let `C` be an additive skeleton of `mod-A`, and
write `J=rad C`.  Then the arrow-to-initial-form functor gives an equivalence

```text
add k(Γ_A) ≃ gr_J C.                                       (0.1)
```

Here the left side is the additive hull of the ordinary polarized mesh
category.  In particular, mesh relations generate every relation among
composites in every categorical radical layer.

The proof below is the finite specialization of the mechanism in Iyama,
*τ-Categories I: Ladders*, Theorems 4.2, 5.2, and 9.2.  Those results were read
from the local primary text as a regression source.  The argument needed here
is included rather than left as a citation.

## 1. The one finite ladder calculation

For an object `T` put `H_T=C(-,T)`.  If `a:U→V`, write
`H_a:H_U→H_V`.  The radical filtration of a representable functor is

```text
(JⁿH_T)(Z)=Jⁿ(Z,T).
```

A radical map `a:Z₀→Y₀` will be called stable under second-order changes if
`a+r` is isomorphic to `a` as a map whenever `r∈J²(Z₀,Y₀)`.  This phrase is
used only inside the proof.

### Lemma 1.1 (finite ladder)

Let `a₀:Z₀→Y₀` be stable under second-order changes and put
`L=coker H_a₀`.  There are maps `b_n:Z_n→Y_n`, beginning with the essential
part of `a₀`, such that, for every `i,n≥0`,

```text
0 → Jⁱ⁻¹H_Zn --H_bn→ JⁱH_Yn → Jⁿ⁺ⁱL → 0.                 (1.1)
```

We use `JᵐH=H` for `m≤0`.  If `a₀` is a monomorphism, all `b_n` are
monomorphisms and the zero at the left of `(1.1)` is valid as written.

Every first map `ν_X:τX→θX` in an almost split sequence satisfies the
hypothesis.

### Construction and proof

We first describe the complete construction, because it is also the diagram
used in the proof.

Factor `a₀` through the minimal right almost split map
`μ_Y₀:θY₀→Y₀`.  In a Krull--Schmidt category, a map into `θY₀` is, after
automorphisms of source and target, a direct sum of a split monomorphism and a
radical map.  Thus, after decomposing the source, we may write

```text
a₀ ≅ (j₀μ_Y₀,h₀μ_Y₀),
```

where `j₀` is split monic and `h₀` is radical.  The second component belongs
to `J²`.  Stability under second-order changes deletes it, so

```text
a₀≅(b₀,0),                    b₀=j₀μ_Y₀.                   (1.2a)
```

This is the “essential part” of `a₀`.

Now suppose `b_n=j_nμ_Yn` with `j_n:Z_n→θY_n` split monic.  Choose a
complement

```text
θY_n≅Y_(n+1)⊕Z_n
```

in which `j_n` is the second summand inclusion.  The right map in the almost
split sequence ending at `Y_n` is then `(f_(n+1),b_n)`.  Project its left map
to `Y_(n+1)`, and call the resulting map `a_(n+1)`.  Take the essential part
`b_(n+1)` of `a_(n+1)` by the preceding paragraph.  With the corresponding
decomposition `τY_n≅Z_(n+1)⊕U_(n+1)`, the almost split sequence has the
matrix form

```text
Z_(n+1) ⊕ U_(n+1)
      -- [ b_(n+1)  -g_(n+1) ; 0  h_(n+1) ] →
Y_(n+1) ⊕ Z_n
      -- [ f_(n+1) ; b_n ] → Y_n.                          (1.2)
```

Thus

```text
b_(n+1)f_(n+1)=g_(n+1)b_n,       h_(n+1)b_n=0.            (1.3)
```

The map `a_(n+1)` is again stable under second-order changes.  Explicitly, it
has the form `ν_Yn c`, where `c:θY_n→Y_(n+1)` is the chosen split projection.
If `r∈J²` has the same endpoints, factor `r=ν_Yn r'` with `r'` radical; this
is the radical-strength form of the left almost split property.  Then
`c+r'` remains split epic, and a unit change of bases carries `ν_Yn(c+r')`
back to `ν_Yn c`.  This proves inductively that `(1.2)` can be continued.  If
`a₀` is monic, so is `b₀`.  If `b_n` is monic and `b_(n+1)(z)=0`, relation
`(1.3)` gives `b_n(g_(n+1)(z))=0`, hence `g_(n+1)(z)=0`.  The first map in
the almost split sequence `(1.2)` therefore kills `(z,0)`; it is monic, so
`z=0`.  Thus `b_(n+1)` is monic.  Induction proves that every `b_n` is
monic.

For completeness, the last assertion of the lemma's statement follows from
the same elementary absorption.  If `r∈J²(τX,θX)`, then the left almost
split property gives `r=ν_Xh`.  The factor `h` is radical, because a nonzero
semisimple part would give a nonzero class of `r` in `J/J²`.  Hence

```text
ν_X+r=ν_X(1+h)≅ν_X.
```

It remains to prove `(1.1)`.  Put `L_n=coker H_bn`.  The maps `f_n` in
`(1.2)` induce maps `L_n→L_(n-1)`.  Their images are precisely
`J L_(n-1)`: the image of the minimal right almost split map
`(f_n,b_(n-1))` is the radical of `H_Y(n-1)`, and the `b_(n-1)` component
vanishes in the cokernel.

These induced maps are injective.  If `s:W→Y_n` represents an element killed
in `L_(n-1)`, write

```text
sf_n=t b_(n-1).
```

Then `(s,-t)` annihilates the second map in `(1.2)`.  Exactness of the
representable sequence belonging to the almost split sequence `(1.2)` makes
`(s,-t)` factor through its first map.  The first component of that
factorization says `s=u b_n`, so the class of `s` in `L_n` is zero.
Consequently

```text
L_n ≅ J L_(n-1),                  hence L_n≅JⁿL.            (1.4)
```

This proves `(1.1)` when `i=0`.

We now induct on `i`, simultaneously for all starting maps and all `n`.
Assume `(1.1)` at `i`.  Apply it to the first map of the almost split
sequence `(1.2)`.  Since its cokernel as a representable functor is
`JH_Yn`, we obtain the exact row

```text
0 → Jⁱ⁻¹H_(Z_(n+1)⊕U_(n+1))
    → JⁱH_(Y_(n+1)⊕Z_n)
    → Jⁱ⁺¹H_Yn → 0.                                      (1.5)
```

Compare `(1.5)` with the two consecutive ladder columns using the matrices
in `(1.2)`.  The identity summand `JⁱH_Zn` cancels.  Relations `(1.3)` then
identify the remaining cokernel in the two ways

```text
coker(JⁱH_Zn --H_bn→ Jⁱ⁺¹H_Yn)
       ≅ coker(Jⁱ⁻¹H_Z(n+1) --H_b(n+1)→ JⁱH_Y(n+1)).       (1.6)
```

The right side is `Jⁿ⁺ⁱ⁺¹L` by the induction hypothesis.  This proves the
surjectivity and middle exactness of `(1.1)` at `i+1`.  When `a₀` is monic,
so are the `b_n`, so the left maps in `(1.1)` are injective.  The induction is
complete.

The calculation `(1.6)` is the entire ladder argument: it is only cancellation
of the common direct summand in the displayed almost split matrix, not a
covering or an infinite construction.  Nilpotence of `J` ensures that only
finitely many nonzero terms occur in the present setting.

We also need the following arrow-reversed part of the same calculation.  It
is stated separately so that the projective boundary used in realization is
not hidden inside the word “dually.”

### Lemma 1.2 (projective-boundary kernel)

Let `P` be indecomposable projective, put `R=rad P` and `S=top P`, and write

```text
0→R --α→ P --π→ S→0.                                      (1.7)
```

Let `δ` be the categorical depth of `π`.  For every object `T` and every
`n≥0`, composition with `α` and `π` induces an exact sequence at the middle
term

```text
Jⁿ⁻δ(S,T)/Jⁿ⁻δ⁺¹(S,T)
  --(h↦πh)→ Jⁿ(P,T)/Jⁿ⁺¹(P,T)
  --(g↦αg)→ Jⁿ⁺¹(R,T)/Jⁿ⁺²(R,T).                          (1.8)
```

A layer with a negative index is zero.

### Proof

Apply `k`-duality to `(1.7)` and work in `mod-Aᵒᵖ`.  The map `Dα` is the
minimal left almost split boundary map and `Dπ` has depth `δ`.  Run the
construction of Lemma 1.1 with every arrow reversed.  Its bottom step is the
ordinary exactness of

```text
0→Hom(S,T) --(h↦πh)→ Hom(P,T) --(g↦αg)→ Hom(R,T),          (1.9)
```

and the induction step is the same matrix comparison `(1.5)`--`(1.6)`, now
with rows and columns interchanged.  At degree `n`, the initial class of a
map through `π` appears in degree `n` precisely when the second factor has
degree `n-δ`; this is the shift on the left of `(1.8)`.  Cancelling the common
summand in the reversed almost split matrix says exactly that the kernel of
the second arrow of `(1.8)` is the image of the first.  This proves `(1.8)`.

This is a finite induction because `J` is nilpotent.  Notice that `(1.8)`
asserts only middle exactness; no abelian structure on the associated graded
category is being assumed.

## 2. Radical layers of an almost split sequence

Let

```text
0→τX --ν_X→ θX --μ_X→ X→0                               (2.1)
```

be an almost split sequence.  Apply Lemma 1.1 to `a₀=ν_X`.  The ordinary
representable exact sequence identifies

```text
coker H_νX ≅ JH_X
```

through `H_μX`.  Taking `n=0` in `(1.1)` therefore gives, for every `i≥0`,

```text
0 → Jⁱ⁻¹H_τX --H_νX→ JⁱH_θX --H_μX→ Jⁱ⁺¹H_X → 0.         (2.2)
```

Quotient `(2.2)` at two consecutive values of `i`.  The resulting sequence
of radical layers is

```text
0 → Jⁱ⁻¹(-,τX)/Jⁱ(-,τX)
  → Jⁱ(-,θX)/Jⁱ⁺¹(-,θX)
  → Jⁱ⁺¹(-,X)/Jⁱ⁺²(-,X) → 0.                              (2.3)
```

For a projective `X`, use its minimal right almost split inclusion
`rad X→X`; the same argument has no `τX` term.  There is a dual version for
left almost split sequences.

We record the boundary consequence needed later.  With the notation of
Lemma 1.2, write

```text
0→R --α→ P --π→ S→0.                                      (2.4)
```

For every injective module `I`, every homogeneous initial class represented
by `f:R→I` extends across `α`: there is `g:P→I` whose initial composite with
`α` is the given class.  To see the depth control explicitly, first extend
`f` ordinarily by injectivity.  If an extension `g` has depth `d` but
`αg∈Jᵈ⁺²`, apply Lemma 1.2 with `n=d`.  Its middle exactness gives
`h:S→I` such that

```text
g-πh∈Jᵈ⁺¹(P,I).                                            (2.5)
```

The correction does not alter the restriction because `απ=0`, and it raises
the depth.  Nilpotence permits repetition until the initial composite is the
prescribed class.  Thus

```text
gr C(P,I) → gr C(R,I)                                      (2.6)
```

is surjective, where the map is precomposition with the degree-one initial
form of `α`.

It follows directly from `(2.3)` and its dual that `gr_J C` has the same
right and left almost split diagrams as `C`, with every irreducible map
replaced by its degree-one initial form.

## 3. The mesh category has the same layer sequences

Let `Q` be the Auslander--Reiten species of `C`.  Over the algebraically
closed field and in finite representation type, its vertex division rings
are `k` and it has no multiple arrows.  We nevertheless phrase this paragraph
for a polarized species, since the proof is the same.

Let `T̂(Q)` be the completed tensor category on the irreducible bimodules,
graded by path length.  Quotient by the closed ideal generated by the
polarized mesh elements

```text
m_X=Σ_(a:Y→X) c_a σ(a)a,
```

and call the result `M̂(Q)`.

For every `X`, decomposition by the last arrow gives a surjection

```text
H_θX → JH_X.
```

Its kernel is the image of `H_τX`.  Indeed, sort a generator `p m_Y q` of
the mesh ideal by the final arrow.  If `q` has positive length, the same
generator already lies in the mesh ideal ending in `θX`; if `q` has length
zero, then `Y=X` and the generator is a left multiple of `m_X`.  Equivalently,
degree by degree,

```text
I(-,X)=T̂(-,τX)m_X + I(-,θX)μ_X.                           (3.1)
```

This proves the representable exact sequence

```text
H_τX → H_θX → JH_X →0                                    (3.2)
```

in the completed mesh category, and its degree-`i` part is exactly the
sequence `(2.3)` without the initial zero.  The dual assertion is identical.

## 4. Comparison, degree by degree

Choose representatives of the irreducible maps in `(2.1)` and the resulting
polarization.  Sending every arrow to its class in `J/J²` defines a graded
functor

```text
Φ:M̂(Q)→gr_J C.                                             (4.1)
```

The mesh elements go to zero because `ν_Xμ_X=0`.  The functor is an
isomorphism in degrees zero and one by construction.

Assume inductively that it is an isomorphism through degree `i`.  For every
target `X`, place the degree-`i` instance of `(3.2)` above `(2.3)`.  The first
two vertical maps are isomorphisms by induction, and both rows are right
exact.  Their cokernels are therefore isomorphic.  Hence `Φ` is an
isomorphism in degree `i+1`.  Induction proves that it is an isomorphism in
every degree.

The radical `J` of `C` is nilpotent because `A` is representation-finite.
Thus `gr_J C` has only finitely many nonzero degrees.  The degreewise
isomorphism forces the same vanishing in `M̂(Q)`.  Completion consequently
adds no morphisms: the ordinary direct-sum mesh category equals its completed
version.  This gives `(0.1)`.

## 5. Dependency and literature audit

The proof uses standard Krull--Schmidt and almost split theory, plus the
explicit finite ladder calculation in Lemma 1.1.  It uses neither a covering
quiver nor a standard-form theorem.

The local primary-source correspondence is:

- Lemma 1.1 is the finite content of Iyama's Theorems 3.3 and 4.2;
- `(2.3)` is the specialization used in his Theorem 5.2;
- identity `(3.1)` is the path-ideal calculation in his Proposition 8.4; and
- the degree induction in Section 4 is the finite content of his Theorem 9.2.

The projective-boundary formula `(1.8)` agrees with Igusa--Todorov,
*Radical layers of representable functors*, Corollary 4.5; this is a regression
check, not an input.

These references audit the argument but are not load-bearing inputs.

## Canonical implications

- The graded-mesh hypothesis in
  [finite layered mesh lifts force additive projective-ray grades](2026-08-28-221132-finite-layered-mesh-lift-and-grade-additivity.md)
  is discharged.
- The exact kernel of the arrow-path functor to `gr_J(mod-A)` is the mesh
  ideal, in every radical degree.
- Finite Auslander realization of the graded category from its projective
  corner is proved separately in
  [Finite Auslander realization of the graded category](2026-08-28-222505-finite-auslander-realization-of-graded-category.md).
