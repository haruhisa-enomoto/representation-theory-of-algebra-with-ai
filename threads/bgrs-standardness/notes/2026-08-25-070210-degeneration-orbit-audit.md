Date: 2026-08-25T07:02:10+09:00
Agent: codex
Type: route audit

# The standard degeneration has the same positive normal obstruction

## The geometric shortcut

Let `S` be the Bretscher--Gabriel standard form of a finite-dimensional
representation-finite algebra `A`.  After identifying the underlying vector
spaces, regard their multiplications as points of the affine variety
`Alg_d(k)` of associative unital algebra structures of dimension `d`.
Bretscher--Gabriel prove that

1. `S` and `A` have the same Auslander--Reiten quiver; and
2. `S` lies in the Zariski closure of the `GL_d`-orbit of `A`.

Thus one might try to prove standardness by showing that the two orbits have
the same dimension.

For an algebraic-group action, an orbit in the boundary of another orbit has
strictly smaller dimension.  Consequently

```text
dim(GL_d . S) = dim(GL_d . A)  implies  S isomorphic to A.       (1)
```

This implication is correct, but the proposed source of the dimension
equality is unavailable.

## Same AR quiver does not determine the orbit dimension

Characteristic two supplies a decisive countertest.  Riedtmann's
representation-finite selfinjective nonstandard algebras have standard forms
with the same Auslander--Reiten quiver.  They are nevertheless nonisomorphic;
indeed Asashiba proves more strongly that a standard and a nonstandard
representation-finite selfinjective algebra are not stably equivalent.
Since the standard form is a degeneration, their algebra orbits therefore
have different dimensions by (1).

Hence the Auslander--Reiten quiver, even together with the fact that both
points are representation-finite, does not determine the stabilizer or orbit
dimension.  Any argument proving equality away from characteristic two must
use additional multiplication data carrying exactly the characteristic
dependence.

Literature locators:

- O. Bretscher and P. Gabriel, *The standard form of a
  representation-finite algebra*, Section 3.1, especially the first paragraph
  and theorem on pp. 36--37; page-delimited derivative
  `references/derived/text/bretscher-gabriel-standard-form.txt`, lines
  892--1033.
- H. Asashiba, *The derived equivalence classification of
  representation-finite selfinjective algebras*, Theorem 2.2(1) and the
  preceding Riedtmann remark; page-delimited derivative
  `references/derived/text/asashiba-derived-classification-rfs-front.txt`,
  lines 981--1011.

Evidence status: **proved/literature** for the cited degeneration, common AR
quiver, and standard/nonstandard separation; **proved/agent** for the orbit
dimension deduction.

## The tangent calculation returns to the Fox gate

The failure is structural rather than accidental.  At a multiplication
`m_S`, the tangent space to the `GL_d`-orbit is the image of the Hochschild
one-cochain differential

```text
delta : C^1(S,S) -> Z^2(S,S).
```

The Bretscher--Gabriel degeneration is the Rees degeneration of the positive
ray-lowering deformation

```text
m_A = m_S + mu_1 + mu_2 + ... .
```

Its first nonzero coefficient is tangent to the orbit precisely when its
class vanishes modulo admissible changes of basis.  After the critical zero
rows are centered and the stable rows are solved, that admissible tangent
map is exactly the stabilized positive Fox map, and its remaining normal
class is exactly the affine relative period class already isolated in the
campaign.

Thus an orbit proof would still have to prove that every positive normal
class arising from the deformation vanishes when `2` is invertible.  The
order-`q` bicycle block makes this explicit: the normal coefficient is `q`;
the order-two fold is movable away from characteristic two and can survive in
characteristic two.  The unresolved trivalent multi-track class is the same
question before it has been reduced to such a fold.

Evidence status: **proved/agent** at the first nonzero filtered layer.

## Canonical implications

- Keep the Bretscher--Gabriel degeneration as a useful global reformulation,
  but not as an independent shortcut.
- Do not infer orbit-dimension equality from the common Auslander--Reiten
  quiver or from representation-finiteness.
- An orbit-rigidity proof becomes genuinely new only if it proves, without
  the excluded contour analysis, that the positive normal space met by the
  standard degeneration has no odd-primary class.  This is equivalent at the
  load-bearing layer to the relative-period/face-complete development lemma.
