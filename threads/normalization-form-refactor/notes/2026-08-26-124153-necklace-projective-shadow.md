# The exceptional necklace has cubic projective shadow

Date: 2026-08-26T12:41:53+09:00
Agent: codex
Status: proved/agent

## Result

Let `m≥2`, put

```text
Δ=D_{3m},                 σ=τ^(2m−1),
```

and let `C` be a `σ`-stable configuration in `ℤΔ`.  The projective
subcategory of the standard configuration quotient

```text
k((ℤΔ)_C/⟨σ⟩)
```

contains one distinguished completed order-two fold.  If its loop is `r`,
its ordinary return is `u`, and its seam is the product of the last and
first return arrows, then, after harmless arrow rescaling,

```text
u=r²,             seam=0,             r³≠0,             r⁴=0,       (1.1)
```

the inserted seam through `r` is nonzero, and `kr³` is a two-sided socle
ideal.  Replacing only the return relation by

```text
u=r²+a r³                                                     (1.2)
```

defines an associative finite-dimensional selfinjective algebra `B_a` with
the same ray category and the same stable Auslander--Reiten quiver.  Every
`B_a` is representation-finite.  If `2` is invertible, all `B_a` are
isomorphic to `B_0`.  In characteristic two there are exactly the two
relative forms `B_0` and `B_1`, where all nonzero `a` give `B_1`, and they
are not isomorphic.

Under descent from the universal mesh functor, the difference `B_1−B_0` is
the projective restriction of the unique class `γ_m` of Claim 16.  In
particular, the stable necklace survives insertion of every permitted
projective configuration, and its projective shadow is precisely the cubic
fold coordinate of Claims 11--12.

No classification of arbitrary algebras with this Auslander--Reiten quiver
is used here.  The only configuration-theoretic input is the independently
constructed **standard** projective corner.

## 1. The standard corner and the triangle quotient

The configuration arithmetic has a particularly transparent form in this
case.  Since `ν=σ³`, quotienting first by `ν` gives three cyclically
permuted sectors.  Their special arrows form a triangle

```text
b --r₃--> a --r₂--> x --r₁--> b.                         (2.1)
```

Each sector is a reduced Brauer quiver `Q` with a distinguished special
arrow.  Quotienting (2.1) by the cyclic permutation identifies `a,b,x` and
the three arrows, producing a single base vertex `b` and the loop `r`.
The complementary path in the distinguished outer cycle becomes an
oriented return

```text
u=α_t⋯α_1,                 t≥2.                          (2.2)
```

The two-arrow route from `b` to the next sector is `r₃r₂`.  The standard
commutativity relation equates (2.2) with that route, and therefore becomes
`u=r²` after the quotient.  The forbidden turn at the base becomes
`α_1α_t=0`.  Going through `r` before taking that turn is a subpath of a
Brauer socle cycle and is nonzero.  The full triangle becomes `r³`; it is
nonzero and is annihilated on both sides by every radical arrow.  This gives
(1.1), including `r⁴=0`.

Away from the base, the relations are the usual reduced-Brauer-tree
relations:

1. a product switching between an alpha cycle and a beta cycle is zero;
2. every full cycle at a nonbase vertex is radical-annihilated; and
3. the two full cycles through a nonbase vertex are equal.

The graph whose vertices are the cycles and whose edges are their
intersections is a tree.  Thus all scalar choices in item 3 clear by root
propagation.  There is no second cyclic scalar block hidden outside (1.1).

This presentation is the direct standard configuration calculation recorded
in Bongartz, *On representation-finite algebras and beyond*,
arXiv:2305.17418v1, source lines 2533--2630 and 2727--2778.  Those lines
construct the standard quotient from the configuration.  We do not use the
later candidate-classification theorem at source lines 2827--2894.

## 2. The cubic family is finite-dimensional and selfinjective

Define `B_a` by keeping all the relations above and replacing `u=r²` by
(1.2); include `r⁴=0` explicitly.  Associativity is automatic because this
is a path-algebra quotient.  There is also a common finite normal form.
Orient the special relation from `u` to `r²+a r³`.  A path cannot contain
two overlapping copies of `u`: between two returns it contains the forbidden
base turn.  The term `r³` is terminal because it is radical-annihilated.
Hence reduction terminates, has no new overlap, and leaves exactly the same
normal paths for every `a`.  In particular all `B_a` have the same finite
dimension and Cartan matrix.

The same normal form proves selfinjectivity without invoking a form theorem.
At each nonbase vertex, the common full Brauer cycle spans the socle of the
corresponding indecomposable projective.  At the base, `r³` spans it.  Every
nonzero normal path has a complementary normal path whose product is the
appropriate socle cycle; the triangular summand `a r³` is already terminal
and does not change that complement.  The functional which is one on these
socle cycles and zero on all other normal paths therefore gives a
nondegenerate associative Frobenius pairing.  The socle cycle starts and
ends at the same vertex, so the Nakayama permutation is the identity.

Modulo the full two-sided socle, (1.2) is independent of `a`.  Thus all
`B_a` are socle equivalent.

## 3. Why socle equivalence preserves finite type here

We use the following elementary selfinjective lemma.

**Lemma.**  Let `E` be a basic selfinjective algebra.  Every indecomposable
nonprojective `E`-module is annihilated by `soc E`.

Indeed, if `M soc E≠0`, some map `eE→M` is nonzero on the simple essential
socle of the indecomposable injective `eE`.  Its kernel is then zero.  The
copy of `eE` in `M` splits because `eE` is injective, so an indecomposable
`M` is projective.

Consequently socle-equivalent selfinjective algebras have the same
nonprojective indecomposable modules: all of them are modules over the common
socle quotient.  A factorization between nonprojective modules through a
projective `P` may be replaced by one through `P/soc P`, because the map out
of `P` kills `soc P`.  Hence the irreducible graph on nonprojectives is also
read in the common quotient.

For the present family the projective attachments agree as well.  Away from
the base their rows are unchanged.  In the base row the triangular map

```text
r ↦ r+a r²,          r² ↦ r²+a r³,          r³ ↦ r³             (3.1)
```

and the identity on the other row generators identifies the radical modules;
the only check not already a zero or socle product is exactly
`u=r²+a r³`.  The quotients by the projective socles are visibly common.
Thus the stable Auslander--Reiten quivers, and in fact the full
Auslander--Reiten quivers, of the `B_a` agree.

Since `B_0` is the projective category of a standard representation-finite
configuration quotient, it is representation-finite.  The lemma gives only
finitely many nonprojective indecomposables for every `B_a`, and there are
the same finitely many indecomposable projectives.  Hence every `B_a` is
representation-finite.

The general fact that socle-equivalent selfinjective algebras have the same
nonprojective indecomposables is independently stated in Erdmann--Skowroński,
*Algebras of generalized dihedral type*, arXiv:1706.00688v4, source lines
270--277.  The proof needed here is included above.

## 4. Exactly two relative forms in characteristic two

If `2` is invertible, replace

```text
r by r+(a/2)r².
```

Its square is `r²+a r³` because `r⁴=0`, so (1.2) becomes the standard
relation.  If `a≠0`, diagonal rescaling of `r` and one return arrow sends
`a` to one.  Thus characteristic two leaves at most `B_0` and `B_1`.

They are distinct.  The base is the unique loop vertex.  Compress the
complementary return through the first adjacent vertex to generators
`p,q`; the resulting two-object full subcategory has

```text
qp=0,             pq=r²+a r³,             r⁴=0.        (4.1)
```

Up to an inner automorphism, an isomorphism from the `a=0` form to the
`a=1` form would have

```text
p ↦ x₁p+x₂rp,
q ↦ y₁q+y₂qr,
r ↦ z₁r+z₂r²+z₃r³,                  x₁y₁z₁≠0.
```

Applying the three relations in (4.1) gives

```text
x₁y₁=z₁²,
x₂y₁+x₁y₂=2z₁z₂,
x₁y₁+x₁y₂+x₂y₁=0.                              (4.2)
```

In characteristic two the last two equations force `x₁y₁=0`, contradicting
(4.2).  This is a complete local calculation; an automorphism of the outer
Brauer tree can only permute which adjacent vertex is used and does not alter
the equations.

## 5. Identification with the twisted necklace

Changes of the universal mesh functor descend to changes of projective
representatives.  Therefore projective restriction gives a map from the
mesh correction cokernel to the relative correction cokernel of the
projective corner.  A mesh coboundary restricts to a projective
representative change, so a zero mesh class cannot produce two distinct
relative projective forms.

The fundamental-group table for configurations shows that the only large
type-`D` periods are

```text
⟨τ^(2m−1)⟩       and       ⟨τ^(4m−2)⟩;
```

all other type-`D` periods are at least the mesh length bound.  Claim 16
shows that the first period has exactly one positive correction class,
`γ_m`, in characteristic two, while the second has none.  Type `A` has no
positive necklace (turns prune to an endpoint), and every `E` period is
beyond the mesh length bound.  Hence `γ_m` is the only possible nonzero
descent class in the present configuration.

Sections 2--4 construct two distinct relative projective forms with this
same stable configuration.  Their difference is not a projective
representative change by (4.2), so its mesh class is nonzero.  It must
therefore be `γ_m`.  The changed projective relation is exactly (1.2), so
the image of `γ_m` is the cubic socle line `kr³`.  This proves both survival
through the projective configuration and the claimed projective-corner
identification.

As an exact smallest-case regression check, QPA over `GF(2)` gives 20
indecomposables for both

```text
qp=0, pq=r²,      r⁴=0
```

and

```text
qp=0, pq=r²+r³,   r⁴=0,
```

and reconstructs identical full Auslander--Reiten translation quivers.
The check is diagnostic only; the proof above is uniform in `m` and in the
reduced Brauer tree.

## Canonical implications

- The open projective-survival clause of Claim 16 is closed.
- The characteristic-two mesh atom and the repeated-square atom of
  Claims 11--12 are the same obstruction viewed before and after projective
  restriction.
- Completion and two-sided socle isolation of the exceptional selfinjective
  fold follow from the triangle quotient, not from a contour census.
- Representation-finiteness of the exceptional cubic form follows from the
  elementary socle-equivalence lemma.
