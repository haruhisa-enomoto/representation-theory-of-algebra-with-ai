# All diamonds correct simultaneously

Date: 2026-08-26T03:40:42+09:00
Agent: codex
Status: proved/agent

## Result

Distinct exact diamonds cannot share both endpoints.  Consequently the
finite census of claim 57 has only one nontrivial overlap type: two diamonds
may share one bidirected bitransit pair, but no third diamond joins that
component.  Each diamond therefore has a private bitransit pair.

Starting from the global zero-detecting lift of claim 36, one endpoint-unit
change on a private bitransit arrow of each diamond makes every diamond
contour scalar, simultaneously and in arbitrary characteristic, while
preserving all zero paths.

This is the normalization compatibility actually needed later; it is weaker
than, and replaces, the classical assertion that distinct diamonds share no
arrow at all.

## 1. A length-two path has no proper interlacement

Let `uv` be a nonzero path of two quiver arrows.  Its proper-whisker
interlacement class is a singleton.  Indeed, a first proper replacement of
`uv` must retain a nonidentity prefix or suffix.  Cancellation then says
that the other quiver arrow has the same ray as the replacement subpath.
Irreducibility forces that subpath to have length one and to be the same
quiver arrow.  Thus there is no first nontrivial step, and no interlacement
chain can leave `uv`.

Equivalently, two distinct contour-related paths of length two are already
an essential contour.

## 2. Common endpoints are impossible

Assume two distinct diamonds share both endpoints.  Claim 57's exact local
and separated-graph census shows that the only Dynkin possibility has a
common return spine

```text
t <-> y <-> x
```

and two distinct plain arms

```text
t --g--> z --d--> x,          t --g'--> z' --d'--> x.    (158.1)
```

Both plain paths represent the common full ray `mu`.  By Section 1,
`gd,g'd'` form an essential contour.  It is nondeep because the shared
diamond value has the surviving first descendant `mu p`.

Claim 56 must therefore make `(gd,g'd')` an exact clean diamond.  Whichever
arm is chosen as its return spine, this forces reverse morphisms

```text
x->z->t              or              x->z'->t.           (158.2)
```

But claim 55's 21-path normal form for the first original diamond has

```text
M(x,z)=0=M(z,t),
```

and the second has the analogous vanishing at `z'`.  Both alternatives in
`(158.2)` are impossible.  Hence distinct diamonds do not share both
endpoints.

Together with claim 57, this proves that every arrow-overlap component is
either one isolated diamond or two diamonds sharing exactly one bidirected
bitransit pair.  In the latter case each diamond's other bitransit pair is
private, and the exact no-triple census prevents further sharing.

## 3. One bitransit correction clears one diamond

Write one diamond as

```text
t --a--> y --b--> x,          t --g--> z --d--> x,
x --lambda--> y --kappa--> t,
```

with ray relations

```text
ab=gd=mu,       p=lambda b,       q=b lambda=kappa a,
s=a kappa,      mu p!=0.                                  (158.3)
```

In the full local category, `M(t,x)` has basis `mu,mu p`.  For arbitrary
ordinary lifts whose two contour products have the same leading ray, rescale
one arrow first and write their remaining difference as `c mu p`.

Both `a` and `b` are bitransit.  Replacing `a` by the endpoint-unit change

```text
a' = a + h a q = a + h s a
```

changes `ab` by `h mu p`; the analogous change

```text
b' = b + h q b = b + h b p
```

does the same.  Thus either forward arrow on the return spine can realize an
arbitrary socle correction.  These changes do not disturb the second local
relation because

```text
q^2=0:
kappa(a+h a q)=q+h q^2=q,
(b+h q b)lambda=q+h q^2=q.                              (158.4)
```

Choose an arbitrary bitransit arrow for an isolated diamond.  For a
two-diamond overlap, choose one forward arrow from each private bitransit
pair.  Claim 57 and Section 2 make all selected arrows pairwise distinct, so
the corrections do not change another diamond side.  Apply the required
scalar and socle correction at every diamond.

## 4. All zero paths remain zero

The only changed representatives are bitransit arrows.  The independently
proved correction theorem

```text
BGRSRayArrowLift.
  pathMap_eq_zero_iff_rayPathMap_eq_zero_of_
    representationFinite_changed_only_on_bitransit
```

shows that such changes preserve the global zero-detecting property.  Its
proof uses the reconstructed singular-pair theorem: neither arrow of a
singular pair can be bitransit, so every singular length-two factor remains
literally zero; every zero ray path contains one of those factors.

Therefore all diamonds become scalar simultaneously without reopening the
singular-path problem.  The proof and the finite overlap census are
characteristic-independent.

## Exact finite input

The overlap census is rerun by

```text
uv run python \
  experiments/normalization-form-theory/simple_diamond_overlap_census.py
```

and has the exact scope recorded in claim 57.  Section 2 is the missing human
argument which removes its two common-endpoint embeddings.

## Canonical implications

- All clean diamonds admit simultaneous zero-preserving scalarization.
- Full arrow-disjointness of diamonds is unnecessary for normalization.
- Outside characteristic two, the remaining fold and bridge corrections
  change only loop representatives at vertices which cannot be diamond
  vertices, so they can be performed after the diamond corrections.
