# Tau-orbit branch-balance diagnostics

The verifier
[`verify_tau_orbit_branch_balance_diagnostics.py`](../../experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py)
tests a cover-free strengthening of the terminal mono--epi inequality.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

Conventions: the source-faithful QPA Rust port through its Python binding,
right modules over `GF(2)`, left-to-right path composition, and uncapped
Auslander--Reiten knitting.

For a three-arm mesh of type `(p,q)`, define

```text
m(p,q)=+1 for (0,1),(0,2),(0,3),
       =-1 for (2,3),(3,3),
       = 0 otherwise,

e(p,q)=+1 for (0,3),(1,3),(2,3),
       =-1 for (0,0),(0,1),
       = 0 otherwise.
```

On every set of three-arm meshes,

```text
sum(q-p-1)=sum m(p,q)+sum e(p,q).
```

The computation exhausted every terminal state in four corpus families:

- 131 positive-definite incidence algebras of connected unlabelled posets on
  five or six points;
- the earlier 75-algebra bound-path corpus;
- the 70 tested cyclic/monomial three-vertex `S5` algebras; and
- all 472 orientations of the hereditary Dynkin quivers
  `D4,...,D8,E6,E7,E8`.

The 748 terminal states contain 4,836 tau-orbits, including 49 cyclic orbits,
and 622 maximal consecutive blocks of three-arm meshes.  There were no
failures of any of the following tests:

- every tau-orbit has nonnegative total `m`- and `e`-balance;
- on a finite tau-orbit ordered from its injective end to its projective end,
  every prefix has nonnegative `m`-balance and every suffix has nonnegative
  `e`-balance;
- no tau-orbit contains two separated three-arm blocks;
- the same prefix and suffix inequalities hold within each maximal block;
- every nonempty block has strictly positive total surplus;
- for adjacent types `(p_i,q_i),(p_(i+1),q_(i+1))` in a block, the transport
  gap `d_i=q_i-p_(i+1)` is nonnegative;
- on every linearly cut block, every contiguous transport subword satisfies
  `d_a+...+d_b>=b-a`;
- a linearly cut block begins with `p_1<=1`, ends with `q_L>=2`, and has
  `q_L-p_1>=2`; and
- if `q_L-p_1=2`, then `d_1+...+d_(L-1)>=L-1`.

The 622 blocks have lengths between 2 and 14.  Their smallest combined
surplus is one.  In particular, within this exact finite scope, any terminal
state with a three-arm mesh has strictly positive magnitude surplus.

The same verifier also constructs two multiplicity-aware incidence
multigraphs.  Their arrow vertices are the monic, respectively epic,
irreducible-arrow occurrences.  Opposite occurrences are joined through a
two-arm mesh, while every selected occurrence at a three-arm mesh is joined
to one new incidence vertex.  Across all 748 terminal states, the monic graph
has 6,347 components and the epic graph has 6,326 components.  Every one of
these 12,673 components is a tree.  Component sizes range from one to 19
vertices.  This is exact finite evidence for acyclicity, not a universal
forest theorem.

If `C_m,C_e` are the two component counts, `h_m,h_e` their cycle ranks, and
`n_00,n_33` the numbers of all-epic and all-monic three-arm meshes, the
verifier also checks the universal Euler identities

```text
M=C_m-h_m-ell+n_33,
E=C_e-h_e-ell+n_00,
S=C_m+C_e-h_m-h_e-2ell+n_00+n_33.
```

The identities themselves follow by counting the vertices and edges after
the fixed-type strands of Claim 30 are glued at three-arm meshes.  They do
not depend on the finite census.  Thus, if acyclicity can be proved without
coverings, the remaining sign is exactly the global boundary-capacity
inequality

```text
C_m+C_e+n_00+n_33 >= 2ell.
```

This boundary inequality is still open.  It is not componentwise: the
bidirected-three-star stress example has a monic tree containing its `33`
mesh and three projective boundary ends, with monic balance `-1`; separate
`03` trees supply the global compensation.

The verifier also tests a sharp sufficient Hall graph for this boundary
inequality.  Its right resources are all monic and epic components plus one
token for every type `00` or `33` mesh.  Its left side has two labelled
demands for each finite arrow-translation orbit.  An orbit sees every colour
component containing one of its arrows and every monochromatic token met by
one of its arms.  Across the 748 states the graph has, statewise summed,
8,056 demands and 13,024 resources, and every demand is matched.  This is
finite evidence only; universal incidence-forest acyclicity and universal
two-fold Hall are both open.

Exactly six linearly cut blocks contain at least two zero gaps.  Three have
gap word `(0,3,0)` and three have `(0,2,2,0)`.  Their complete type words are

```text
(00,03,01,13)             (0,3,0)
(01,13,02,23)             (0,3,0)
(02,23,03,33)             (0,3,0)

(00,03,12,02,23)          (0,2,2,0)
(00,03,12,03,33)          (0,2,2,0)
(01,13,12,03,33)          (0,2,2,0).
```

Thus every intervening gap between consecutive zeros is at least two in
this scope.  In particular, once a zero is followed by a unit gap, no later
zero occurs in that block.  This stronger pattern is a diagnostic, not a
universal theorem.

For a linearly cut block the identity

```text
sum_(i=1)^L(q_i-p_i-1)
 =q_L-p_1-L+sum_(i=1)^(L-1)d_i
```

shows how the last three tests imply strict block surplus: the interval
inequality gives total gap at least `L-2`, except that endpoint difference
two invokes the stronger last test.  This is a reduction of the computational
certificate, not a proof of the universal inequalities.

The verifier also records a fixed binary potential on three consecutive
mesh types.  In the displayed scope, the linearly cut blocks contain 66
distinct three-mesh states and 87 distinct four-mesh shifts.  The potential
is one on the 25 states listed in
`2026-08-30-142051-three-mesh-phase-potential.md` and zero on every other
state.  There were no failures of

```text
d_i+d_(i+1) >= 1+phi_i,
d_(i+2)     >= 1+phi_(i+1)-phi_i.
```

Together with `d_i>=0`, these two local inequalities telescope to every
contiguous transport inequality above.  Thus the unbounded interval target
has a finite four-mesh local sufficient condition.  The computation does not
prove that condition for arbitrary algebras.  Moreover, the bidirected
three-star obstruction recorded separately shows that this particular fixed
potential is not universal, although its actual interval inequalities hold.

The computation also identifies the proof boundary.  Liu's cover-free
five-arrow length comparison correctly forbids an epi-to-mono translated-arm
reversal when both adjacent three-arm meshes have no projective/injective
middle summand.  That one-step rule is not sufficient: boundary-free
transitions `(2,3)->(2,3)` and `(2,3)->(3,3)` occur.  A proof must control a
whole branching block, not impose monotonicity on adjacent mesh types.

The complete machine-readable output is
`data/magnitude-module-categories/tau-orbit-branch-balance.json`.  This is
exact only in the stated finite scope; the universal branch-balance lemma and
the rejection equality lift remain open.
