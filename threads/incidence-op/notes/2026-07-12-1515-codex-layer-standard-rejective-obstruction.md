Date: 2026-07-12 15:15 JST
Agent: codex
Type: counterexample

# Layer standards do not recover the tilted heart, and arbitrary layer rejectivity is not PDS-indexed

## Outcome

The reduced-word layer construction supplies the standard modules of the
Iyama--Reiten 2-Auslander algebra, but it does not supply the ordinary
Auslander category of the tilted heart used to build the AIRT word.
This fails already for the unique nonhereditary tilted algebra of type `A3`.

Independently, coordinate right/left rejective subcategories of the additive
layer category are not indexed by positive/PDS subwords for an arbitrary
reduced word.  The word

```text
123212=w_0(A3)
```

gives an exact six-layer counterexample: one coordinate-projectivity family
has 30 members rather than 24, while the other has the correct profile but a
different labelled closure system.

These are counterexamples to two proposed **bridges**, not to OP or weak OP
for any algebra.  In particular, they do not weaken the still-open
trace/PDS statement for an actual Hom-adapted tilted heart.

The durable certificate is

```text
experiments/incidence-op/layer_standard_rejective_obstruction.g
data/incidence-op/layer_standard_rejective_obstruction.json
results/incidence-op/layer_standard_rejective_obstruction.md
```

Run it at repository root with

```text
gap -q experiments/incidence-op/layer_standard_rejective_obstruction.g
```

## 1. What the reduced-word source actually proves

Let `w=s_(i_1)...s_(i_t)` be reduced, let `M_w` be the standard cluster
tilting object in `Sub Lambda_w`, and put

```text
Gamma_2=End_(Lambda_w)(M_w).
```

Iyama--Reiten prove that `Gamma_2` is strongly quasihereditary and that its
standard modules are

```text
Delta_i=Hom_(Lambda_w)(L_i,M_w).                            (1.1)
```

The exact statement and proof are at

```text
references/items/arxiv/1002.3247/source/2AUS_ALGEBRA.tex:250-306.
```

Their contravariant duality

```text
Sub Lambda_w  <->  F(Delta)
```

is at the same source, lines `436-479`.  Restricting this fully faithful
duality to the layers gives, up to the fixed module-side convention,

```text
End_(Gamma_2)(direct-sum_i Delta_i)
   isomorphic to End_(Lambda_w)(direct-sum_i L_i)^op.        (1.2)
```

This is the correct ordinary layer algebra.  It is obtained from the sum of
the standard modules, not from the projective generator of `Gamma_2`.

Amiot--Iyama--Reiten--Todorov identify layers with the indecomposables of a
single finite hereditary torsionfree class for a `c`-sortable word, and
dually with a finite torsion class for a co-`c`-sortable word.  The exact
finite-class results are at

```text
references/items/arxiv/1002.4131/source/csortable5.tex:958-1130.
```

Their general layer/root theorem is at lines `442-487`.  Nothing there says
that the layers of the concatenated two-sector word `a b` form the HRS tilted
heart, or that (1.2) is the Auslander algebra of that heart.  Indeed, the
paper explicitly treats extensions beyond the wholly sortable case as a
separate problem at lines `1157-1175`.

## 2. Minimal two-sector counterexample

Work with right modules and let

```text
H=k(1->2->3),
T=P_1 direct-sum P_3 direct-sum S_1.
```

A direct `Ext^1` check shows that `T` is tilting.  Its endomorphism algebra is,
up to opposite,

```text
B=k(x->y->z)/(the length-two path),                         (2.1)
```

the nonhereditary tilted algebra of type `A3`.  It has the five
indecomposables consisting of the three simples and the two arrow modules.

The two hereditary sectors are

```text
ind Fac(T): 111, 001, 100, 110;
{X:Hom(T,X)=0}: 010.                                        (2.2)
```

In the right-module convention take the admissible Coxeter word `c=321`.
The corresponding co-sortable and sortable words are

```text
a=2321=(2)(321),       b=2,                                 (2.3)
```

where the supports `{2} subset {1,2,3}` verify the co-sortable factorization.
Thus the special two-sector word from the campaign is

```text
Omega=a b=23212.                                            (2.4)
```

The preprojective layer formula gives dimension vectors

```text
010, 011, 001, 111, 110.                                    (2.5)
```

These are thin modules, so their Hom spaces can be checked directly from the
four arrows of the doubled `A3` quiver.  In position order the Hom-dimension
matrix is

```text
1 1 0 0 1
0 1 1 1 0
0 0 1 1 0
0 0 0 1 1
0 0 0 0 1.                                                  (2.6)
```

Consequently

```text
dim End_(Lambda)(direct-sum_i L_i)=11.                      (2.7)
```

For (2.1), a direct Hom calculation among its three simples and two arrow
modules gives

```text
dim End_B(direct-sum_(X in ind B) X)=10.                    (2.8)
```

Equations (2.7)--(2.8) prove:

### Proposition 2.1

For the special AIRT word `Omega=23212` of the representation-finite tilted
algebra (2.1),

```text
add{L_1,...,L_5} is not equivalent to ind(mod B),
```

and its endomorphism algebra is neither the ordinary Auslander algebra of
`B` nor its opposite.  Equality of inversion roots does not extend to an
additive-category equivalence.

This proof is field independent.  The QPA certificate over `GF(2)` merely
reconstructs the same thin modules and Hom matrices automatically.

## 3. Arbitrary-word rejectivity fails

Now take

```text
omega=123212=w_0(A3).
```

Its six preprojective layers, in word order, are

```text
S_1,
(2->1),
(3->2->1),
S_3,
(2->3),
S_2,                                                        (3.1)
```

where displayed arrows are the nonzero maps in the doubled quiver.  Their
Hom-dimension matrix is

```text
1 1 1 0 0 0
0 1 1 0 0 1
0 0 1 1 1 0
0 0 0 1 1 0
0 0 0 0 1 1
0 0 0 0 0 1.                                                (3.2)
```

It follows by taking irreducible maps and their compositions that

```text
E=End(direct-sum_i L_i)
```

is the 14-dimensional monomial algebra with quiver

```text
1->2->3->4->5->6,
     \---------->6
```

where the extra arrow is `2->6`, and relations

```text
(1->2->6)=0,   (2->3->4)=0,   (4->5->6)=0.                 (3.3)
```

The description (3.1)--(3.3) uses only zero and identity maps, so it is valid
over every field.

For `C subset {1,...,6}`, let `e_C` be the sum of its vertex idempotents.
A path-basis decomposition of `E e_C E` into the six rows `e_i E e_C E`
gives

```text
E e_C E right projective
 iff (2 in C => 1 in C),
     (3 in C => 2 in C),
     (5 in C => 4 in C).                                   (3.4)
```

Hence there are 24 right-projective coordinate ideals, with profile

```text
[1,3,5,6,5,3,1].                                           (3.5)
```

The left path-basis calculation gives

```text
E e_C E left projective
 iff (2 in C => 6 in C),
     (3 in C => 4 in C),
     (5 in C => 6 in C).                                   (3.6)
```

There are therefore 30 left-projective coordinate ideals, with profile

```text
[1,3,6,8,7,4,1].                                           (3.7)
```

On the Coxeter side, the positive/PDS supports of `123212` are the 24
distinguished supports for the elements of `W(A3)`.  The direct suffix test
gives profile

```text
[1,3,5,6,5,3,1].                                           (3.8)
```

Thus (3.7) already refutes PDS indexing on the left.  On the right, (3.5)
is only a numerical coincidence.  In the natural missing-set convention,

```text
D={2,5}
```

is positive, but its kept complement `C={1,3,4,6}` violates the second
implication in (3.4).  There is not even a hidden coordinate permutation:
the family in (3.4) is closed under intersections, while the positive
supports

```text
{2,5},  {3,4,5}
```

have the non-positive intersection `{5}`.  Intersection closure is invariant
under every permutation of coordinates.

### Proposition 3.1

For an arbitrary reduced word, neither the positive/PDS supports nor their
natural complements classify all right/left rejective coordinate
subcategories of `add{L_i}`.  This fails for `123212` in type `A3`.

## 4. Consequence for the campaign

The standard-module cover has now been separated cleanly from the desired
tilted-heart closure theorem:

```text
reduced word
  -> 2-Auslander algebra Gamma_2
  -> standards Delta_i / preprojective layers L_i
```

is a valid construction, but the final layer category is not the module
category of the tilted algebra, and its arbitrary coordinate rejective
families are not PDS families.  Thus this route cannot transport quotient or
submodule closure from `B` without a new theorem that directly compares the
two different additive categories.  Such a theorem would have to overcome
Proposition 2.1 and cannot be an equivalence or an isomorphism of their
endomorphism algebras.

## Proposed ledger changes

- Add `refuted`: for the special two-sector AIRT word, the ordinary layer
  category is equivalent to `ind(mod B)` or its endomorphism algebra is the
  ordinary Auslander algebra of `B`; cite Proposition 2.1.
- Add `refuted`: for an arbitrary reduced word, all right/left rejective
  coordinate subcategories of the layer category are indexed by positive/PDS
  subwords; cite Proposition 3.1 and the paired certificate.
- Retain the correct Iyama--Reiten statement (1.1)--(1.2) as structural
  context only.  Keep the tilted-heart Hall-support/PDS circuit lemma open.
