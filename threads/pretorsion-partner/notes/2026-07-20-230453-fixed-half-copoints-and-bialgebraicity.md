Date: 2026-07-20 23:04:53 JST
Agent: codex
Type: proof and synthesis

# Fixed-half copoints and arbitrary bialgebraicity

## 1. Setup

Let `A` be a finite-dimensional algebra over a field.  Fix a
quotient-closed additive subcategory `T`, put

```text
F₀=φ(T),   Z₀=T∩F₀,
```

and identify a realized middle with its set of indecomposable isomorphism
classes.  The natural inclusion-ordered fixed-`T` middle lattice is

```text
L_T={Z:Z₀⊆Z⊆T and Z=T∩Cogen Z}.
```

Its closure on `ind T` is

```text
c_T(C)=ind(T∩Cogen(Z₀∪add C)).                    (1.1)
```

By Claims 42, 62, and 64, this is also the natural fixed-`T` partner
lattice; (1.1) is finitary and anti-exchange.  The partner reconstructed
from a middle `Z` is

```text
F_Z={Y:t_T(Y)∈add Z}.                              (1.2)
```

There is an exact dual setup for fixed submodule-closed `F`, with

```text
T₀=ψ(F),   Z₀'=T₀∩F,
c_F(C)=ind(F∩Gen(Z₀'∪add C)).                      (1.3)
```

All orders in this note are natural inclusion orders unless explicitly
said otherwise.

## 2. What finitary anti-exchange gives abstractly

Let `c` be a finitary closure operator on an arbitrary set `E`, and let
`L=Fix(c)`.

### 2.1 Copoint separation

The union of a chain of closed sets is closed.  Indeed, a point in the
closure of the union has a finite witness, and that finite witness lies in
one member of the chain.  Consequently, if `C` is closed and `x∉C`, Zorn's
lemma gives a maximal closed set `M_x` containing `C` and omitting `x`.
Such an `M_x` is a copoint rooted at `x`, and

```text
C=∩_{x∉C} M_x.                                     (2.1)
```

The copoints are exactly the completely meet-irreducible elements of `L`.
One direction follows immediately from maximality: in a meet expression
for a copoint rooted at `x`, some factor must still omit `x`.  Conversely,
if `M` is completely meet-irreducible, then the intersection of all strict
closed supersets is strictly larger than `M`; any point in the difference
makes `M` maximal among the closed sets omitting that point.

Thus every finitary closure lattice is co-spatial.  Anti-exchange is not
needed for this conclusion.

### 2.2 Roots and the exact coalgebraicity obstruction

If `c` is also anti-exchange, a copoint has a unique root `x`, and

```text
c(M∪{x})=M∪{x}                                     (2.2)
```

is its unique upper cover.  For if a second point `y` entered the left hand
side, maximality would also put `x` in `c(M∪{y})`, contradicting
anti-exchange.

The following are equivalent:

1. `L` is co-algebraic;
2. every copoint is cocompact;
3. every completely meet-irreducible is cocompact.

When they hold, the cocompact elements are exactly the finite, possibly
empty, meets of copoints.  Indeed, (2.1) proves co-algebraicity from
cocompact copoints.  Conversely, a completely meet-irreducible expressed as
a meet of cocompact elements must equal one factor.  Applying cocompactness
to (2.1) gives the finite-meet description.

### 2.3 Sharp abstract counterexample

On `E=Z`, let `c(S)` be the ordinary order-convex hull.  This closure is
finitary, with two-point witnesses, and anti-exchange.  Its closed sets are
the integer intervals, including rays, the empty set, and `Z`.

Only the top `Z` is cocompact.  If a proper interval `K` lies to the left of
some `p∉K`, then

```text
D_n=[p+n,∞)∩Z
```

has empty total intersection contained in `K`, while no finite intersection
is contained in `K`; use the leftward rays in the dual case.  The copoints
are exactly the initial and final rays, so the lattice is co-spatial but not
co-algebraic.  Finitarity plus anti-exchange therefore does not by itself
settle co-algebraicity of fixed-half lattices.

## 3. Exact reject classification of fixed-`T` copoints

For a target `X∈ind(T\Z₀)` and a class `C⊆ind T`, put

```text
R_X(C)=r_{Z₀∪add C}(X),
Γ_X={R_X(C):C⊆ind T}.                               (3.1)
```

Here `r_D(X)` is the intersection of the kernels of all maps from `X` to
objects of `D`.  Then

```text
X∈c_T(C)  iff  R_X(C)=0,
R_X(C∪D)=R_X(C)∩R_X(D).                             (3.2)
```

Every member of `Γ_X` is attained by a finite seed.  This is a finite-length
argument: an arbitrary intersection of submodules of `X` stabilizes after a
finite subintersection.  It should not be attributed merely to finitarity of
the closure.

Call `R∈Γ_X` an atom when it is a minimal nonzero member under inclusion.
For such an atom set

```text
M_T(X,R)={Y∈ind T:R⊆r_Y(X)}.                        (3.3)
```

### Theorem 3.1

There is a root-preserving bijection

```text
CMI(L_T)  ↔  ⨆_{X∈ind(T\Z₀)} At(Γ_X),              (3.4)
```

given by `(X,R)↦M_T(X,R)`.  Its inverse sends a copoint `M` rooted at `X`
to

```text
R=r_M(X).                                           (3.5)
```

The unique upper middle of `M_T(X,R)` is

```text
add(M_T(X,R)∪{X}).                                  (3.6)
```

#### Proof

Choose a finite `C` attaining `R`.  Since `R⊆r_{Z₀}(X)` and
`R⊆r_C(X)`, (3.3) contains both `Z₀` and `C`; it omits `X`.  Every map
from `X` to an object of (3.3) kills `R`, while `C∪Z₀` attains `R`, so

```text
r_{M_T(X,R)}(X)=R.                                  (3.7)
```

The class is closed under (1.1).  If `Y` embeds into a finite direct sum of
objects of `Z₀∪M_T(X,R)`, compose any map `X→Y` with that embedding.  Every
component kills `R`, hence the original map kills `R`.

If `Y∉M_T(X,R)`, then

```text
r_{M_T(X,R)∪{Y}}(X)=R∩r_Y(X)<R.                    (3.8)
```

This is an attained member of `Γ_X`, so atomicity forces it to be zero.
Thus adjoining any outside object forces `X`, and (3.3) is a copoint rooted
at `X`.

Conversely let `M` be a copoint rooted at `X`.  Since `X∉Cogen M`, the
attained reject `R=r_M(X)` is nonzero.  An attained

```text
0<R'<R
```

would make `c_T(M∪C_{R'})` a strict closed enlargement of `M` still
omitting `X`, contrary to maximality.  Hence `R` is an atom.  Formula (3.3)
then gives a closed class containing `M` and omitting `X`, so maximality
gives equality.  Anti-exchange makes the root unique, proving the disjoint
union in (3.4).  Formula (3.6) follows from (2.2).  ∎

### 3.2 The simple kernel form

There is an even shorter description once a copoint is already given.  If
`M` is rooted at `X` and `0≠K⊆r_M(X)` is any submodule, then

```text
M={Y∈ind T: every f:X→Y kills K}.                   (3.9)
```

Indeed, the right hand side is closed, contains `M`, and omits `X`, so
copoint maximality forces equality.  In particular one may take `K` to be
a simple submodule.  Different embedded simple submodules can define the
same copoint; the canonical parameter in (3.4) is the full attained reject
`r_M(X)`.

The earlier semisimple parameter

```text
soc r_{Z₀}(X)∩r_C(X)=soc R_X(C)
```

is useful for separation polymatroids and numerical witness bounds, but it
is unnecessary for classifying copoints.

The partner represented by (3.3) is reconstructed using (1.2).

## 4. Exact trace classification of fixed-`F` copoints

Fix `X∈ind(F\Z₀')` and put

```text
H_X(C)=t_{Z₀'∪add C}(X),
Θ_X={H_X(C):C⊆ind F}.                               (4.1)
```

Then

```text
X∈c_F(C)  iff  H_X(C)=X,
H_X(C∪D)=H_X(C)+H_X(D),                             (4.2)
```

and every value is finitely attained by ACC on the finite-length module
`X`.

For a maximal proper attained trace `H∈Θ_X`, define

```text
N_F(X,H)={Y∈ind F:t_Y(X)⊆H}.                        (4.3)
```

Exactly dually to Theorem 3.1,

```text
CMI(L_F)  ↔  ⨆_{X∈ind(F\Z₀')} MaxProp(Θ_X),         (4.4)
```

with inverse `N↦t_N(X)`.  Closure of (4.3) follows by precomposing maps
`Y→X` with a generating epimorphism onto `Y`.  If `Y` is outside (4.3),
then `H+t_Y(X)` is a strictly larger attained trace, hence equals `X` by
maximality.  Conversely, an attained trace strictly between `t_N(X)` and
`X` would produce a strict closed enlargement of `N` still omitting its
root.

Thus the top projection and Nakayama reduction used for polymatroid ranks
are also unnecessary for copoints.

## 5. Every fixed-half copoint is cocompact

The finite-dimensional module structure rules out the abstract escape in
Section 2 over every field.  No finiteness of quotient isomorphism types is
needed.

### Theorem 5.1: simple-kernel descent

Let `U∈T` be any finite-length module, not necessarily indecomposable, and
let `K⊆r_{Z₀}(U)` be a simple submodule.  Define

```text
D_T(U,K)={Y∈T: every f:U→Y kills K}.                 (5.1)
```

Then `D_T(U,K)` is a cocompact element of `L_T`.

#### Proof

The class contains `Z₀`, avoids `U`, and is closed under (1.1) by composing
maps with cogenerating monomorphisms.  Induct on the composition length of
`U`.

Let closed middles `(Z_i)_{i∈I}` satisfy

```text
∩_{i∈I}Z_i⊆D_T(U,K).                                (5.2)
```

Since the identity of `U` does not kill `K`, some indecomposable summand
`V` of `U` lies outside `D_T(U,K)`.  The total-intersection hypothesis
gives an index `i₀` with `V∉Z_{i₀}`.  Hence the additive class `Z_{i₀}`
also omits `U`.  Put

```text
L=r_{Z_{i₀}}(U).
```

This reject is nonzero: finite length makes `r_{Z_{i₀}}(U)=0` equivalent
to a monomorphism into a finite sum of `Z_{i₀}`-objects, while
`Z_{i₀}=T∩Cogen Z_{i₀}`.  If `K⊆L`, then
every map from `U` to every object of `Z_{i₀}` kills `K`, so
`Z_{i₀}⊆D_T(U,K)` and one factor suffices.

Otherwise simplicity gives `K∩L=0`.  Set

```text
U'=U/L,   K'=(K+L)/L.                               (5.3)
```

Then `U'∈T` by quotient closure, `K'` is simple, and
`K'⊆r_{Z₀}(U')`: every map `U'→Z₀` pulls back to a map `U→Z₀` killing
`K`.  Thus `D_T(U',K')` is an eligible closed middle of the same form and
has a strictly shorter source.

For every `Y∈Z_{i₀}`, all maps `U→Y` kill `L` by definition of the reject,
so they factor uniquely through `U'`.  Hence

```text
Z_{i₀}∩D_T(U,K)=Z_{i₀}∩D_T(U',K').                 (5.4)
```

The total intersection in (5.2) is contained in the right-hand class of
(5.4).  By induction, a finite subintersection lies in
`D_T(U',K')`; adjoining `Z_{i₀}` and using (5.4) makes it lie in
`D_T(U,K)`.  The length-one case is the first alternative, so the induction
terminates.  ∎

### Theorem 5.2: simple-quotient descent

Let `U∈F` be any finite-length module and let `q:U→S` be an epimorphism to
a simple module such that

```text
q(t_{Z₀'}(U))=0.
```

Define

```text
D_F(U,q)={Y∈F:qf=0 for every f:Y→U}.                 (5.5)
```

Then `D_F(U,q)` is a cocompact element of `L_F`.

#### Proof

This class contains `Z₀'`, avoids `U`, and is closed under (1.3) by
precomposing maps with generating epimorphisms.  Again induct on the length
of `U`.

Since `q` is nonzero on some indecomposable summand `V` of `U`, that
summand lies outside `D_F(U,q)`.  Given
`∩_iZ_i⊆D_F(U,q)`, choose `i₀` with `V∉Z_{i₀}`; then `Z_{i₀}` omits
`U`.  Put

```text
H=t_{Z_{i₀}}(U)<U.                                  (5.6)
```

The inequality is strict because finite length makes a full trace equal to
generation by finitely many `Z_{i₀}`-objects, whereas `U∉Z_{i₀}`.

If `q(H)=0`, then `Z_{i₀}⊆D_F(U,q)`.  Otherwise

```text
q'=q|_H:H→S
```

is epic, `H∈F` by submodule closure, and `q'` kills `t_{Z₀'}(H)` because
every map `Z₀'→H→U` is killed by `q`.  Every map from an object of
`Z_{i₀}` to `U` has image in `H`, so corestriction gives

```text
Z_{i₀}∩D_F(U,q)=Z_{i₀}∩D_F(H,q').                  (5.7)
```

Now `H` has strictly smaller length.  Induction followed by adjoining
`Z_{i₀}` proves cocompactness.  ∎

### Corollary 5.3: arbitrary fixed-half bialgebraicity

Every natural fixed-half partner lattice of every finite-dimensional
algebra over every field is bialgebraic.

For fixed `T`, let a copoint `M` be rooted at `X`.  Choose a simple
submodule `K⊆r_M(X)`.  Formula (3.9) gives

```text
M=D_T(X,K),
```

so Theorem 5.1 makes it cocompact.  Dually, for a fixed-`F` copoint `N`
rooted at `X`, choose a maximal submodule `P⊇t_N(X)` and let
`q:X→X/P`.  Then `X/P` is simple and copoint maximality gives

```text
N=D_F(X,q),
```

so Theorem 5.2 applies.

There is also a direct cocompact decomposition.  For a closed `C∈L_T` and
each `X∈ind(T\C)`, choose a simple

```text
K_X⊆r_C(X).
```

Then `C⊆D_T(X,K_X)`, the latter class omits `X`, and therefore

```text
C=∩_{X∈ind(T\C)}D_T(X,K_X).                         (5.8)
```

Every factor is cocompact by Theorem 5.1.  Dually, for each `X∈ind(F\C)`,
choose a maximal submodule containing `t_C(X)` and use its simple quotient
in Theorem 5.2.  Thus every natural fixed-half lattice is co-algebraic;
Claims 62 and 64 give algebraicity.
For fixed `T`, ambient pretorsion order reverses the natural order; for fixed
`F`, it agrees with it.  Bialgebraicity survives the order duality.

This is a fiber theorem.  It does not by itself assert global algebraicity
or co-algebraicity of `PT(A)`.

## 6. Global completely irreducible labels

Take `T=mod A`.  Then `Z₀=0` and `L_T=L_S(A)`.  Theorem 3.1 gives all
completely meet-irreducibles of `L_S(A)` as

```text
M(X,R)={Y:R⊆r_Y(X)},
R∈At{r_C(X):C⊆ind A}.                               (6.1)
```

Take dually `F=mod A`.  The classification (4.4) gives all completely
meet-irreducibles of `L_Q(A)` as

```text
N(X,H)={Y:t_Y(X)⊆H},
H∈MaxProp{t_C(X):C⊆ind A}.                          (6.2)
```

Combining (6.1)--(6.2) with Claims 47 and 65 completely labels the global
irreducibles of `PT(A)` for arbitrary representation type:

```text
CJI(PT(A))
 = {(Gen X,mod A):X∈ind A}
   ⊔ {(ψ(M(X,R)),M(X,R)):(X,R) as in (6.1)},         (6.3)

CMI(PT(A))
 = {(mod A,Cogen X):X∈ind A}
   ⊔ {(N(X,H),φ(N(X,H))):(X,H) as in (6.2)}.         (6.4)
```

These are classifications of complete irreducibles.  They do not classify
ordinary noncompact irreducibles, and they do not imply that `PT(A)` itself
is algebraic or co-algebraic.

## 7. Canonical implications

- Natural fixed-half lattices are always algebraic, spatial, and co-spatial.
- Their completely meet-irreducibles now have the exact reject-atom and
  trace-coatom descriptions (3.4) and (4.4).
- Co-algebraicity is exactly cocompactness of these copoints; it is not a
  formal consequence of anti-exchange.
- The simple-kernel/simple-quotient length descent makes every fixed half
  bialgebraic, without a field or representation-type restriction.
- Claims 47 and 65 together with the copoint theorem give the explicit
  arbitrary-type global labels (6.3)--(6.4).
- The abstract integer-interval escape is blocked by finite module length:
  every attempted escaping meet descends to a strictly shorter source or
  target.
