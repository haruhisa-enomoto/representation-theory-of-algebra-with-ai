# Bicoloured incidence Euler reduction

Date: 2026-08-30T17:32:02+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal category.  This note constructs two intrinsic
incidence multigraphs from the finite mono and epi degree strands and proves
exact Euler formulas for the two balances in Claim 45.  The construction uses
almost-split sequences, multiplicity-aware arm occurrences, and Liu's finite
degree descent from Claim 30.  It uses no covering or finite-hammock theorem.

The Euler formulas are `proved/agent`.  Acyclicity is
`verified-computationally` only in Claim 45's exact 748-state scope and in the
separate radical-square-zero example of Claim 49.  The residual boundary
inequality remains open.

## 1. The two incidence multigraphs

Fix one of the two irreducible-map kinds, mono or epi.  Start with one vertex
for every arrow occurrence of that kind; parallel arrows remain distinct.

- At a two-middle mesh, Claim 30 pairs every selected upper occurrence with
  its opposite selected lower occurrence.  Add an edge between the two arrow
  vertices.
- At a three-middle mesh having at least one selected arm, add one incidence
  vertex and join it to every selected upper and lower arrow occurrence.

Multiple edges and loops are retained.  Denote the monic graph by `G_m` and
the epic graph by `G_e`, and write

```text
(C_m,h_m)=(number of components of G_m, total cycle rank of G_m),
(C_e,h_e)=(number of components of G_e, total cycle rank of G_e).
```

Claim 30 makes the construction intrinsic at the required level.  The
two-arm edges are the fixed-cokernel, respectively fixed-kernel, smoothings.
Liu's strict right- or left-degree descent shows that the unglued smoothings
form finite paths even inside cyclic Auslander--Reiten components.  A choice
of polarization labels repeated middle-summand occurrences; all Euler counts
below retain those occurrences.

## 2. Exact Euler identities

Let `A_m` be the number of monic irreducible-arrow occurrences and let `r_X`
be the number of monic opposite pairs at a two-arm mesh `X`.  If `n_00`
counts type `(0,0)` three-arm meshes, then

```text
|V(G_m)|=A_m+E_3-n_00,
|E(G_m)|=sum_(alpha(X)=2) r_X
          +sum_(alpha(X)=3)(p_X+q_X).                    (1)
```

Every monic arrow occurs once as an upper arm, since a monomorphism starting
at an injective would split.  Claim 30 therefore gives

```text
A_m=E_1+sum_(alpha(X)=2)r_X+sum_(alpha(X)=3)p_X.          (2)
```

Using `C_m-h_m=|V(G_m)|-|E(G_m)|`, equations `(1)`--`(2)` give

```text
C_m-h_m=E_1+E_3-n_00-sum_(alpha(X)=3)q_X.                (3)
```

The local type list gives

```text
M=E_3-n_00-sum_(alpha(X)=3)p_X+n_33,                     (4)
```

while Claim 30 gives

```text
ell=E_1+sum_(alpha(X)=3)(p_X-q_X).                        (5)
```

Combining `(3)`--`(5)` proves

```text
M=C_m-h_m-ell+n_33.                                      (6)
```

The dual count is similar.  An epic graph has one incidence vertex at every
three-arm mesh except type `(3,3)`.  Its selected three-arm valency is
`(3-p_X)+(3-q_X)`.  Counting lower epic arms, with the one epic lower arm at
each one-middle mesh, gives

```text
C_e-h_e=E_1-2E_3-n_33+sum_(alpha(X)=3)p_X.                (7)
```

The local type list also gives

```text
E=sum_(alpha(X)=3)q_X-2E_3+n_00-n_33.                    (8)
```

Equations `(5)`, `(7)`, and `(8)` prove

```text
E=C_e-h_e-ell+n_00.                                      (9)
```

Adding `(6)` and `(9)` yields the exact terminal formula

```text
chi(A-mod)-rank(A)
 =C_m+C_e-h_m-h_e-2ell+n_00+n_33.                       (10)
```

Thus a universal proof that both incidence graphs are forests would leave
the exact bicoloured boundary-capacity target

```text
C_m+C_e+n_00+n_33 >= 2ell.                              (11)
```

This is an equivalent-strength reduction, not a proof of `(11)`.

## 3. Exact forest census

The durable verifier is

```text
experiments/magnitude-module-categories/
  verify_tau_orbit_branch_balance_diagnostics.py
```

with command

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

The conventions remain the QPA Python binding to the source-faithful Rust
port, right modules over `GF(2)`, left-to-right path composition, and uncapped
knitting.  The four corpus families are exactly those of Claim 45.

Across all 748 terminal states, the verifier finds

```text
monic incidence components       6,347
epic incidence components        6,326
components with nonzero cycle rank   0
largest component                   19 vertices.
```

Every recorded component profile is `(v,v-1,0)`.  The verifier asserts the
complete two component-size distributions, not only the absence of failures,
and checks `(6)` and `(9)` independently in every terminal state.  All earlier
tau-orbit, block, gap, endpoint, and phase-certificate failure lists remain
empty.

The Claim 49 radical-square-zero algebra is an independent stress case.  For
each colour its six component profiles are

```text
(1,0,0), (1,0,0), (1,0,0), (4,3,0), (4,3,0), (7,6,0).
```

Its verifier asserts both lists in

```text
data/magnitude-module-categories/rsz-phase-obstruction.json.
```

All acyclicity statements in this section are `verified-computationally`
only in the displayed finite scopes.

## 4. What the forests do and do not supply

The graph formulation isolates an admissible no-hook target.  A cycle would
be an alternating crown of finite fixed-charge strands joined at three-arm
meshes.  To prove universal acyclicity without coverings, one must still show
that such an uncoloured incidence cycle can be oriented or refined to a
pre-sectional crown to which Liu's degree descent or Brenner's
composition-length no-hook propagation applies.  The classical sources do
not state this conversion at the required interface.

Even universal acyclicity would not prove the terminal sign by itself.
Positivity is not componentwise.  In the bidirected-three-star example, the
seven-vertex monic tree centered at the `33` mesh contains three projective
boundary ends and has monic balance `-1`; two separate trees centered at the
`03` meshes have balance `+1` each.  Global compensation succeeds, but no
single-tree nonnegativity theorem can be true.

The active route therefore has two genuinely separate obligations:

1. exclude incidence crowns, proving `h_m=h_e=0`; and
2. pair boundary excess across the two colours so as to prove `(11)`.

The second obligation is the same global phenomenon seen in Claim 50's
reserve: a local loss can be paid by a different ancestry component.  The
incidence formulation makes the needed cross-component transport explicit,
but it does not yet construct it.

## 5. A two-fold arrow-orbit Hall target

There is a canonical sufficient formulation of the second obligation.  Let
the right resources be

```text
the components of G_m and G_e,
one additional token for every type 00 or type 33 mesh.                  (12)
```

By Claim 36 there are `ell` finite arrow-translation orbits.  Put two labelled
copies of each such orbit on the left.  Make an orbit adjacent to every mono
or epi incidence component containing one of its arrow occurrences, and to
the correction token of every type `00` or `33` mesh through which one of its
arrows passes as an upper or lower arm.

A left-saturating matching gives

```text
2ell <= C_m+C_e+n_00+n_33.                              (13)
```

Hence `(13)`, together with `h_m=h_e=0`, proves the terminal magnitude
inequality by `(10)`.  This is a proved conditional reduction and uses no
covering theory.

The durable verifier tests the matching as well.  In the 748-state scope it
has, summed state by state,

```text
left demands       8,056,
available resources 13,024,
matching failures       0.
```

Equivalently, all `4,028` finite arrow orbits have both labelled demands
matched.  In the bidirected-three-star example the graph has 12 demands, 14
resources, minimum left degree five, and matching size 12.  These are again
finite diagnostics, not a universal Hall theorem.

The benefit of `(12)` is that it names the missing cross-colour transport
without returning to one-arm normalization.  More precisely, an
inclusion-minimal deficient subset of the **labelled** demands has deficiency
one and no private resource.  It therefore contains an alternating cycle of
finite arrow-orbits and monochromatic resources.  When the incidence graphs
are forests, their unique paths lift this cycle to a coloured closed crown;
see
[`2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md`](2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md).
The precise remaining no-hook task is to turn such a crown, or an incidence
cycle from Section 4, into an oriented pre-sectional crown.  That conversion
is not yet proved.

## Canonical implications

- Add the Euler identities `(6)`, `(9)`, and `(10)` as Claim 53.
- Record the exact 12,673-component forest census as finite evidence, not a
  universal theorem.
- Keep cycle exclusion and bicoloured boundary capacity as separate proof
  obligations.
- Use the two-fold arrow-orbit matching as the exact target for the boundary
  obligation.
- Do not seek a componentwise sign theorem; Claim 49 already refutes it.
