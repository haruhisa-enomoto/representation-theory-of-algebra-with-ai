Date: 2026-07-14T12:12:18+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Correction: the fixed-F cubical realization is not proved

## 1. Withdrawal

The abstract rectangle/cube Stokes identity in
`2026-07-14-120202-codex-fixed-f-rectangle-cube-compactification-closure.md`
is correct, but its specialization to the fixed-F current is not proved.
The note did not give a literal coordinate/face map whose three lower faces
are

```text
M_Q=[z projective],       E_Q=[P->z],       V_Q=[v->z], (1.1)
```

and it did not prove that the full safety/induced-display weight is invariant
away from exactly the four named repair/suspension boundaries.

Therefore the following assertions of the 12:02 note are withdrawn:

```text
the fibre-product specialization in Section 3;
the identification of its faces with (1.1) and their S duals;
the claim that the marker difference in Section 6 is an E-face boundary;
the exhaustion assertion at the end of Section 4;
Phi_F=0 and the statement that the fixed span-three gate is closed. (1.2)
```

The fixed-F component remains open at its marker, triple-overlap, equality,
and safety-compactification boundary.  Universal corank five remains open.

## 2. Exact face audit showing the gap

Use the notation of the 12:02 note.  The rails actually constructed there
have the following endpoint meanings.

| proposed coordinate | literal lower endpoint | literal upper endpoint |
|---|---|---|
| base wall rail `A^x_0,...,B^x_(m-1)` | `A^x_0=P->a`, the wall arrow of the Q **core** | `B^x_(m-1)=a*->I`, the wall arrow of the S **core** |
| satellite vertex rail `Y_0,...,Y_n` | `Y_0=P_z`, hence the Q marker face `M_Q` | `Y_n=I_z`, hence the S marker face `M_S` |
| interlocked rail `B^V_(-1),A^V_0,...,A^V_n` | `B^V_(-1): I_z->x_(q-1)`, a marker/partner edge | `A^V_n:x_(q+n)->P_z`, the opposite marker/partner edge |

Thus the lower endpoint of the first rail is `P->a`, not `E_Q=P->z`, and
the endpoints of the third rail are marker/partner intersections, not all
old-partner faces `V_Q,V_S`.

The wall-exit arrows

```text
A^E_(k,l): W_k->Y_l,
B^E_(k,l): Y_l->W_(k+1)                               (2.1)
```

do satisfy the diagonal transport

```text
A^E_(k,l) -> B^E_(k,l) -> A^E_(k+1,l+1).             (2.2)
```

But (2.2) is a relation inside the wall-by-satellite rectangle; it was not
exhibited as an independent third axis.  In particular, simply taking the
fibre product of the three rows in the table does not turn its lower faces
into the Boolean access union (1.1).  The sentence asserting that it does is
the precise unsupported step.

The fallback sentence about applying rectangles to `M/E`, `M/V`, and
`M/(E cap V)` does not repair this.  A marker-only occurrence has no chosen
E or V arrow rail, while an overlap occurrence belongs to two rails with
different mesh offsets.  One first needs a transition complex proving that
the separate runs glue with the claimed incidence numbers.

## 3. Safety invariance was also assumed, not proved

The abstract Stokes law applies to a weight `c` only after proving

```text
c(sigma^2 omega)=c(omega)                              (3.1)
```

at every interior state.  Individual arrow incidence transports under the
mesh axioms, and the following local statements remain available:

```text
z->c iff c->z                       (tau c=c),
z->v iff a->z                       (tau v=a),
R_c cap R_v=empty,
raw E and raw interlocked V arrows transport,
the fixed V fold is the double-F repair.               (3.2)
```

However, the weight in the 12:02 note was declared to include the entire
safe induced five-vertex display, collision exclusions, and the primitive
face condition.  Mesh transport of the displayed arrows in (3.2) does not
by itself prove transport of every absent cross-arrow or of uniqueness of a
good face.  At a projective/injective end, one endpoint may also change
root or coroot access before one of the proposed axes ends.

The known `R_c`, `R_v`, double-F, and `F_sus` configurations are candidate
discontinuities, and their local analyses remain useful.  What is missing is
the converse: every failure of (3.1) must be shown to be one of those four
states or a listed equality fold.  Section 4 of the 12:02 note asserted this
converse without a cross-arrow transition table.

There is also a concrete warning in its marker calculation.  With

```text
q_s=[P_z->x_s],       r_s=[x_s->I_z],
r_s=q_(s+n-1),                                         (3.3)
```

the Q marker blocker `q_(i-1)` is the repair arrow `z->v`, not the wall-exit
arrow `P->z`.  Hence the finite difference displayed there cannot simply be
called an E-face crossing.  It should be assigned only after the
marker/repair transition complex has been constructed.

## 4. Statements which survive

The correction does not affect the following results.

1. The finite square/cube orbit identity itself, with signs

   ```text
   + faces - pair edges + triple corner.               (4.1)
   ```

2. The exact wall and interlocked arrow index ranges in Section 2 of the
   12:02 note, with the terminal restrictions

   ```text
   sigma A^V_t=B^V_t       for 0<=t<=n-1,
   sigma B^V_t=A^V_(t+1)   for -1<=t<=n-1.             (4.2)
   ```

3. The strict nonmarker overlap theorem

   ```text
   W_2 <-> W_(m-2),                                    (4.3)
   ```

   including `m<2` absence and the endpoint/fold cases `m=2,3,4`.
4. The corrected suspended-F filter proof.  If `P->v`, then the oriented
   triangle `P->z->a->P` forces `tau z=a` or `tau a=P`.  The first gives the
   collision `z=v`.  In the second, `c->a` gives `P->c`, while `a->P` and
   the existing `a->c` give the forbidden transitive triangle

   ```text
   a->P->c,       with chord a->c.                     (4.4)
   ```

   Thus `P-/->v`, and the strict nonmarker `F_sus` rise/fall theorem is
   restored.
5. The equality/fold table in the 12:02 note remains a candidate boundary
   list.  It is not, after this correction, an exhaustive signed-zero proof.

## 5. Exact remaining local lemma

To close the fixed-F component by this route, one must prove a **fixed-F
transition-complex lemma** with the following independently checkable data.

1. Its cells are labelled occurrences, not only underlying vertices.
2. Its lower boundary is exactly the Boolean union `M_Q union E_Q union V_Q`
   and its upper boundary is exactly the dual S union, with incidence
   coefficients `+1,-1,+1` on faces, pair overlaps, and the triple overlap.
3. Interior transitions are explicit mesh moves on the E and interlocked V
   rails; the three-mesh offset is included rather than identified away.
4. The safe/repair state has a complete transition table proving that its
   only noncollision boundary states are `R_c`, `R_v`, double-F, and
   `F_sus`.
5. Marker/repair corners assign the blocker in (3.3) with the correct sign,
   and the table includes `M cap E cap V` rather than assuming it empty.
6. Equality folds `z=P,I,c,x_s` have the occurrence multiplicities stated
   before any quotient by a symmetry.

This is a genuinely local, non-target-strength lemma: it fixes one center,
one partner orbit, one F wall, and one satellite component.  But it is not a
formal consequence of the abstract cube identity; it is the missing
realization theorem.

## 6. Correct checkpoint

After this correction the proved fixed-F package is

```text
raw E transport and raw interlocked V transport;
strict nonmarker E cap V = reflected wall-ascent edge;
disjoint local repair species and their surviving raw mesh relations;
balanced double-F fixed fold;
periodic disjoint center repair;
strict nonmarker F_sus rise/fall, with the proof (4.4);
abstract square/cube inclusion-exclusion identity.     (6.1)
```

The open package is

```text
literal access-face realization;
marker/repair and M cap E cap V corners;
exhaustive safety-transition table;
equality-fold compactification;
the resulting fixed-F signed-zero law.                 (6.2)
```

Accordingly the active gate returns to the marker/collision compactification
left at the end of the 11:55 note.  The nonfixed long lollipop and global
occurrence-to-five-set assembly are separately open.

## Proposed ledger changes

- Do not promote the 12:02 fixed-F closure or its equation `Phi_F=0`.
- Retain the exact rail indices, wall-ascent overlap, and corrected
  suspended-F filter at their proved scopes.
- Record the transition-complex conditions in Section 5 as the exact local
  realization gap before marker compactification can be reasserted.
