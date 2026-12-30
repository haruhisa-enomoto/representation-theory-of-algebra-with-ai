Date: 2026-07-12 15:50 JST
Agent: codex
Type: proof

# Triangular algebras are finite rejective hereditary windows, but ORT/Gottwald cannot see their regular coordinates

## 1. Outcome

The proposed broad class has an exact and named hereditary-window
formulation.  If

```text
A=kQ/I,       H=kQ,       Q acyclic,
```

then inflation identifies `mod A` with a full subcategory of `mod H` closed
under both submodules and factor modules.  Conversely, Iyama's rejective
subcategory theorem says that every such full subcategory is the module
category of a factor algebra of `H`.  Thus representation-finite triangular
algebras are exactly the **finite rejective windows** in hereditary module
categories.

This reformulation does not extend the ORT/Gottwald proof.  Their Weyl-group
theorems enumerate cofinite hereditary subcategories and encode only finitely
many missing preprojective or preinjective modules.  A finite rejective window
can contain regular imaginary-root modules whose membership is not represented
by any Coxeter inversion root.

The commutative diamond is a complete first obstruction.  Its window contains
the all-ones module `M` of affine null-root dimension
`delta=(1,1,1,1)`.  In the ambient hereditary category there is an explicit
indecomposable module `E` outside the window fitting into

```text
0 -> M -> E -> M -> 0.                                      (1.1)
```

Hence the ambient complement of the window is neither quotient closed nor
submodule closed: it contains `E` but omits both its quotient and submodule
`M`.  More generally, every cofinite hereditary quotient- or submodule-closed
subcategory contains all regular modules, so no alternative cofinite
completion can realize even the empty internal state of the window.

Simple reflections fix `delta`, and BGP reflection carries `M` to another
regular module of the same imaginary dimension.  Therefore the ORT/Gottwald
reflection induction has no decreasing letter for this coordinate.  This is a
sharp obstruction to the **ambient-hereditary** extension, not a counterexample
to graded OP.  The diamond itself has 11 indecomposables, 168 closed states on
each side, and satisfies graded OP; the fixed profile certificate is
`experiments/incidence-op/canonical_matrix_transpose_battery.py`, paired with
`data/incidence-op/canonical_matrix_transpose_battery.json` and
`results/incidence-op/canonical_matrix_transpose_battery.md`.

## 2. Exact rejective-window formulation

Let `H=kQ` for a finite acyclic quiver and let `A=H/I`.  Inflation along the
surjection `H -> A` is exact and fully faithful.  Its essential image is

```text
W_I={X in mod H : XI=0}                                    (2.1)
```

in right-module conventions.  Submodules and quotients of an `I`-annihilated
module are again `I`-annihilated, so `W_I` is closed under both operations.

Iyama, *Rejective subcategories of artin algebras and orders*, proves the
converse: a full additive subcategory of `mod H` is rejective if and only if
it is closed under submodules and factor modules, if and only if it is the
inflation image of `mod(H/I)` for a factor algebra.  The exact statement and
proof are at

```text
references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex:
590-626.
```

Iyama uses left modules; applying the statement to opposite algebras gives
the displayed right-module convention.  Since a factor of an acyclic path
algebra is triangular, and the window is finite exactly when the factor is
representation finite, this proves the claimed equivalence of classes.

There is also an exact closure-system restriction statement.  Write
`W=ind W_I`.  Then

```text
L_Q(A)
 = {C subset W : add C is quotient closed in mod H},

L_S(A)
 = {C subset W : add C is submodule closed in mod H}.        (2.2)
```

Indeed, a quotient in `mod H` of a finite direct sum of objects of `W_I`
again lies in `W_I`, and the quotient is the same object and morphism after
inflation.  Thus internal quotient closure and ambient quotient closure agree,
including collective quotients of arbitrary finite direct sums.  The
submodule argument is dual.

Consequently the broad triangular target is precisely the following window
identity:

```text
sum_(C quotient closed in H, C subset W) q^|C|
  =
sum_(D submodule closed in H, D subset W) q^|D|              (2.3)
```

for every finite rejective hereditary window `W`.  Formula (2.3) is an exact
normal form, but it is equivalent to the desired class theorem and supplies
no cancellation by itself.

## 3. Exact local literature boundary

### 3.1 ORT

Oppermann--Reiten--Thomas work with a hereditary path algebra and classify
**cofinite** additive quotient-closed subcategories.  In non-Dynkin type,
every such subcategory contains all regular and preinjective indecomposables;
only a finite set of preprojectives is missing.  The missing preprojectives
are the positions of the leftmost reduced word.  See

```text
references/items/papers/
  oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/
  source/arxiv_2014-01-10.tex:249-420.
```

In particular, the theorem is not a classification of finite
quotient-closed subcategories containing regular objects.

ORT explicitly test the tempting finite analogue on the submodule side and
reject it.  For a non-Dynkin hereditary algebra, finite submodule-closed
categories containing a quasi-simple regular module need not be of the form
`C(Pi/I_w)` for any Weyl element.  Their Kronecker example and verdict are at
the same source, lines `2602-2612`.

### 3.2 Gottwald

Gottwald's arbitrary-field theorem likewise concerns **cofinite**
submodule-closed subcategories of a hereditary Artin algebra.  Its word
positions are preinjective modules.  Cofiniteness forces every preprojective
and regular module to be present; see

```text
references/items/papers/
  gottwald-cofinite-submodule-closed-categories-and-the-weyl-group/
  source/gottwald_1705.04280.tex:46-73, 501-558.
```

The later infinite-word statement concerns submodule-closed subcategories of
the preinjective component, not arbitrary finite windows containing regular
modules (`2060-2080`).

### 3.3 Verdict of the scoped search

Iyama supplies exactly the categorical name and factor-algebra equivalence
for finite bi-subquotient-closed windows.  ORT and Gottwald supply the Weyl
enumerations on cofinite preprojective/preinjective complements.  The checked
local sources contain no theorem enumerating all quotient- or
submodule-closed additive subcategories **inside a finite rejective window**.

Rejective-chain and quasi-hereditary results construct chosen nested chains;
they do not enumerate the two families in (2.2).  Thus replacing “triangular
factor algebra” by “finite rejective hereditary window” is useful language,
but does not make (2.3) a published consequence.

## 4. The commutative diamond self-extension

Let `Q` be

```text
       1
      / \
     0   3
      \ /
       2

0 -> 1 -> 3,       0 -> 2 -> 3,                              (4.1)
```

let `H=kQ`, and let `A` be the quotient identifying the two composites from
`0` to `3`.  This is the four-point commutative-diamond incidence algebra.

Define the `H`-module `M` by

```text
M_i=k for every vertex i,       every arrow map is id_k.      (4.2)
```

It satisfies the commutativity relation, so `M in mod A`.  The identity maps
and connectedness force every endomorphism to be a common scalar, hence
`End_H(M)=k` and `M` is indecomposable.  Its dimension vector is

```text
delta=(1,1,1,1),       q_H(delta)=4-4=0.                     (4.3)
```

The underlying graph of `Q` is affine `A_3`, so `delta` is its null root.
The hereditary Euler identity also gives
`dim Ext_H^1(M,M)=dim End_H(M)-<delta,delta>=1`, whereas preprojective and
preinjective indecomposables are exceptional.  Thus `M` is regular and
`delta` is imaginary, not a positive real root.

Now put `E_i=k^2` at every vertex.  Take three arrow maps in (4.1) to be the
identity matrix and take the remaining arrow, say `2->3`, to be

```text
J = [1 1]
    [0 1].                                                   (4.4)
```

This is a valid `H`-module because `H` imposes no relation.  It is not an
`A`-module: one composite from `0` to `3` is `I_2`, while the other is `J`.

The identity arrows force an endomorphism of `E` to have the same matrix `X`
at all four vertices, and the remaining compatibility is `XJ=JX`.  Therefore

```text
End_H(E)={a I_2+b(J-I_2) : a,b in k}
        isomorphic to k[epsilon]/(epsilon^2),                (4.5)
```

a local ring.  Hence `E` is indecomposable.

The line spanned by the first standard basis vector at every vertex is stable
under all four arrow maps.  On that submodule and on the corresponding
one-dimensional quotient, every induced arrow map is the identity.  This
gives the nonsplit exact sequence (1.1):

```text
0 -> M -> E -> M -> 0,

M in W_I,          E notin W_I.                              (4.6)
```

This is a hand certificate; it uses no enumeration and works over every
field.  It also makes the imaginary-root issue categorical rather than merely
numerical.

## 5. Three precise failures of the hereditary reflection transplant

### 5.1 Cofinite completion fails on the empty state

The empty set is both quotient closed and submodule closed inside the finite
window.  Its most direct cofinite ambient completion is

```text
ind H \ W_I.                                                (5.1)
```

But (5.1) contains `E` and omits `M`.  The epimorphism `E -> M` in (4.6)
shows that it is not quotient closed; the monomorphism `M -> E` shows that it
is not submodule closed.

Nor can another cofinite completion have empty intersection with the window.
ORT's hereditary proposition forces every cofinite quotient-closed category
to contain every regular module, including `M`.  Gottwald's dual argument
does the same for cofinite submodule-closed categories.  Thus restriction of
their cofinite families to `W_I` misses at least the empty internal state on
both sides.

### 5.2 There is no ambient Coxeter coordinate for `M`

Every inversion root of the affine Weyl group of `Q` is a positive real root.
The window coordinate `M` has imaginary dimension `delta`, so it cannot label
a position in any reduced word for that ambient Weyl group.  Consequently an
ORT/Armstrong support model built from the ambient quiver cannot label all
coordinates of the triangular window.

### 5.3 Reflection never consumes the null-root coordinate

For every simple reflection of affine `A_3`,

```text
s_i(delta)=delta,                                           (5.2)
```

because the affine Cartan matrix annihilates `delta`.  The module `M` has no
exceptional simple summand, so each applicable BGP reflection carries it to a
nonzero indecomposable regular module with the same dimension vector.  Thus
successive source/sink reflections rotate the orientation but never make this
coordinate projective, preinjective, or absent.  The decreasing
preprojective/preinjective word induction used by ORT and Gottwald has no step
corresponding to `M`.

## 6. What remains possible

If the ambient quiver `Q` is Dynkin, the regular/imaginary obstruction
disappears, and (2.2) lets ORT/Gottwald label every ambient closed category.
Even there, however, one still needs a new theorem saying that the Weyl
elements whose categories lie inside a fixed rejective window have matching
graded quotient and submodule restrictions.  No checked source supplies that
restricted-window identity; proving it would be genuine progress for the
Dynkin-ambient subclass, not a formal restriction of the ambient theorem.

The diamond obstruction also does not rule out choosing a **different** finite
Coxeter system adapted to a particular algebra.  Indeed the existing
`D_4`-Bruhat certificate models the diamond profile through a noncanonical
finite root realization.  What fails here is the proposed uniform transport
from the canonical ambient hereditary algebra `kQ` and its ORT/Gottwald
reflection sequence.

Therefore the broad statement

```text
every representation-finite triangular algebra satisfies graded OP
```

remains open.  The rejective-window formulation is exact, but the ambient
hereditary Coxeter proof stops at the regular imaginary-root boundary.  No OP
or weak-OP counterexample is produced.

## Proposed ledger changes

None requested.  If later recorded, distinguish the proved rejective-window
equivalence and restriction formula (2.2) from the refuted ORT/Gottwald
transplant.  Record the explicit self-extension (4.4)--(4.6) as the first
regular-coordinate obstruction, and keep triangular graded OP open.
