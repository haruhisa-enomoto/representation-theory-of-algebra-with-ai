Date: 2026-07-14T18:41:31+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine maximal strands; endpoint cap faces; sigma partial-bijection geometry

# A first projective cap on the returned affine strand cannot be injective

## 1. Outcome

The projective-injective first-cap degeneration has empty actual-AR support.
For every clean returned affine endpoint, the first projective is

```text
p=t_m=tau(t_(m-1)),       m>=1,                       (1.1)
```

and `t_(m-1)` is nonprojective by minimality of `m`.  Auslander--Reiten
translation maps nonprojective indecomposables to noninjective
indecomposables.  Hence

```text
p is noninjective.                                    (1.2)
```

Thus `p` cannot be projective-injective at depth one, depth two, or any
depth at least three.  No sigma reflection, adjacent cap-face family,
zero-top map, color, or ownership rule needs a PI repair.

This corrects the open `projective-injective endpoint` clause in the clean
affine notes and the sentence in
`2026-07-14-182703-codex-affine-periodic-continuation-impossible.md`
saying that a PI first cap remains to be audited.  Distinct off-rail PI
contacts, role collisions, folds, and W2 markers remain nonclean sectors;
they are not first caps on this tau strand.

## 2. Vertex proof

The clean forward rail is

```text
t_0=Q,       t_(i+1)=tau(t_i),                       (2.1)
```

until its first projective `p=t_m`.  Since `m>=1` and `t_(m-1)` is
nonprojective, (2.1) defines `p` as an element of `im(tau)`.  In a
representation-finite module category,

```text
im(tau)={noninjective indecomposables}.               (2.2)
```

Equation (1.2) follows immediately.  This uses neither valuation one nor
the absence of parallel arrows.

The three depth rows are explicit.

```text
m=1:       p=T=tau(Q),       Q nonprojective,
m=2:       p=P=tau(T),       T nonprojective,
m>=3:      p=t_m=tau(t_(m-1)), t_(m-1) nonprojective. (2.3)
```

In every row, `p` is projective by definition and noninjective by (2.2).
Consequently the previously proved endpoint data remain unchanged:

```text
m=1:       the cap face F_T and direct zero-top map;
m=2:       the cap face F_2 and BUZQ -> APQU;
m>=3:      the cap face F_m and BUZQ -> Apuq.         (2.4)
```

No feasible-family calculation can acquire an extra injective-root status
at `p`, because the proposed status is categorically impossible.

## 3. Independent arrow-occurrence proof

The same conclusion is visible without using the vertex bijection (2.2).
For the first projective at depth `m`, the final two delta arrows are

```text
delta_(2m+5)=p -> t_(m-2),
delta_(2m+6)=t_(m-1) -> p.                           (3.1)
```

The clean recurrence has

```text
sigma(delta_(2m+4))=delta_(2m+5).                    (3.2)
```

Every arrow occurrence in `im(sigma)` has noninjective source, because
its source is a tau-translate.  The source of `delta_(2m+5)` is `p`.
Thus (3.2) again forces `p` noninjective.

This occurrence proof retains parallel arrows individually.  If one tried
to declare `p` injective, the strand would have to stop before
`delta_(2m+5)`, contradicting the exact clean recurrence rather than
creating a new cap family.

## 4. Other local roles

The same audit prevents a hidden PI role from being smuggled into the two
clean maximal strands.

1. The other projective root `A` satisfies

   ```text
   gamma_1=U->B,
   gamma_2=A->U=sigma(gamma_1).                       (4.1)
   ```

   Hence `A=tau(B)` and is noninjective.  It is projective but not PI.

2. Every forward rail role `t_i` with `i>=0` is a tau-image and therefore
   noninjective.  Before the first cap it is also nonprojective; the first
   cap is projective noninjective.

3. The cap predecessor `c=t_(m-1)` is nonprojective by minimality and is
   itself a tau-image for the displayed returned rail.  It is neither a PI
   cap nor an injective wall leaf.

4. The returned leaves `B,Z` may be injective, but the actual gamma/delta
   continuations require them to be nonprojective.  They are injective
   nonprojective walls, not PI vertices.

Thus the clean local packet has projective-noninjective roots at its forward
caps and injective-nonprojective roots at its returned walls.  A PI
identification between them would be a role collision contradicting the
tau/sigma incidence above.

## 5. Exact separation from nonclean PI data

A projective-injective indecomposable may of course exist elsewhere in the
AR quiver.  Its relevance divides as follows.

```text
disjoint from the displayed induced contact:
  no change to the clean face family or occurrence map;

extra irreducible contact with a cap face:
  an off-rail contact sector; re-enumerate the induced family;

identified with A,p,B,Z, or a rail role:
  a forbidden clean-role collision, or a fold quotient requiring a
  separate occurrence audit;

appearing as an additional W2 marker:
  part of W2 ownership, not the first cap on the selected delta strand.
```

At each actual W2 returned leaf, the selected forward delta strand still
ends at a tau-image and hence at a noninjective first projective.  W2 may
carry other PI decoration, but it cannot turn that cap into a PI vertex.

## 6. Corrected clean endpoint table

Combining the finite sigma-interval theorem with the three cap-face results
now gives the exhaustive clean table

```text
m=1:       absolutely closed on F_T;
m=2:       absolutely closed on the transported 5/6 subcurrent of F_2,
           with its separate +[AU;F_2]/6 entrance sector retained;
m>=3:      absolutely closed on F_m;
periodic:  impossible from the injective-start occurrence;
p PI:      impossible because p lies in im(tau).      (6.1)
```

The remaining affine gates are therefore all nonclean or global:

```text
extra contact, fold, off-rail collision, W2;
unlabelled once-only cap-face ownership;
the separate depth-two entrance-seat owner;
occurrence-to-support assembly.                      (6.2)
```

## 7. Adversarial audit

- `projective` does not imply `injective`; the first cap is specifically
  projective **and noninjective**.
- The argument uses `p=tau(t_(m-1))`, not merely the existence of an arrow
  into `p`.
- Parallel irreducible arrows do not help: the occurrence proof applies to
  each sigma image separately.
- A distinct PI module touching the face is an extra contact, not a new
  status of `p`.
- A collision with an injective returned leaf contradicts the clean tau
  labels; it must not be folded into the clean family table.
- This result changes no factor family or coefficient current.  It removes
  an impossible endpoint row.

## Proposed ledger changes

- Delete the projective-injective first-cap degeneration from row 51 and
  T1/O7: it has empty actual-AR support because every first cap is a
  tau-image and hence noninjective.
- Correct the corresponding open clause in
  `2026-07-14-182703-codex-affine-periodic-continuation-impossible.md`.
- Retain off-rail PI contacts, folds/collisions, and W2 markers only under
  their existing nonclean sectors; do not list them as a fourth clean
  endpoint type.
