# CN/DN even-fork boundaries with a selected terminal coordinate

Constructing author: `/root/paper_candidates`, 2026-09-27. This is a disjoint original construction for the terminal-masked CN/DN cases, not an audit of the both-terminal-free argument. The exact ordinary-strip transfer and exceptional-source treatment are proved here. The ordinary-strip height theorem is used at its constructing authors' stated evidence level, without independent recheck.

## CN notation and authoritative equations

The first arm has C₁ selected and D₁ free. The second arm has C₂,D₂ both free. Put

x_t=X_t, y_t=Y_t, v_t=(D₁)_t, c_t=(C₂)_t, d_t=(D₂)_t.

All negative-time coordinates are zero, and the selected C₁ coordinate is zero. For an unselected source its possible fork initial impulses v₀,c₀,d₀ are retained. The recurrence from the supplied θ/τ data is

v_{t+1}=x_t,
c_{t+1}=[y_t−d_{t−1}]_+,
d_{t+1}=[x_t−c_{t−1}]_+.

Write a_t,b_t for the nonfork incoming terms at X,Y. The terminal residuals are

z_X(t)=a_t+c_t−y_{t−1},
z_Y(t)=b_t+d_t+v_t−x_{t−1}.

Only after forming them are the selection masks applied. The free D₁ residual is x_t≥0, so D₁ never occurs as an unselected proper-kernel term. The selected C₁ residual can have a negative part, but such a kernel summand is already selected and does not enter the directed graph of further proper approximations.

Assume at least one of X,Y is selected. The case with both free is outside this note.

## The ordinary-strip core

Delete the C₁,D₁ arm. Retain C₂,D₂ as rows0,1 in one extra ordinary column L+1 beyond the original terminal column L. Put both coordinates of column L+2 in the selected set; all farther coordinates may also be selected. Preserve every original strip selection.

The row convention is θ(j,s)=(j−1,s)+(j+1,s+1), τ(j,s)=(j,s+1). Thus the extra-column residuals are exactly

z_{C₂}(t)=y_t−d_{t−1},
z_{D₂}(t)=x_t−c_{t−1},

because the new outer selected column has zero y-coordinates. At the old terminal column the ordinary residuals are

z'_X(t)=a_t+c_t−y_{t−1},
z'_Y(t)=b_t+d_t−x_{t−1}.

The only difference from the original CN system is the summand v_t in z_Y.

## All sources other than D₁

For these sources v₀=0. There are two possibilities.

1. **Y is selected.** Its y-coordinate is zero in both systems regardless of the extra v_t. The residual discrepancy affects only a selected vertex and hence cannot alter the unselected-kernel multiset. Every other unselected residual agrees, and the removed free D₁ has no negative residual.

2. **Y is free.** By the standing terminal-mask assumption, X is selected. Since the source is unselected, x₀=0 and x_t=0 for all t. Therefore v_t=0 for every t, and the two systems agree exactly on their common coordinates.

Induction proves equality of every unselected proper-kernel multiset for all these sources. In particular, neither source C₂ nor source D₂ has been dropped or modified: their initial delta is simply the ordinary source at the corresponding extra-column vertex.

## The removed D₁ source

Now v₀=1 and all core coordinates initially vanish.

- If Y is selected, the source feeds only selected Y. All core coordinates stay zero. At the next stage there may be a negative residual at selected C₁, but there is no unselected kernel summand. Thus this source has relative height1.
- If Y is free, X is selected. At time1 the core vector is exactly the unit vector at Y, and its previous core vector is zero. Since x_t=0, one has v_t=0 for every t≥1. From that point the core recurrence is exactly the ordinary-core recurrence with source Y, delayed by one time step. No additional unselected negative part occurred at time0. Therefore

K_CN(D₁)=K_ordinary(Y)

as multisets of unselected kernel summands. D₁ is a source clone of the existing unselected terminal Y. Since D₁ itself never occurs in an unselected kernel, adding this clone cannot create a cycle. Its height equals the height of Y; the one-step ladder-time delay does not add a step to the relative-kernel height.

This distinction between ladder time and approximation height is essential. The source does not acquire an extra proper-resolution layer merely because the first nonzero core coordinate occurs at time1.

## Exact graph and height consequence

The original CN unselected-kernel graph is the ordinary-core graph with one additional no-incoming vertex D₁. That vertex is either a height1 source with no outgoing arrows or a source clone of terminal Y. Consequently global acyclicity and the maximum finite height are preserved, apart from the harmless possible isolated height1 vertex.

The outer fully selected column introduces no unselected vertex. If one uses the bi-infinite ordinary-strip formalism, select every column at or beyond L+2; this leaves all core recurrences unchanged. A compatible ordinary-strip realization of the remaining left boundary is still required and is not supplied or audited here.

The separately completed statement in `homological/acyclic-strip-reduction.md`, Section6, supplied by its constructing author, is: for any selected subset of the bi-infinite ordinary two-row strip with acyclic frontier/join graph, every image vertex has height≤2 and every vertex has height≤3. This note uses that statement without rechecking its proof. It follows that the terminal-masked CN case has the same bounds after combination with a compatible left-boundary realization. The added D₁ vertex is never an image; its source-clone description preserves the source bound3.

If both X and Y are selected, the free C₂,D₂ vertices already give a two-cycle. Indeed the C₂ source produces a negative residual of multiplicity1 at D₂ at time1, and the D₂ source produces one at C₂ at time1. Thus this subcase cannot satisfy the acyclicity hypothesis. This observation follows directly from the displayed arm recurrence and does not invoke a finite census.

## DN dual

Exchange the rows X↔Y and C↔D. For DN the first arm has D₁ selected and C₁ free. Delete that arm, retain the N arm as the extra ordinary column, and cap it by a fully selected column. The removed free C₁ source has no unselected kernel if X is selected; if X is free and Y selected, it is a no-incoming clone of terminal X, with a one-step ladder-time delay. The same graph and height conclusions follow.

## Evidence and scope

The recurrence proof retains all initial free-fork impulses. It handles precisely CN/DN with at least one selected terminal coordinate; it does not inspect or replace the separately owned both-terminal-free proof. No experiment, finite computation, certificate, data output, canonical edit, or manuscript edit was made.
