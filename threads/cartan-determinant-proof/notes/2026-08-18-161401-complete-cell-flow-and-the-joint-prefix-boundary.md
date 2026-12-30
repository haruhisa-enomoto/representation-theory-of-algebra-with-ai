# Complete cell flow forces root relation capacity and delayed return paths

Date: 2026-08-18T16:14:01+09:00

Agent: codex; proofs and full-flow shell by internal agent `d4_cellflow`,
the first-opposite-cell Hall subset independently found by internal agent
`counterexample_compiler`, and the shell independently audited by
`counterexample_compiler`, `sign_termination`, and lead codex

## Status

The root relation-capacity inequality, the first-opposite-cell refinement,
the all-run weighted-ballot inequalities, and the relation-length return-path
theorem below are proved/agent.  They use the complete unshifted right and
opposite resolutions, including exactness in degrees zero through two and
every higher twisted differential component.  They do not close the
determinant-negative `D=4` branch.  In that branch they give a new all-field
diagonal lower bound and an exact delayed-cell-flow obstruction; the nonzero
delayed quotient itself is supplied over `C` by Claim 46.  A single exact
dimension/support shell is verified-computationally to pass every current
scalar gate and all four complete Claim-42 potential matchings, proving that
the remaining issue is compatibility of the common maps and optimized cuts,
not support capacity alone.

Use the Betti convention of Claims 40 and 46:

```text
B_q(y,x)=dim e_y E^q e_x,
sum_q (-1)^q B_q=C^(-1).
```

If one instead stores the Euler matrix as `C^(-T)`, transpose every displayed
matrix simultaneously.

## 1. A root relation-capacity theorem

Let

```text
P_i=direct_sum_p x_p e_(t(p))E -> S_i
```

be a complete minimal unshifted right resolution, in a strict cell order,
with root cell `p=0` of type `i`.  Claim 39 gives

```text
# {p:t(p)=l}=C_(i,l).
```

After evaluation at the terminal idempotent `e_j`, put

```text
V^q=direct_sum_p e_(t(p))E^q e_j.
```

The degree-zero differential is the direct twisting matrix.  Hence

```text
rank(d_0)=dim V^0-delta_(ij)=(C-I)_(i,j).              (1)
```

Every vector in the root summand `e_iE^2e_j <= V^2` is a cycle: a twisted
differential component strictly lowers the cell coordinate, and the root has
no earlier cell.  Exactness in degree two therefore makes the root projection

```text
pr_0 d_1:V^1 -> e_iE^2e_j                              (2)
```

surjective.  On the other hand, `im d_0<=ker d_1`.  Thus (2) factors through
a quotient of dimension at most

```text
dim V^1-rank(d_0)=(CB_1-C+I)_(i,j).
```

Consequently, entrywise,

```text
C-I+B_2 <= C B_1.                                      (R)
```

Applying the same argument to the opposite resolutions and transposing back
gives

```text
C-I+B_2 <= B_1 C.                                      (L)
```

No basis matching is needed for this proof.  It is the degree-two root
version of the full cell flow and is valid over every field.  More generally,
if `r_(q-1)` is the rank of the evaluated differential into degree `q`, the
same root argument gives

```text
B_q <= sum_(h=0)^(q-1) (-1)^(q-1-h) C B_h + (-1)^q I,
```

and its opposite analogue.  The case `q=2` is the first relation-sensitive
one.

### First-opposite-cell refinement

Assume rank two and `B_1(i,i)=B_1(j,j)=0`, with `i!=j`.  In the right cell
word for `P_i`, let `f` be the first type-`j` cell.  In the even side of the
Claim-42 matching graph take:

1. every degree-zero type-`j` unit coordinate (`C_(i,j)` coordinates);
2. the root's `e_iE^2e_j` block (`B_2(i,j)` coordinates); and
3. the first type-`j` cell's `e_jE^2e_j` block
   (`B_2(j,j)` coordinates).

The degree-zero nodes and incoming boundaries of the two degree-two blocks
can meet only degree-one terminal-`j` blocks on type-`i` cells.  The first
type-`j` degree-two block can map out only to degree-three blocks on earlier
cells, and firstness makes every earlier cell type `i`.  Higher twisted terms
do not change these endpoint or strict-order facts.  Hall's inequality gives

```text
C_(i,j)+B_2(i,j)+B_2(j,j)
 <= C_(i,i)(B_1(i,j)+B_3(i,j)).                        (H_R)
```

The opposite resolution gives

```text
C_(i,j)+B_2(i,j)+B_2(i,i)
 <= C_(j,j)(B_1(i,j)+B_3(i,j)).                        (H_L)
```

These are genuinely stronger than `(R)`--`(L)` in many dimension shells.

### All-run weighted-ballot inequalities

The first-opposite-cell subset is only the first member of a complete
run-indexed family.  Put the negative `D=4` terminal diamond in the standard
order

```text
C=[[a,b],[c,d]],                   ad-bc=-1,
B_1=[[0,p],[q,0]],
B_2=[[u,t],[z,v]],
B_3=[[x,h],[0,y]],                 B_4=[[0,m],[0,0]].
```

Euler then gives

```text
z=c+q,                    x=u+d+1,                    y=v+a+1.
```

Consider either complete right cell word and evaluate at terminal vertex
`0`, the column on which `B_4` vanishes.  Let `N_0,N_1` be its total numbers
of type-`0`, type-`1` cells.  For a type-`0` run of length `beta` not
containing the distinguished root, let `A` be the number of type-`1` cells
strictly before the run and `B` the number of type-`0` cells strictly before
it.  Hall's inequality gives

```text
z A+u beta-(d+1)B <= z N_1-(d+1)N_0.                 (BR)
```

Indeed, take every surviving type-`0` degree-zero unit together with every
degree-two block in the prefix ending at that run.  Its neighbors lie among
all `N_1` degree-one blocks, of capacity `q N_1`, and the `B` earlier
type-`0` degree-three blocks, of capacity `xB`.  Thus

```text
N_0-delta_(root,0)+zA+u(B+beta) <= qN_1+xB.
```

Using `x-u=d+1`, `ad-bc=-1`, and respectively

```text
(N_0,N_1)=(a,b) or (c,d),
```

turns the right side into the endpoint in `(BR)`.  Explicitly the two
endpoint heights are

```text
Phi_R0=zb-(d+1)a=qb-a+1,
Phi_R1=zd-(d+1)c=qd-c.
```

Equivalently, scan the word with step weight `+z` on a type-`1` cell and
`-(d+1)` on a type-`0` cell.  Immediately before every nonroot type-`0` run,
the current height plus `u` times the run length cannot exceed the final
height.  In suffix form, if `R_0,R_1` count the cells remaining from that
run onward,

```text
z R_1-(d+1)R_0 >= u beta.                             (BR')
```

Apply the same argument to the opposite resolutions and evaluate at
terminal vertex `1`, the zero column of `B_4^T`.  For a nonroot type-`1`
run of length `beta`, let `A` count preceding type-`0` cells and `B` count
preceding type-`1` cells.  Then

```text
z A+v beta-(a+1)B <= z N_0-(a+1)N_1.                 (BL)
```

The two opposite words have counts `(N_0,N_1)=(a,c)` and `(b,d)`, and their
endpoint heights are

```text
Phi_L0=za-(a+1)c=qa-c,
Phi_L1=zb-(a+1)d=qb-d+1.
```

Thus all four complete words are weighted rational-Dyck paths with the two
Farey-adjacent Cartan rows or columns as endpoints.  The central two H2
inequalities are the first-run instances of `(BR)` and `(BL)`; later runs
give genuinely new constraints.

For example, in the right word rooted at `1`, write

```text
1^(alpha_0) 0^(beta_1) 1^(alpha_1) ...
```

and put `A_(k-1)=sum_(r<k)alpha_r` and
`B_(k-1)=sum_(r<k)beta_r`.  Every run satisfies

```text
(c+q)A_(k-1)+u beta_k-(d+1)B_(k-1) <= qd-c.          (BR1)
```

This is an exact, cap-free consequence of the complete resolution, valid
over every field.  It retains the cell subsequence rather than only the
total dimensions.

There is also a top-sensitive terminal-run refinement.  In a right word let
`r>=1` be the length of its final type-`1` run.  At terminal vertex `1`, the
`r` diagonal degree-three blocks have total capacity `ry`.  No block in that
same-type final run has a later degree-two neighbor: same-type reachability
requires an intervening type-`0` cell.  Their only neighbors are the earlier
type-`0` degree-four blocks.  Applying this to the two right roots gives

```text
r_0 y<=ma,                    r_1 y<=mc.                (TR)
```

If a final run has length one, its penultimate cell has type `0`.  At terminal
vertex `0`, that cell's diagonal degree-three block can then meet only the
last cell's degree-two block, so `x<=z`.  Hence the two right words imply the
order-independent disjunction

```text
x<=z  or  2y<=m min(a,c).                              (TR')
```

Transposing gives final type-`0` runs in the two opposite words and

```text
y<=z  or  2x<=m min(c,d).                              (TL')
```

The singleton cases of `(TR)` give `y<=ma,y<=mc`; opposition gives
`x<=mc,x<=md`.  These counts are exact: the right resolutions have type-`0`
cell counts `C_(0,0)=a,C_(1,0)=c`, while the opposite resolutions have
type-`1` counts `(C^T)_(0,1)=c,(C^T)_(1,1)=d`.

## 2. Exact `D=4` numerical consequences

Put the negative terminal diamond in the standard order

```text
C=[[a,b],[c,d]],                 ad-bc=-1,
B_1=[[0,p],[q,0]],
B_3=[[x,h],[0,y]],               B_4=[[0,m],[0,0]].     (3)
```

The Euler equation gives

```text
B_2=[[u,t],[z,v]],
u=x-d-1,                         v=y-a-1,
t=b+p+h-m,                       z=c+q.                 (4)
```

The `(1,0)` entries of `(R)` and `(L)` imply

```text
2c+q <= dq,                      2c+q <= aq,
2c+q <= q min(a,d).                                      (5)
```

Claim 10 gives `J^4!=0`.  In a loopless two-vertex algebra, a nonzero
length-four radical product has nonzero length-three prefix and suffix in
the two opposite off-diagonal corners.  Therefore both off-diagonal Cartan
corners strictly exceed their arrow layers; in particular

```text
q<c.                                                      (6)
```

Equations (5)--(6) prove the all-field necessary bound

```text
min(a,d)>=4,                                              (7)
q>=ceil(2c/(min(a,d)-1)).                                (8)
```

Thus every rank-two `D=4` negative target has both diagonal Cartan entries
at least four.  This is a theorem, not a bounded census.

The first-cell inequalities sharpen (5) to

```text
2c+q+u <= dq,                    2c+q+v <= aq.           (9)
```

Combining (9) with the quadratic relation-capacity inequality gives the
Diophantine gate

```text
max(0,pq-a+1) <= u <= q(d-1)-2c,
max(0,pq-d+1) <= v <= q(a-1)-2c.                       (10)
```

In the other off-diagonal corner the exact inequalities are

```text
b+t <= p min(a,d),
b+t+v <= a(p+h),                 b+t+u <= d(p+h).       (11)
```

The global top matching gives the crude word-independent bounds

```text
mc <= h(c-1)+y(d-1),
mc <= h(c-1)+x(a-1).                                    (12)
```

Here a same-top-type degree-three source can contribute only after another
cell of the opposite type, so at most `c-1` such source blocks are available;
the root zero-top-type cell cannot contribute, leaving `d-1` or `a-1` on the
two module sides.  Individual cell words satisfy sharper prefix inequalities.

The system (4), (8), and (9)--(12) has integer dimension shells with
`min(a,d)=4`; hence this package does not prove a stronger universal
diagonal bound or a contradiction.

## 3. A strict negative shell passes every scalar and potential-flow gate

The all-run inequalities are not a cap-free contradiction.  The following
exact shell passes the complete Claim-42 matching test in all four right and
opposite resolutions:

```text
C =[[15,14],[14,13]],                 det C=-1,
B_0=[[1,0],[0,1]],
B_1=[[0,3],[3,0]],
B_2=[[4,3],[17,5]],
B_3=[[18,0],[0,21]],
B_4=[[0,14],[0,0]].                                  (21)
```

Its alternating sum is

```text
I-B_1+B_2-B_3+B_4=[[-13,14],[14,-15]]=C^(-1).
```

Both arrows are strict (`3<14`).  The exact verifier checks both terminating
simple-syzygy recurrences and Betti bounds, necklace equality
`tr B_2=9=3*3`, every one-sided and mixed Claim-40 tau interval, quadratic
relation capacity, both terminal products, H1, H2, and all four top Hall
inequalities.  Taking

```text
Q_0=[[0,0],[2,0]]
```

also passes the Claim-46 dimension sandwich: `Q_0<=B_2` and the top entry of
`B_1Q_0B_1` is `18>=14`.

In binary cell-type notation, exact feasible words are

```text
right root 0:     01000101011000001001011011111
right root 1:     100100010101010001110011011
opposite root 0:  01101010101101001010111000100
opposite root 1:  101010101010101010101010100
```

They have respectively the required cell multiplicities `(15,14)`,
`(14,13)`, `(15,14)`, `(14,13)`, correct roots, and correct zero-top final
types.  The two evaluated matching totals are

```text
right 0:       312/312, 339/339,
right 1:       291/291, 315/315,
opposite 0:    312/312, 339/339,
opposite 1:    291/291, 315/315.
```

Thus even the complete potential support of both unshifted resolutions,
together with all currently imposed scalar ranks, does not orient the
determinant.  This is verified-computationally for the single exact shell
`(21)`; it is a dimension/support countermodel, not an `A_infinity` algebra or
ordinary algebra.

The words also have ample *capacity-only* delayed return support.  For the
central corner use the right-root-`1` and opposite-root-`0` words.  Their
maximum *possible alternating-chain* lengths in the Claim-42 support graph
are `16` and `20`.  At every even threshold through `16` each has at least
two possible return cells, hence degree-one source capacity at least
`2*3=6>dim Q_0=2`.  This passes (16)'s coarse potential path count for
`n_0=3`, for example.  It does **not** pass the exact quotient theorem by
itself: a possible alternating chain is not an actual nonzero `Delta`-chain,
and the shell specifies neither `n_0`, `R_0`, the higher products, the actual
delayed maps, nor `dim(W intersect U)`.  Those data cannot be inferred from a
potential matching.

## 4. The delayed quotient can enter a root only along long return paths

Let

```text
n_0=min{n>=2:m_n((E^1)^tensor n)!=0},
R_0=im m_(n_0),                   Q_0=E^2/R_0.
```

Write the strict twisting matrix of `P_i` as `Delta`.  The component of the
degree-one differential from cell `p` to cell `r` is a sum over descending
cell chains of length `ell`:

```text
m_(ell+1)(Delta,...,Delta,z),       z in E^1.            (13)
```

If `ell+1<n_0`, (13) is zero by minimality of `n_0`.  If
`ell+1=n_0`, its value lies in `R_0`.  Therefore the composite of `d_1` with
the quotient `E^2->Q_0` has the exact support restriction

```text
cell p can feed a Q_0 coordinate at cell r
only along a Delta-path p -> ... -> r of length ell>=n_0. (14)
```

Apply the root-cycle proof of Section 1 after projecting the root summand to
`e_iQ_0e_j`.  It proves more than a dimension inequality: the map

```text
direct_sum_(p in N_i^(>=n_0)) e_(t(p))E^1e_j
  -> e_iQ_0e_j                                               (15)
```

is surjective, where `N_i^(>=n_0)` consists of cells which admit a descending
twisting path of length at least `n_0` to the root.  In particular,

```text
dim e_iQ_0e_j
 <= sum_(p in N_i^(>=n_0)) B_1(t(p),j).                  (16)
```

There is an exact unit/higher coupling hidden in (16).  Let `W` be the
degree-one source subspace displayed in (15), and let

```text
U=im(d_0)<=V^1.
```

Because `d_1d_0=0`, the root delayed map kills `U`; because of (14), it
kills every coordinate outside `W`.  Hence it induces a surjection

```text
W/(W intersect U) ->> e_iQ_0e_j,                       (16a)
dim e_iQ_0e_j <= dim W-dim(W intersect U).              (16b)
```

This is the precise joint use of the unit equation and the higher
relation-length flow.  Forgetting the location of `U` recovers (16);
forgetting the long-path restriction and taking `W=V^1` recovers the
root inequality with `B_2` replaced by `Q_0`.

The opposite full resolution gives the left analogue.  This is the desired
direct coupling between the relation-length filtration and the complete
unit/higher cell flow; (14) includes every higher operation, rather than
replacing it by binary reachability.

### Rank-two central return

For the central corner `e_1Q_0e_0` in (3), every source in (15) has type
`1`, and every path back to the type-`1` root has even length.  Put

```text
ell_0=the least even integer >=n_0.
```

Every delayed central class is hit, on both module sides, by degree-one
cochains supported on same-type return cells with return length at least
`ell_0`.  If `nu_R,nu_L` count such return cells in the chosen complete
right and left resolutions, then

```text
dim e_1Q_0e_0 <= q nu_R <= q(d-1),
dim e_1Q_0e_0 <= q nu_L <= q(a-1).                     (17)
```

A single contributing path has `ell_0/2+1` type-`1` cells and `ell_0/2`
type-`0` cells.  Strictness makes them distinct, so

```text
min(a,d)>=ell_0/2+1,               c>=ell_0/2.          (18)
```

If `n_0` is even, `R_0` is diagonal by arrow parity and the whole central
corner survives in `Q_0`.  Equations (4) and (17) then read

```text
c+q <= q(min(a,d)-1).                                  (19)
```

When `n_0` is odd, Claim 46 still gives
`e_1Q_0e_0!=0` over `C`, so (18) remains nonvacuous, but its dimension is not
determined by the Euler table.

## 5. Exact remaining invariant

The return theorem does not by itself produce a terminal array in

```text
ker rho_2 intersect ker lambda_2.
```

The reason is now precise.  Each complete one-sided resolution already
surjects onto the root delayed quotient by its own long-return map (15).
After a maximal terminal cut, those return paths may lie entirely in the
removed prefix.  The two-sided tensor resolution therefore need not use a
genuinely mixed boundary to kill the delayed root coordinate.

What remains is a **joint optimal-prefix/cut-crossing theorem**, not
cut-crossing alone.  In a general algebra we do not yet know that any maximal
one-sided top prefix is top-exact.  Claim 45 proves this for the canonical
normal-path resolutions of monomial algebras, but its flag example shows that
arbitrary prefixes need not be good.

A sufficient general `D=4` theorem would select, in the same right/left cell
models, maximal terminal cells `x,z` such that both of the following hold:

1. at least one associated maximal prefix is one-sided top-exact; hence the
   selected map `(rho_2,lambda_2)` is injective by Claim 46;
2. a nonzero class in the delayed corner `e_1Q_0e_0` has compatible right and
   left long-return lifts whose projections survive both selected prefix
   quotients, thereby furnishing a nonzero array in
   `ker rho_2 intersect ker lambda_2`.

Those conclusions contradict each other.  The quantifiers matter: proving a
good prefix for one terminal choice and cut crossing for another does not
close the branch.

Neither `(R)`--`(L)`, the all-run ballot inequalities, nor the long-return
support theorem controls this joint selection.  They control the two
one-sided root projections, cell orders, and capacities.  Thus the missing
invariant is the relative position, in the bivariate prefix persistence
system, of the two surjective long-return maps (15), together with existence
of a top-exact maximal prefix at the same cut; it is not another unfiltered
Betti inequality.

## Verification notes

- The root and first-cell subsets were checked directly against the exact
  Claim-42 max-flow graph.
- The all-run inequalities were checked against every run in the four words
  of `(21)`.
- `experiments/cartan-determinant-proof/verify-d4-full-cellflow-survivor.py`
  is the exact certificate for (21).  It is self-contained and checks every
  listed scalar inequality, the Claim-40 intervals, the four cell words, and
  all eight terminal max flows.  Reproduction:

  ```text
  UV_CACHE_DIR=/tmp/cartan-d4-uv-cache uv run python \
    experiments/cartan-determinant-proof/verify-d4-full-cellflow-survivor.py
  ```

  The completed run used Python `3.12.11` and `uv 0.11.28`.  Two
  independent max-flow implementations reproduced all eight saturations.
- The root, all-run, terminal-run, and delayed-support statements have
  independent proofs.  The shell `(21)` has only the stated
  verified-computationally dimension/support status.

## Canonical implications

- Add the complete cell-flow and delayed-return theorem to the proof catalog.
- Record (21) as a verified dimension/support countermodel to every current
  scalar and potential-matching orientation argument.
- The live proof target is the relative position of the two actual delayed
  maps in bivariate prefix persistence, with the same terminal pair also
  giving a top-exact prefix.  Further unfiltered Betti or Hall inequalities
  do not address this missing compatibility.
