Date: 2026-07-14T11:29:08+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; fixed-bounce current

# The fixed-F span-three defect is an interlocked-strip interior boundary

## 1. Statement and limitation

The previous fixed-bounce note transported the wall contact and one
old-partner exit by the same power of `sigma`.  The transported exit landed
three partner positions before the desired dual exit.  This note couples the
two arrow orbits instead of transporting one arrow in isolation.

The coupling proves the following.

**Interlocked-strip theorem.**  Every strict nonfixed, collision-free
Q old-partner fifth token on a fixed-bounce strip corresponds bijectively to
the aligned S old-partner fifth token, provided the satellite strip reaches
both occurrence positions.  The apparent span-three discrepancy is exactly
the three intervening mesh rotations which change a forward inter-rail arrow
into the reverse inter-rail arrow.  In particular:

- every cyclic strict nonfixed satellite component balances with no boundary;
- every chain component balances away from its satellite walls and collision
  positions;
- the only remaining fixed-F old-partner boundaries are satellite wall
  markers, a `tau`-fixed reverse-edge fold, labelled core/rail collisions, and
  the subdivided-wall `F_sus` corner where the ordinary F face is absent.

This does not prove the endpoint identity among those four boundary classes.
Universal corank five remains open.

## 2. Fixed-bounce and wall conventions

Fix a periodic partner occurrence orbit

```text
tau x_r=x_(r+1)                                        (2.1)
```

around a `tau`-fixed center `c`, and a wall chain

```text
X_0=P,...,X_m=I,       tau X_k=X_(k-1).                (2.2)
```

Suppose that the Q fixed bounce occurs at the isolated wall contact indexed
by `i`.  Its core is

```text
C_Q={P,c,a,v},       a=x_i, v=x_(i-1),
P->a, c<->a, c<->v, tau v=a, tau c=c, P-/->v,
N^-_(C_Q)(v)={c}, N^-_(C_Q)(c)={a,v}.                  (2.3)
```

The optional chord `v->P` is allowed.  The factor ladder is `v,c,v,0`.
Mesh transport of the wall contact gives

```text
x_(i-k+1)->X_k->x_(i-k),       0<=k<=m.                (2.4)
```

Thus the aligned S core, written in the original orientation, is at

```text
j=i-m+1,
C_S={I,c,a*,v*},       a*=x_j, v*=x_(j+1),
a*->I, c<->a*, c<->v*, tau a*=v*.                     (2.5)
```

An S old-partner token is an arrow `z->v*`; it makes `z` corooted through

```text
z->v*->c->a*->I.                                      (2.6)
```

## 3. Old-partner exits are automatically safe off the fixed fold

Let `z_0` be a nonprojective occurrence outside `C_Q` and suppose

```text
v=x_(i-1)->z_0.                                       (3.1)
```

There are three possible ways in which (3.1) could fail to be the unique
persistent old-partner provenance.  Two are impossible and the third is
exactly the fixed boundary.

First, `z_0->c` is impossible.  Since `v->c` is a core arrow, it would give
the transitive triangle

```text
v->z_0->c,       v->c.                                (3.2)
```

Second, `P->z_0` is impossible.  The arrow would have the bypass

```text
P->a->c->v->z_0.                                      (3.3)
```

This bypass is nonsectional at `a->c->v`, because `tau v=a`.  The
finite-type CBHR arrow-bypass theorem requires an arrow bypass in an actual
representation-finite AR quiver to be sectional.

Finally, if `z_0->v` also occurs, then `v<->z_0` is a 2-cycle.  The
fixed-member lemma forces one member of every AR 2-cycle to be `tau`-fixed.
The vertex `v` is not fixed, since `tau v=a!=v`; hence

```text
tau z_0=z_0.                                          (3.4)
```

This is precisely the fixed reverse-edge boundary.  Outside (3.4), (3.1)
automatically satisfies the fixed-bounce safety conditions and cannot also
be a wall exit.  Since it roots `z_0`, it is exactly one Q old-partner token.

The dual exclusions are identical.  If `z->v*` is a strict nonfixed S
old-partner exit, then:

- `c->z` would give the transitive triangle
  `c->z->v*` with chord `c->v*`;
- `z->I` would have the nonsectional bypass
  `z->v*->c->a*->I`, nonsectional at `v*->c->a*` because
  `tau a*=v*`;
- `v*->z` would force `z` to be `tau`-fixed.

Thus the strict dual exit is automatically safe and has unique provenance.

## 4. The forced two-arrow strip

Index the maximal satellite occurrence chain through `z_0` by

```text
tau z_t=z_(t+1)                                       (4.1)
```

whenever the translate is defined.  Applying mesh rotation to (3.1) once
and twice gives

```text
z_1->x_(i-1),
x_i->z_1.                                             (4.2)
```

Inductively, for every index `t` for which the displayed satellite
occurrences exist,

```text
A_t: x_(i-1+t)->z_t,
B_t: z_(t+1)->x_(i-1+t).                              (4.3)
```

The two rows are interlocked:

```text
... -> z_(t+1) -> x_(i-1+t) -> z_t -> ...             (4.4)
```

where the arrows in (4.4) are read from the middle outward according to
(4.3).  More invariantly,

```text
sigma(A_t)=B_t,       sigma(B_t)=A_(t+1).              (4.5)
```

The construction is reversible whenever the corresponding `tau^(-1)` is
defined.  Hence it is a partial bijection on decorated arrow occurrences.
Repeated underlying vertices do not cause branching: they are separate
occurrence positions in (4.3).

## 5. Exact removal of the span-three offset

The desired S old partner in (2.5) is

```text
v*=x_(j+1)=x_(i-m+2).                                 (5.1)
```

In (4.3), take

```text
t_*=-m+3.                                             (5.2)
```

Then the reverse inter-rail arrow is

```text
B_(t_*) : z_(-m+4)->x_(i-m+2)=v*.                    (5.3)
```

By Section 3, if `z_(-m+4)` is noninjective, nonfixed, and distinct from the
S core, (5.3) is automatically a safe S old-partner token.

Thus the occurrence map is

```text
Psi:
 (C_Q; x_(i-1)->z_0)
   |->
 (C_S; z_(-m+4)->x_(j+1)).                            (5.4)
```

Its inverse starts from the S arrow, applies `sigma^(-1)` to recover
`x_(j+1)->z_(-m+3)`, and walks the unique interlocked strip back to
`x_(i-1)->z_0`.  Therefore (5.4) is a bijection on every strict nonfixed
collision-free component on which all intervening satellite occurrences
exist.

The earlier one-arrow calculation applied the full wall shift to `A_0` and
obtained

```text
sigma^(-(2m-1))(A_0)=z_(-m+1)->x_(j-2).               (5.5)
```

Formula (5.3) is three `sigma`-rotations later in the coupled arrow orbit:
the intervening states are the reverse edge, the next forward edge, and the
next reverse edge.  Hence the `+3` was not an interior charge; it measured
the information lost by retaining only one orientation of the inter-rail
arrow.

## 6. Componentwise consequences

If the satellite is cyclic and nonfixed, all indices in (4.3) are read
modulo its occurrence period.  The translation `0 |-> -m+4` is a bijection,
so (5.4) pairs the entire old-partner sector.  No wall term remains.

If the satellite is a chain, restrict to those Q positions for which both
`z_0` and `z_(-m+4)` and the intervening strip occur away from the satellite
walls.  Equation (5.4) is again a bijection.  The excluded Q/S positions are
exactly the first or last finitely many positions cut off by the shift
`t_*`; they are satellite-wall faces of the same two-coordinate Stokes box.
When the endpoint vertex is projective or injective, it is respectively the
Q or S marker token, subject to the already labelled safety/repair face.

The formula is valid for every wall length `m`.  For `m<=3`, `t_*` is zero
or positive and the bijection walks toward the other satellite wall.  There
is no separate short-strip interior exception.

## 7. Exact residual boundary list

After the strict interior bijection, the fixed-F old-partner component can
fail only in the following ways.

1. **Satellite wall.**  One of the translates needed in (4.3) is undefined.
   The corresponding projective/injective endpoint is a marker face.  If a
   fixed-bounce predecessor condition changes there, the endpoint is retained
   as its labelled repair face; it is not discarded.
2. **Fixed reverse edge.**  Both `v->z` and `z->v` occur.  Then `z` is
   `tau`-fixed by (3.4).  The occurrence is a repair/fixed-fold token, not a
   persistent old-partner token.
3. **Core or rail collision.**  Some `z_t` equals a labelled occurrence of
   `P,I,c,x_r`, or two required fifth occurrences have the same underlying
   vertex.  The collision factor is an edge/corner predicate of the
   occurrence cube.  Occurrence labels remain distinct even when underlying
   vertices coincide.
4. **Subdivided wall.**  At an `F_sus` endpoint the direct wall contact
   `P->a` is absent and is replaced by `P->z->a`.  The no-bypass exclusion
   (3.3) therefore no longer applies, and an optional old-partner contact
   `v->z` can coexist.  This is the labelled suspended corner, not an
   ordinary F-face extension.

There is no separate center-repair boundary inside the old-partner sector:
the coexistence `v->z->c` is excluded by (3.2).  The optional original F
chord `v->P` also introduces no new case; none of the arguments above uses
its absence.

## 8. Adversarial audit

The theorem uses actual-AR input in three places, all load-bearing.

- Mesh rotation (4.3) uses the full translation-incidence axiom and
  valuation one.  It is not asserted for a partially knitted marked quiver.
- The wall-exit exclusion uses the CBHR arrow-bypass theorem on the explicit
  bypass (3.3).  The proof checks its failure of sectionality explicitly via
  `tau v=a`; it does not invoke a vague no-chord heuristic.
- The reverse-edge classification uses the proved fixed-member lemma for an
  actual AR 2-cycle.  Since the four core vertices and the fifth vertex are
  distinct, `tau v=a!=v` is enough to force `tau z=z`.

Rootedness/corootedness is direct from the displayed paths, not inferred from
an abstract translation quiver.  Cardinality five is used to interpret one
satellite occurrence as the only added vertex; the interlocked-arrow
bijection itself is support-uniform.  No computation or synthetic model is a
proof input.

## 9. Consequence and next finite gate

The fixed span-three packet is now closed on every strict nonfixed interior
component.  What remains is an endpoint theorem for the four classes in
Section 7.  The smallest genuinely new case is the `tau`-fixed reverse-edge
fold together with the subdivided-wall `F_sus` corner.  A useful next test is
whether these are precisely the fixed specialization of the length-four
single-hook lollipop corridor; if not, their mismatch is a smaller finite
fixed/collision obstruction than the former span-three current.

## Proposed ledger changes

- Replace the fixed-F span-three *interior* residual by the proved
  interlocked-strip bijection (5.4): cyclic strict nonfixed components and
  collision-free chain interiors balance occurrence by occurrence.
- Retain only the satellite-marker, `tau`-fixed reverse-edge, labelled
  collision, and `F_sus` subdivided-wall endpoints as the fixed-F boundary.
- Keep the endpoint identity, fixed-F balance, and universal corank five
  open.
