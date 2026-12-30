# Iyama rejection turns the boundary correction into a Hasse-boundary problem

Date: 2026-08-22T13:40:31+09:00
Agent: Codex (GPT-5)

Update (2026-08-22T14:40:45+09:00): the magnitude proof no longer needs the
terminal-transport lemma proposed here.  The needed arrow and side
preservation follow from a single `Ext^1` connecting map; see
[`2026-08-22-143723-iyama-ext-boundary-injection.md`](2026-08-22-143723-iyama-ext-boundary-injection.md).
The stronger Hasse-cover description below remains diagnostic.

## Scope

Retain the representation-directed primitive deletion

```text
B=A/AeA,                  Q=(A-mod)/[B-mod].
```

The previous note identifies `Q` with a thin-peak tau-category and, through
Iyama IV, with the category of subspace representations of a finite poset
`T`.  This note rewrites the remaining correction

```text
c-r=(number of new B-arrows)-(number of new B-meshes)   (1)
```

in that poset.  It removes Scheuer's canonical hammock decomposition from
the formulation.  The Hasse description below is an exact computationally
tested candidate reduction; the terminal transport from Iyama's invertible
ladder to a relative irreducible is the remaining proof obligation.

## 1. Projective and injective boundary slots

Let `P` and `I` be the unique source and sink of `Q`.  The other
tau-projective vertices are indexed by `s in T`; write them `p_s`.  Fix the
following order convention:

```text
s<=t  iff  Hom_Q(p_t,p_s) != 0.                         (2)
```

Thus `T` is the opposite of the direct Hom order on the projective boundary.
Iyama's eta recurrence gives the Nakayama bijection from injective boundary
slots to projective boundary slots.  Write `q_s` for the injective slot paired
with `p_s`.  Both boundary orders and this pairing are reconstructed from the
translation quiver by Iyama's phi/theta/eta recurrences; no explicit subspace
formula for `q_s` is needed here.

Define the two sides by

```text
T^+={s in T | Hom_Q(p_s,E) != 0},       T^-=T\T^+.      (3)
```

In the `T`-space realization, if `X=(V;(V_t))`, then `p_s` represents
`X |-> V_s`, while its Nakayama-paired injective `q_s` corepresents
`X |-> D(V/V_s)`.  Thus the plus set is a filter for (2).  Since `E` has
one-dimensional total space, these two evaluations are complementary and
give the exact side transfer

```text
Hom_Q(p_s,E) != 0  iff  Hom_Q(E,q_s) = 0.               (4)
```

Hence `p_s` is a plus marker exactly when `q_s` is a minus marker.  This is
the intrinsic tau-category form of the side-transfer that previously used
Scheuer plus a separate `Ext^1` argument.

## 2. New meshes are selected poset vertices

Let

```text
0 -> M_s -> W_s -> N_s -> 0                            (6)
```

be a new almost-split sequence in `B-mod`.  Iyama II, Theorem 6.3 and
Remark 6.3.3, give boundary markers

```text
p_s=tau_A^-(M_s),              q_s=tau_A(N_s),         (7)
```

and say that `(q_s,p_s)` is the Nakayama pair obtained by the eta ladder in
`Q`.  Different new meshes have different `p_s` and different `q_s`.
Therefore the new meshes are a subset

```text
R subset T,                       |R|=r.               (8)
```

## 3. Candidate cover-graph form

Suppose `X->Y` is a new irreducible arrow in `B-mod`.  Let `p_u` be the
projective boundary marker belonging to the source and let `q_v` be the
injective boundary marker belonging to the target; write `p_v` for the
Nakayama partner of `q_v`.  Naturality of the relative source and sink maps
gives a nonzero map

```text
p_v -> p_u.                                               (9)
```

The expected rejection-square factorization says that if (9) factored
through another projective boundary slot, the relative source/sink square
would factor `X->Y` through the corresponding `B`-term, contradicting
irreducibility.  Thus a new arrow should give a cover `u<v` in (2).

Conversely, let `u<v` be a cover and suppose the new meshes labelled by both
`u` and `v` exist.  The normalized nonzero map `p_v->p_u` cannot factor
through another projective slot.  The converse needed here is that applying
the two rejection adjoints lifts any factorization of the induced map between
the `B`-terms to one of `p_v->p_u`.  Once that lifting statement is written
out, every Hasse edge with both endpoints in `R` is a new arrow.

If only one endpoint belongs to `R`, the same construction may terminate at
a projective or injective boundary term of `B`; record such a new arrow as a
boundary half-edge.  Thus the proposed description, after contracting the
negative edge belonging to each new mesh, is

```text
the full Hasse subgraph on R, together with some boundary half-edges.     (12)
```

The exact diagnostic in Section 6 confirms this description, including unit
multiplicity, throughout the directed corpus.  It is not used as a theorem
until the rejection-square lifting above is proved.

This also explains the direction observed in the relative source and sink
formulas.  A new arrow entering the mesh labelled `s` has source marker
`p_t` at a lower cover `t<s`; a new arrow leaving that mesh has target marker
`q_t` at an upper cover `s<t`.

## 4. The exact terminal-transport lemma

For the new relative mesh (6), put

```text
q=tau_A(N),                 p=tau_A^-(M).
```

Iyama II, Remark 6.3.3, makes `(q,p)` a Nakayama pair in `Q`.  Its invertible
ladder starts at `mu_q^-` and ends at `mu_p^+`.  The side cut is the Hom
evaluation already established in (4):

```text
p is plus   iff Hom_Q(p,E) != 0,
p is minus  iff Hom_Q(E,q) != 0.                      (13)
```

Let `Irr_B^new(-,N)` be the quotient of the direct sum of the `B`-irreducible
spaces ending at `N` by the inherited ambient irreducibles, and define
`Irr_B^new(M,-)` dually.  The precise missing statement is the following.

### Terminal-transport lemma

```text
Psi^+_(M,N): Hom_Q(p,E) -> Irr_B^new(-,N),
Psi^-_(M,N): Hom_Q(E,q) -> Irr_B^new(M,-)              (14)
```

are injective endpoint-comparison maps.  The first is obtained by evaluating
the invertible ladder at `E` and comparing its spliced projective resolution
with the relative sink resolution; the second is dual.

In the cover-graph form, (14a) is the lower plus edge and (14b) the upper
minus edge observed in Section 6.  Iyama I, Theorem 6.2(iii), splices the
two ends of an invertible ladder into one minimal projective-resolution
complex.  Iyama II, Lemma 6.3.1, identifies the other complex with the
relative mesh (6).  Comparing their minimal projective covers gives (14);
the unfinished diagram chase is to prove that a class killed in the new-arrow
quotient would already be zero in `Q`, which is the injectivity assertion.

Corollary 8.2.2 by itself is insufficient: essentiality says that the
auxiliary cancellation objects `u_i^+` and `u_i^-` vanish, but it does not
assert the required nonzero `E`-coordinate or identify it with a relative
irreducible.  The exact source statements for (14) are:

- Iyama I, Theorem 4.1: radical layers along a ladder;
- Iyama I, Theorem 6.2(iii): the spliced complex of an invertible ladder;
- Iyama II, 6.3.1--6.3.3: relative tau-sequence and Nakayama pair;
- Iyama IV, XDC: Hom reconstruction from the translation quiver.

## 5. Why (14) proves the correction inequality

By (4), exactly one domain in (14) is one-dimensional and the other is zero.
Choose from each plus mesh a new arrow into its target in the image of
`Psi^+`, and from each minus mesh a new arrow out of its source in the image
of `Psi^-`.
Different plus meshes have different targets and different minus meshes have
different sources.  The projective marker of the source of a selected plus
arrow remains plus, whereas the source marker of a selected minus arrow is
the original minus label.  Hence the two collections are disjoint.  This is
an injection from new meshes to new arrows and gives directly

```text
c>=r.                                                   (15)
```

Equivalently, in the candidate Hasse graph, repeatedly follow the lower plus
or upper minus edge.  Finiteness forces the path to leave `R`, so each
component has a boundary half-edge and at least as many positive edges as
selected vertices.

## 6. Exact diagnostic

The cover description and endpoint statement were tested on all 373
directed primitive deletions in the existing 75-algebra corpus:

```text
new meshes                         401
plus meshes with a lower plus edge 143 / 143
minus meshes with an upper minus edge
                                      258 / 258
new incoming Hasse edges           295 / 295 covers
new outgoing Hasse edges           360 / 360 covers
internal Hasse edges on R          200 / 200 present
non-Hasse new internal edges         0
```

The test used exact AR knitting with no length bound.  The command was

```text
uv run python \
  .research-scratch/magnitude-module-categories/iyama-deletion/\
eta_boundary_potential_probe.py
```

This is diagnostic evidence for the cover model and terminal-transport
lemma, not their proof.

## Canonical implications

- The side cut is intrinsic to Iyama's Hom reconstruction and Nakayama
  pairing; no canonical hammock decomposition is needed to state it.
- Replace the former vague `c>=r` target by the terminal-transport lemma
  (14), with the Hasse graph retained as an exact diagnostic model.
- Do not yet replace the proved Scheuer boundary argument in Claim 9: the
  terminal-to-relative-middle identification in (14) still needs a fully
  explicit proof.
