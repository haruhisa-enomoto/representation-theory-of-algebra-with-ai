# Multiplicative bases for representation-finite algebras away from characteristic two

Date: 2026-08-27T18:07:19+09:00
Agent: codex
Evidence status: proved/agent

Correction: the reverse-seam first-layer transport and stable source paths in
the proof of Proposition 4.3 must be read through
[`2026-09-01-101647-reverse-seam-ray-level-correction.md`](2026-09-01-101647-reverse-seam-ray-level-correction.md).
That note replaces the original cancellation step by effective endpoint
transport and two short middle-radical estimates.  The proposition and the
later proof spine are unchanged.

## Abstract

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field of characteristic different from two. We prove,
without using the Bautista--Gabriel--Roiter--Salmerón multiplicative-basis
theorem or a reconstruction theorem for ray categories, that `A` has a
normed multiplicative basis compatible with every radical power. For a basic
algebra the basis contains one element from every orbit of a nonzero
morphism under units at its two endpoints; multiplication of these elements
is exactly the multiplication of the corresponding orbits. Thus the
linearization of this orbit category is isomorphic to `A`. Successive
one-dimensional layers in each primitive Hom-space first make this orbit
calculus intrinsic. We then choose arrow representatives for which precisely
the combinatorially zero paths vanish and normalize all equal nonzero paths.
The unbounded reductions are proved by explicit representation-infinite
sources; one finite calculation exhausts overlaps among the resulting
four-object configurations. A final finite induction shows that every
remaining scalar discrepancy comes from rescaling individual arrows. The
only division by `2` occurs when a radical-loop representative `r` is
replaced by `ar+br²` in order to cancel an `r³` term in a loop-square
relation.

## 1. Statement and proof strategy

Let `k` be an algebraically closed field. A basis `B` of a finite-dimensional
`k`-algebra is **normed multiplicative** if it contains a complete set of
primitive orthogonal idempotents and the product of any two members of `B` is
either zero or another member of `B`.

For this paragraph, regard a basic algebra as a category whose objects are its
primitive idempotents and whose morphisms from `x` to `y` form `e_yAe_x`. For
a nonzero morphism `f:x→y`, its **ray** is its orbit under multiplication by
units in `End(x)` and `End(y)`. The rays, together with zero, form a category;
its `k`-linearization has the nonzero rays as a formal basis. A **ray
transversal map** sends each formal ray to one representative of that orbit,
and sends every identity ray to the corresponding primitive idempotent. A
basic algebra is **standard** if some ray transversal map is an algebra
isomorphism. Section 2 proves that ray multiplication is intrinsic.

The purpose of this dossier is to prove the following theorem without using a
classification of representation-finite algebras, a reconstruction theorem
for ray categories, or a multiplicative-basis theorem as an input.

**Theorem A.** Suppose `char(k) ≠ 2`.

1. Every basic finite-dimensional representation-finite `k`-algebra `A` has
   a normed multiplicative basis indexed by all its nonzero rays, including
   the identity rays.
2. If `B` is this basis, then `B ∩ rad(A)^n` is a basis of `rad(A)^n` for
   every `n ≥ 0`.
3. The basis map from the linearized ray category to `A` is an isomorphism.
4. Every finite-dimensional representation-finite `k`-algebra, without a
   basicness assumption, has a normed multiplicative basis compatible with
   every radical power.

Only elementary finite-dimensional algebra, linear algebra, quiver
representations, and the standard foundations of Auslander--Reiten theory are
assumed. The proof-producing finite calculation in Section 7 checks one
four-object equal-path configuration, its possible extra arrows, and the ways
two or three copies can overlap. Sections 4--6 prove by hand that every
configuration submitted to that calculation is one of those encoded inputs.

The argument has four jobs. First, finite type forces the subbimodules of each
primitive Hom-space into one chain. Its successive layers are the rays, so a
ray transversal is already a basis adapted to all radical powers. Second, we
choose arrow representatives for which an arrow path is zero precisely when
its ray product is zero. This makes quotients by sets of rays genuine algebra
quotients. Third, a minimal-counterexample induction and explicit
representation-infinite source categories reduce every remaining equal-path
relation not annihilated by both endpoint radicals to three local corrections:
a loop-square fold, a
loop--arrow--loop bridge, or a four-object diamond. The fold correction is
the sole use of `2⁻¹`; the diamond census is the only computer-assisted finite
exhaustion. Fourth, the remaining proportionality constants form a function
on equal-ray path pairs. A finite induction on alternating ray chains shows
that this function is obtained by rescaling individual arrows. The common
path values then multiply exactly by the ray table.

### Organization

Section 2 proves the endpoint-chain and ray calculus. Section 3 gives one
typed coefficient-retraction test for every finite-type obstruction used
later. Sections 4 and 5 construct a zero-detecting presentation and the
proper-quotient induction. Sections 6 and 7 prove and certify the three local
forms and one simultaneous correction. Section 8 proves exactness of scalar
path discrepancies. Sections 9 and 10 assemble the basis and pass from basic
to arbitrary algebras. Sections 11 and 12 audit dependencies and record the
finite certificates used in the body.

### Conventions and notation

Choose a complete indexed set `(e_x)` of primitive orthogonal idempotents.
We regard `A` as a `k`-category with
`A(x,y)=e_yAe_x`. Paths and morphisms are composed from left to right: if
`f:x→y` and `g:y→z`, then `fg:x→z`. Thus `fg` denotes the ordinary algebra
product `gf`. All ray and path equations below use this convention. In the
ordinary algebra order, every displayed path product must therefore be read
in reverse order.

The sole notational exception is a corner-bimodule expression such as
`(e_yAe_y)(e_yAe_x)(e_xAe_x)`: it denotes the usual left and right algebra
actions, not left-to-right path composition.

All modules used in transfer arguments are right modules; the corner
induction in Proposition 2.1 is written for left modules. A **corner
parameter** is a generator of the radical of a primitive corner. An
**ordinary arrow** is a chosen lift of an arrow of the ordinary quiver, hence
of a class in `rad A/rad²A`.

For a selected finite set of objects, its **relative quiver** is the ordinary
quiver of the corresponding full subcategory. Thus a morphism between two
selected objects is a relative arrow exactly when it does not factor through
a selected object as a product of two nonisomorphisms.

## 2. Endpoint chains and intrinsic ray calculus

This section isolates the elementary local consequence of finite
representation type on which the whole proof rests.

### 2.1. Finite type forces uniserial endpoints

For primitive idempotents `e_x,e_y`, put

```text
R_x=e_xAe_x,             R_y=e_yAe_y,             M_yx=e_yAe_x.
```

**Proposition 2.1.** If `A` is representation-finite, then:

1. `A` has only finitely many two-sided ideals;
2. `R_x ≅ k[t_x]/(t_x^(n_x))` for some `n_x ≥ 1`;
3. the `R_y`--`R_x` subbimodules of `M_yx` form a chain; and
4. if `M_yx ≠ 0`, some `m∈M_yx` satisfies

   ```text
   M_yx=R_y m R_x,             M_yx=R_y m  or  M_yx=mR_x.
   ```

**Proof.** For every two-sided ideal `I`, the right module `A/I` has
annihilator `I`. Thus `A/I ≅ A/J` implies `I=J`. Since a representation-finite
algebra has only finitely many modules of dimension at most `dim_k A`, it has
only finitely many ideals.

Let `R=eAe` be primitive. Induction `Ae⊗_R-` is left adjoint to the corner
functor `e(-)`, and its unit is the canonical isomorphism
`V≅e(Ae⊗_R V)`. A left adjoint whose unit is an isomorphism is fully
faithful. Hence `R` is representation-finite.
It is local with residue field `k`. If `m=rad R` had
`dim_k(m/m²)≥2`, then each projective point `[ℓ]∈P((m/m²)*)` would define a
two-dimensional module with basis `u,v` by

```text
r u=ℓ(r+m²)v,             r v=0             (r∈m).
```

These are pairwise nonisomorphic indecomposable nonsplit self-extensions of
the unique simple module. This contradicts finite type. Thus
`dim_k(m/m²)≤1`. Nakayama's lemma now gives either `R=k`, or a
`t∈m\m²` with `m^i=kt^i+m^(i+1)` for every `i`. Nilpotence shows that
`1,t,…,t^(n-1)` is a basis and `t^n=0`, proving the truncated-polynomial
description.

If `N⊆M_yx` is an endpoint subbimodule, then the ideal `ANA` recovers it in
the `(y,x)` component:

```text
e_y(ANA)e_x=R_y N R_x=N.
```

There are therefore only finitely many endpoint subbimodules. They are the
submodules of `M_yx` over the commutative local algebra
`T=R_y⊗_k R_x^op`. A finite-length module over a local algebra with infinite
residue field has linearly ordered submodules whenever it has only finitely
many submodules: two incomparable submodules would yield two independent
simple lines in their sum modulo their intersection, and hence the projective
line of diagonal simple submodules. Thus the endpoint subbimodules of `M_yx`
form a chain.

The top of this chain module is one-dimensional, so some `m` generates it
over `T`. After dividing `T` by the annihilator of `m`, let `r,s` be the
images of the two corner parameters. The ideals of the resulting commutative
local algebra form a chain, so its maximal ideal modulo its square has
dimension at most one. One of `r,s` generates that maximal ideal. Nakayama
then says that the corresponding endpoint corner maps onto the effective
algebra. Hence that endpoint alone generates `M_yx`. ∎

For `0≠f:x→y`, define its endpoint-generated subbimodule and its radical by

```text
U(f)=End(x) f End(y),
R(f)=rad End(x) f + f rad End(y).
```

We say that the source, respectively target, **controls** a nonzero morphism
`f:x→y` if `U(f)=End(x)f`, respectively `U(f)=fEnd(y)`, in left-to-right
composition. A morphism controlled at both ends is **bitransit**. A morphism
is **full** if `U(f)=A(x,y)`. These properties are unchanged by endpoint
units, so we use the same words for the ray of `f`. A ray is **source-only**
if it is source-controlled but not target-controlled, and **target-only** is
defined dually.

### 2.2. Rays are the successive endpoint layers

Two nonzero morphisms lie in the same **ray** if endpoint units carry one to
the other. There is also a zero ray in every Hom-set. We order nonzero rays
in one Hom-set by their endpoint subbimodules: `ρ<σ` means
`U(ρ)⊊U(σ)`. Proposition 2.2 constructs the intrinsic ray product. After
that construction, an ordinary-arrow path is **stable** when its ray product
is nonzero.

**Proposition 2.2.** The following statements hold.

1. `ray(f)=U(f)\R(f)`. The nonzero rays in `A(x,y)` are the successive
   one-dimensional layers of the endpoint-submodule chain.
2. Rays admit an intrinsic associative composition with zero.
3. Inserting a nonidentity endoray into a nonzero product strictly lowers
   its resulting ray in the preceding order.
4. Every nonidentity ray is a product of irreducible rays and hence has a
   stable ordinary-arrow path.
5. Any transversal of all nonzero rays, with the primitive identities chosen
   for the identity rays, is a
   basis of `A`; its intersection with `rad(A)^n` is a basis of that ideal
   for every `n`.

**Proof.** Proposition 2.1 identifies every cyclic endpoint module with a
cyclic module over a truncated polynomial algebra. Its radical is `R(f)`,
its top is one-dimensional, and its generators are exactly `U(f)\R(f)`.
Units at a controlling endpoint act transitively on these generators. This
proves (1), and choosing one lift of every successive simple layer gives the
basis assertion in (5).

For nonzero `f:x→y` and `g:y→z`, put

```text
D(f,g)=End(x) f rad End(y) g End(z).
```

If the ordinary product `fg` vanishes, define the ray product to be zero.
Otherwise the endpoint subbimodules `D(f,g)` and `U(fg)` are comparable.
If `fg∈D(f,g)`, define the ray product to be zero; otherwise
`D(f,g)⊂R(fg)` and define it to be `ray(fg)`. Changing representatives
inserts a middle unit, so it changes `fg` only by outer units and a term in
`D(f,g)`. The definition is therefore intrinsic.

For associativity, suppose `(ray(f)ray(g))ray(h)` is nonzero. Then
`D(f,g)⊂R(fg)` and `D(fg,h)⊂R(fgh)`. If `ray(g)ray(h)` were zero, multiplying
its middle-radical expression by `f` would put `fgh` in `D(fg,h)`, a
contradiction. Moreover every generator `frgh` of `D(f,gh)` is in
`R(fgh)`: first write `frg` as a sum in
`rad End(x)fg+fg rad End(z)`, and then multiply by `h`. Thus the other
parenthesization is also the ray of `fgh`. The converse implication is dual;
if neither side is nonzero, both are zero. This proves (2).

If a nonidentity endoray `ρ` were inserted internally into a nonzero product,
its representative lies in the middle radical. The resulting product is
therefore in `D(f,g)⊂R(fg)`, strictly below the original ray. This proves
(3).

In the linearized ray category, the radical ideal is generated by a lift of
`rad/rad²`, namely the irreducible rays. Induction on the nilpotent radical
filtration writes every radical basis ray as a linear combination of products
of irreducible rays. Since each such product is zero or one ray and the rays
are linearly independent, one product equals the given ray. This proves (4).

Finally `e_y rad(A)^n e_x` is an endpoint subbimodule and hence a terminal
tail of the chain in `A(x,y)`. Membership is constant on rays, so the chosen
ray representatives lying in that tail form a basis. This completes (5). ∎

The category with these ray Hom-sets and products is denoted `P=ray(A)`.
Proposition 2.2 also gives the cancellation rule used repeatedly below:

```text
λμκ=λνκ≠0          implies          μ=ν.
```

Indeed, if `μ` were a lower endpoint layer than `ν`, the left side would be
obtained from the right side by inserting a nonidentity endoray into a
nonzero product.

## 3. A finite-type obstruction interface

All local contradictions later in the proof use the same mechanism: embed a
small representation-infinite category so that coefficient projection is
natural. This section proves that mechanism once.

An **occurrence** of a finite source category `K` in a target category `C`
means a functor `F:K→C` together with the displayed source objects and
morphisms used to define it. We call the objects of `K` **occurrence
objects**. Distinct occurrence objects, and distinct displayed occurrence
arrows, may have the same images in `C`; equations in an occurrence diagram
are therefore read in `K` before applying `F`. Every obstruction below states
which source paths have nonzero images and then checks coefficient projection
in the target.

### 3.1. Infinite thin sources

For a finite connected acyclic quiver `Q` and a nonzero connected dimension
vector `d≥0`, put

```text
q_Q(d)=Σ_x d_x² - Σ_(a:x→y) d_x d_y.
```

**Lemma 3.1.** If `q_Q(d)≤0`, then `kQ` is representation-infinite.

**Proof.** The representation space of dimension `d` has dimension
`Σ_a d_s(a)d_t(a)`. The base-change group has dimension `Σ_x d_x²`, and
the common scalar subgroup fixes every point. Hence every orbit has dimension
at most `Σ_x d_x²-1`. If `q_Q(d)≤0`, the representation space cannot be a
finite union of orbits. If `kQ` had only finitely many indecomposables,
Krull--Schmidt would give only finitely many modules of the fixed dimension
vector, a contradiction. ∎

For a radical-square-zero quiver, its **separated graph** has a top copy
`x⁺` and a socle copy `x⁻` of every vertex, and an arrow `x→y` gives an
edge `x⁺—y⁻`. An undirected cycle in the separated graph gives a family by
placing `k` at every displayed
vertex, making all but one edge map `1`, and making the remaining edge map
`q∈k×`; the alternating product around the cycle is the isomorphism
invariant. Four edges incident with one separated vertex give a family by
placing `k²` at the centre and taking four labelled kernel or image lines

```text
⟨e₁⟩,  ⟨e₂⟩,  ⟨e₁+e₂⟩,  ⟨e₁+q e₂⟩.
```

The first three lines force every endomorphism to be scalar, and the fourth
records the parameter. Their top--socle realizations are pairwise
nonisomorphic indecomposable modules. Consequently the separated graph of a
representation-finite radical-square-zero algebra is a forest of maximum
degree three.

### 3.2. Natural Hom retractions

We transfer the explicit infinite families above through a functor whenever
coefficient projection splits every Hom-map naturally.

**Lemma 3.2.** Let `F:K→C` be a `k`-linear functor between finite-dimensional
`k`-categories. Suppose each Hom map has a retraction

```text
E_xy:C(Fx,Fy)→K(x,y)
```

natural in both variables. If `K` is representation-infinite, then `C` is
representation-infinite.

**Proof.** Restriction along `F` has left adjoint
`F_!M=M⊗_K C(F-,-)`. Naturality of `E` gives a retraction from
`F*F_!M` to `M` of the adjunction unit. Thus every indecomposable `K`-module
is a summand of the restriction of an extended module. If `C` had only
finitely many indecomposables, their restrictions would have only finitely
many indecomposable summands, contradicting the representation-infinite type
of `K`. ∎

The following coefficient form makes the later finite checks transparent.

**Lemma 3.3 (typed coefficient projection).** Let `K` be a normed thin
category: `End_K(u)=k`, every Hom-space has dimension at most one, and the
product of distinguished basis morphisms is zero or distinguished. Whenever
`K(u,v)≠0`, denote its distinguished morphism by `b_uv`. Let `C` be a
category whose Hom-spaces have fixed bases, and let `F:K→C` be nonzero and
injective on every nonzero source Hom-space. Repeated source objects may have
the same image.

For source morphisms

```text
p:i→u,                    q:v→j
```

and an ambient basis element `θ∈C(Fu,Fv)`, call `(p,θ,q)` forbidden if `p,q`
are not both identities and one of the following holds:

- `K(u,v)=0`;
- `K(u,v)≠0` and `θ≠F(b_uv)`; or
- `K(u,v)≠0` but `p b_uv q=0` in `K`.

Assume that, whenever `K(i,j)=k b_ij`, every forbidden triple satisfies

```text
[F(b_ij)](F(p) θ F(q))=0,                              (3.1)
```

where `[r](h)` denotes the coefficient of the basis element `r` in `h`.
Then the Hom maps of `F` have a natural two-variable retraction.

**Proof.** Define `E_uv:C(Fu,Fv)→K(u,v)` by taking the coefficient of
`1_Fu` when `u=v`, the coefficient of `F(b_uv)` when `K(u,v)=k b_uv`,
and zero when `K(u,v)=0`. Injectivity on each source Hom-space makes this
definition unambiguous even when occurrence objects repeat. It visibly
retracts every Hom map.

By linearity it is enough to check source basis paths `p,q` and one ambient
basis element `θ`. Naturality is the typed equality

```text
E_ij(F(p) θ F(q))=p E_uv(θ) q.                          (3.2)
```

If `p,q` are both identities, this is tautological. If
`θ=F(b_uv)` and the source product is nonzero, functoriality proves (3.2).
If that source product is zero, its image and both sides of (3.2) are zero.
In all remaining cases the right side is zero. If `K(i,j)=0`, so is the
left side by definition; otherwise (3.1) says exactly that its only possible
nonzero coefficient vanishes. These cases exhaust (3.2). ∎

For use in the algebra before quotient induction, take the ray-transversal
bases supplied by Proposition 2.2; later take the standard ray bases of
linearized proper quotients. Thus every finite occurrence below is checked
by a finite list of typed coefficient equations.

The tree occurrences admit a further compression which we shall use
repeatedly.

**Lemma 3.4 (leaf peeling).** Let `K=kQ`, where the underlying graph of the
acyclic quiver `Q` is a tree, and let `F:K→kP` send every source path to a
nonzero ray and no arrow to an identity. At every branching source, for every
ordered pair of distinct outgoing arrows `(a,b)`, require that the image of
each source path beginning with `b` and maximal under right extension not
factor through `F(a)`. Dually, at every branching sink and for every ordered
pair of distinct incoming arrows `(a,b)`, require that the image of each
source path ending in `b` and maximal under left extension not have `F(a)` as
a right factor. Then the coefficient projection of Lemma 3.3 is natural.

**Proof.** If (3.1) fails, choose a forbidden equality

```text
F(p) θ F(q)=F(ν)≠0                                    (3.3)
```

minimizing the total source lengths. The tree has a unique source path `ν`
between its endpoints. If `p` is nonidentity and `p,ν` begin with the same
arrow `a`, write `p=ap'` and `ν=aν'`. All terms in (3.3) are ray-basis
elements and the product is nonzero, so Proposition 2.2 cancels the common
ray `F(a)` and gives

```text
F(p') θ F(q)=F(ν').
```

The ambient middle basis element `θ` and its source Hom-slot have not
changed. Hence the first two forbidden conditions remain forbidden. The
shortened triple can cease to be forbidden only if `θ=F(b_uv)` and
`p'b_uvq=ν'`; restoring `a` then gives `pb_uvq=ν`, so the original triple
was the genuine source factorization and was not forbidden. This also covers
the case in which the shortened outside context becomes trivial. Minimality
therefore forces `ν` to begin along another branch.
Extend it maximally to `νt`. Then

```text
0≠F(νt)=F(p) θ F(qt)
```

factors the maximal branch image through the wrong first arrow, contrary to
the hypothesis. If `q` is nonidentity, the dual argument uses its last arrow.
At least one of `p,q` is nonidentity, so all forbidden triples are excluded.
Lemma 3.3 applies. ∎

## 4. A presentation which detects every zero ray path

The first global construction makes the zero relations literal. This is the
essential bridge between the algebra and quotient induction in its ray
category.

### 4.1. Singular products

Choose arbitrary representatives of the ordinary-quiver arrows. Recall that
a path is stable when its ray product is nonzero. A ray-zero path is **universally
zero** if it evaluates to zero for every same-ray choice of its arrows, and
**singular** otherwise. A singular path is **critical** if deleting its first
or last arrow leaves a stable path.

**Lemma 4.1.** Let `φ:x→y` and `ψ:y→z` be nonzero rays with
`φψ=0`. Suppose some representatives `f∈φ` and `g∈ψ` satisfy
`fg≠0`. Then `φ` is target-controlled but not source-controlled, while `ψ`
is source-controlled but not target-controlled. There are representatives
`f'∈φ`, `g'∈ψ` with `f'g'=0`. If `φ,ψ` are ordinary-arrow rays
and `f,g` are chosen ordinary-arrow lifts, the new representatives may be
chosen congruent to `f,g` modulo `rad²A`.

**Proof.** If the source controlled `f`, every middle unit could be moved
through `f` to a source unit; if the target controlled `g`, it could be moved
through `g` to a target unit. In either case vanishing could not depend on
the representatives. Proposition 2.1 therefore says that `f` is controlled
only at its target `y` and `g` only at its source `y`.

By the definition of zero ray product, `fg` lies in
`End(x)f rad End(y)g End(z)`. Moving the outer factors through the two
controlling endpoints writes

```text
fg=frg                         for some r∈rad End(y).
```

Thus `f'=f(1-r)` and `g'=g` have zero product, and `1-r` is a unit, so they
represent `φ,ψ`. If `φ` is an ordinary-arrow ray and `f` is an
ordinary-arrow lift, then `fr∈rad²A`; hence `f'≡f (mod rad²A)`, while
`g'=g`. ∎

The next lemma bounds both the second corner layer and the dimension of the
middle sandwich for an inward pair.

**Lemma 4.2 (inward-pair bound).** Suppose `f:b→c` is target-only and `g:c→a` is
source-only. If `rad End(c)=(t)`, then

```text
f t²=0  or  t²g=0,             and             dim_k f End(c) g≤1.
```

**Proof.** It is enough first to take full Hom generators `μ,ν`. One-way
control gives the four estimates

```text
rad End(b) μ ⊆ μt²End(c),        A(c,b)μ⊆(t²),
ν rad End(a) ⊆ End(c)t²ν,        νA(a,c)⊆(t²).
```

For example a first `t`-coefficient in `hμ` would give, after a unit change,
`hμ=t` and hence `μt=(μh)μ`, making the source control `μ`.

Assume `μt²≠0≠t²ν`. If the outer ray product is nonzero, use the acyclic
four-arm source

```text
                 u
                 | t
                 v
l --μ→           c --ν→ r
                 | t
                 v
                 d.
```

Here `u,c,d` are distinct occurrence objects, all mapped to the ambient
object `c`; the vertical occurrence arrows both map to the corner parameter
`t`. The objects `l,r` map to `b,a`, respectively.

Its dimension vector is `2` at the centre and `1` on the four leaves, so its
Tits value is zero. Coefficient projection retains, in their typed slots,

```text
μ, ν, t, μν, μt, tν, t².
```

The only exceptional coefficients are

```text
[t](hμ),       h∈A(c,b);       [t](νq),       q∈A(a,c);
[μν](μrν),     r∈rad End(c).
```

The displayed estimates kill the first two, and the definition of a nonzero
ray product kills the third. Lemmas 3.1--3.3 contradict finite type.

If the outer ray product is zero, Lemma 4.1 lets us choose `μν=0`. The return
products now lie in the third corner-radical power, since a term of exact
corner order two would
contradict `μt²≠0` or `t²ν≠0` after multiplying by the other arm. Use the
seven-object thin category

```text
u --ν→ u'          l --μ→ c --ν→ r
| t                         | t
v                           v
c                         d ←μ-- l',
```

The seven occurrence objects are `u,u',c,l,r,d,l'`; the objects `u,c,d`
all map to the ambient `c`, the two arrows marked `t` map to its corner
parameter, `l,l'` map to `b`, and `u',r` map to `a`.

with the sole relation on `l→c→r`, whose image is `μν=0`. For dimensions
`3` at the centre, `2` at two
adjacent vertices, and `1` at the other four, its relation variety has
dimension `21` while every orbit has dimension at most `20`. Coefficient
projection retains `ν,t,tν,t²,μ,μt` in the typed slots. Its only exceptional
coefficients are

```text
[μt](sμ),       s∈rad End(b);       [tν](νv),       v∈rad End(a);
[t](hμ), [t²](hμ),       h∈A(c,b);
[t](νq), [t²](νq),       q∈A(a,c).
```

The first line is killed by the one-way endpoint estimates and the last two
by the improved return estimates. Again Lemma 3.2 contradicts finite type.

Thus one square-depth arm vanishes. If, for example, `μt²=0`, the four
one-way estimates show that both outer endpoint radicals annihilate
`μEnd(c)ν`; if `t²ν=0`, use the dual calculation. This sandwich lies in the
endpoint socle of `A(b,a)`, which has dimension at most one because its
endpoint subbimodules form a chain.

It remains to justify the passage from arbitrary `f,g` to full generators.
For a full generator `μ` of `A(b,c)`, divide the two endpoint corners by
their annihilators on `μ`. The resulting cyclic bimodule is
`k[z]/(z^L)`. If the source and target radical parameters act on it with
leading terms `z^p` and `z^q`, then `min(p,q)=1`: together their images
generate `(z)`. On every layer `z^j k[z]/(z^L)`, with at least two lower
layers still present, source control is equivalent to `p=1` and target
control to `q=1`. Hence a target-only `f` satisfying `ft²≠0` forces
`q=1<p`; the full generator `μ` is target-only as well. Moreover, up to an
endpoint unit, `f=μt^j`, so `ft²≠0` implies `μt²≠0`. Dually, a source-only
`g` with `t²g≠0` comes from a source-only full generator `ν` with
`t²ν≠0`. This contradicts the full-generator case. Therefore the displayed
square-depth alternative holds for `f,g`, and
`fEnd(c)g⊆μEnd(c)ν` gives the dimension bound. ∎

### 4.2. Critical paths have length two

The transit estimate now propagates the inward controls along a minimal
singular path and leaves only one adjacent pair.

**Proposition 4.3.** Every critical singular path has length two.

**Proof.** Let `α₁⋯α_n:x₀→x_n` be critical and choose arrow values
`a₁,…,a_n`. At the cut `x_i`, put

```text
P_i=a₁⋯a_i rad End(x_i) a_(i+1)⋯a_n       (0<i<n).     (4.1)
```

Every proper subpath of either stable end deletion is stable. Thus the
prefix and suffix at every cut are nonzero rays with zero singular product;
Lemma 4.1 makes the prefix target-only and the suffix source-only at `x_i`.
Choose one system of representatives with zero full value and one with
nonzero full value, and pass between them one arrow at a time. Telescoping
the first step at which zero changes to nonzero gives a nonzero term with one
inserted endpoint radical. Hence `P_m≠0` for some cut `m`.

Suppose `P_i≠0` and `i>1`. Then

```text
a_i rad End(x_i) a_(i+1)⋯a_n≠0.                         (4.2)
```

If `α_i` were not source-controlled, it would be target-only, while the
suffix beginning at `α_(i+1)` is source-only. Lemma 4.2 would make the
space between them at most one-dimensional. Its nonzero radical sandwich
would then be the whole space, so the stable subpath `α_i⋯α_n` would belong
to its middle-radical sandwich and have zero ray product, a contradiction.
Thus `α_i` is source-controlled. Dually, if `i<n-1`, then `α_(i+1)` is
target-controlled. Source control transports the radical in (4.1) one cut
to the left, giving `P_i⊆P_(i-1)`; target control transports it one cut to
the right, giving `P_i⊆P_(i+1)`. Starting from `P_m`, all `P_i` are nonzero.
For `1<i<n`, the two neighboring cuts then show that `α_i` is controlled at
both ends.

Assume `n≥3`. Contract the stable interior to
`δ=α₂⋯α_(n-1):c→d`, with outer arrows `α:b→c` and `β:d→a`.
The first and last cut say that `α` and `αδ` are target-only, while `δβ`
and `β` are source-only. The nonzero sandwiches show that neither `αδ` nor
`δβ` lies in its endpoint socle. If, for instance, a full source-controlled
generator `γ` of `A(c,a)` satisfied `δβ=rγ` with a radical `r`, then the
first sandwich would give a nonzero product `αr'rγ` with two successive
middle radical factors, contradicting Lemma 4.2 for the inward pair
`(α,γ)`. Hence `δβ` is full; dually `αδ` is full.

Every arrow in `δ` is bitransit, so their stable product is bitransit. If
`δ` were a proper endpoint layer of a full generator, a radical factor on
the source would make `δβ` nonfull, and a radical factor on the target would
make `αδ` nonfull. Therefore `δ` itself is full. A factorization of `δ`
through `a` would, using source-control of `δβ` and transport through the
bitransit `δ`, put `δ` in its proper endpoint radical; the dual argument
excludes a factorization through `b`. Endpoint factorizations are already in
that radical. Thus `δ` is an arrow in the four-object relative quiver.
Choose compatible corner parameters `σ,ρ` with `σδ=δρ`. The nonzero cut
sandwiches give `ασ≠0` and `ρβ≠0`.

There is no first-layer reverse across `δ`. Otherwise a return `h:d→c` can
be normalized so that `δh=σ` and `hδ=ρ`. The arrow `h` is full and bitransit.
It factors through neither outer endpoint: such a factorization would put
`δh=σ` or `hδ=ρ` in the second corner layer by the one-way return estimate.
Hence it is a relative arrow. Use the typed tree

```text
c₁ --δ→ d₀ --β→ a
          | h
          v
b  --α→ c₀ --δ→ d₁.
```

Put dimension `2` at `d₀,c₀` and `1` at the leaves. Its Tits value is zero.
Project onto all nine nonzero path images. Every naturality equation in which
the middle basis element is a displayed source-path image and the full source
composite is nonzero follows directly from functoriality. After removing
those equations, Lemma 3.3 asks only for

```text
[σ](qα)=0,       q∈A(c,b);       [h](qα)=0,       q∈A(d,b);
[h](βq)=0,       q∈A(a,c);       [ρ](βq)=0,       q∈A(a,d).
```

The outer equations are the one-way return estimates; the two `[h]`
equations hold because a nonzero `h`-coefficient would put the product in the
full ray of `h` and would therefore factor `h` through the displayed outer
object, contrary to relativity. Lemmas 3.1--3.3 contradict finite type.
Therefore

```text
[σ](δA(d,c))=0,             [ρ](A(d,c)δ)=0.
```

Now use the eight-object thin category

```text
                         d₁ --β→ a₁
                         | ρ
                         v
b₀ --α→ c₀ --δ→ d₀ --β→ a₀
             | σ
             v
       b₁ --α→ c₁,
```

with the sole relation on the central path `αδβ=0`. Give `c₀,d₀`
dimension `3`, `c₁,d₁` dimension `2`, and the four leaves dimension `1`.
The seven arrow matrices have dimension `31`. On the open set where the
first column and its image through the central matrix are nonzero, the one
scalar relation leaves a constructible subset of dimension `30`; every orbit
has dimension at most `29` because common scalars act trivially.

Project onto the eleven nonzero source paths. The complete nonformal part of
the Lemma 3.3 table is

```text
[ασ](sα)=0,       s∈rad End(b);       [σ](hα)=0,       h∈A(c,b);
[ρβ](βv)=0,       v∈rad End(a);       [ρ](βq)=0,       q∈A(a,d);
[σ](δr)=0,        r∈A(d,c);           [ρ](rδ)=0,       r∈A(d,c).
```

The first four are the one-way endpoint and return estimates; the last two
are the reverse coefficients just excluded. Thus coefficient projection is
a natural Hom retraction and transfers the representation-infinite source to
`A`, a contradiction. Hence `n=2`. ∎

To correct all singular pairs independently, we must now show that distinct
critical pairs do not ask us to change the same arrow.

**Proposition 4.4.** Distinct singular paths of length two share no arrow.

**Proof.** An arrow cannot occur second in one singular pair and first in
another, because Lemma 4.1 would make both endpoints fail to control it.
Suppose two pairs share their first arrow: `αβ` and `αγ`. Choose
representatives with both products zero. If `rad End(m)=(t)` at the common
vertex, Lemma 4.2 and singularity give

```text
αtβ≠0,  αtγ≠0,          αt^qβ=αt^qγ=0  for q≥2.
```

Multiplying a hypothetical factorization of `tβ` through `γ` by `α` gives
zero on one side and a nonzero multiple of `αtβ` on the other. Thus `tβ`
and `tγ` do not factor through the opposite direct arms.

Use the six-object tree

```text
             u --β→ y₁
             |--γ→ z₁
             | t
             v
             d --β→ y₂
              --γ→ z₂.
```

Put dimension `2` at `u,d` and `1` at the leaves. Its Tits value is zero.
Projection onto the seven nonidentity source paths has exactly the following
nonformal coefficient equations:

```text
[tβ](βv)=0,   v∈rad End(y_β);     [tγ](γw)=0,   w∈rad End(y_γ);
[t](βq)=0,    q∈A(y_β,m);         [t](γr)=0,    r∈A(y_γ,m);
[tβ](γu)=0,   u∈A(y_γ,y_β);       [tγ](βv)=0,   v∈A(y_β,y_γ).
```

The first four are the one-way endpoint and return estimates; the last two
are the cross-factor exclusions. Lemmas 3.1--3.3 contradict finite type.
Duality treats a shared second arrow. ∎

### 4.3. Simultaneous zero detection and deep equal-ray paths

Call a nonzero ray `r:x→y` **deep** if multiplication by every nonidentity
endoray at either endpoint is zero.

**Theorem 4.5.** Ordinary-arrow representatives can be chosen so that a path
evaluates to zero exactly when its ray product is zero. For the same choice,
any two stable paths representing one deep ray have nonzero proportional
values.

**Proof.** Every singular path contains a minimal critical contiguous
subpath, hence a singular adjacent pair by Proposition 4.3. Proposition 4.4
makes all singular adjacent pairs arrow-disjoint. Apply Lemma 4.1
independently to each pair. Universally zero paths remain zero, singular paths
contain one of the killed factors, and stable paths remain nonzero by the
definition of ray composition.

Zero detection says that the value of a path for a
deep ray is annihilated by both endpoint radicals. The endpoint socle in
`A(x,y)` is one-dimensional by Proposition 2.1. Hence any two nonzero path
values for the deep ray are proportional. ∎

## 5. Ray ideals, algebra quotients, and low zigzags

The zero-detecting presentation makes quotient induction noncircular. It also
separates the two kinds of equal-path problem: deep rays are already scalar,
whereas nondeep rays require local normalization.

### 5.1. Interlacing and essential contours

Two stable paths are **equipollent** if they have the same nonzero ray. They
are elementarily **interlaced** if they have the form

```text
aub,             avb,
```

where `u,v` are equipollent and at least one outside context `a,b` is
nonidentity. Interlacing is the equivalence relation generated by these
replacements. A **contour** is a pair of equipollent paths; it is
**essential** if its two sides are not interlaced.

If the two inner path values in an elementary interlacing are proportional,
the two outer path values are proportional by associativity. Induction on the
total length of the outside contexts therefore propagates proportionality
inside each interlacing class. Two paths from different interlacing classes
are, by definition, the sides of an essential contour. Theorem 4.5 already
treats those whose common ray is deep. Consequently it is enough to normalize
the nondeep essential contours.

### 5.2. Ray ideals lift to algebra ideals

We first turn a combinatorial ray ideal into an ordinary algebra ideal; this
is what makes the later minimal-counterexample quotients legitimate.

An **ideal** `I` of the ray category `P` consists in each Hom-set of zero and
some nonzero rays, and is closed under every defined left and right ray
product: if `r∈I` and `λrκ≠0`, then `λrκ∈I`. The quotient `P/I` is
the Rees quotient which replaces every ray in `I` by zero.

**Proposition 5.1.** Let `I` be a proper ideal of `P=ray(A)` and use the
zero-detecting presentation of Theorem 4.5. There is a two-sided ideal `J_I`
of `A` such that

```text
ray(A/J_I) ≅ P/I.
```

**Proof.** In each Hom-chain, a ray ideal is a terminal tail: if it contains
a ray, ideal closure contains every lower endpoint layer. Choose one path
value `b_r` for every nonzero ray and let `J_I` be the span of the `b_r` with
`r∈I`. This subspace is intrinsic because it is the corresponding terminal
endpoint subbimodule.

Multiply two ray-transversal elements, one indexed by a ray in `I`. If the
ray product is zero, zero detection makes the ordinary product zero. If it
is nonzero, its leading ray lies in `I` and every lower term lies in the same
tail. Hence `J_I` is a two-sided ideal. The surviving ray layers and their
leading products are exactly those of the Rees quotient `P/I`. ∎

We now prove parts 1--3 of Theorem A. Block decomposition reduces them to the
basic connected case. Assume those parts fail there and choose a basic
connected counterexample `A` of minimal dimension. Every nonzero proper ray quotient is
the ray category of the smaller representation-finite algebra `A/J_I`.
Minimality gives parts 1--3, and hence standardness, for that quotient.
Thus

```text
k(P/I) is representation-finite for every 0≠I⊊P.        (5.1)
```

A finite ray category satisfying (5.1) will be called **mild**. Notice that
standardness of `A` has not been assumed: it is used only for smaller honest
algebra quotients.

### 5.3. Low zigzags

A **zigzag** is a finite or one-sided infinite typed sequence of nonzero rays

```text
z_(i-1) ←σ_i-- x_i --ρ_i→ z_i                    (i=1,2,…)
```

such that `σ_i,ρ_i` are incomparable by factorization at their common source
and `ρ_i,σ_(i+1)` are incomparable by factorization at their common target.
The displayed `x_i,z_i` are occurrence objects and need not have distinct
images in `P`. A finite zigzag is a **crown** when its two ends are identified
and the same two incomparability conditions hold cyclically. A nonidentity
ray is **profound** if every defined multiplication by an irreducible ray on
either side is zero. A zigzag is **low** if none of its displayed rays is
profound.

**Proposition 5.2.** A finite mild ray category has no infinite low zigzag.

**Proof.** First suppose `kP` is representation-finite. A crown is the image
of a radical-square-zero even cycle, or of the two-arrow Kronecker category
in length two. Let `K_n` denote that radical-square-zero source category and
map its displayed arrows to the crown rays. Since `K_n` has no composable
nonidentity arrows, a forbidden coefficient in Lemma 3.3 can arise only when
multiplication through a displayed arrow returns another displayed ray. At a
source or sink this is one of the four neighboring factorizations excluded
by the crown definition. A factorization through the same occurrence arrow
is the legitimate source factorization, while a nonidentity self-sandwich
lies strictly below that arrow and cannot return to it by radical nilpotence.
Thus coefficient projection is natural. Lemmas 3.2 and 3.3 transfer the
explicit cycle or Kronecker family of Section 3.1 and exclude the crown.

Now let `P` be mild and suppose it contains a low crown. Extend one crown ray
on either side as long as a nonzero irreducible multiplication is possible.
Finiteness and radical depth make this process stop at a profound ray `ω`.
Because the crown is low, `ω` is not a crown ray. Its generated ideal consists
of `ω` alone among nonzero rays, so the crown survives in the proper quotient
`P/⟨ω⟩`. This contradicts the first paragraph and mildness.

Finally, an infinite low zigzag in a finite ray category repeats a ray at the
same parity. The segment between two equal occurrences closes to a low crown,
including the two-arrow case. ∎

## 6. The local structure of nondeep contours

Proposition 5.2 supplies the finiteness needed to follow successive
factorizations until they stop. We now use it to show that every nondeep
essential contour has one of three explicit local forms. For each form we
identify one or more arrows whose representatives can be changed without
destroying the zero relations already made literal; these selected arrows
are the **correction carriers**. No classification of the algebra is needed.

We first isolate the endpoint calculation repeatedly used in this section.

**Lemma 6.0 (endpoint valuation).** Let `G:x→y` be a full generator of an
endpoint-chain Hom-space. After quotienting the two corner rings by their
annihilators on `G`, choose parameters `σ,ρ`. There is one effective
parameter `z` and positive integers `p,q` such that, up to units,

```text
σG=z^pG,                    Gρ=z^qG,                    min(p,q)=1.
```

Consequently every nonzero ray in the Hom-chain is uniquely `z^jG` up to
endpoint units; call `j` its **endpoint depth**. If the
target controls `G` and `uG=Gρ≠0` for a nonidentity source endoray `u`, then
`p=q=1`, `u` is the first source parameter, and `G` is bitransit.

**Proof.** Evaluation identifies the endpoint-generated bimodule with a
cyclic module whose effective algebra is `k[z]/(z^L)`. The images of the two
corner radicals generate `(z)`, giving the displayed leading powers and
`min(p,q)=1`. Its submodules are exactly the tails `(z^i)`, so endpoint
depth is unique. Multiplying a fixed Hom-layer by an effective endpoint power
adds the corresponding exponents whenever the product is nonzero. Under target
control `q=1`. If `u=σ^m` and `uG=Gρ`, then `mp=q=1`, so
`m=p=1`. ∎

### 6.1. A decisive endpoint factor

Let an essential nondeep contour have common ray

```text
r=γα=δβ:x→y,
```

where `α:z→y` and `β:t→y` are its distinct terminal arrows. Orient it so
that the target controls the Hom-chain and

```text
μ=rρ≠0
```

for the first target parameter `ρ`. The quotient `P'=P/⟨μ⟩` has
representation-finite linearization.

**Lemma 6.1 (endpoint factor).** At least one of the following holds:

1. `ρ` factors through `α` or `β`;
2. `r` is controlled at both endpoints, and the first source parameter
   `σ∈P(x,x)` satisfies `σ=γu` or `σ=δv` for a nonidentity ray of the
   indicated type.

**Proof.** Assume that neither conclusion holds. We give the complete finite
reduction.

Every proper divisor of `μ` survives in `P'`. Indeed, if
`0≠μ=asb`, with a nonidentity outside factor, and `s=cμd`, then
`μ=(ac)μ(db)` is a proper radical multiple of itself; iteration contradicts
nilpotence. Equalities between surviving rays in a Rees quotient are
unchanged equalities in `P`.

The rays `α,β,αρ,βρ` survive because `γαρ=μ=δβρ`.
Suppose `ρ²≠0` in `P'`. Unfold one incoming and one outgoing occurrence
of `ρ` together with `α,β` as the occurrence four-star

```text
z --α→ y₀ ←ρ-- y₁,          t --β→ y₀ --ρ→ y₂,
```

where `y₀,y₁,y₂` all map to `y`. The only wrong-branch
factorizations in Lemma 3.4 are

```text
ρ=uα,  ρ=vβ;        α=wρ,  β=sρ;        α and β factor mutually.
```

The first pair is conclusion 1, the second pair factors an ordinary arrow
through a nonidentity loop, and the last pair contradicts irreducibility or
noninterlacement. Hence the coefficient projection is natural. The
center-`2`, leaf-`1` vector has Tits value zero, contradicting finite
type of `kP'`. Therefore `ρ²=0` in `P'`.

Apply the same four-star test to the four incoming rays
`α,β,αρ,βρ`. The arrows `α,β` cannot factor through a longer ray, and
they do not factor through each other. The complete residual list is

```text
αρ=τα,       αρ=φβ,       βρ=ψα,       βρ=χβ.           (6.1)
```

If none held, Lemmas 3.1--3.4 would again split a representation-infinite
four-star into `kP'`. Interchanging the two branches reduces (6.1) to

```text
(I)  αρ=τα,    τ:z→z;          (II) αρ=φβ,    φ:z→t.   (6.2)
```

The equality `ρ²=0` also holds in `P`. Otherwise
`ρ²=a(rρ)b=(ar)ρb`. In the corner at `y`, write
`ar=ρ^i`, `b=ρ^j`. The factor `ar` is radical, so `i≥1`;
uniqueness of endpoint depth gives `i=1,j=0`. Thus `ρ=ar`, and the two
expressions `r=γα=δβ` factor `ρ` through both terminal branches,
contrary to the standing assumption.

We also record a source-layer consequence. If a nonidentity endoray `u` at
`x` satisfies `ur=rρ`, Lemma 6.0 says that `u` is the first source
parameter `σ` and `r` is bitransit. If `σ` factors through `γ` or
`δ`, conclusion 2 holds.

**State (I).** Assume `αρ=τα`. The following four substitutions will be
used repeatedly:

```text
τ=αh       gives ρ=hα;                  α=τh contradicts irreducibility;
τ=hγ       gives conclusion 2;          γ=hτ gives μ=0 through ρ²=0.
```

Also `γ,δ` do not factor through each other, since such a substitution in
`γα=δβ` interlaces the contour. If `βρ=ψα`, the four rays
`β,ψ,τ,α` form a crown in `P'`; its only remaining neighbor
factorizations are `ψ=βh`, `ψ=hτ`, and `τ=hψ`, which give,
respectively, `ρ=hα`, `β=hα`, and `α=hβ`. If
`βρ=ψβ`, the six rays `β,ψ,δ,γ,τ,α` form a crown; its remaining
factorizations `ψ=βh`, `ψ=hδ`, and `δ=hψ` give conclusion 1,
conclusion 2, or `μ=0`. All rays are proper divisors of `μ`; the displayed
outside context gives each a nonzero multiplication by an adjacent arrow, so
both crowns are low. Proposition 5.2 excludes them. Hence `βρ` factors through neither
terminal branch.

Now use the following hereditary oriented occurrence tree. Distinct
occurrence vertices may have the same image in `P`.

```text
v₀ ←δ-- v₁ --γ→ v₂ ←τ-- v₃ --α→ v₄ ←ρ-- v₅ ←β-- v₆,
                              ↑
                              γ
                              u.
```

Its three length-two source-path images are `γτ,r=γα,βρ`, all proper
divisors
of `μ`. Lemma 3.4 reduces the complete table to one unexcluded equation:

```text
γτ=ξγ.                                                  (6.3)
```

Indeed, the wrong branches at the contour fork interlace the contour; those
at `τ,α` are the four substitutions above; those at the final sink are
the two excluded returns of `βρ`; and the reverse of (6.3) factors
`γ` through `τ`. If (6.3) failed, the tree's arm lengths
`(3,3,1)` and null vector

```text
(4; 3,2,1; 3,2,1; 2)
```

would contradict finite type. Thus (6.3) holds and `μ=ξr`.

Use next

```text
v₀ ←δ-- v₁ ←ξ-- v₂ --γ→ v₃ ←τ-- v₄ --α→ v₅ ←ρ-- v₆ ←β-- v₇,
                 |
                 δ
                 v
                 u.
```

The complete residual table at its three-branch source is

```text
δ=ξh₁,        γ=ξh₂,        ξδ=δh₃,        ξδ=γη.       (6.4)
```

All other branch checks are the exclusions just listed. Substituting the
first two equations in `μ=ξr=rρ` gives `μ=0` through `ρ²=0`;
the third gives the excluded return `βρ=h₃β`; the fourth gives
`αρ=ηβ`. The tree has arm lengths `(2,5,1)` and null vector

```text
(6; 4,2; 5,4,3,2,1; 3),
```

so one row of (6.4) must hold and only the last survives. Finally unfold the
three paths `γτ,γη,γα` as a four-star. All branch failures except
`τ=ηq` are the preceding irreducibility and endpoint-factor alternatives.
That last equation gives
`ηqα=τα=αρ=ηβ`, so cancellation factors the arrow `β` through
`α`. This contradiction excludes state (I).

**State (II).** Assume `αρ=φβ` and that neither branch has a
self-return, meaning that no endorays `τ,χ` satisfy `αρ=τα` or
`βρ=χβ`. Use the first tree
above with `φ` in place of `τ` and its left arm oriented as

```text
v₀ ←γ-- v₁ --δ→ v₂ ←φ-- v₃ --α→ v₄ ←ρ-- v₅ ←β-- v₆,
                              ↑
                              γ
                              u.
```

All source paths survive. The branch checks reduce to

```text
γφ=ξδ.                                                  (6.5)
```

For example, `δ=hγφ` gives `μ=0`, while a factorization at the
`φ,α` fork gives conclusion 1 or contradicts irreducibility. The same
`(3,3,1)` null vector forces (6.5), and hence `μ=ξr`. Lemma 6.0
identifies `ξ` with the first source parameter; it factors through neither
contour branch by assumption.

The second tree is

```text
v₀ ←γ-- v₁ ←ξ-- v₂ --δ→ v₃ ←φ-- v₄ --α→ v₅ ←ρ-- v₆ ←β-- v₇,
                 |
                 γ
                 v
                 u.
```

Its three-branch residual table is

```text
δ=ξq₁,        γ=ξq₂,        ξγ=δq₃,        ξγ=γq₄,     (6.6)
```

together with the final-sink alternative `βρ=ηα`. The first two rows
give `μ=0`; the third is precisely the reverse cross after cancellation;
the fourth is the self-return state already excluded. Thus the
`(2,5,1)` null vector forces

```text
βρ=ηα,                    ξγ=δη.                        (6.7)
```

The second equality follows by comparing
`μ=ξγα=δηα` and canceling the common terminal arrow.

The six rays `γ,δ,φ,α,β,η` now form a crown in `P'`. Its six
neighboring pairs are exhausted as follows: at the original contour source,
factorization interlaces `γα` and `δβ`; at the `δ,φ` pair it gives
conclusion 2 or `μ=0`; at `φ,α` it gives conclusion 1 or
irreducibility failure; at `α,β` it contradicts irreducibility; at
`β,η` it gives conclusion 1 or irreducibility failure; and at
`η,γ` it gives conclusion 2 or `μ=0`. Every ray is a proper divisor of
`μ`, and the corresponding outside context supplies a nonzero adjacent-arrow
multiplication. Thus the crown is low. Proposition 5.2 excludes it in the representation-finite
quotient. This contradiction excludes state (II), and the lemma follows. ∎

### 6.2. Three coarse shapes

We now derive the geometric consequences of Lemma 6.1. The following proof
is arranged so that every unbounded path is reduced before the finite
calculation in Section 7 begins.

A **fold** is an essential contour at one object with one side a positive
power of the corner parameter; it has order two when that side is `r²`. A
**bridge** is an essential contour between distinct objects of the form
`σ^b g∼gρ^a`, where `g` is the full connecting Hom ray. If
`σg=gρ^q`, the integer `q` is its ramification exponent; the bridge is
**unramified** when `q=1`, equivalently when `g` is bitransit.
A path is **simple** if no object occurs twice along it.

**Proposition 6.2.** Every nondeep essential contour is, up to reversal and
interlacement, one of:

1. an order-two fold `r² ∼ u` at one object;
2. an unramified bridge `sg ∼ gt` between two objects; or
3. two simple, internally disjoint paths with common full ray, every proper
   segment of each path being a full Hom generator.

**Proof.** We give the reductions in order.

**Primitive bridge exponent.** If a full generator `g:x→y` transports
corner parameters by

```text
sg=gt^q≠0,
```

and an essential contour compares `s^b g` with `g t^a`, Lemma 6.0 gives
`a=qb`. If `b≥2`, successive replacements of the rightmost copy of `sg`
interlace the two sides. Thus `b=1` and `a=q`.

Assume `q≥2`. Pass to the opposite category and interchange the endpoint
names. The primitive contour then has the dual form

```text
s^qg ∼ gt,                    q≥2.
```

Write a stable connecting path as `g=βg'`, with `β` its first arrow.
Nondeepness implies `s^(q+1)g≠0`: this is direct
for a surviving source extension, and follows as a prefix of
`gt²=s^(2q)g≠0` for a surviving target extension. In the quotient by
`⟨s^(q+1)g⟩`, use the following two-centre four-leaf occurrence. All four
objects on the horizontal spine map to the source of `g`; the two lower
leaves map to the target of its first arrow `β`:

```text
u₀ --s→ u₁ --s→ u₂ --s→ u₃
            |β       |β
            v        v
           v₁       v₂.
```

The middle `s` is the central edge; its four incident branches are labelled
`s,β,s,β`. Its nontrivial path images include

```text
s²,        s³,        sβ,        s²β,
```

all proper divisors of the killed ray. Lemma 3.4 gives the complete branch
table

```text
β=sh₁,        s=βh₂,        s²=βh₃,        sβ=βh₄.      (6.8)
```

The first row contradicts irreducibility. The middle rows replace an initial
`s`-power by a path beginning with `β`; after cancellation against the
other contour side this is a proper interlacement. Repeated use of the last
row similarly moves every `s` past `β` and creates the same common
boundary. Thus every row is impossible. The two central weights `2` and
four leaf weights `1` have Tits value zero, contradicting finite type.
Hence a genuine bridge has `q=1` and `g` is bitransit.

For a pure corner power `s^n∼βhδ`, use the same two-centre tree with the
two `β`-leaves replaced by the initial arrow `β` leaving the base and the
terminal arrow `δ` entering it; orient the three consecutive `s`-occurrences
so that both boundary arrows are outer branches. If `n≥3`,
all source paths survive in the quotient by `⟨s^(n+1)⟩`, and the complete
branch table is

```text
β=sh₁,        s²=βh₂,        δ=h₃s,        s²=h₄δ.      (6.9)
```

The first and third rows contradict irreducibility; the second and fourth
replace the initial or terminal `s²` and properly interlace the contour.
The same null vector gives a contradiction. Therefore a fold has exponent
exactly two.

Suppose now `r²∼u=βhδ`. Nondeepness gives `r³≠0`. If the seam `δβ` were
nonzero, the mixed four-star with arms `r,δ` entering and `r,β` leaving would
have all four length-two paths nonzero. Its only four branch failures are

```text
β=rη,       r=βη,       δ=ηr,       r=ηδ.
```

The first and third contradict irreducibility; the other two interlace the
fold. The central `2`, leaf `1` null vector and Lemma 3.3 therefore give a
contradiction. Hence `δβ=0`. Zero detection gives `u²=0`, so `r⁴=0`; thus

```text
r³≠0,                  r⁴=0.                            (6.10)
```

**Common cuts.** First prove that the connector of an unramified bridge
`σg=gτ` is one ordinary arrow. Write `g:x→y`. Suppose a reverse ray
exists and take a full generator `h:y→x`. In the full two-object corner
`B=(e_x+e_y)A(e_x+e_y)`, both `g` and `h` are relative arrows. This corner is
representation-finite: for a right `B`-module `X`, induction to `A` and
restriction back give

```text
(X⊗_B (e_x+e_y)A)(e_x+e_y)≅X,
```

so every indecomposable `B`-module occurs among the restrictions of the
finitely many indecomposable `A`-modules. If `σ,τ` are relative loops, then
in `B/rad²B` the four arrows `σ,g,τ,h` form the separated cycle

```text
x⁺—y⁻—y⁺—x⁻—x⁺,
```

contradicting Section 3.1. Otherwise, say `σ` is not a relative loop. Its
first corner-radical ray factors through the other object, so `σ=ga` for
some `a:y→x`. Substitution and cancellation give

```text
gag=gτ        ⇒        ag=τ,
```

and `σg∼gag∼gτ` properly interlaces the bridge. The target case is
dual. Hence no reverse Hom exists.

Suppose a path for `g` has an internal object and write `g=αβ` with
`α,β` full. Neither endpoint parameter factors through that cut, since
substitution and cancellation would again interlace the bridge. Let
`s=σ²g=gτ²≠0` and pass to `P/⟨s⟩`. Use the typed tree

```text
x₀ --τ→ x₁ --τ→ x₂ ←g-- y₀ --σ→ y₁ --σ→ y₂
          ↑                              ↘
          β                               α
          |                                \
         z_β                              z_α.
```

Its length-two paths map to `τ²,βτ,σ²,σα`, all proper divisors of
`s`. The two branching vertices give the complete Lemma 3.4 table

```text
τ factors through β;       β factors through τ;
σ factors through α;       α factors through σ.          (6.11)
```

The first and third rows are the excluded endpoint-through-cut
factorizations; the other two make the full rays `β,α` proper endpoint
multiples. Give the four internal occurrence vertices weight `2` and the
four leaves weight `1`; direct substitution gives Tits value zero. Thus
the bridge connector has no internal object.

Now suppose the two sides of an essential contour share a proper cut
`pq=rs` at `z`. Let `g:a→z` and `h:z→b` be the full generators.
If the target controlled `g`, the two prefixes would be `gθ^i,gθ^j`;
comparison of `i,j` cancels a common power and interlaces the contour.
Thus `g` is source-only; dually `h` is target-only. Write the two prefixes
as `ρ^i g,ρ^j g` and the two suffixes as `hτ^m,hτ^n`. Cancelling a common
endpoint power would interlace the contour, so

```text
min(i,j)=0,                    min(m,n)=0.
```

The two zero exponents cannot occur on the same contour side: that would
identify the full ray `gh` with a proper endpoint multiple. Hence, after
interchanging the sides, the remaining comparison is

```text
ρ^i(gh) ∼ (gh)τ^j,                 i,j>0.               (6.12)
```

The ray `gh` is full, since a proper endpoint factor would be a common
outside context and again interlace the contour. Equation (6.12) is a
primitive bridge. The preceding exponent argument makes it unramified, and
the connector result says that a stable connector has no internal object.
But `gh` has the internal object `z`, a contradiction. Hence no
essential contour has a common internal object.

A nondeep nonsimple path has the form `v=usw`, where `s` is a positive
corner power at a repeated vertex. If both `u,w` are nonidentity and
`u` is target-only while `w` is source-only, Lemma 4.2 places
`uEnd(z)w` in the endpoint socle. Since `usw≠0`, the entire path would be
deep. Otherwise either `u` is source-controlled or `w` is target-controlled,
which moves `s` toward an endpoint. For example, target control of `w` gives
`sw=wτ^e≠0`, so

```text
usw ∼ (uw)τ^e
```

inside the nonidentity prefix `u`. The dual move pushes the closed power
to the source. At an endpoint, writing the remaining prefix or suffix in the
full endpoint chain completes the same move. Repeating it interlaces the
path with

```text
s^m G             or             G t^n,                 (6.13)
```

where `G` is the full Hom generator. Applying this to the non-cycle side of
a fold shows that its cycle is simple. Replacing a nonfull proper cycle
segment by its endpoint form in (6.13) would create a nonsimple representative
and interlace the fold with `r²`; hence all proper cycle segments are full.
The same argument excludes chords and loops away from the base.

**The fold parameter is a loop.** Suppose the corner parameter `r` is not
an ordinary loop. Choose an internal object `z` on a path for it and full
generators `p:x→z`, `q:z→x`. Endpoint depth gives `r=pq`. Cut the
simple fold cycle at a nonbase vertex `y`, writing `u=ab` with `a,b`
full. The zero seam gives `ba=0`, while `ab=r²`. The common-cut theorem
makes `p,q,a,b` the four relative arrows

```text
x ⇄ y,                    x ⇄ z
```

in the full three-object subcategory. Its separated graph is the union of
two three-vertex paths. Any two supplementary relative arrows join those
components twice and create a separated cycle. Hence at most one of the
following occurs: a loop at `y`, a loop at `z`, a cross-arrow in either
direction, or no supplementary arrow.

A loop at `y` makes `r,a,ε,b` a crown in
`P/⟨r³⟩`; fullness, relative irreducibility, and the common-cut theorem
give all four neighbor nonfactorizations. A loop `ε` at `z` makes
`qp=ε^m` with `m≥2`. The contour
`ε^m∼qp` is essential and nondeep because
`r³=p(qp)²q≠0`. The exponent-two and zero-seam results then give
`pq=0`, contradicting `r=pq`.

For a cross-arrow, say `c:z→y`, kill the radical of the `y`-corner.
The base corner through `x` survives, as does `h=qa` because
`p h b=r³≠0`. Endpoint chains give

```text
h=(qp)^m c,                    pc=r^n a,                 m,n≥1.
```

Associativity then yields `h=(qp)^(m+n-1)h`, contradicting nilpotence.
The opposite cross-arrow is dual.

In the bare case pass to `P/⟨r³⟩` and use the seven-object tree

```text
z₀ --q→ x₀ --p→ z₁ --q→ x₁ --p→ z₂,
             ↘a              ↑b
              y₀             y₁.
```

Its three consecutive internal vertices have weight `2` and its four
leaves weight `1`, so the Tits value is zero. Lemma 3.4 reduces the
complete branch table to mutual factorizations of

```text
a  and  pqp,                    b  and  qpq.             (6.14)
```

The arrows `a,b` do not factor. Conversely, every bare relative path from
`y` to `z` passes through `x`; a factorization of `pqp` through
`a` is at or below `abp=r²p`, a strictly deeper layer. The other three
rows are dual or symmetric. Thus the occurrence splits and contradicts
finite type. Every possible relative quiver has been excluded, so `r` is
the unique ordinary loop at the fold base.

**The residual simple-side case.** Orient an arbitrary contour at a
controlling target. If its common ray is the `n`-th target layer below the
full ray `G:t→x`, choose one side in endpoint form and write

```text
u ∼ Gρ^n.                                                (6.15)
```

If `u` is nonsimple, endpoint migration turns it into a source or target
endpoint form. A target form lies in the same interlacing class as the right
side of (6.15); a source form is the bridge or fold already treated. Hence
in the remaining case `u` is simple. Replacing any nonfull proper segment
of `u` by its positive endpoint form creates a nonsimple path in the same
class, so the same argument shows that every proper segment is full.

Assume `n≥1`, write `u=aβ` with terminal arrow `β:y→x`, and put
`ν=Gρ^(n+1)`. Work in the proper quotient `Q=P/⟨ν⟩`. Neither `ρ`
nor `G` factors through `y`: substitution would give the two contour
sides a common terminal segment or a common internal cut.

If `ρ` does not factor through the source `t`, use the repeated-center
four-star

```text
                         x⁻
                          | ρ
                          v
             t --G→     x⁰     ←β-- y
                          | ρ
                          v
                         x⁺.
```

The nontrivial paths `ρ²,Gρ,βρ` survive as proper divisors of `ν`.
The complete coefficient table consists of

```text
G factors through β;       β factors through G;
ρ factors through β;       ρ factors through G.          (6.16)
```

The first and third rows are the excluded common-cut factorizations, the
second factors an arrow, and the fourth is the case assumption. Thus the
center-`2`, leaf-`1` four-star splits, contradicting finite type.

It remains that `ρ` factors through `t`. Write `ρ=ch`, with
`c:x→t` and `h:t→x`. Target control gives `h=Gρ^s`, while
`cG=ρ^d` with `d≥1`. The equality `ρ=ch` and uniqueness of endpoint
depth give `d+s=1`, hence

```text
h=G,                       cG=ρ.                         (6.17)
```

Use the six-occurrence tree

```text
       xˡ --c→ t⁰ --a→ yˡ
                  |
                  G
                  v
       yʳ --β→ x⁰ --c→ tʳ.
```

Its nontrivial paths are `ca,cG,Gc,βc,cGc`, and each is a proper
divisor of `ν`. Lemma 3.4 gives exactly

```text
a factors through G;        Gc factors through a;
β factors through G;        cG factors through β.        (6.18)
```

The first row makes the contour sides share the prefix `G`; the third
factors the arrow `β`; the fourth makes `ρ` factor through `y`. If
`Gc=aη`, then

```text
Gρ^n=G(cG)^n=(Gc)^nG=(aη)^nG,
```

which shares the prefix `a` with `u=aβ` and interlaces the contour.
Thus every row of (6.18) is excluded. The two central weights `2` and four
leaf weights `1` have Tits value zero, again contradicting finite type.
The two cases exhaust the possible return of `ρ`, so `n=0`.

The common ray is now the full ray `G`. Endpoint migration shows that any
nonsimple representative of `G` would be a strictly lower endpoint layer,
which is impossible. Thus both sides are simple and segment-full, and the
common-cut result makes their interiors disjoint. ∎

### 6.3. Folds and bridges have disjoint correction data

The fold calculation becomes literal only after one knows that its corner
parameter is a quiver loop. If `U` is the value of the competing simple
cycle, (6.10) gives, for a chosen loop representative `r`,

```text
U=A r²+B r³,                    A≠0,       r⁴=0.
```

When `char(k)≠2`, choose `a∈k×` with `a²=A` and replace

```text
r  by  a r+(B/(2a))r².                                  (6.19)
```

Its square is `U`. This is the only division by `2` in the proof.

The **completed support** of a fold is its base loop together with the
vertices and arrows of its competing simple cycle. The **bridge-incidence
graph** has the bridge endpoint objects as vertices and one directed edge
for each essential bridge connector `g:y→x`. Proposition 6.3 will show that
each endpoint parameter in such a bridge is represented by a literal loop.

**Proposition 6.3.** Completed fold supports are pairwise vertex-disjoint.
Every essential bridge has literal support

```text
s ↻ y —g→ x ↺ t,                  sg=gt,                 (6.20)
```

where `s,t` are loop arrows and `g` is a bitransit arrow. The directed
bridge-incidence graph is a disjoint union of paths, each containing at most
one fold base.

**Proof.** Two folds at one base, cut at nonbase cycle vertices, produce in
the quotient by the common square ray a two-centre four-leaf tree with
central weights `2` and leaf weights `1`. Fullness and distinct contour
classes exclude all branch factorizations. Thus one base supports at most one
fold.

We use first one consequence of the fold-migration argument in Proposition
6.2. Every stable path interlaced with the simple side of a fold is again
simple, segment-full, and has no loop at a nonbase vertex: otherwise migrate
that loop to the endpoint power, producing an interlacement between the
simple side and the loop-square side.

Suppose folds with distinct bases `x,x'` share a nonbase cycle vertex `y`.
Cut their cycles as

```text
ab,  a:x→y, b:y→x;          cd,  c:x'→y, d:y→x'.
```

If the base loops are `ρ,σ`, then the six rays `ρ,a,c,σ,d,b` give the
source--sink hexagon

```text
x⁺—x⁻—y⁺—x'⁻—x'⁺—y⁻—x⁺.
```

At each loop--segment corner, irreducibility excludes factoring a loop
through a segment and fullness excludes a segment as a positive loop
multiple. If `a` factored through `c`, replacement inside the nonidentity
suffix `b` would give a path in the first fold class passing through the
other base `x'`; the preceding observation forbids the loop `σ` at that
nonbase vertex. The reverse comparison and the two comparisons between
`b,d` are symmetric.

This occurrence is protected in the sense of Lemma 3.3: `ρ,σ` are ordinary
arrows, so a forbidden radical composite cannot generate their first layers,
and `a,b,c,d` are full, so every nonidentity endpoint insertion lies below
them. Coefficient projection is therefore natural. The radical-square-zero
hexagon family of Section 3.1 contradicts finite type. Hence fold supports
are disjoint.

For a primitive unramified bridge, Proposition 6.2 already makes `g` one
ordinary arrow and excludes the reverse Hom. Suppose a source parameter is
not a loop and cut it as `s=λα` through an internal object. Put
`c=s²g=g t²≠0` and work in `P/⟨c⟩`. Use

```text
y₀ --λ→ z₀ --α→ y₁ --λ→ z₁ --α→ y₂
                         |
                         g
                         v
                         x₁
                         ↑
                         t²
                         |
                         x₀.
```

Its three arms have length two. The longest horizontal source path maps to
`s²`; the two directed paths ending at `x₁` map to `αg` and its left
extension `sg`; and the lone vertical source arrow maps to `t²`. All of
these, and hence all shorter source paths, survive as proper divisors of
`c`. For the vertical arrow this follows from the ambient equality
`c=gt²`; `gt²` is not asserted to be a directed source path in the
displayed occurrence.
The complete Lemma 3.4 table says:

```text
s factors through g;       g factors through s;
gt factors through t²;     t² factors through gt.        (6.21)
```

The first and last require the excluded reverse Hom; the second contradicts
fullness of `g`; and unique endpoint depth excludes the third. With weight
`3` at the centre, `2` at its three neighbours, and `1` at the
leaves, the Tits value is zero. This contradiction makes `s` a loop; the
target argument is dual. Hence both endpoint parameters are literal loops,
proving (6.20).

Two bridges cannot share an origin or terminus. A common terminus, for
example, gives a mixed four-star consisting of the two incoming connector
arrows, the endpoint loop as a third incoming arrow, and another occurrence
of that loop leaving the centre. Fullness, irreducibility, and the two
excluded reverse Hom-spaces give the coefficient retraction; the four-star
null vector gives a contradiction. A directed cycle of bridges gives an
undirected cycle in the separated graph formed by their loops and connectors.
Thus each component is a directed path.

Suppose one bridge path joined two fold bases, and take the minimal directed
subpath

```text
x₀→x₁→⋯→x_m,                 m≥1,
```

between them. Cut each fold cycle once at a nonbase vertex. In the separated
occurrence the loop--bridge spine is

```text
x₀⁻—x₀⁺—x₁⁻—x₁⁺—⋯—x_m⁻—x_m⁺.
```

At each end, one full fold segment attaches as a direct leaf at the inner
spine vertex and the other as a length-two arm through the outer spine
vertex. This is a tree with two trivalent vertices.

The occurrence is protected. A fold segment factoring through an interior
bridge vertex would replace it inside its nonidentity cycle complement by an
interlaced fold path passing through a loop-bearing nonbase vertex, excluded
by the fold observation above. Reverse factorizations of bridge arrows or
base loops contradict irreducibility, and endpoint factorizations of fold
segments contradict fullness.

Put weight `2` on the path between the trivalent vertices and weight `1` on
the direct leaf and both vertices of the length-two arm at each end. The
weight-`2` spine contributes `4`; each end contributes

```text
(1-2)+(1+1-2-1)=-2.
```

Hence the Tits value is `4-2-2=0`. Lemma 3.3 gives the Hom retraction, and
Lemmas 3.1--3.2 contradict finite type. This excludes two fold anchors on
one bridge path. ∎

For a bitransit connector `g:y→x`, let `R̄_y,R̄_x` be the two corner
rings modulo their annihilators on `g`. Define
`θ_g:R̄_y→R̄_x` by

```text
u g=g θ_g(u).
```

This is a well-defined algebra isomorphism: source control gives existence, target
control gives surjectivity, and cancellation gives uniqueness. In particular
it bijects the same-ray representatives of the two first corner parameters.

After applying (6.19) at every fold base, normalize a bridge path by retaining
the fold loop if it has an anchor, or choosing an arbitrary loop at one
vertex if it has none. Recursively choose the next loop representative to be
`θ_g` of the preceding one; choose backwards by `θ_g⁻¹`. Since the
incidence component is a path and has at most one prescribed anchor, no
compatibility cycle or conflicting choice occurs. The resulting literal
equations are

```text
r_i g_i=g_i r_(i+1)
```

on every bridge.

These changes preserve zero detection. A representative-dependent singular
pair has one-way arrows by Lemma 4.1; none of its arrows is a bitransit loop
or connector, so every deliberately killed singular factor is unchanged. A
universally zero path remains zero under arbitrary same-ray changes. Every
other ray-zero path is singular and contains a killed adjacent pair by
Proposition 4.3. Hence every zero path remains zero.

### 6.4. The residual four-object window

It remains to treat the third case of Proposition 6.2. Contract full proper
segments until one interior object on each simple arm remains and write

```text
G=ab=gd:t→x,

t —a→ y —b→ x,                  t —g→ z —d→ x.          (6.22)
```

The four arm maps are arrows in the full relative quiver: any factorization
through another selected object would give a common internal cut, and an
endpoint factor would contradict fullness.

**Proposition 6.4.** The four-object relative quiver contains return arrows

```text
x —λ→ y —κ→ t
```

and satisfies

```text
λκ=0,              ab=gd,              bλ=κa.           (6.23)
```

Moreover `a,b` are bitransit.

**Proof.** We first show that the common full ray `G` is bitransit. Suppose
it is target-only and its first target descendant `Gρ` survives. The terminal
arrows of both arms are target-controlled. Indeed, if `b` were source-only,
write `bρ=q^m b` with `m≥2`; if the prefix `a` were source-controlled, the
first target valuation of `Gρ` would be at least two, while if `a` were
target-only, Lemma 4.2 would kill the same square-depth product. Both are
impossible.

Lemma 6.1 therefore factors `ρ` through one terminal arrow; write

```text
ρ=λb,                    q=bλ.                           (6.24)
```

Then `qb=bρ`, so the source action on `b` reaches its first target layer and
`b` is bitransit. In the proper quotient by `⟨Gρ⟩`, use the six-occurrence
two-centre four-leaf tree

```text
             t --a→ yᶜ --b→ xᵒ
                    ↑
                    λ
                    |
             yᵇ--b→xᶜ←d--zᵇ.
```

All of its paths survive. Besides the arrows, their images are

```text
G=ab,       ρ=λb,       q=bλ,       dλ,
qb=bρ,      dλb=dρ,
```

and they are proper divisors of `Gρ` through
`Gρ=a(qb)=g(dλb)`. Lemma 3.4 reduces a failed coefficient projection to
a factorization at one of the two forks. At the lower fork, `b` and `d`
cannot factor through one another. At the upper fork, any factorization of
the relative arrow `a` through a nonidentity entering branch is impossible.
After those branch splittings, the only two remaining equations are

```text
q=κa                  or                  dλ=ma.          (6.25)
```

The tree has Tits value zero, so one equality in (6.25) must hold. In either
case a source endoray `s` satisfies `sG=Gρ`. Endpoint valuation forces `s`
to be the first source parameter and makes the source control `G`.
Consequently the target-only case is impossible; the source-only case is
dual. Thus `G` is bitransit. The same cancellation shows that `a` is
bitransit.

Let `σ` and `ρ` be the first source and target parameters of `G`. They
cannot both be loops in the four-object relative quiver. Suppose they were.
The six relative arrows

```text
σ, ρ, a, b, g, d
```

form two disjoint three-leaf stars in the separated graph, centered at the
source and target occurrences. There is no supplementary relative arrow. A
parallel arrow creates a separated cycle; an edge incident with either
center creates a four-star; and an edge joining two leaves creates the tree
obtained by joining two three-leaf stars. The four-star has null vector `2`
at its center and `1` on its leaves. For the joined-stars tree, put weight
`2` at the two old centers and the two joined leaves, and `1` at the four
remaining leaves; its Tits value is zero. Relative irreducibility supplies
the coefficient retractions for these radical-square-zero occurrences, so
Section 3 excludes every case.

Now put `Q=P/⟨Gρ⟩` and use the duplicated terminal fork

```text
yᵗ --b→ xᵗ ←d-- zᵗ
            |ρ
            v
yᵇ --b→ xᵇ ←d-- zᵇ.
```

The two length-two source paths map to `bρ` and `dρ`, which survive as
proper divisors because

```text
Gρ=a(bρ)=g(dρ).
```

The complete Lemma 3.4 table has the following forms:

```text
b and d factor through one another;
ρ factors through b or d;
bρ=q' b or dρ=q'' d;
bρ=h d or dρ=h' b.
```

The first line splits relative arrows. The second requires a reverse arrow
from `x` to `y` or `z`. The self-return equations in the third line require
loops at `y` or `z`, and the crossed equations in the fourth require an
arrow between `y` and `z`. All are supplementary relative arrows and were
excluded in the preceding separated-graph audit. Hence coefficient
projection is natural. The occurrence has two central weights `2`, four leaf
weights `1`, and Tits value zero, contradicting finite type of `kQ`.

After applying duality if necessary, we may therefore orient the contour so
that `ρ` is not a relative loop. It also cannot factor through the source
`t`. Indeed, target control of the full ray would reduce such a factorization
to

```text
ρ=hG,                    h:x→t.
```

Bitransitivity and valuation then give `Gh=σ` and `σG=Gρ`. Put again
`Q=P/⟨Gρ⟩` and use the six-occurrence tree

```text
yᵇ --b→ x⁰ --h→ t⁰ --a→ yᵃ
            ↑d          |g
            |           v
           zᵈ          zᵍ.
```

Every source path survives. The adjacent paths and the paths across both
centers are proper divisors of `Gρ=GhG`, as witnessed by

```text
Gρ=a(bh)G=g(dh)G=G(ha)b=G(hg)d,

Gρ=a(bha)b=a(bhg)d=g(dha)b=g(dhg)d.
```

Lemma 3.4 leaves only mutual factorization of `a,g` at the branching source
and of `b,d` at the branching sink. All four equations split relative arm
arrows. Coefficient projection therefore retracts onto a two-centre
four-leaf tree, whose central-`2`, leaf-`1` vector has Tits value zero. This
again contradicts finite type of `kQ`.

Thus the first relative path for `ρ` exits through `y` or `z`; valuation
gives (6.24) after interchanging the arms. This again makes `b` bitransit.
Reapply the six-occurrence five-entry tree used above to this newly chosen
return. Its hypotheses depend only on (6.24) and the proper quotient by
`⟨Gρ⟩`, so it again yields the dichotomy (6.25).

We now exclude the crossed alternative `dλ=ma` in (6.25), where `m:z→t`.
Put

```text
s=gm∈P(t,t),                  r=mg∈P(z,z).
```

Then

```text
sG=Gρ,                       sa=aq,
rd=dρ,                       sg=gr.                     (6.26)
```

For example, `sa=gm a=gdλ=abλ=aq`; the other identities follow in the
same way. The first identity and endpoint valuation make `s` the first
source parameter. The second and third make `a,g,d` bitransit, so all four
arm arrows are bitransit.

The ray `dλ` is full. Indeed, if `dλ=rⁱe` were a positive source layer,
then `eb` would be a proper layer below the relative arrow `d`; target
control would write `eb=dρʲ` with `j≥1`, whereas
`(dλ)b=dρ`. If `dλ=eqⁱ` were a positive target layer, transport through
the bitransit arrow `b` would again make `(dλ)b` a descendant strictly
deeper than `dρ`. Both alternatives are impossible. Hence `m` is full:
a positive endpoint layer of `m` would remain a positive layer after
multiplication by the bitransit arrow `a`.

In fact `m` is a relative arrow in the full four-object corner. Take the
last selected object on a hypothetical relative factorization before its
target `t`. Ending at `t` makes `m` a proper target layer; ending at `y`
makes `ma` nonfull; ending at `x` makes `s=gm` either a source parameter of
endpoint depth at least two or a return through `x`, both already excluded; and
ending at `z` leaves only a unit by fullness. These alternatives exhaust the
four selected objects.

Work now in the proper quotient `Q=P/⟨Gρ⟩`, whose linearization is
representation-finite by Proposition 5.1. The following four possible
factorization failures are impossible:

```text
q=ha,             qb=ed,             mg=dh,
gmg=ae.                                                 (6.27)
```

Each hypothetical equality produces a low four-crown in `Q`:

```text
q=ha       gives     h, b, d, m;
qb=ed      gives     a, q, e, g;
mg=dh      gives     λ, a, g, h;
gmg=ae     gives     d, mg, e, b.
```

Here all rays survive because they are proper divisors of `Gρ`. We audit the
four crowns in the displayed order.

1. If `q=ha`, the crown is `h,b,d,m`. A comparison `h=bv` gives
   `va=λ`, hence the excluded return `ρ=vG`. If `h=um`, then cancellation
   in `uma=bλ` gives `ud=b`; if `m=uh`, it gives `ub=d`. The reverse
   comparisons split one of the relative arrows `b,d,m`.
2. If `qb=ed`, the crown is `a,q,e,g`. The pair `a,q` is incomparable by
   the first row and irreducibility of `a`. Comparing `q,e` cancels in
   `qb=ed` and factors `b` through `d` or conversely. The only nonsplitting
   comparison at `e,g` is `e=hg`, which gives

   ```text
   qb=hgd=hab        ⇒        q=ha,
   ```

   the first excluded row.
3. If `mg=dh`, the crown is `λ,a,g,h`. If `h=ug`, cancellation factors
   the relative arrow `m` through `d`; the reverse comparison splits `g`.
   If `h=λu`, then

   ```text
   mg=dλu=mau,
   ```

   and cancellation factors `g` through `a`; the reverse comparison splits
   `λ`.
4. If `gmg=ae`, the crown is `d,mg,e,b`. A comparison between `mg,e`
   cancels in the displayed equality and factors `a` through `g` or
   conversely. If `e=bv`, then

   ```text
   gmg=abv=Gv=gdv        ⇒        mg=dv,
   ```

   the third excluded row; the reverse comparison splits `b`. Finally
   `b,d` are distinct relative arrows.

Thus every neighboring comparison in all four cycles is excluded, and
Proposition 5.2 excludes all four rows in `Q`.

Consider now the thin eight-occurrence category

```text
                    y₁ --b→ x₁ --λ→ y₀ --b→ x₀
                                           ↑a       ↑d
                                           |        |
                                           t₀ --g→ z₀ --m→ t₁ --g→ z₁,
```

that is, with the eight arrows

```text
y₁→x₁→y₀→x₀,        t₀→y₀,        t₀→z₀→x₀,
z₀→t₁→z₁
```

carrying respectively the labels displayed above. Impose the single
relation `ab=gd` from `t₀` to `x₀`; repeated labels have
the same image in `Q`. Every source path survives. The central paths give
`G`, the upper tail gives `q,bρ`, and the lower tail gives `s,r,sg=gr`;
all are proper divisors of `Gρ` because

```text
a(bλb)=Gρ,                    (gmg)d=Gρ.
```

Choose a forbidden coefficient equality of least total source length and
cancel common initial and terminal source arrows. Away from the central
square the source is a tree, so the first unmatched arrow would split a
relative arrow. Crossing the square once and cancelling again leaves,
according to the tail used, exactly one of the four equations in (6.27).
Thus Lemma 3.3 gives a Hom-bifunctor retraction from `kQ` onto this thin
source.

For the dimension vector

```text
(2,3,3,2,1,2,2,1)
```

in the order `(t₀,y₀,z₀,x₀,y₁,x₁,t₁,z₁)`, the base-change group has
dimension `36`, the eight arrow matrices have total dimension `40`, and
the single `2×2` commutativity relation imposes at most four equations.
The representation variety therefore has dimension at least `36`, while
every orbit has dimension at most `35` because common scalars stabilize
every point. Hence the source is representation-infinite, contradicting
finite type of `kQ`. The crossed alternative is impossible, and so
`q=κa`.

We next prove that `κ` is a relative arrow. Put `σ=aκ`. Then
`σG=Gρ` and `σa=aq`; hence `σ` and `q` are the first source and target
parameters for the bitransit arrow `a`. Since `κa=q`, the ray `κ` is full
in `P(y,t)`: a positive source or target layer of a larger ray would remain
positive after multiplication by `a` and would express the first parameter
`q` with endpoint depth at least two.

We also need that `dλ` is full in `P(z,y)`. It is nonzero because
`g(dλ)b=Gρ`. If `dλ=θⁱe`, `i≥1`, were a positive source layer of a full
ray, then `eb` would be a proper target layer `dρʲ`, `j≥1`; the additional
source radical would put `(dλ)b` strictly below `dρ`, contrary to
`(dλ)b=dρ`. If `dλ=eqⁱ` were a positive target layer, transport
`qⁱb=bρⁱ` through the bitransit arrow `b` would give the same contradiction.

Assume that a stable relative factorization of `κ` has length greater than
one, and let `v` be the last selected object before its arrival at `t`.
There are four cases.

- If `v=t`, then `κ` is a positive target layer, contradicting fullness.
- If `v=y`, fullness makes the preceding endomorphism a unit; the final
  factor is already the relative arrow `κ`.
- If `v=x`, write the preceding ray as `bρⁱ` and the final factor as
  `φ:x→t`. Cancellation in `κa=bλ` gives

  ```text
  ρⁱφa=λ,                    hence                    ρ=ρⁱφG.
  ```

  The corner endoray `φG` is radical. First-layer valuation forces `i=0`
  and `φG=ρ`, making `ρ` factor through the source `t`, which was just
  excluded.
- If `v=z`, write `κ=ηφ`, with `φ:z→t`, and put `w=φa:z→y`.
  Since `q=κa`, the ray `w` is nonzero. Fullness of `dλ` and the endpoint
  chain write it either as a source layer `w=θ dλ` or a target layer
  `w=dλqʲ`, with the unit cases included. In the first case,
  `bλ=q=ηθdλ`, and cancellation of `λ` factors the relative arrow `b`
  through `d`. The case `j=0` in the second form does the same. If `j≥1`,
  then `q=(ηdλ)qʲ` has endpoint depth at least two, impossible.

Only the `v=y` case survives, so `κ` is a relative arrow.

Finally assume `λκ≠0`. In the full two-object category on `{t,x}`, choose a
relative arrow in each cross direction. The first source and target
parameters are relative loops; otherwise either would factor through the
other object, contradicting the return exclusion above. These two loops and
two cross arrows form a separated four-cycle, contradicting Section 3.1.
Thus `λκ=0`, completing (6.23). ∎

The relations (6.23) define the bounded window. A longer arm gives two
overlapping windows. A shared-arrow overlap of two windows determines a
partial identification of their four roles because every proper arm segment
is full and the relative quivers agree on shared objects. These are the
human completeness statements needed by the finite calculation in the next
section.

## 7. Exact completion and overlap certificates

The remaining local questions are finite:

1. which additional relative arrows can occur in the four-object window;
2. whether either simple arm can contain another internal object; and
3. how two or three completed windows can share arrows.

This section states the exact calculation and explains why it exhausts the
mathematical possibilities. All arithmetic is integral; no sampling or
characteristic-dependent linear algebra is used.

A **partial role identification** of two windows is a partial bijection
between their two copies of `{t,y,z,x}` such that an arrow has both endpoints
identified exactly when the corresponding arrow in the other copy is the
same target arrow. Unidentified occurrence objects remain distinct. The
overlap enumeration below considers precisely those identifications sharing
at least one arrow; for three windows it applies the same condition to every
pair.

The bounded statements below are checker-certified. Their complete input is
the six-arrow typed window (7.1), the four rewrite rules (7.2), all remaining
ordered pairs of its four roles, and all partial role identifications of two
or three copies. Their output consists of normal-path lists, explicit
nonpositive integral Tits vectors for every rejected graph, and every
two-sided naturality equation for the coefficient retractions. Section 7.2
gives the exact files, commands, and totals. The programs do not discover or
assume the unbounded reduction: Propositions 6.2 and 6.4 prove that every
mathematical case has exactly one of these finite inputs.

### 7.1. The certificate theorem

The next proposition is exactly the bounded output used later: it removes
supplementary arrows and long arms and supplies a private correction pair in
every possible diamond overlap.

**Proposition 7.1 (finite certificate).** Let `P` be the mild ray category
in the zero-detecting minimal-counterexample setting of Section 5. Every
residual window supplied by Proposition 6.4 is the clean diamond

```text
t —a→ y —b→ x,              t —g→ z —d→ x,
x —λ→ y —κ→ t,

λκ=0,              ab=gd,              bλ=κa.           (7.1)
```

It has no supplementary relative arrow and each arm has exactly one internal
object. If two distinct clean diamonds share an arrow, each has a bidirected
bitransit arrow-pair not used by the other. No arrow-overlap component
contains three diamonds.

**Proof.** The monic rewriting system

```text
gd→ab,              κa→bλ,              λκ→0,
λbλ→0                                                    (7.2)
```

is terminating and confluent. The last rule is the sole completion rule. An
exact word enumeration gives 21 normal paths in 13 nonzero Hom-slots; eight
slots have two paths. The deepest path

```text
ω=abλb
```

is annihilated by every composable radical arrow. In each nonzero Hom-slot,
explicit left and right normal-path contexts send each layer to `ω` and,
when there are two layers, separate the shallow layer from the deep one.
Hence `kω` is the unique minimal nonzero two-sided ideal. The natural map
from the presentation (7.2) to the full relative window cannot kill `ω`,
because it maps to the nonzero ray `(ab)(λb)`. It is therefore injective, so
(7.2) is the exact local multiplication table.

The separated graph of the six arrows in (7.1) is two disjoint four-vertex
paths. Enumerating the ten other ordered object pairs and testing the Cartan
form of every separated component leaves only

```text
t→t,       x→x,       z→z,       x→t,       y→z,       z→y.  (7.3)
```

No two candidates in (7.3) coexist. Every one of the four rejected single
edges and every one of the fifteen rejected candidate pairs carries an
explicit nonnegative integral vector `v` with `vᵀCv≤0`; Lemma 3.1 and the
radical-square-zero realization exclude it.

The two endpoint loops are excluded by the orientation and first-layer
valuation. An arrow `x→t` gives, in the proper quotient by the next contour
layer, a four-crown formed by that arrow, the full contour ray, and the two
first return layers. A loop at `z` gives another four-crown; its only
nonobvious factorization would identify a first descendant with a higher
one. A cross-arrow `y→z` or `z→y` expresses the proper descendant of one
arm as a positive endpoint power of the new arrow, and transport through the
opposite arm again equates a first descendant with a higher one. Thus none
of (7.3) occurs.

Suppose an arm has a second interior vertex. Two overlapping exact windows
have one of two orientations. In the directed orientation use, in the
decisive quotient, the five-object target

```text
t --a→ y --b→ x,       y --κ→ t,       x --λ→ y,
t --g→ z₁ --r→ z₂ --d→ x,

ab=0,  λκ=0,  aκa=0,  κaκ=0,  grd=0,  bλ=κa.
```

The eight occurrence objects and their target images are

```text
m↦y, t₀↦t, y₀↦y, x₀↦x,
z₁ˡ↦z₁, z₂ˡ↦z₂, z₁ʳ↦z₁, z₂ʳ↦z₂.
```

Its arrows are

```text
m --κ→ t₀ --a→ y₀,       m --b→ x₀ --λ→ y₀,
t₀ --g→ z₁ˡ --r→ z₂ˡ,    z₁ʳ --r→ z₂ʳ --d→ x₀,
```

with the sole source relation `κa=bλ`. Coefficient projection to this
source satisfies all 120 two-sided naturality equations. In the vertex order

```text
(m,t₀,y₀,x₀,z₁ˡ,z₂ˡ,z₁ʳ,z₂ʳ)
```

take dimension vector

```text
(2,3,2,3,2,1,1,2),
```

The eight arrow matrices contribute dimension `40`, the single `m→y₀`
relation imposes at most `2·2=4` equations, and the base-change group has
dimension `36`. Thus the representation variety has dimension at least `36`,
while every orbit has dimension at most `35`, because common scalars act
trivially. In the returning orientation, coefficient projection from a
six-vertex affine tree is natural; its null vector is
`(1,2,1,2,1,1)`.

The overlapping windows see every possible additional relative arrow except
the reverse `s` of their connecting arm arrow `r`. In the directed
orientation the two exact corner tables force `rs=sr=0`; every longer path
containing `s` also vanishes. The exact target presentation has 25 normal
paths without `s`. Adjoining `s` adds one isolated basis slot, giving 26;
coefficient projection sends that slot to zero and satisfies all 128
two-sided naturality equations.
In the returning orientation the reverse Hom already contains a path `q`
with `rq,qr≠0`. Cancellation makes an extra arrow `s` satisfy `rs=sr=0`;
then endpoint uniseriality would make the incomparable lines `kq` and `ks`
comparable, a contradiction. Thus the two source retractions exhaust both
orientations and long arms are impossible.

For overlaps, identify two four-role sets by a partial bijection preserving
their induced arrows and sharing at least one arrow. There are 18 such
identifications. Integral separated-Cartan testing leaves seven: one
identical embedding, two embeddings sharing both endpoints and the return
spine, and four embeddings sharing exactly one bidirected pair. The two
common-endpoint cases would give two different length-two full paths with
the same ray. They form another nondeep essential contour, which would
require return Hom-spaces absent from both exact 21-path windows. Hence they
cannot occur.

Starting from any of the four surviving one-pair overlaps, enumerate a third
four-role embedding which shares an arrow, preserves every induced shared
quiver, and shares no endpoint pair. There are 210 possibilities. Every one
has an explicit nonpositive integral Tits vector, so no third diamond occurs.
Each diamond in a two-diamond component therefore keeps its other bidirected
pair private. This proves the proposition. ∎

### 7.2. Reproducible certificate boundary

The calculation in Proposition 7.1 is proof-producing rather than empirical.
Its complete finite encoding consists of:

```text
four roles:              t,y,z,x;
six arrows:              a,b,g,d,λ,κ with typed endpoints in (7.1);
rewrite rules:           (7.2);
supplementary choices:   ordered object pairs not already arrows;
overlaps:                injective partial role identifications preserving
                         induced ordered edges;
rejections:              nonnegative integral vectors v with vᵀCv≤0;
retractions:             coefficient projections checked against every
                         source arrow on both sides.
```

The deterministic checker verifies:

```text
21 clean normal paths and 13 nonzero Hom-slots;
19 supplementary-edge Tits certificates;
25, 26, and 28 target normal paths in the long-arm cases;
120, 128, and 73 two-sided naturality equations;
18 raw pair overlaps, 7 separated-positive survivors;
210 raw third-diamond extensions and 221 pair/triple rejection certificates.
```

The source files are
`simple_diamond_completion.py`, `simple_side_long_arm_obstructions.py`, and
`simple_diamond_overlap_census.py`. They use integer word reduction,
integer Cartan forms, and exact coefficient tables. A QPA computation over
`GF(5)` independently reproduces only the dimensions `21,25,26,28`; it is
not used for field-independent validity. The unbounded part of the proof is
entirely outside the programs: Proposition 6.2 gives simple segment-full
arms, Proposition 6.4 gives every four-object window, and the paragraph
before Proposition 7.1 proves that a long arm or overlap has precisely the
encoded form.

From the repository root, the complete rerun is:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/normalization-form-theory/simple_diamond_completion.py
uv run python experiments/normalization-form-theory/simple_diamond_overlap_census.py
uv run python experiments/normalization-form-theory/simple_side_long_arm_obstructions.py
uv run python -m pytest tests/test_normalization_form_exact_cleaving.py -q
```

The compact output and the division between human and machine obligations are
recorded in
`results/multiplicative-basis-away-from-two/diamond-certificates-2026-08-27.md`.

### 7.3. One simultaneous selector

We now combine the three local corrections, in an order that also handles
possible incidence between a diamond arrow and a fold cycle.

**Theorem 7.2.** If `char(k)≠2`, the zero-detecting arrow representatives can
be changed within their rays so that the two sides of every nondeep contour
have proportional values, while every zero ray path remains literally zero.

**Proof.** We make the corrections in the order diamonds, folds, bridges.
For a clean diamond, the Hom-space from `t` to `x` has two ray layers, with
basis represented by `G=ab=gd` and
`ω=aqb=abλb`, where `q=bλ=κa`. After rescaling one arm, its two values
differ by `cω`. For a scalar `h∈k`, the same-ray change

```text
a' = a+h aq
```

changes `ab` by `hω` and leaves the return equation unchanged because
`q²=bλκa=0`. Choose `h` to remove the discrepancy. Proposition 7.1 lets us
choose the altered arrow in a private bitransit pair for every diamond; these
arrows are all distinct, so the corrections commute and affect no other
diamond.

Now normalize every fold by (6.19), using the value of its competing cycle
*after* the diamond corrections. A diamond correction may lie on a nonbase
part of such a cycle, but it merely changes that cycle value inside the same
ray layer, and the subsequent triangular square root absorbs the change.
Conversely, the fold correction changes only its base-loop arrow. Proposition
7.1 says that a clean diamond has no supplementary arrow at any of its four
vertices, in particular no loop, so a later fold correction cannot change a
diamond path. Distinct fold corrections are compatible because completed
fold supports are vertex-disjoint.

Finally propagate the normalized fold loop, or an arbitrary initial loop in
an unanchored component, along each bridge path as after Proposition 6.3.
Every bridge endpoint carries a loop and hence is not a diamond vertex. A
component is a path with at most one fold base, so it has neither a transport
cycle nor two prescribed values; at an anchored component the already
normalized fold loop is retained. Thus bridge propagation changes no diamond
and does not undo a fold. This proves cross-family compatibility without any
stronger arrow-disjointness assertion.

Every changed arrow is bitransit. By Lemma 4.1, no such arrow belongs to a
representative-dependent singular pair. The literal factors killed in
Theorem 4.5 are therefore untouched, and universally zero pairs remain zero
under same-ray changes. Hence zero detection is preserved.

Completed folds, bridges, and diamonds are now literal. For any other
nondeep contour, remove a proper common context from one elementary
interlacement and induct on total path length. The induction ends either at
two identical paths or at an essential contour, which Proposition 6.2 makes
one of the three normalized forms. Associativity propagates proportionality
back through the removed contexts. ∎

## 8. Exactness of contour functions

The selector leaves scalar discrepancies between paths with the same ray.
This section proves that arrow rescaling removes all of them. The coefficient
group may be any abelian group; no hypothesis on the characteristic enters.

### 8.1. Contour functions and factorization joins

Let `Z` be an abelian group, written additively. A **contour function** assigns
`c(p,q)∈Z` to parallel stable paths with the same ray and satisfies

```text
c(p,q)+c(q,r)=c(p,r),
c(up,uq)=c(p,q)=c(pv,qv)                                 (8.1)
```

whenever all paths displayed in the relevant equality are stable (in
particular, their ray products are nonzero). For an arrow function `a`, put

```text
(δa)(p,q)=Σ_(arrow occurrences in p) a(α)
           -Σ_(arrow occurrences in q) a(β).             (8.2)
```

We shall prove `c=δa`.

Order the nonzero rays starting at one object by right divisibility:

```text
α≤β                  if and only if                  β=αξ.
```

**Lemma 8.1.** Two rays with a common upper bound have a join. If three
pairwise incomparable rays have all three pairwise joins, one of the joins
lies above the other two. The left-divisibility dual holds at a fixed target.

**Proof.** If incomparable `α,β` had two minimal common upper bounds
`u=αp=βq` and `v=αr=βs`, the four residual rays `p,q,r,s` would form a
crown. They are low because each has a nonzero multiplication by the last
arrow of `α` or `β`. Proposition 5.2 excludes this crown. Finiteness now
gives a unique least common upper bound.

For three incomparable rays `α,β,γ`, suppose their joins
`u=α∨β`, `v=β∨γ`, `w=γ∨α` were pairwise incomparable. The six residual
factors in these three join equations form a low six-crown by cancellation.
Thus two joins are comparable. If, say, `u≤v`, then `v` is also an upper
bound of `α,γ`, so `w≤v`. ∎

**Lemma 8.2.** If the two sides of an essential contour begin with distinct
arrows `α,β` and have common ray `μ`, then `μ=α∨β`. Dually, `μ` is the
greatest common lower bound of their terminal arrows.

**Proof.** The arrows are incomparable, since a factorization of one through
the other would cancel to a proper interlacement. Let `j=α∨β` and write
`μ=jξ`. If `ξ` were nonidentity, the two paths for `j`, followed by the common
suffix `ξ`, would interlace the contour sides. Hence `ξ` is an identity. ∎

At most three arrows start or stop at an object, because four give the
separated four-star of Section 3.1. Lemma 8.2 therefore leaves at most three
interlacing classes above one ray.

### 8.2. Efficient low tackles

A **low chain segment** is a nonempty finite consecutive part of a low zigzag
in the display of Section 5.3, with all four neighbor nonfactorizations
retained at each internal source and target. A one-ray segment is allowed: it
is low precisely when its ray is nonprofound. A **source tackle rooted at
`y`** is such a segment which starts at `y` and whose last ray is an arrow
`τ`; this last arrow is its **hook**. Thus a nonprofound arrow starting at
`y` is by itself a source tackle rooted at `y`. Reversing arrows gives a
target tackle and its **cohook**.

The **path height** `h(ν)` of a ray is the greatest length of an arrow path
representing it. Read the path heights along a tackle from its root toward
its hook. Order the resulting finite words lexicographically, with a proper
extension larger when all common entries agree. Tackles at one root have
bounded length: otherwise the finitely branching tree of their initial
segments would contain an infinite low zigzag, contrary to Proposition 5.2.
Thus a source tackle of maximal path-height word exists whenever any source tackle
does; call it **efficient**.

**Lemma 8.3 (boundary and replacement).**

1. If the hook `τ` of an efficient source tackle occurs in a side `pτu` of
   an essential contour, then
   `p` is the identity. The dual statement holds for cohooks.
2. Suppose three arrows `β,γ,δ` start at one object and `γ` is the hook of
   an efficient tackle. Assume that `β∨γ` and `γ∨δ` exist and that either
   `β∨δ` does not exist or `γ≤β∨δ`. Then one of `β,δ` replaces `γ` as
   the hook of an efficient tackle with the same preceding chain. The
   fixed-target dual also holds.

**Proof.** Write the efficient tackle as

```text
T=(ρ₁,σ₁,…,ρ_(n-1),σ_(n-1),τ),       τ=ρ_n.
```

Let `v=pτu` be one contour side and let the other begin with `α` and end
with `ζ`. Assume `p` is nonidentity.

First suppose `T=(τ)`. The other side cannot be the single arrow `ζ`,
since then its irreducible ray would equal the longer ray `pτu` with
nonidentity `p`. Hence the rays `τu` and `ζ` are low: each has a nonzero
neighbor displayed by the two contour sides. They are incomparable.
Indeed, `τu=hζ` would give the contour sides a common terminal context,
whereas `ζ=hτu` would factor the irreducible ray `ζ` through a
nonidentity ray; the residual equality case `ζ=τ` would identify the
distinct terminal arrows of an essential contour. Hence `(τu,ζ)` is a
source tackle rooted at the same object as `T`. Its path-height word is larger than
that of `T`: its first entry is larger if `u` is nonidentity, and if `u` is
an identity it is a proper extension of the one-entry word. This contradicts
efficiency.

We may therefore assume that `T` has a predecessor `σ_(n-1)` to its hook.
The two rays `τu,ζ` cannot extend the tackle. An equality `τu=hζ` would
give the contour sides a common terminal context. The opposite comparison
`ζ=hτu` would factor the irreducible boundary arrow `ζ` through a
nonidentity composite, with equality excluded by the distinct contour sides.
An equality `σ_(n-1)=τu h` would, after cancellation, factor the hook `τ`
through its tackle neighbor. The other contour side cannot be
the single arrow `ζ`: its irreducible ray would then equal the distinct
longer ray `pτu` with nonidentity `p`. Thus `ζ` has a nonzero neighboring
arrow on that side, while `τu` has the nonzero left context `p`. Both new
rays are low. By
efficiency, the remaining neighbor condition must fail, giving

```text
τu=σ_(n-1)u_(n-1).                                      (8.3)
```

Substitute this equality into `v`. At the next alternating step, the two
rays `pσ_(n-1),α` cannot extend the tackle. An equality
`pσ_(n-1)=αh` would give the contour sides a common initial context, while
the opposite comparison `α=(pσ_(n-1))h` would factor the irreducible
boundary arrow `α` through a nonidentity composite. An equality
`ρ_(n-1)=h pσ_(n-1)` would violate the preceding tackle
comparison after cancellation. The other side cannot be the single arrow
`α` for the same irreducible-versus-longer-ray reason. Thus `α` and
`pσ_(n-1)` again have displayed nonzero neighbors and are low. Efficiency
therefore gives

```text
pσ_(n-1)=p_(n-2)ρ_(n-1).                                (8.4)
```

Alternating (8.3) and (8.4) down the finite tackle yields nonidentity paths
`u_i,p_(i-1)` with

```text
ρ_(i+1)u_(i+1)=σ_i u_i,
p_iσ_i=p_(i-1)ρ_i                   (1≤i<n).             (8.5)
```

At every step, one excluded factorization is the contour common-context
factorization and the other is the tackle neighbor factorization; the
displayed adjacent equation supplies lowness. At `i=1`, the same comparison
forces `ζ` to be a terminal factor of `ρ₁u₁`; write
`ρ₁u₁=hζ`. Starting with `p_(n-1)=p` and `u_n=u`, successive
substitution in (8.5) rewrites the first contour side as

```text
pτu ∼ p_(n-2)ρ_(n-1)u_(n-1) ∼ ⋯ ∼ p₀ρ₁u₁=p₀hζ.
```

Each step is a proper contextual interlacement supplied by the nonidentity
factor on the other side of the displayed transition. The last path shares
the nonidentity terminal context `ζ` with the other contour side
`αqζ`. It is therefore interlaced with both sides, a contradiction. Thus
`p` is the identity. The cohook statement is dual.

For the replacement statement, first suppose the tackle is the singleton
`(γ)`. The joins with `γ` make `β` and `δ` nonprofound, so `(β)` and
`(δ)` are source tackles at the same root. Their one-entry path-height words equal
that of `(γ)`, hence both are efficient replacements.

Otherwise let `σ` precede `γ`. Both replacement arrows
are low: their joins with `γ` give nonzero proper contexts. Replacing the
last hook by `β` can fail only if `β≤σ`. Indeed, the apparent opposite
comparison `σ≤β` forces `σ=β` because `β` is irreducible, and hence also
gives `β≤σ`. The same holds for `δ`. If both replacements
failed, `β∨δ` would exist and satisfy `β∨δ≤σ`. This contradicts the
first hypothesis alternative. Under the second alternative it gives
`γ≤β∨δ≤σ`, contradicting the original neighbor
nonfactorization. Thus one replacement works. Its path-height word is unchanged
because both last rays are arrows, so it is efficient. ∎

### 8.3. The residue induction

Say that `c` **clings** to a ray `μ` if one can choose one path from every
interlacing class over `μ` so that all pairwise `c`-values among the choices
are zero.

We shall repeatedly use the following elementary observation. If an arrow
function has zero coboundary on every essential contour of a ray category,
then its coboundary is zero on every contour: along one elementary
interlacement, remove the common nonidentity context, and induct on total
path length; then use the cocycle identity along an interlacing chain.
Consequently such a correction preserves clinging for every ray.

**Lemma 8.4 (source correction).** For each object `y`, there is an arrow
function `a_y` such that `c-δa_y` clings to every ray to which `c` already
clings and to every nonzero ray starting at `y`.

**Proof.** Let `M_y(P)` be the number of pairs `(T,ν)` in which `T` is a
source tackle rooted at `y` and `ν` is a nonzero ray factoring through the
hook of `T`. This is finite. We induct on `M_y(P)`.

If `M_y(P)=0`, every arrow starting at `y` is profound: a nonprofound arrow is
already a singleton source tackle, and its own nonzero ray factors through
its hook. A profound arrow lies on no essential contour. For
if another path had the same ray, the arrow would have a nonzero neighboring
multiplication; a different one-arrow path cannot represent the same
irreducible ray. Hence every ray starting at `y` has one interlacing class,
and no correction is needed.

Assume `M_y(P)>0`. Choose an efficient source tackle with hook `τ`, and
choose a longest nonzero arrow path containing that occurrence of `τ`. Let
`μ` be its ray. Then

```text
⟨μ⟩={0,μ}.                                                (8.6)
```

Indeed, a nonzero multiplication of `μ` by any nonidentity ray would, after
taking the adjacent arrow in that ray, lengthen the chosen path through
`τ`. Thus `μ` is profound. Since `τ` is low, `μ≠τ`; the quotient
`P̄=P/⟨μ⟩` is proper and all arrows survive.

No new low tackle is created in `P̄`. A nonzero factorization among
surviving rays in the quotient is exactly the same factorization in `P`,
and every quotient witness that a ray is low lifts to `P`. The pair
`(T,μ)` has disappeared, so `M_y(P̄)<M_y(P)`. Mildness and Proposition
5.1 make `kP̄` representation-finite and make every further proper residue
eligible for the same induction. Apply the induction hypothesis in `P̄`
and lift its arrow function to `P`. Call the resulting contour function
`c'`. It clings to every previously protected ray and every ray starting at
`y`, except perhaps `μ`. Any further arrow correction whose coboundary
vanishes on `P̄` preserves all of this work.

Let `N` be the number of interlacing classes over `μ`. Different classes
have different first arrows, so the three-arrow bound gives `N≤3`. If
`N>1`, choose a path in a second class. Together with the chosen maximal
path it is an essential contour. Lemma 8.3 makes the selected occurrence of
`τ` the first arrow of the maximal path. A second occurrence there would
have a nonidentity prefix and is therefore impossible. If the other contour
side contained `τ`, Lemma 8.3 would make it start with `τ` too, which would
interlace the two sides. Thus `τ` occurs exactly once on one side and not on
the other.

If `N=1`, no correction is needed. Suppose `N=2`, and choose representatives
`p,q` with `p` beginning in `γ=τ`; put `d=c'(p,q)`. If `γ` occurs in no
essential contour of `P̄`, define `a'(γ)=d` and set `a'` to zero on every
other arrow. The occurrence count in the preceding paragraph gives
`(c'-δa')(p,q)=0`, and `δa'` vanishes on every surviving essential
contour.

It remains to treat `N=2` when `γ` occurs in a surviving essential contour.
Let `β` begin `q`, and let `δ` be the other initial arrow in that surviving
contour. There are exactly these three arrows at the source. Lemma 8.2 gives

```text
μ=β∨γ,
```

while `γ∨δ` survives. Join control, maximality of `μ` along the `γ`-path,
and `N=2` leave exactly two possibilities:

```text
β∨δ does not exist;        or        β∨δ=β∨γ=μ>γ∨δ.     (8.7)
```

To see the exhaustion, Lemma 8.1 orders any three existing joins. No join
can lie strictly above `μ`, by maximality. If `β∨δ<μ`, extending its two
sides to `μ` supplies a third interlacing class over `μ`; hence an existing
third join must equal `μ`. Equality `γ∨δ=μ` would give the same third class,
so that join is strictly smaller.

Lemma 8.3 says that `β` or `δ` replaces `γ` as an efficient hook. If `β`
does, then (8.7) shows that every essential contour containing `β` has
killed ray `μ`; put the value `-d` on `β` alone. Since `β` occurs on the
`q`-side, this makes `(δa')(p,q)=d`. If `δ` is the efficient
replacement, put equal values on the two companion hooks:

```text
a'(γ)=a'(δ)=d,                    a'(ξ)=0 otherwise.      (8.8)
```

The killed contour sees `γ` exactly once and `δ` not at all. Every
surviving essential contour sees either neither selected hook or, by (8.7),
one of them as the unique first arrow on each side. Hence `δa'` vanishes on
`P̄`, whereas (8.8) removes `d`. Equal signs work over every coefficient
group; opposite signs leave `2d` on the surviving `γ∨δ` contour and
therefore fail in general.

Finally suppose `N=3`. Choose representatives `p,q,r` beginning in
`γ,β,δ`. Every pair of initial arrows has join `μ` by Lemma 8.2. Relabel
`β,δ` if necessary so that Lemma 8.3 makes `β` an efficient replacement
hook. Define

```text
a'(β)=c'(q,r),              a'(γ)=c'(p,r),
a'(ξ)=0 otherwise.                                      (8.9)
```

The two selected hooks occur uniquely at the exposed boundaries. The
cocycle identity gives

```text
c'(p,q)=c'(p,r)-c'(q,r),
```

so (8.9) kills all three discrepancies. Any essential contour in `P̄`
containing one of the selected hooks would begin with it and one of the
other two arrows, and Lemma 8.2 would give one of the three killed joins.
Thus `δa'` vanishes on `P̄`.

The cases `N=1,2,3` exhaust the correction over `μ`. Adding `a'` to the
lifted residue correction proves the induction step. ∎

**Theorem 8.5.** Every abelian-valued contour function on a finite mild ray
category is an arrow coboundary.

**Proof.** List the objects and apply Lemma 8.4 successively. Its preservation
clause ensures that after the last object the corrected function clings to
every ray. For an essential contour, choose the clinging representatives of
its interlacing classes. A path and its chosen representative are connected
by finitely many elementary interlacements. In one elementary step, (8.1)
removes the common nonidentity context and replaces its value by that of a
strictly shorter equipollent pair. Induction on the total path length,
together with the cocycle identity along the finite interlacing chain,
therefore transports the contour value to the value between the chosen
representatives, which is zero.

The same length induction expresses every nonessential contour value as a
sum of shorter contour values; it ends either at a literal equality or at
essential contours, all now zero. Hence the corrected function is identically
zero. Summing the finitely many arrow functions gives `c=δa`. ∎

## 9. Assembly of the multiplicative basis

We now return to the minimal counterexample fixed after Proposition 5.1.
Theorem 7.2 gives a zero-detecting presentation in which all nondeep contours
are scalar. Theorem 4.5 gives the same conclusion for deep contours, and
interlacing propagates it to every two paths with the same nonzero ray.

Write `ε(α)` for the current representative of an ordinary arrow `α`, and
for a path `p=α₁⋯α_m` write
`ε(p)=ε(α₁)⋯ε(α_m)` for its value in `A`.

For parallel stable paths `p,q`, define `c(p,q)∈k×` by

```text
ε(p)=c(p,q) ε(q).
```

Associativity and zero detection give the multiplicative version of (8.1),
so `c` is a `k×`-valued contour function. Apply Theorem 8.5. There are arrow
scalars `a(α)∈k×` such that

```text
c(p,q)=a(p)a(q)^(-1),          a(p)=∏_(α in p)a(α).
```

Replace every arrow value by `a(α)^(-1)ε(α)`. Then any two paths with the
same nonzero ray have equal values. Since the change is by nonzero scalars,
zero detection remains true.

For every nonidentity nonzero ray `r`, choose any positive-length path `p_r`
with that ray and put

```text
b_r=ε(p_r).
```

For the identity ray `1_x`, put `b_(1_x)=e_x`. Thus `b_r` is defined for
every nonzero ray and is independent of the chosen path. If composable rays
`r,s` are both nonidentity, concatenating their chosen positive-length paths
gives

```text
b_r b_s=0              if rs=0,
b_r b_s=b_(rs)         if rs≠0.                          (9.1)
```

If either ray is an identity, (9.1) follows directly because the
corresponding `e_x` is the identity at the relevant endpoint.

The elements `b_r`, already including the primitive identities, form a ray
transversal.
Proposition 2.2 says that this is a vector-space basis and that its
intersection with every `rad(A)^n` is a basis of that ideal. Equation (9.1)
makes it normed multiplicative. The linear map

```text
kP→A,                  r↦b_r
```

is bijective by the basis statement and multiplicative by (9.1). It is an
isomorphism. This contradicts the minimal choice of `A` and proves parts
1--3 of Theorem A for basic connected algebras. Direct products treat the
basic disconnected case.

## 10. Matrix-unit amplification

Let now `A` be any finite-dimensional representation-finite `k`-algebra and
let `B` be its basic algebra. For primitive idempotents `e_i` and positive
multiplicities `n_i`, write

```text
A ≅ End_B(⊕_i (e_iB)^(n_i))^op.
```

Let `C` be the basic normed ray basis. For every
`b∈e_jCe_i` and rectangular matrix position `(u,v)`, let `E_uv(b)` be the
matrix with sole entry `b`. Then

```text
E_uv(b)E_vw(d)=E_uw(bd),
E_uv(b)E_zw(d)=0                  if v≠z.                (10.1)
```

Since `bd` is zero or a member of `C`, the decorated rectangular matrix
units form a normed multiplicative basis of `A`.

If `J=rad(B)`, then

```text
rad(A)^m = ⊕_(i,j) M_(n_j×n_i)(e_j J^m e_i).            (10.2)
```

One inclusion follows by multiplying entries. Conversely, expand an element
of `e_jJ^m e_i` as a sum of products through intermediate primitive
idempotents and choose compatible intermediate matrix positions. Equation
(10.2) follows. Decorating the members of `C∩J^m` therefore gives a basis of
`rad(A)^m`. Morita equivalence preserves representation-finiteness, so this
proves part 4 of Theorem A.

## 11. Dependency and characteristic audit

The proof uses only the following nontextbook ingredients, all proved above:

```text
finite type → endpoint chains                    Sections 2.1--2.2;
finite thin source + Hom retraction → obstruction Sections 3.1--3.2;
zero-detecting arrow presentation                 Section 4;
honest ray quotients and low-zigzag finiteness    Section 5;
fold/bridge/diamond selector                      Sections 6--7;
exactness of contour functions                    Section 8.
```

No multiplicative-basis theorem or standardness theorem is used for the
original algebra. Standardness enters only for smaller honest quotients in
the minimal-counterexample induction. The finite programs prove only the
bounded statement of Proposition 7.1; Propositions 6.2 and 6.4 supply the
human exhaustion bridge.

The sole characteristic-sensitive equation is the triangular square root
(6.19). It requires a square root of `A`, supplied by algebraic closedness,
and division by `2`. All zero detection, quotient induction, weak-zigzag
arguments, contour-function exactness, and the final assembly are
characteristic-independent. Thus the obstruction in characteristic two is
localized to completed order-two folds: when the competing cycle has value
`Ar²+Br³`, changing the base-loop representative to `ar+br²` alters the
coefficient of `r³` by `2ab`, which need not permit the term `Br³` to be
removed in characteristic two.

## 12. Computational certificate boundary

Only Proposition 7.1 has a machine-certified finite part. Its mathematical
input and exhaustive scope are stated before that proposition; Section 7.2
records the exact integral certificates, commands, and output totals. Every
other occurrence obstruction in Sections 3, 4, and 6 is proved in the text
by a displayed thin source, a complete residual factorization table, and an
explicit nonpositive Tits vector or orbit-dimension count.
