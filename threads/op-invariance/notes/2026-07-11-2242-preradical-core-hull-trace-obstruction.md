Date: 2026-07-11 22:42 JST
Agent: codex
Type: proof

# The preradical core--hull adjunction has an exact trace, but it only counts torsion theories

## Outcome

Let `C=mod A`, with `A` representation-finite, and take preradicals only on
this finite module category.  There are exact identifications

```text
L_Q(A) = Idem(C),       L_S(A) = Rad(C),
```

where `Idem` denotes idempotent preradicals and `Rad` denotes radicals.  I
investigated the three canonical ways in which this observation might produce
an internal weak-OP proof.

1. The standard duality assignment exchanges `Idem(C)` with
   `Rad(C^op)`.  This is exactly the tautological opposite-algebra statement.
   Making it internal by an exact contravariant self-equivalence of `C` would
   force `A` to be Morita equivalent to `A^op`; the hereditary A3 fork and D4
   source star already do not have such a self-duality.
2. Radical hull and idempotent core do give a genuine same-category
   adjunction

   ```text
   overline(-) : Idem(C) <--> Rad(C) : hat(-).
   ```

   Its linearizations satisfy the cyclic trace identity

   ```text
   tr(hat_* overline_*) = tr(overline_* hat_*).
   ```

   But both traces are exactly the number of torsion theories, not the number
   of all idempotent preradicals or all radicals.  More sharply, the canonical
   adjunction-incidence matrix has rank exactly `#tors A` over every
   coefficient field.  On the mandatory controls its ranks are

   ```text
   A2: 5 instead of 6,
   A3: 14 instead of 24,
   D4: 50 instead of 192.
   ```

   Thus every perfect-pairing attempt depending only on the unit, counit, or
   order data of this adjunction loses exactly the non-torsion fibers.
3. There is a canonical internal perfect pairing using the projective
   generator `P=A` and injective cogenerator `I=DA`.  Objectwise it sends the
   annihilator of the trace `t_T(X)` to

   ```text
   Hom_A(X/t_T(X), I),
   ```

   not to the native Sub-side span through `T`.  Its coordinate shadow is the
   residual category `partial(T)`, and this already identifies the distinct A2
   quotient-closed classes `{b}` and `{a,b}`.  Auslander--Reiten duality does
   not repair the middle factor: it replaces the dual of stable Hom by an
   Ext-one space with a tau shift, rather than by the native reverse Hom.

These are sharp no-go results for the canonical preradical/Galois/perfect-
pairing mechanisms.  They do not prove or refute weak OP.  A surviving
preradical proof would have to construct an isomorphism between the two
*excess spaces* killed by the core--hull adjunction; the adjunction itself is
provably blind to them.

## 1. Exact dictionary

For a quotient-closed additive subcategory `T`, define its trace preradical

```text
t_T(X) = sum_{T in T, f:T->X} im(f).
```

The sum is finite because `A` is representation-finite and all Hom spaces are
finite dimensional.  It is a quotient of a finite direct sum of objects of
`T`, hence belongs to `T`.  Therefore

```text
t_T(t_T(X))=t_T(X),
```

and the fixed objects of `t_T` are exactly `T`.

Conversely, let `t` be an idempotent preradical and put

```text
T_t={X:t(X)=X}.
```

Naturality shows that `T_t` is closed under finite direct sums and quotients.
Moreover, `t(X)` belongs to `T_t`, so the inclusion `t(X)->X` shows
`t(X)<=t_(T_t)(X)`.  If `Y in T_t` and `f:Y->X`, naturality gives

```text
f(Y)=f(t(Y)) <= t(X),
```

and hence the reverse inclusion.  Thus `t=t_(T_t)`.

Dually, for a submodule-closed additive `F`, put

```text
r_F(X)=intersection_{F in F, g:X->F} ker(g).
```

Choosing bases of the finitely many Hom spaces shows that
`X/r_F(X)` embeds into a finite direct sum of objects of `F`, so it belongs
to `F`.  Hence `r_F(X/r_F(X))=0`, i.e. `r_F` is a radical, and its zero
objects are exactly `F`.

If `r` is any radical, its zero class `F_r={X:r(X)=0}` is submodule-closed.
The quotient `X/r(X)` belongs to `F_r`.  Every map from `X` to an object of
`F_r` kills `r(X)`, while the particular quotient map has kernel `r(X)`.
Consequently `r=r_(F_r)`.  This proves the two claimed bijections without
using OP.

The order test which will be load-bearing below is

```text
t_T <= r_F   <=>   Hom_A(T,F)=0 for all T in T, F in F.       (1.1)
```

For the forward implication, apply naturality to a map `T->F`, using
`t_T(T)=T` and `r_F(F)=0`.  Conversely, every map from an arbitrary module
to `F` kills every image coming from `T`, so `t_T(X)<=r_F(X)`.

## 2. Opposite duality is exact but not internal

For a preradical represented by a monomorphism `t:T->Id_C`, take its
cokernel `t*:Id_C->T*` and then reverse arrows.  This gives the canonical
duality assignment

```text
Delta_C(t)=(t*)^op in Pr(C^op).
```

It exchanges preradical product and coproduct and therefore induces a poset
anti-isomorphism

```text
Idem(C)  ~=  Rad(C^op).                                  (2.1)
```

This abstract statement has now been written explicitly by
Fernandez-Alonso--Magana--Sandoval-Miranda--Santiago-Vargas,
*Galois Connections and Preradicals in Abelian Categories*, arXiv:2509.21564:
the construction and operation swap are in
`references/items/arxiv/2509.21564/source/GLFC.tex`, lines 321--358, and the
idempotent/radical anti-isomorphisms are at lines 361--377.  Their general
adjoint-pair theorem preserves idempotents in the left-adjoint direction and
radicals in the right-adjoint direction, rather than swapping them; see the
same file, lines 1222--1249.

For finite-dimensional modules, composing (2.1) with ordinary vector-space
duality identifies the right side with `Rad(mod A^op)`.  This recovers

```text
L_Q(A) ~= L_S(A^op),
```

which is the tautological opposite-algebra half of OP.

There is a precise obstruction to making this construction internal by a
duality of module categories.

### Proposition 2.1 (self-duality obstruction)

If there is an exact contravariant equivalence

```text
H: mod A -> mod A,
```

then `A` is Morita equivalent to `A^op`.

### Proof

View `H` as a covariant equivalence `mod A -> (mod A)^op` and compose with
ordinary vector-space duality `(mod A)^op -> mod A^op`.  This gives a
covariant equivalence `mod A -> mod A^op`, which is precisely Morita
equivalence.  QED.

For a split basic algebra, Morita equivalence fixes the basic representative.
The quiver `1->2<-3` is not isomorphic to its opposite: its unique
two-valent center is a sink, whereas the opposite center is a source.
Similarly, the D4 center-source orientation is not isomorphic to its
center-sink opposite.  Thus the A2 line admits this special self-duality after
swapping vertices, but the first branching A3 and D4 controls already do not.
An internal exact self-duality cannot be a proof mechanism for the full
representation-finite class.

This proposition only rules out a construction induced by an exact
contravariant equivalence.  It does not rule out a genuinely aggregate
same-category bijection of preradicals which is not induced objectwise.

## 3. Radical hull and idempotent core

For a preradical `sigma`, write

```text
hat(sigma)     = greatest idempotent preradical <= sigma,
overline(sigma)= least radical >= sigma.
```

Only their restrictions to `Idem(C)` and `Rad(C)` are needed.  Define the
left and right Hom orthogonals in the usual way.  Equation (1.1) gives the
following exact formulas.

### Theorem 3.1 (core--hull formulas and adjunction)

For `T in L_Q(A)` and `F in L_S(A)`,

```text
overline(t_T) = r_(T^perp),
hat(r_F)      = t_({}^perp F).                         (3.1)
```

Moreover, on the indicated ordered sets,

```text
overline(-): Idem(C) <--> Rad(C) :hat(-)              (3.2)
```

is an adjunction:

```text
overline(t) <= r   <=>   t <= hat(r).                 (3.3)
```

### Proof

A radical `r_F` lies above `t_T` exactly when `F subset T^perp`, by (1.1).
Radical order reverses inclusion of zero classes, so the least such radical
is `r_(T^perp)`.  This proves the first formula.  Dually, the idempotent
preradicals below `r_F` are exactly the `t_T` with
`T subset {}^perp F`; the greatest one is `t_({}^perp F)`.

For idempotent `t` and radical `r`, minimality of the radical hull and
maximality of the idempotent core give

```text
overline(t)<=r  <=> t<=r <=> t<=hat(r),
```

which is (3.3).  QED.

The two composites are

```text
hat(overline(t_T)) = t_({}^perp(T^perp)),
overline(hat(r_F)) = r_(({}^perp F)^perp).             (3.4)
```

They retain only the torsion theory generated by the input.  The triangular
identities imply that both composites are idempotent and that the common
closed image is the set of idempotent radicals, equivalently the torsion
classes/torsion theories of `A`.

## 4. The strongest canonical trace identity

Let `I=Idem(C)`, `R=Rad(C)`, and work over any coefficient field `K`.  Form
the free vector spaces

```text
V_I=K[I],      V_R=K[R].
```

Linearize the two set maps in (3.2):

```text
B:V_I->V_R,  e_t |-> e_(overline t),
H:V_R->V_I,  e_r |-> e_(hat r).                       (4.1)
```

The composites `HB` and `BH` are deterministic linearizations of the two
idempotent maps in (3.4).  A deterministic map has a one on the diagonal at
`x` exactly when it fixes `x`.  Hence

```text
tr(HB)=# {idempotent radicals}=#tors A,
tr(BH)=# {idempotent radicals}=#tors A.                (4.2)
```

The equality also follows formally from cyclicity of trace for rectangular
matrices:

```text
tr(HB)=tr(BH).                                        (4.3)
```

Thus the most canonical linear trace theorem exists, but it proves only the
classical equality between torsion and torsion-free classes.  It does not
count all of `I` or `R`.

This failure cannot be repaired by polynomial functional calculus.  Since
`HB` and `BH` are idempotent, for every polynomial `f` with `f(0)=0`,

```text
tr f(HB)=f(1)#tors A=tr f(BH).                         (4.4)
```

If `f(0)` is nonzero, the two traces acquire the extra terms

```text
f(0)(#I-#tors A),       f(0)(#R-#tors A),              (4.5)
```

whose equality is exactly weak OP.  In other words, every cyclic word with a
genuine core--hull factor sees only the common torsion image; inserting the
identity operator reintroduces the unknown ambient dimensions.

## 5. Exact rank of the adjunction pairing

There is an equally sharp perfect-pairing obstruction.  Put

```text
K_(T,F)=1[t_T <= r_F]=1[Hom_A(T,F)=0],                (5.1)
```

with rows indexed by `L_Q(A)` and columns by `L_S(A)`.  This is the canonical
incidence kernel of the adjunction, not the pretorsion-pair matrix studied in
`2026-07-11-2010-pretorsion-incidence-obstruction.md`.

### Theorem 5.1 (exact torsion rank)

Over every coefficient field,

```text
rank K = #tors A.                                     (5.2)
```

### Proof

For a quotient-closed `T` and submodule-closed `F`, put

```text
U_T = {}^perp(T^perp),       V_F = {}^perp F.
```

Both are torsion classes.  Since `U_T` is the least torsion class containing
`T`, equation (1.1) becomes

```text
K_(T,F)=1[T subset V_F]=1[U_T subset V_F].            (5.3)
```

Thus every row is determined by `U_T` and every column by `V_F`, so the rank
is at most the number `m=#tors A`.

Both endpoint maps are surjective onto the torsion-class lattice.  Select
the row `T=U` for each torsion class `U`, and for a torsion class `V` select
the column `F=V^perp`.  On these rows and columns, (5.3) is

```text
Z_(U,V)=1[U subset V],                                (5.4)
```

the zeta matrix of the torsion-class poset.  After a linear extension this
matrix is unitriangular, so its determinant is one over every field.  Hence
`rank K>=m`, proving (5.2).  QED.

More generally, any matrix whose `(T,F)` entry depends only on the two
adjunction endpoints `(U_T,V_F)` has rank at most `#tors A`.  This includes
all scalar weights built solely from the unit/counit order relation, its
Moebius inversion, or the core--hull images.  It cannot be a perfect pairing
unless every quotient-closed and every submodule-closed class is already one
half of a torsion theory.

The mandatory split hereditary controls make the loss explicit:

| algebra | `#L_Q=#L_S` | `#tors A=rank K` | excess dimension per side |
|---|---:|---:|---:|
| `A2` line | 6 | 5 | 1 |
| `A3` fork | 24 | 14 | 10 |
| `D4` center source | 192 | 50 | 142 |

The stored exact GF(2) controls report the same values: A2 and both A3
orientations in `data/pretorsion_residual_qpa.json` (`qclosed_count`,
`sclosed_count`, and the classical/stable count), and D4 in
`data/pretorsion-partner/pretorsion_census_dynkin_d.json`.  The rank statement
itself is field-independent and does not rely on those computations.

At A2 the nontrivial row collapse is already visible by hand.  With

```text
a=S1, b=S2, x=(k->k),       0 -> b -> x -> a -> 0,
```

the quotient-closed class `{a,b}` and the whole category have the same
torsion closure.  Hence their rows in (5.1) agree.  This is not an accidental
rank defect: Theorem 5.1 identifies every defect direction as a zero-sum
direction inside a core--hull fiber.

## 6. The natural internal composition pairing lands on the residual side

The core--hull incidence uses only zero/nonzero Hom.  One might retain all
linear composition data instead.  There is indeed a canonical same-algebra
perfect pairing.

Use right modules, let

```text
P=A_A,          I=D(_A A).
```

For every module `X`, evaluation at `1 in A` gives a natural perfect pairing

```text
Hom_A(P,X) x Hom_A(X,I) -> k.                          (6.1)
```

Equivalently `Hom_A(P,X)=X` and `Hom_A(X,I)=D X`.

For an additive `T`, let `U_T(X)` be the image of the composition map

```text
direct-sum_{Y in T} Hom(P,Y) tensor Hom(Y,X) -> Hom(P,X).
```

Under `Hom(P,X)=X`, this subspace is exactly `t_T(X)`.  Its annihilator under
(6.1) is therefore

```text
U_T(X)^perp
 = {g:X->I : g(t_T(X))=0}
 = Hom_A(X/t_T(X),I).                                 (6.2)
```

The last object is naturally the **left** `A`-module
`D(X/t_T(X))`; the pairing itself has not manufactured a new right
`A`-submodule.  Applying ordinary duality back recovers the marked right-module
quotient `X/t_T(X)`.  Thus the full annihilator family is equivalent to the
full family of marked trace quotients, not to a native Sub-side class.

The native Sub-side span is instead

```text
V_T(X)=image[direct-sum_{Y in T} Hom(X,Y) tensor Hom(Y,I)
             -> Hom(X,I)].                            (6.3)
```

Its annihilator in `X` is the reject `r_T(X)`.  Equations (6.2) and (6.3)
are different: the transpose of a trace-through-`T` composition map produces
the dual of the quotient by the trace, not the span of reverse compositions
through `T`.

After this return to right modules, the additive support of the marked
quotients in (6.2) is the residual category

```text
partial(T)=add{X/t_T(X):X in mod A}.                  (6.4)
```

It is submodule-closed.  Indeed, if `N` is a submodule of `X/t_T(X)` and
`Y` is its inverse image in `X`, then

```text
t_T(Y)=t_T(X)
```

because naturality gives one inclusion and `t_T(X) in T` gives the other.
Thus `N=Y/t_T(Y)` is again a residual quotient.

Consequently the actual radical obtained from this coordinate shadow is
`r_(partial(T))` (the classical coequalizer radical `c(t_T)`), rather than the
native reject radical attached to the original coordinate set `T`.
Indeed, for a radical `r_F`, the coproduct identity

```text
(t_T:r_F)(X)/t_T(X)=r_F(X/t_T(X))
```

shows that `(t_T:r_F)=t_T` exactly when `partial(T) subset F`.  Since
`partial(T)` is already submodule-closed, `r_(partial(T))` is the greatest
radical with this property, which is precisely `c(t_T)`.

The map (6.4) is not injective even in A2.  For the notation above,

```text
t_{ {b} }(a,b,x)       =(0,b,b),
t_{ {a,b} }(a,b,x)     =(a,b,b),

partial({b})           ={a},
partial({a,b})         ={a}.                          (6.5)
```

So the natural internal perfect pairing distinguishes the full quotient
functors if all marked values are retained, but its canonical radical/support
shadow already collapses two quotient-closed states.  Retaining the full
marked quotient functor leaves the coordinate set `L_S(A)`, exactly as the
two-term transpose route leaves the coordinate-quotient locus.

Auslander--Reiten duality does not turn (6.2) into (6.3).  The missing middle
duality would have to identify `D Hom(Y,X)` with `Hom(X,Y)` in a manner
compatible with composition.  AR duality instead identifies the stable dual
with an `Ext^1(X,tau Y)` space (with the usual projective/injective
quotients).  Hence it produces a shifted, extension-decorated state, not the
native reverse-Hom span.  On the full Auslander composition algebra, a
nondegenerate associative same-algebra pairing would make that algebra
Frobenius; the independent obstruction is already recorded in
`2026-07-11-1551-holant-transpose-obstruction.md`, Section 8.

For orientation, the existing exact hereditary residual controls show how
severe the support collapse becomes: the distinct `partial` images number 5
on A2, 14 on A3, and 50 on D4 (for D4, count the distinct `partial` fields in
`data/residual_bridge_d4_map.txt`).  These are again the torsion/Cambrian
cores, not the 6, 24, and 192 original states.

## 7. What remains possible

The adjunction gives canonical splittings at the level of free vector spaces:

```text
K[Idem] = K[torsion theories] + N_Q,
K[Rad]  = K[torsion theories] + N_S,                  (7.1)
```

where `N_Q` and `N_S` are the zero-sum spaces inside the fibers of
`hat overline` and `overline hat`.  Their dimensions are

```text
dim N_Q=#L_Q-#tors A,
dim N_S=#L_S-#tors A.                                 (7.2)
```

The core--hull maps, their unit/counit incidence, and every nonconstant cyclic
trace word vanish on these excess directions.  Therefore weak OP is exactly
the assertion

```text
dim N_Q=dim N_S,                                      (7.3)
```

but (7.3) receives no information from the adjunction itself.  The known
semibrick interval decomposition describes these fibers, while the hereditary
A3 singleton-semibrick example in
`2026-07-11-1856-semibrick-extension-fiber-obstruction.md` proves that they
do not pair termwise.

A genuine continuation would need an independently constructed map
`N_Q -> N_S`, necessarily mixing different torsion/semibrick fibers in the
branching examples.  It could use extension data, but it cannot be a function
only of radical hull, idempotent core, Hom orthogonality, or the objectwise
annihilator support.  No such map was found here.

## Adversarial audit

1. The quotient-side trace uses all maps from arbitrary finite direct sums;
   the proof of the dictionary does not replace it by single-object
   quotients.
2. Right modules are used in the explicit A2 calculation.  `Delta` lands in
   the opposite category and is not advertised as an internal solution.
3. The rank theorem is exact over every coefficient field because its
   load-bearing submatrix is a poset zeta matrix with determinant one.
4. A2, the A3 fork, and the D4 source star are all checked.  A2 kills the
   residual perfect-pairing shadow; A3 and D4 additionally kill an internal
   exact module duality and exhibit large core--hull rank loss.
5. The conclusion is scoped to canonical adjunction/perfect-composition
   constructions.  It does not rule out a nonlinear aggregate injection
   which uses the full marked quotient functors or mixes torsion fibers.

## Proposed ledger changes

- Add as a `proved/agent` structural no-go: radical hull and idempotent core
  restrict to an adjunction between `L_Q` and `L_S`, but its canonical
  incidence matrix has exact rank `#tors A`; its cyclic trace counts torsion
  theories only.  Mandatory ranks are `5/6`, `14/24`, and `50/192` on
  hereditary A2, A3, and D4.
- Record the internal composition-pairing obstruction: the annihilator of
  `t_T(X)` is `Hom(X/t_T(X),DA)`, whose native support is `partial(T)`, not
  the Sub-side reverse-composition span; `partial({b})=partial({a,b})={a}`
  already in A2.
- Keep weak OP open.  Any preradical continuation must act nontrivially on
  the excess spaces `N_Q,N_S`; core/hull, Hom orthogonality, and residual
  support all factor them away.
