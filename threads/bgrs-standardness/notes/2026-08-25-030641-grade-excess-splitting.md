Date: 2026-08-25T03:06:41+09:00
Agent: codex
Type: theory

# The correction complex splits by positive grade excess

## Positive grade on a representation-finite ray category

Let `P` be the ray category of a locally representation-finite distributive
category.  Bretscher--Gabriel's grade defines a positive integral cocycle on
the arrows of `P`: if a nonzero ray `sigma` is represented by a path `p`, put

```text
gr(sigma)=sum_(alpha in p) gr(alpha).
```

The contour relations make this independent of `p`, and

```text
gr(sigma tau)=gr(sigma)+gr(tau)                            (1)
```

whenever the ray product is nonzero.  Every nonidentity ray has positive
grade.  This is the grade cocycle used by Bautista to prove that the universal
abelian cover has no oriented cycle.

If `omega` is properly lower than the parallel ray `s`, uniseriality writes
`omega=s q` or `omega=q s` with `q` nonidentity.  Hence

```text
Delta(s,omega):=gr(omega)-gr(s)=gr(q)>0.                  (2)
```

Moreover, two parallel rays of the same grade are equal: they are comparable
in the uniserial Hom flag, and a proper comparison would add the positive
grade of a nonidentity factor.

Evidence status: **proved/literature + proved/agent**.  The grade cocycle is
Bretscher--Gabriel, *The standard form of a representation-finite algebra*,
1.1 and 1.4--1.5; its positive-cover use is Bautista, *On algebras of strongly
unbounded representation type*, 3.2, pp. 397--398.  The two consequences are
the displayed one-line factorization arguments.

## Homogeneous first variation

Use the common ray-indexed vector space of the multiplicative base form `kL`
and the standard form `kP`.  After the exact centered critical-wall
normalization, the remaining product defect is supported on nonzero ray
products and is strictly lowering.

Give an elementary correction

```text
h(s)=omega
```

the positive degree `Delta(s,omega)`.  If `uv=s` and a defect coefficient has
output `omega`, then every nonzero term in

```text
(d h)(u,v)=u h(v)+h(u)v-h(uv)                             (3)

has the same excess.  For example, if `h(u)=u'` and
`u'v=omega`, then (1) gives

```text
gr(u')-gr(u)
 = gr(omega)-gr(uv)
 = Delta(s,omega).                                        (4)
```

The right outer term is identical.  For a ray-zero pair, use the formal path
grade `gr(u)+gr(v)`; if `u'v=omega=uv'`, then

```text
gr(u')-gr(u)=gr(v')-gr(v)
             =gr(omega)-gr(u)-gr(v).                      (5)
```

Thus the stable rows and the critical zero rows both preserve the excess.
The first-variation complex is an integral direct sum over `Delta>0`.

The nonlinear filtration is compatible with the same splitting.  Composing
a degree-`Delta` correction with a degree-`Epsilon` correction produces only
terms of degree `Delta+Epsilon`, by (1).  Consequently one may solve the
standardization problem in increasing excess and integrate by the usual
finite unitriangular induction.

Evidence status: **proved/agent**.

## Uniqueness at fixed output

Fix `Delta>0`, an endpoint pair, and a lower output ray `omega`.  There is at
most one parallel source ray `s` for an output correction of degree `Delta`,
because it would have to satisfy

```text
gr(s)=gr(omega)-Delta,                                    (6)
```

and parallel rays of equal grade coincide.  Hence the apparently large
fixed-output star consists only of the different factorizations of one ray
`s`; it does not mix several source rays at the same excess.

Nonzero left and right whiskering preserve the marked pair and its excess:

```text
(s,omega) -> (sigma s, sigma omega),
(s,omega) -> (s tau, omega tau).                           (7)

Ray cancellation makes each nonzero map in (7) injective on the marked
basis.  The global degree-`Delta` system is therefore made from monomial
transport tracks, output gates for the factorizations of one uniquely
determined ray, and binary critical-wall rows.  A coefficient larger than
one can occur only when one marked correction pair is encountered repeatedly
around a contour circuit.

The last sentence does not yet say that an arbitrary determinant is a power
fold: several distinct transport tracks can still couple through different
factorization gates.  It does remove the earlier ambiguity in which one
fixed-output residual row seemed to involve several unrelated source labels.

## Consequence for the remaining proof

The relative period theorem may now be proved degree by degree.  At a fixed
excess:

1. no-fold monomial tracks are covers and their stable contour defects are
   exact by Roiter;
2. every zero row is the binary connection supplied by one critical pair;
3. a repeated marked pair has a well-defined positive winding number, and the
   terminal-fold lemma turns it into a power return;
4. the only unresolved possibility is an odd-primary relation assembled from
   several distinct degree-`Delta` tracks.

Thus the assembly lemma need only rule out a genuinely multi-track
odd-primary period.  It no longer has to control arbitrary mixtures of
radical depths or several source rays over one fixed output.

## Canonical implications

- Use grade excess, not absolute lower-ray depth, for the filtered induction.
- At fixed excess and fixed output, the higher source ray is unique.
- Cross-output coupling is monomial transport of marked pairs; repeated
  coefficients are genuine contour windings.
