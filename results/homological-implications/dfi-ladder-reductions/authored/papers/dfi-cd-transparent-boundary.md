# DFI mixed C/D fork as a transparent ordinary-strip boundary

Constructing author: `/root/paper_candidates`, 2026-09-27. This is a new recurrence construction from the supplied even-fork incidence data, not an audit of another agent's argument. The exact kernel-graph transfer is proved below. Its height consequence uses the separately completed ordinary-strip theorem at its constructing authors’ stated evidence level, without independent audit.

## Setup and retained source impulses

Use the incidence and translation supplied in `root/even-fork-elimination.md`. The terminal strip vertices are X,Y, identified with rows0,1 at column L. In a mixed CD fork, one arm has only C selected and the other has only D selected. All selected y-coordinates are zero in the proper-approximation recurrence.

Write c_t for C on the D-selected arm and d_t for D on the C-selected arm: these are the two free fork coordinates. Set c_{−1}=d_{−1}=0 and allow

c_0=a_0,  d_0=a_1,

where a=(0,0) for an original strip source and a is one of (1,0),(0,1) for a free fork source. The selected fork coordinates have initial value zero, since this is the recurrence for an unselected source.

The exact free-arm recurrences are

c_{t+1}=Y_t,  d_{t+1}=X_t  (t≥0).

In particular they have no negative residuals. If I_X(t),I_Y(t) denote the nonfork incoming terms at the terminal strip vertices, their residuals are

z_X(t)=I_X(t)+c_t−Y_{t−1}=I_X(t)+a_0·1_{t=0},
z_Y(t)=I_Y(t)+d_t−X_{t−1}=I_Y(t)+a_1·1_{t=0}.

Apply the terminal selection masks only after forming these residuals. Both residuals are nonnegative. Consequently no terminal strip vertex or free fork vertex occurs as an unselected proper-kernel term. Negative residuals on the two selected fork vertices can still occur; they are already-selected kernel summands and are irrelevant to the graph of further proper approximations.

## Ordinary-strip convention

Let u_{j,s}(t) be the ladder coordinate at column j and row s∈Z/2. The supplied interior convention

θ(j,s)=(j−1,s)+(j+1,s+1),  τ(j,s)=(j,s+1)

means that the residual at (j,s) is

z_{j,s}(t)=u_{j−1,s−1}(t)+u_{j+1,s}(t)−u_{j,s−1}(t−1).

A selected coordinate has next value zero; an unselected coordinate has next value [z]_+. Negative parts are the kernel multiplicities. All coordinates at negative times are zero.

## Exact transparent-tail construction

Remove the two selected fork vertices and replace the two free fork vertices by the two rows at column L+1. Append ordinary strip columns L+2,L+3,… with no selected vertices. Preserve all original strip selections. At time0 put a_s at (L+1,s), and set every farther appended coordinate to zero.

Write u_{L,0}=X and u_{L,1}=Y. For every d≥1 define the appended coordinates by

u_{L+d,s}(t)
 = u_{L,s−d}(t−d) + a_{s−d+1}·1_{t=d−1},

where row indices are modulo2. The first term is the outgoing terminal response; the second term is the outgoing ray of the initial fork impulse. For d=1 this gives exactly

u_{L+1,0}(t)=c_t,  u_{L+1,1}(t)=d_t.

The identity

u_{L+d+1,s}(t)=u_{L+d,s−1}(t−1)

holds for every d≥1,t≥0, including the initial impulse terms. Hence the ordinary residual at each added coordinate is simply

z_{L+d,s}(t)=u_{L+d−1,s−1}(t)≥0.

Its positive part equals the asserted formula for u_{L+d,s}(t+1). Thus every appended coordinate satisfies the ordinary recurrence exactly and produces no negative kernel term.

At the original terminal column,

u_{L+1,s}(t)−u_{L,s−1}(t−1)=a_s·1_{t=0},

so the ordinary residual is I_s(t)+a_s·1_{t=0}, exactly the original CD residual. The original terminal selection masks and all more interior recurrences therefore agree. Induction on t proves the entire comparison for each original unselected source, including both free fork sources.

No linearity assumption about the clipped interior recurrence is used. The nonnegative formula constructs the added coordinates for whatever terminal sequences the original interior produces.

## Consequence for proper kernels

For every unselected original source, the unselected proper-kernel multiset is unchanged by this unfolding:

- all original interior residuals agree;
- terminal residuals are nonnegative on both sides;
- the free fork and every added-column residual are nonnegative;
- the only omitted negative residuals are on selected fork vertices.

The comparison retains kernel multiplicities and source impulses. In particular it gives an exact transfer of the directed graph whose arrows connect an unselected source to its unselected proper-kernel summands. The two free fork sources become the two first-tail sources, not deleted vertices.

The added infinite ordinary ladder need not terminate: an outgoing positive ray may travel arbitrarily far. This is harmless for the recurrence comparison, but the height theorem applied afterward must concern the stabilized frontier/join kernel graph and must allow frontiers missing an axis intercept. A theorem only about finite closed staircases cannot be invoked without that extension.

## Relation to ordinary-frontier height arguments

For an ordinary-strip source v=(k,s), write two adjacent selected frontier corners as (a_1,b_1),(a_2,b_2), with a_1<a_2 and b_1>b_2. Their projected selected columns are

l_1=k−a_1+b_1,  l_2=k−a_2+b_2.

Their join projects to j=k−a_2+b_1, and

l_2<j<l_1.

Thus every ordinary kernel image lies strictly between two selected columns, whether or not the staircase complement is finite. In particular an empty right tail receives no proper-kernel images.

Moreover, if every selected column is ≤L and the source column k>L, all minimal frontier lifts have b=0 or1. Translating k farther right adds the same constant to every a-coordinate and changes neither domination nor the projected joins. Thus all far-right sources in a fixed row have the same proper-kernel multiset as the first-tail source in that row. They are source clones with no incoming arrows. Adjoining all such clones does not create a cycle and does not change the maximum height, provided the original finite source graph includes both free fork sources.

This last paragraph uses an ordinary-strip realization on the other side as well. Any separate left-boundary unfolding must preserve its selected set and recurrence; this note does not supply or audit that unfolding.

The homological constructing author subsequently supplied the completed ordinary-strip theorem in `homological/acyclic-strip-reduction.md`, Section6 (reported SHA256 `f899a4c0b9a4114d4a4a11e5734b2937c2cdb8c61827a5d9d4580e65a5267cec`): for any selected subset of the bi-infinite two-row strip, if the adjacent-frontier-join graph is acyclic, every image vertex has height≤2 and every vertex has height≤3. Missing axes and empty tails are allowed. The open-axis unit-square ingredient was supplied by its own constructing author. This note uses that reported completed argument without a second proof check.

Consequently the mixed CD right boundary inherits the same bounds whenever the remaining boundary has a compatible ordinary-strip realization: every original kernel image has height≤2, and every original unselected source, including either free fork source, has height≤3. The source-clone observation above preserves acyclicity on adjoining the empty right tail. This settles the right CD boundary transfer at the level needed for that combination, but it does not settle unrelated boundary cases or the full DFI conjecture by itself.

## Scope and artifacts

This is a symbolic recurrence proof. No computational certificate is needed or claimed. No experiment/data output, canonical edit, manuscript edit, or independent proof audit was performed.
