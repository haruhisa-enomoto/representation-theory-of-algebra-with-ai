Date: 2026-07-14T18:27:03+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine maximal strands; factor-tau ladder death geometry; periodic fixed sector

# A returned affine strand cannot have a periodic continuation

## 1. Outcome

The periodic alternative left open in the clean nonprojective-`Q` affine
classification has empty actual-AR support.  The reason is at the level of
arrow occurrences, before any coefficient-current calculation.

The returned delta strand begins with

```text
delta_0=Z->X,
```

where `Z` is an injective wall leaf.  Thus `delta_0` has no sigma
predecessor.  In a finite AR quiver, sigma is a partial bijection on arrow
occurrences.  A forward sigma orbit which begins outside the image cannot
enter a cycle; it must terminate at an arrow whose target is projective.

If every forward translate

```text
t_0=Q,              t_(i+1)=tau(t_i)
```

were nonprojective, the exact delta recurrence would make every forward
sigma iterate of `delta_0` exist.  This contradicts finiteness.  Hence there
is a first projective

```text
p=t_m
```

at finite depth.  In particular:

- there is no clean cyclic rise/fall packet to balance;
- there is no residual periodic endpoint orbit;
- there is no line-valued holonomy on the returned strand, because its
  occurrence component is an interval, not a cycle.

Under the existing clean hypotheses, the affine endpoint list is therefore
exhausted by depth one, depth two, and depths at least three.  The established
theorems close depth one and all depths at least three absolutely.  Depth two
remains the unique clean absolute-endpoint exception.

This does not eliminate periodic tau-components elsewhere in the AR quiver,
and in particular does not alter the genuine wall-free periodic
`F_sus` sector.

## 2. Finite sigma components on arrow occurrences

Let `Gamma` be the AR quiver of a representation-finite algebra.  Replace
each valued arrow by its individual arrow occurrences.  Concretely, one may
choose a basis of every finite-dimensional irreducible-map space.  For an
occurrence

```text
alpha:x->y
```

whose target `y` is nonprojective, translation incidence pairs it with an
occurrence

```text
sigma(alpha):tau(y)->x.                              (2.1)
```

The multiplicities on the two sides agree.  Choosing a bijection in each
paired irreducible-map space makes `sigma` a partial bijection.  The argument
below is independent of those choices.

Its domain and image have the intrinsic descriptions

```text
dom(sigma) = {arrow occurrences with nonprojective target},
im(sigma)  = {arrow occurrences with noninjective source}.  (2.2)
```

Indeed, `tau` is a bijection from nonprojective indecomposables to
noninjective indecomposables.  Thus (2.1) gives the inclusion into the second
set, and the inverse translation-incidence pairing gives every occurrence
whose source lies in `im(tau)`.  In particular, `sigma` is injective wherever
it is defined.

Because the algebra is representation-finite and every irreducible-map space
is finite-dimensional, the occurrence set is finite.  Its sigma components
are therefore finite paths and cycles.  More explicitly, if

```text
alpha_0, alpha_1=sigma(alpha_0), alpha_2=sigma(alpha_1), ...    (2.3)
```

were infinite, then `alpha_r=alpha_s` for some `r<s`.  Partial injectivity
pulls this equality backwards `r` times and gives

```text
alpha_0=alpha_(s-r)=sigma(alpha_(s-r-1)).             (2.4)
```

Hence `alpha_0` lies in `im(sigma)`.  Consequently an occurrence outside
`im(sigma)` cannot have every forward iterate defined.  Its forward orbit
ends at some `alpha_L` outside `dom(sigma)`, and by (2.2) the target of
`alpha_L` is projective.

This is an occurrence statement.  A repeated bare pair of vertices does not
identify two parallel occurrences and cannot turn a path into a cycle.

## 3. Application to the returned delta strand

At the returned injective leaf, the established actual sigma strand begins

```text
delta_0=Z->X,
delta_1=U->Z,
delta_2=X->U,
delta_3=Y->X,
delta_4=U->Y,
delta_5=Q->U,
delta_6=Y->Q,                                        (3.1)

sigma(delta_i)=delta_(i+1).                          (3.2)
```

Here `Z` is injective.  Therefore (2.2) gives

```text
delta_0 notin im(sigma).                             (3.3)
```

Assume `Q` is nonprojective and set `t_0=Q`.  Whenever the indicated
translates exist, mesh incidence continues (3.1) by

```text
delta_(2j+8)=t_j -> t_(j+1),
delta_(2j+9)=t_(j+2) -> t_j,             j>=0,       (3.4)
```

and the two consecutive sigma steps are literal:

```text
sigma(t_j->t_(j+1))=t_(j+2)->t_j,
sigma(t_(j+2)->t_j)=t_(j+1)->t_(j+2).                (3.5)
```

Suppose that every `t_i` were nonprojective.  Then every `t_(i+1)` is
defined, and every target in (3.4) is nonprojective.  Equations (3.2) and
(3.5) consequently define `sigma^r(delta_0)` for every `r>=0`.  This
contradicts (2.3)--(2.4) and (3.3).

Thus a first projective `p=t_m` occurs at finite depth.  The final two arrows
on the clean recurrence are exactly

```text
delta_(2m+5)=p -> t_(m-2),
delta_(2m+6)=t_(m-1) -> p,                           (3.6)
```

and the second is the projective cap where sigma becomes undefined.  This
recovers the endpoint assumed in the depth-one and longer-strand cap-face
theorems; it is not an extra hypothesis in the clean returned sector.

## 4. Why a periodic tau orbit and multiple arrows do not escape

Suppose first that the forward tau sequence repeated a vertex before meeting
a projective:

```text
t_i=t_j,                  0<=i<j.                    (4.1)
```

Injectivity of `tau` along the defined segment cancels the first `i`
translates and makes `Q` periodic.  Every member of that cycle is
nonprojective, so (3.4)--(3.5) continue forever, contradicting Section 3.
The same argument excludes a collision with `X,U,Y`, since these are
`t_(-3),t_(-2),t_(-1)` on the already displayed translate rail.

In the valuation-one clean sector, a period in the vertex labels already
repeats the corresponding delta arrow.  With parallel irreducible arrows,
one might instead pass through different occurrences having the same source
and target.  This does not help: there are finitely many such occurrences,
and sigma is a partial bijection on them.  Iterating the proposed vertex
period eventually repeats an occurrence and gives the same pullback
contradiction (2.4).

Thus a genuinely periodic actual-AR continuation is impossible.  An
apparent periodic diagram obtained by identifying only module labels has
forgotten the injective-start occurrence and is not the returned strand.

## 5. Separation from folds, contacts, collisions, and W2

The no-periodicity statement is narrower than a classification of every
degenerate endpoint.

1. A collision of a forward `t_i` with `A`, `B`, `Z`, or another role off
   the displayed tau rail can merge vertex roles or the gamma/delta
   geometries without making the `t` orbit periodic.  This is a genuine
   collision/fold sector and can change the five-face family.
2. Extra induced contacts do not change the fact that the chosen delta
   occurrence eventually reaches a projective target, but they can change
   the localized current before that cap and invalidate the clean cap-face
   table.
3. A W2 packet replicates wall roles and changes root-birth ownership.  At
   each actual terminal returned leaf the selected sigma strand still begins
   with an injective-source occurrence and is therefore finite, but the W2
   current is not reduced to the W0 clean face by this observation.
4. A projective-injective first cap is still a projective cap, not a periodic
   sector.  Any additional endpoint decoration it creates must be audited in
   the projective-injective degeneration.

These cases remain separate from the nonexistent clean periodic case.  They
are the only ways in which the hypotheses of the existing one-face
classification can fail before the forced projective cap.

## 6. No cyclic rise/fall or line holonomy is needed

The periodic `F_sus` theorem balances rises and falls on a genuinely
two-sided, wall-free tau cycle.  Its subdivider orbit is disjoint from the
projective/injective base wall.  No arrow occurrence in that argument is
asserted to be a forward sigma continuation from an injective-source
occurrence.  Hence Section 3 does not refute or modify that theorem.

For the affine returned packet, by contrast, the occurrence component has
the boundary (3.3).  It cannot be cyclic.  Therefore:

```text
cyclic rise/fall:       not applicable;
periodic endpoint:      absent;
cycle holonomy:         absent on this strand.       (6.1)
```

A line system on the finite sigma interval may be normalized successively
after choosing one endpoint generator.  This is not a claim of canonical
mesh normalization: the resulting endpoint scalar can depend on the initial
choice.  It only says that there is no gauge-invariant closed monodromy,
because there is no closed occurrence path.  A separate stable sigma cycle
elsewhere may carry line-valued holonomy, but it cannot own this returned
current.

If bare vertex labels are folded so that the interval appears closed, any
resulting scalar is part of the fold/collision data.  It is not a holonomy of
the clean returned occurrence strand.

## 7. Consequence for the clean affine endpoint table

For nonprojective `Q`, the first projective depth satisfies `m>=1`.  Combining
the forced existence of `m` with the established cap-face results gives

```text
m=1:       absolutely closed on F_T;
m=2:       coefficient/relative current closed,
           absolute endpoint [APQUY] remains;
m>=3:      absolutely closed on F_m.                 (7.1)
```

There is no fourth clean periodic row.  This does not solve the depth-two
owner, any nonclean face, or the global occurrence-to-support allocation.

## 8. Adversarial audit

- The proof uses actual AR translation incidence and finitely many
  irreducible-arrow occurrences, not an arbitrary marked translation quiver.
- Injectivity of the **source** of `delta_0`, not projectivity of an unrelated
  vertex, is what puts the start outside `im(sigma)`.
- Parallel arrows are retained as distinct occurrences; bare vertex
  repetition is never used as arrow equality.
- The conclusion excludes only a periodic continuation attached to this
  injective-start delta strand.  It does not exclude stable periodic
  tau-components or the proved periodic `F_sus` packet.
- The interval argument removes cyclic holonomy but does not provide the
  global support-labelled claimant incidence or a canonical scalar
  trivialization.

## Proposed ledger changes

- Remove the clean periodic tau continuation from the open part of the affine
  endpoint row: a finite sigma partial-bijection orbit starting at the
  injective-source occurrence `Z->X` must terminate at a projective cap.
- Record the clean nonprojective-`Q` endpoint table as exhaustive: depth one
  and all depths at least three close absolutely, while depth two remains the
  sole clean absolute-endpoint exception.
- Keep folds, off-rail role collisions, extra contacts, W2, projective-
  injective endpoint decoration, unlabelled ownership, and global assembly
  open.
- Record that no cyclic rise/fall or line-valued holonomy is present on the
  returned strand; any such phenomenon belongs to a separate stable cycle or
  to a nonclean fold quotient.
