Date: 2026-07-14T16:33:32+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: endpoint reduced-basis transgression; projective-wall side atom; boundary-moment current

# Addendum: the matched wall supplies the missing Hasse boundary term

## 1. Controlling refinement

The augmentation obstruction in
`2026-07-14-163102-codex-reduced-basis-homotopy-and-weighted-contact-obstruction.md`
is exact, but its statement of the open side-atom gate must be combined with
the concurrent matched-wall theorem
`2026-07-14-163056-codex-side-atom-projective-wall-square-and-external-root-obstruction.md`.

The obstruction says that the side current alone,

```text
Omega_side=-1/3[Pq]+1/2[Pqa],                        (1.1)
```

cannot be an ordinary Hasse boundary because its augmentation is `+1/6`.
At a strict matched projective wall there is an additional actual base

```text
qa in N_(2,2),       weight -1/6.                    (1.2)
```

Thus the complete wall/contact current has augmentation zero:

```text
Xi_wall+Omega_side
 =-1/6[qa]-1/3[Pq]+1/2[Pqa].                         (1.3)
```

## 2. Explicit actual-Hasse primitive

The matched wall contains the real Boolean square

```text
q -> Pq -> Pqa,
q -> qa -> Pqa.                                      (2.1)
```

Define the rational Hasse 1-chain

```text
J_wall
 =(1/3)[Pq->Pqa]+(1/6)[qa->Pqa].                    (2.2)
```

Every edge in (2.2) is an actual good-base cover edge.  Its ordinary
boundary is

```text
partial J_wall
 =-1/3[Pq]-1/6[qa]+(1/3+1/6)[Pqa]
 =Xi_wall+Omega_side.                                (2.3)
```

This is the requested Hasse-chain identity in the strict matched-wall
sector.  The first edge retains the side-atom decorations

```text
a:L->A,       d:S->L,       R:A->A,                  (2.4)
```

and the second is the other actual wall side of the same square.  The
factor-ladder wall theorem supplies the decorated sigma/reversal role map;
no edge or 2-cell is freely adjoined.

Equation (2.3) also explains the coefficients.  The unweighted path square
controls route homotopy, while the weighted primitive uses unequal edge
coefficients `1/3,1/6` determined by the two source-base changes.  A mere
choice between the two saturated paths would not produce (2.3).

## 3. Correct open boundary

The matched strict wall row is closed.  If `tau(a)` is an exterior root not
among the selected root pair, the side edge already exists on both sides
and the wall leaves instead the isolated actual current

```text
Xi_ext=-1/6[qa; tau(a) not in J].                    (3.1)
```

Its augmentation is nonzero, so the same no-go theorem proves that (3.1)
cannot be an ordinary boundary of Hasse edges inside that support alone.
The exact remaining gate is the sigma orbit of (3.1), together with
asynchronous rail endpoints and contact rows where the strict square role
map fails.

Thus read the final paragraphs of the 16:31 note as follows:

```text
matched projective wall:
  closed by the actual primitive J_wall;

exterior-root/asynchronous wall:
  requires an additional occurrence of opposite augmentation or a proved
  larger contact complex.                            (3.2)
```

## Proposed ledger changes

- Combine the reduced-basis augmentation no-go with the matched-wall
  theorem by recording the explicit actual-Hasse primitive (2.2)--(2.3).
- Mark the strict matched side atom closed; retain only the exterior-root
  wall atom and asynchronous/contact endpoints as the live side-current
  gate.
