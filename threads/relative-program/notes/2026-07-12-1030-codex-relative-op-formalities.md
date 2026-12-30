Date: 2026-07-12 10:30 JST
Agent: codex
Type: proof

# Relative OP: formal definitions, duality, deformation, and the Frobenius cutoff

## Scope and standing hypotheses

Let `E` be a Krull--Schmidt exact category with finitely many isomorphism
classes of indecomposable objects.  As in the relative-program ledger, full
additive subcategories are closed under isomorphisms, finite direct sums, and
direct summands, and are identified with subsets of

```
X_E = ind E,             n = |X_E|.
```

Whenever the extraction lemma is used below, retain the ledger's standing
nilpotence hypothesis on radicals.  This includes the intended examples of
finite extension-closed subcategories of `mod A` with an induced or coarser
exact structure.

For `C subseteq X_E`, write `add C` for the corresponding additive
subcategory.  It is **deflation-closed** if, for every deflation

```
U ->> V
```

with `U in add C`, one has `V in add C`.  It is **inflation-closed** if, for
every inflation

```
U >-> V
```

with `V in add C`, one has `U in add C`.  Denote the two closure systems by
`Def(E)` and `Inf(E)`.

The size of `C` is

```
|C| = number of indecomposable isomorphism classes in C.
```

It is not composition length, Grothendieck-group rank, or the size of a
missing set.  In particular the relative profiles are

```
R_def(E;q) = sum_{C in Def(E)} q^{|C|},
R_inf(E;q) = sum_{C in Inf(E)} q^{|C|}.                 (1)
```

This is the same present-object grading used in the OP ledger; no reversal of
the exponent is made.

**Graded relative OP** for `E` is

```
R_def(E;q) = R_inf(E;q).                               (OP_E)
```

**Weak relative OP** is its specialization

```
|Def(E)| = |Inf(E)|,                                   (wOP_E)
```

or equivalently equality at `q=1`.  Graded OP implies weak OP, but no converse
is formal.

## 1. Opposition and exact (anti-)equivalence

Give `E^op` the opposite exact structure: an `E`-conflation

```
X >-> Y ->> Z
```

becomes the `E^op`-conflation

```
Z >-> Y ->> X.
```

The identity on objects then gives size-preserving identifications

```
Def(E^op) = Inf(E),             Inf(E^op) = Def(E),     (2)
R_def(E^op;q) = R_inf(E;q),     R_inf(E^op;q) = R_def(E;q).
```

Thus relative OP is exactly invariance of the deflation profile under exact
opposition:

```
OP_E  <=>  R_def(E;q) = R_def(E^op;q).
```

If

```
F : E -> E'
```

is a covariant exact equivalence, it induces size-preserving isomorphisms on
the two closure systems separately.  If `F` is a contravariant exact
equivalence, meaning that it sends `X >-> Y ->> Z` to the conflation
`FZ >-> FY ->> FX`, it instead induces

```
Def(E) ~= Inf(E'),             Inf(E) ~= Def(E')        (3)
```

by inclusion-preserving, size-preserving maps.  Consequently:

1. graded and weak OP are invariants of exact equivalence;
2. an exact contravariant self-equivalence of `E` proves graded OP for `E`;
3. involutivity is unnecessary -- an exact anti-equivalence is enough.

An equivalence only of stable categories, derived categories, or underlying
additive categories does not meet the hypothesis in (3).

It is useful to package the failure as

```
Delta_E(q) = R_def(E;q) - R_inf(E;q).
```

Equation (2) says `Delta_{E^op} = -Delta_E`.  More generally, suppose an
anti-equivalence of an underlying additive category sends one exact structure
`S` to another exact structure `S'`.  Then

```
R_def(S;q) = R_inf(S';q),       R_inf(S;q) = R_def(S';q),
Delta_S(q) = -Delta_{S'}(q).                            (4)
```

Hence duality-fixed vertices of a deformation space satisfy graded OP, while
a two-element duality orbit only pairs the two OP defects with opposite sign.
It does not prove OP at either vertex separately.

### Exact-structure cube labels under `k`-duality

For the ledger's exact-structure cube on a representation-finite algebra, the
preceding pairing has a concrete label formula.  Let `D` be a subset of the
nonprojective indecomposable right `A`-modules, with `Z in D` labelling the AR
conflation

```
0 -> tau_A Z -> M_Z -> Z -> 0,
```

and write `E_D(A)` for the corresponding exact structure.  To avoid confusing
the subset `D` with vector-space duality, write the latter as `D_k`.  Applying
`D_k` gives

```
0 -> D_k Z -> D_k M_Z -> D_k(tau_A Z) -> 0.            (5)
```

Contravariant equivalence preserves the almost-split property with the arrows
reversed, so (5) is the AR conflation in `mod A^op` ending at
`D_k(tau_A Z)`.  Thus the dual cube label is

```
D^vee = { D_k(tau_A Z) : Z in D }.                     (6)
```

Here `tau_A` bijects nonprojectives with noninjectives, and `D_k` sends
noninjectives to nonprojectives over `A^op`, so this is indeed a bijection of
the two wall-label sets.  The restricted duality is an exact anti-equivalence

```
E_D(A) -> E_{D^vee}(A^op),
```

and hence

```
R_inf(E_D(A);q) = R_def(E_{D^vee}(A^op);q),
R_def(E_D(A);q) = R_inf(E_{D^vee}(A^op);q).             (7)
```

In particular, internal relative OP at the vertex `D` is equivalent to the
paired **deflation-cube** identity

```
R_def(E_D(A);q) = R_def(E_{D^vee}(A^op);q),             (8)
```

and weak OP is its `q=1` specialization.  Even after choosing an
anti-isomorphism `A ~= A^op`, the transported label `D^vee` need not equal
`D`.  A duality-fixed label proves OP; a nonfixed pair only has opposite
defects as in (4).  This label transport is load-bearing in cube tests.

## 2. Formal deformation and product facts

Let `S_0 subseteq S_1` be exact structures on the same additive category,
where `S_1` has all conflations of `S_0` and possibly more.  More conflations
impose more closure relations, so

```
Def(S_1) subseteq Def(S_0),       Inf(S_1) subseteq Inf(S_0).       (9)
```

Both rank profiles therefore decrease coefficientwise along refinement of
the exact structure.  The two decreases need not be equal.  In particular,
OP at the split endpoint does not formally propagate along the exact-structure
cube.

For the split exact structure every deflation and inflation splits.  Since
our additive subcategories are summand-closed, every subset of `X_E` is closed
on both sides, and therefore

```
R_def(E_split;q) = R_inf(E_split;q) = (1+q)^n.          (10)
```

If `E = E_1 direct-sum E_2` is an exact direct product, every additive
subcategory and every conflation separates into the two factors.  Thus

```
R_def(E;q) = R_def(E_1;q) R_def(E_2;q),
R_inf(E;q) = R_inf(E_1;q) R_inf(E_2;q).                (11)
```

Graded (respectively weak) OP is therefore preserved under finite exact
products.

## 3. A first coefficient obstruction and the Frobenius consequence

Let `p(E)` and `i(E)` be the numbers of indecomposable projective and
indecomposable injective objects of `E`.

**Proposition.** Under the standing extraction hypothesis,

```
[q^{n-1}] R_def(E;q) = p(E),
[q^{n-1}] R_inf(E;q) = i(E).                            (12)
```

**Proof.** The only subset of size `n-1` missing `x` is `X_E minus {x}`.  If
`x` is projective, a deflation from the additive category on the other
indecomposables to `x` would split and make `x` a summand of its source, which
is impossible.  Hence that complement is deflation-closed.

Conversely, if `x` is not projective, choose a nonsplit deflation `Y ->> x`
and write `Y = Y' direct-sum x^m`, with no `x`-summand in `Y'`.  Every
`x -> x` component lies in `rad End(x)`, since an invertible component would
split the deflation.  The extraction argument can be checked directly here:
substitute `m` copies of the deflation into its `x`-inputs.  After `r`
iterations the remaining `x`-components are products in `rad^r End(x)`.
Nilpotence makes them zero, and cancellation of a split source summand leaves
a deflation from an object of `add(Y')` to `x`.  Thus `X_E minus {x}` is not
deflation-closed.  This proves the first identity.  The second is its exact
opposite.  This also independently rechecks the top-class case of relative
ledger rows 1 and 4.  QED.

Therefore `p(E) != i(E)` is an immediate obstruction to graded relative OP.
It says nothing by itself about weak OP.

If `E` is Frobenius, its projectives and injectives coincide.  Hence the two
families have exactly the same closed sets of size `n-1` (the complements of
the projective-injectives), and in particular

```
[q^{n-1}] R_def(E;q) = [q^{n-1}] R_inf(E;q).            (13)
```

Together with the unique empty and full subcategories, Frobenius structure
forces agreement in degrees `0`, `n-1`, and `n`.  Nothing in this argument
gives the remaining coefficients or weak OP.

### Syzygy does not interchange the two geometries

The naive stronger Frobenius claim is false even for the smallest useful
symmetric example.  Let

```
A = k[t]/(t^3),       E = mod A,
M_r = A/(t^r),        r=1,2,3.
```

This is a representation-finite Frobenius exact category, with `M_3`
projective-injective.  Quotients and submodules cannot increase Loewy length,
and every shorter indecomposable occurs respectively as a quotient and a
submodule.  Hence

```
Def(E) = Inf(E)
       = { empty, {M_1}, {M_1,M_2}, {M_1,M_2,M_3} },
R_def(E;q) = R_inf(E;q) = 1+q+q^2+q^3.                (14)
```

On the stable indecomposables, however,

```
Omega(M_1) = M_2,             Omega(M_2) = M_1.
```

Thus syzygy sends the closed set `{M_1}` to `{M_2}`, which is neither
deflation-closed nor inflation-closed.  It also does not permute the full
ground set, since `Omega(M_3)=0` stably.  Therefore the stable syzygy
autoequivalence does not furnish an objectwise map `Def(E) -> Inf(E)`.

This refutes the straightforward interpretation of the older "Frobenius
symmetry via syzygy" proposal.  It does **not** refute relative OP for all
finite Frobenius exact categories.  Such a theorem, if true, requires a
non-objectwise mechanism or extra structure.  An exact contravariant
self-equivalence remains a valid sufficient condition by (3).

## 4. Torsion and torsion-free classes: the exact formal boundary

Let `A` be a finite-dimensional algebra and use right modules.  Let `T` be a
torsion class and `F` a torsion-free class, each with the exact structure
induced from `mod A`.  They are extension-closed, so these are exact
categories.

For a torsion-free class `F`, submodule closure implies that every ambient
epimorphism between objects of `F` has kernel in `F`.  Therefore its relative
deflations are exactly the ambient epimorphisms whose source and target lie in
`F`, and

```
Def(F) = trace on F of Def(mod A).                     (15)
```

Its relative inflations are more delicate: an ambient monomorphism between
`F`-objects is an inflation only when its cokernel also lies in `F`.
Consequently `Inf(F)` is generally a cokernel-starved geometry, not formally
the trace of the ambient submodule geometry.

Dually, quotient closure of a torsion class `T` makes every ambient
monomorphism between `T`-objects an inflation, so

```
Inf(T) = trace on T of Inf(mod A),                     (16)
```

whereas a relative deflation requires its kernel to remain in `T`.
Thus `Def(T)` is kernel-starved and need not be the ambient quotient trace.
The latter failure is already recorded concretely in relative ledger row 16.

Let `D = Hom_k(-,k)`.  With right-module conventions it is an exact
contravariant equivalence

```
D : mod A -> mod A^op.
```

It sends torsion classes to torsion-free classes and conversely.  Restriction
to an induced exact category gives the exact, size-preserving identities

```
R_def(T;q) = R_inf(DT;q),       R_inf(T;q) = R_def(DT;q),
R_def(F;q) = R_inf(DF;q),       R_inf(F;q) = R_def(DF;q).             (17)
```

Thus relative OP (and weak OP) holds for `T` if and only if it holds for the
dual torsion-free class `DT` over `A^op`, and similarly for `F` and `DF`.
This halves a duality-stable test list, but it does not prove the property for
either member.  In particular, `D` normally exchanges the two kinds of
classes and changes the algebra side; it is not a self-duality of one chosen
torsion(-free) class.

Equations (15)--(17) isolate the genuinely nonformal question.  Ambient OP for
`mod A` compares two full ambient profiles.  It neither compares a trace with
a kernel/cokernel-starved closure system nor gives equality on each chosen
trace fiber.  Therefore OP for an induced torsion or torsion-free exact
category is not inherited from ambient Dynkin OP without an additional
argument.

A useful sufficient condition is nonetheless immediate: if an algebra
anti-isomorphism (or another exact anti-equivalence) combines with `D` to
stabilize the chosen full subcategory and its induced exact structure, then
that restriction proves graded relative OP by (3).

## 5. Hand control: all type-A2 induced classes satisfy graded OP

This smallest case is a useful convention check.  Write the three
indecomposables of a hereditary category of type `A_2` as `K,M,C`, with its
unique nonsplit indecomposable conflation

```
0 -> K -> M -> C -> 0.                                 (18)
```

In the full category, deflation closure has the single implication
`M => C`, while inflation closure has `M => K`.  Therefore

```
R_def(q) = R_inf(q) = 1 + 2q + 2q^2 + q^3.            (19)
```

The five torsion-free classes are

```
empty, {K}, {C}, {K,M}, {K,M,C},
```

and the five torsion classes are

```
empty, {K}, {C}, {M,C}, {K,M,C}.
```

For each proper two-object class, the third term needed for (18) is absent,
so its induced exact structure is split.  The singleton and empty cases are
also split.  Equation (10), together with (19) at the full class, proves graded
relative OP for every torsion and torsion-free class of type `A_2`.

This is only a base case.  Beginning in larger Dynkin type, multiple
conflations and kernel/cokernel starvation can interact, so the argument does
not propagate formally.

## 6. Adversarial audit and current conclusion

1. The closure definitions above use deflations from arbitrary direct sums in
   `add C`, not quotients or subobjects of one indecomposable at a time.
2. All exponents count present indecomposable isomorphism classes; there is no
   ORT missing-set reversal.
3. Opposition, vector-space duality, and a self-duality of one exact category
   have been kept distinct.  Cross-category equations such as (17) are not
   promoted to within-category OP.
4. Frobenius equality of projectives and injectives proves only (13).  Stable
   syzygy is explicitly blocked by (14), so no stable/derived equivalence is
   being used as an exact anti-equivalence.
5. The torsion(-free) problem remains genuinely open beyond the hand base
   case: one side is an ambient trace and the other is starved.  No equivalent-
   strength reduction has been presented as a proof.

The formal picture is therefore sharp: exact self-duality gives graded OP;
ordinary Frobenius structure gives a top-layer equality but not a syzygy
bijection; and standard module duality pairs the torsion and torsion-free
questions across the opposite algebra without resolving either one.

## Proposed ledger changes

- Add the precise definitions of `R_def(E;q)`, `R_inf(E;q)`, graded relative OP,
  and weak relative OP, with grading by the number of present indecomposable
  isomorphism classes.
- Add as `proved/agent`: exact opposition swaps the two profiles; exact
  anti-equivalence pairs them; an exact contravariant self-equivalence implies
  graded relative OP; dual deformation vertices have opposite defect
  polynomials; split exact structures and finite exact products preserve OP.
- Record the cube-label formula as `proved/agent`: vector-space duality sends
  the wall indexed by the AR conflation ending at `Z` to the opposite-algebra
  wall ending at `D_k(tau_A Z)`.  Hence
  `R_inf(E_D(A);q)=R_def(E_{D^vee}(A^op);q)`, so vertexwise OP is a paired
  deflation-cube identity and must not silently reuse the same `D`-label.
- Add as `proved/agent`: under the standing extraction hypothesis, the
  `q^{n-1}` coefficients are the numbers of indecomposable projectives and
  injectives.  Record this note as an independent reproof of the top-class
  case of ledger rows 1/4.  Hence Frobenius exact categories agree in degrees
  `0,n-1,n`, but full graded and weak OP remain open without extra duality.
- Replace the naive objectwise version of Frontier 7's syzygy-intertwining
  proposal by a refutation: in `mod k[t]/(t^3)`, syzygy swaps `M_1,M_2` but
  sends the closed set `{M_1}` to the nonclosed set `{M_2}` and does not act on
  the projective ground point.  Keep the broader Frobenius OP question open.
- Add as `proved/agent`: standard duality pairs relative OP for a torsion class
  with relative OP for its dual torsion-free class over `A^op`; `Def(F)` and
  `Inf(T)` are the ambient traces, while `Inf(F)` and `Def(T)` are respectively
  cokernel- and kernel-starved and require nonformal arguments.
- Add the hand base case `verified by proof`: every induced exact category on a
  torsion or torsion-free class of hereditary type `A_2` satisfies graded
  relative OP; proper two-object cases have split induced structure.
