Date: 2026-07-12 08:10 JST
Agent: codex
Type: proof

# Exact maximal-string boundary transfer and the turn-gauge obstruction

## Outcome

There is an exact maximal-string descent theorem for every
representation-finite string algebra (hence for every algebra in the gentle
campaign).  The local factor attached to a maximal string is defined using
ambient `Fac`, so it retains occurrence identifications, self-overlaps, and
generation by direct sums.  Global quotient-closed sets are precisely
compatible tuples of these local closed sets.  Consequently every partition
of the maximal strings gives an exact full-overlap-state contraction.

The corresponding conditional Horn deletion--contraction recurrence is
stable only after retaining two decorations:

1. forbidden stem covers in the deletion channel;
2. forced boundary members in the contraction channel.

The mandatory tests are exact.  On hereditary `A3`, `1->2<-3`, deletion of
the long string forbids the pair of arm modules, while contraction forces the
two endpoint simples.  On the 13-string crossing algebra, four such
five-boundary-variable kernels contract to the known non-palindromic profile.

A natural fixed-gauge shortcut is rigorously impossible.  With the six
quotient-closed states of an oriented `A2` as interface, the sink-turn `A3`
matrix has determinant `q^2` and generic rank 6, while the opposite/read-back
source-turn matrix has rank 3.  Thus no invertible zeta, Möbius, or other
two-sided gauge (even after invertible diagonal boundary weights) can
intertwine the scalar local matrices.  The deletion/contraction channels must
remain separate, or the state must be enlarged.

This is a transfer theorem and a precise obstruction, not Gentle OP: the
remaining equality of the total Q and opposite contractions is still
target-strength.

## 1. Maximal-string local systems

Let `A` be a representation-finite string algebra and let `M(A)` be its finite
set of **maximal string occurrences**, modulo inversion.  An occurrence is
retained here: a maximal string may revisit a quiver vertex or contain two
positions yielding isomorphic substring modules.

For `t in M(A)`, put

```text
E_t = {isomorphism classes M(u) : u occurs as a contiguous substring of t}.
```

Every indecomposable string module belongs to at least one `E_t`: extend a
representative string at both ends until it is maximal.  This terminates
because representation-finiteness gives a bound on string length.

Define the exact local closure system

```text
Q_t = {C subset E_t :
       Y in E_t and Y in Fac_A(add C) imply Y in C}.
```

The ambient subscript is load-bearing.  `Q_t` is not automatically the
quotient-closed system of an abstract hereditary line.  For a clean maximal
string it is that system, but a self-overlap (for example, a lollipop string)
can identify interval occurrences and create additional graph maps.  Those
data remain in `Q_t`.

### Theorem 1 (maximal-string descent)

Restriction is a rank-preserving bijection

```text
L_Q(A)  ->  {(C_t)_t : C_t in Q_t and
             C_t intersect E_t intersect E_u
             = C_u intersect E_t intersect E_u for all t,u}.       (1.1)
```

Equivalently, `L_Q(A)` is the inverse limit of the exact local systems `Q_t`
over all their overlaps.  No acyclicity or tree condition on the overlap
diagram is required.

### Proof

If `C` is globally quotient closed, every restriction `C intersect E_t` is in
`Q_t`, and restrictions plainly agree on overlaps.

Conversely, let `(C_t)` be a compatible tuple and put `C=union_t C_t`.  Take
an epimorphism

```text
f : direct_sum_i X_i -> Y,       X_i in C, Y indecomposable.        (1.2)
```

Expand every component `X_i -> Y` in the standard graph-map basis for string
modules.  If `g_ij` are all graph maps which occur, then

```text
Y = sum_(i,j) image(g_ij),                                      (1.3)
```

because the image of each original component is contained in the sum of the
images of its graph-map summands, while (1.2) is onto.  The nonzero image of a
graph map is an indecomposable substring module `U_ij` and a quotient of
`X_i`.

Choose a maximal extension `t_i` of the particular string occurrence
representing `X_i`.  The factor substring defining `U_ij` occurs inside
`t_i`; hence `X_i,U_ij in E_(t_i)`.  Local closedness of `C_(t_i)` forces
`U_ij in C_(t_i)`, so `U_ij in C`.

Now choose a maximal extension `t_Y` of the occurrence representing `Y`.
Every `U_ij` is also an image substring of `Y`, hence lies in `E_(t_Y)`.
Compatibility therefore puts every `U_ij` in `C_(t_Y)`.  Equation (1.3) and
local closedness of `C_(t_Y)` force `Y in C_(t_Y) subset C`.  Thus `C` is
closed under quotients of arbitrary direct sums.  This proves surjectivity;
injectivity follows because the `E_t` cover `ind A`.  Sizes are preserved
because a compatible tuple represents its union, not a disjoint union.  QED.

The proof is also an independent image-replacement verification of the
direct-sum issue behind the peak-stem model: each graph-map image is first
forced on the source maximal string, and the resulting family is then allowed
to cover the target top together on the target maximal string.

## 2. Exact separator contraction

Partition `M(A)=P disjoint_union R`, and set

```text
V_P = union_(t in P) E_t,       V_R = union_(t in R) E_t,
B   = V_P intersect V_R.
```

Let `L(P)` be the sets `C_P subset V_P` whose restriction to every `E_t`,
`t in P`, lies in `Q_t`; define `L(R)` similarly.  For `E subset B`, define
the boundary tensors

```text
Z_P(E;q) = sum q^|C_P minus B|
           over C_P in L(P) with C_P intersect B = E,               (2.1)
```

and similarly `Z_R`.

### Corollary 2 (full-overlap-state transfer)

```text
R_Q(A;q) = sum_(E subset B) q^|E| Z_P(E;q) Z_R(E;q).                (2.2)
```

Indeed, Theorem 1 says that a global set is exactly a pair agreeing on `B`,
and its size is

```text
|E| + |C_P minus B| + |C_R minus B|.
```

Thus the complete safe state is the **full selected-module pattern on the
overlap**, with each local factor still carrying its peak-cover closure.  It
may later be compressed, but replacing it at the outset by one brick, one
active-arrow bit, or independent marginal hit counts is not justified.

## 3. Conditional decorated Horn minors

For a finite Horn system `D` on ground set `V`, allow in addition a family of
forbidden sets.  An admissible set satisfies all Horn implications and
contains no forbidden set.  For boundary `B subset V`, write

```text
Z_D^B(E;q) = sum_(C admissible, C intersect B=E) q^|C minus B|.      (3.1)
```

Fix `z in V minus B` and let

```text
F = cl_Horn({z})
```

be its full forced block (including `z`).  There are two decorated minors.

- In `D\z`, implications `S -> z` become forbidden families `S`; rules with
  `z` in their premise become inactive.  Existing forbidden families
  containing `z` disappear, and all other rules/decorations remain.
- In `D/z`, remove `F`; delete conclusions already in `F` and remove `F` from
  all remaining premises.  Replace every forbidden family `G` by `G minus F`.
  If some `G subset F`, this channel is inconsistent and has value zero.
  The new boundary is `B minus F`.

Partitioning admissible sets according to membership of `z` proves the exact
conditional recurrence

```text
Z_D^B(E;q)
 = Z_(D\z)^B(E;q)
   + 1_(F intersect B subset E) q^|F minus B|
       Z_(D/z)^(B minus F)(E minus F;q).                            (3.2)
```

For the peak-stem Horn system, the new forbidden families are precisely the
full proper-stem covers of the deleted root, and `F intersect B` is the forced
quotient boundary of the contracted root.  This is the position-decorated
component layer which survives the direct-sum audit.

## 4. Mandatory hereditary `A3` fork audit

Let

```text
1 -> 2 <- 3,
x=M(1->2), y=M(3->2), w=M(1->2<-3), and s_i=S_i.
```

Take the boundary

```text
B={s1,s2,s3,x,y}.
```

A boundary pattern `E` is locally quotient closed on the two arrows exactly
when

```text
x in E => s1 in E,       y in E => s3 in E.                       (4.1)
```

The rules involving the long string are

```text
w -> s1,   w -> s3,   {x,y} -> w.                                 (4.2)
```

The last rule is the epimorphism `x direct_sum y -> w`; it is the direct-sum
generation which a single-brick state loses.  Applying (3.2) to `z=w`:

- deletion forbids `{x,y}`;
- contraction forces `{s1,s3}` and contributes one internal element `w`.

Hence the exact sink-turn kernel is

```text
K_sink(E) = 1_(not (x,y subset E)) + q 1_({s1,s3} subset E).       (4.3)
```

For the opposite source turn `1<-2->3`, the rules are

```text
x -> s2,   y -> s2,   w -> x,   w -> y,
```

so there is no forbidden deletion family and contraction forces `x,y,s2`:

```text
K_source(E) = 1 + q 1_({x,y} subset E).                            (4.4)
```

For the two flow shapes, with `x` the left and `y` the right arrow module,

```text
K_(1->2->3)(E) = 1 + q 1_(x in E),
K_(1<-2<-3)(E) = 1 + q 1_(y in E).                                (4.5)
```

Summing (4.3) over all boundary states (4.1), with weight `q^|E|`, gives

```text
1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6 = [4]!_q.               (4.6)
```

Thus the state passes the fork.  Equations (4.3)--(4.4) also show why neither
the deletion terms nor the contraction terms can be matched pointwise under
opposite reversal.

## 5. Exact four-factor contraction for the crossing

Consider

```text
a:1->0, b:2->0, c:0->3, d:0->4,       ad=bc=0.                    (5.1)
```

Its 13 indecomposables are the five simples, four arrow modules, and the four
length-two maximal strings

```text
ac, bd, ab^{-1}, c^{-1}d.                                         (5.2)
```

For an arrow `e:t->h`, its quotient-closed `A2` interface state is one of the
six subsets

```text
empty, {S_h}, {S_t}, {S_t,M(e)}, {S_t,S_h}, {S_t,S_h,M(e)}.       (5.3)
```

Let `E_e` denote such a state.  The four states must assign the same bit to
the common simple `S0`.  All other compatibility is already carried by the
four maximal-string factors.  With the obvious membership notation, their
internal kernels are

```text
K_ac(E_a,E_c)       = 1 + q 1_(a in E_a),
K_bd(E_d,E_b)       = 1 + q 1_(b in E_b),
K_source(E_c,E_d)   = 1 + q 1_(c in E_c and d in E_d),
K_sink(E_b,E_a)     = 1_(not (a in E_a and b in E_b))
                       + q 1_(S1 in E_a and S2 in E_b).            (5.4)
```

Theorem 1 gives the exact cyclic contraction

```text
R_Q(A;q) = sum q^|E_a union E_b union E_c union E_d|
                 K_ac K_source K_bd K_sink,                        (5.5)
```

where the sum is over the six states (5.3) on each arrow with the common
`S0` bit agreeing.

The kernels and formula (5.5) were derived by hand from the Horn rules.  The
finite six-state expansion was checked by a short exact scratch enumerator;
the following split by the common `S0` bit is included as a self-contained
arithmetic certificate (the scratch file is not permanent evidence):

```text
S0 absent:
  [1,4,8,13,17,16,12,8,4,1]

S0 present:
  [0,1,6,17,34,55,71,74,65,48,29,14,5,1].                        (5.6)
```

Adding (5.6) yields

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1],                         (5.7)
```

the known non-palindromic crossing profile.  Thus (5.5) encodes exactly the
crossing interaction which the uncrossed nerve product misses.  OP for this
particular algebra also follows from its self-opposite symmetry; (5.5) is not
being used to claim a new proof of the global campaign target.

## 6. Fixed zeta/Möbius gauge: a rigorous `A3` obstruction

Order the six quotient-closed states of an oriented arrow `t->h` as

```text
0=(0,0,0), 1=(0,1,0), 2=(1,0,0),
3=(1,0,1), 4=(1,1,0), 5=(1,1,1),                                (6.1)
```

where the coordinates are `(S_t,S_h,M)`.  Regard a clean `A3` local kernel as
a `6 x 6` matrix, with zero when the two copies of the middle simple disagree.
For the sink and source turns, (4.3)--(4.4) give

```text
K_sink =
[1 0 1   1   0   0]
[0 1 0   0   1   1]
[1 0 1+q 1+q 0   0]
[1 0 1+q q   0   0]
[0 1 0   0   1+q 1+q]
[0 1 0   0   1+q q],                                             (6.2)

K_source =
[1 1 0 0   0 0]
[1 1 0 0   0 0]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q].                                               (6.3)
```

Over `Q(q)`, direct row reduction gives

```text
det K_sink = q^2,       rank K_sink = 6,
det K_source = 0,       rank K_source = 3.                        (6.4)
```

For orientation word `o`, the opposite line read from the old right endpoint
has word `reverse(o)`.  Thus a sink word `RL` must be compared with the
transpose of the source word `LR`.  Any fixed invertible boundary gauge would
in particular require

```text
K_source^T = G_left K_sink G_right                                (6.5)
```

with `G_left,G_right` invertible (similarity and congruence are special
cases).  Equation (6.4) makes (6.5) impossible.  Multiplying either tensor by
an invertible diagonal `q^|E|` boundary metric does not change this rank
obstruction.

In particular, the zeta and Möbius matrices of the six-state inclusion poset
cannot supply the desired gauge.  One might instead try the literal
Q-to-S cross-incidence matrices

```text
Z_(F,E)=1_(E subset F)       or       1_(F subset E),               (6.6)
```

where `E` runs over the six Q-closed `A2` states and `F` over the six
S-closed states.  Both matrices in (6.6) have determinant zero, so neither is
an invertible change of basis.

There is one bookkeeping false positive worth recording.  Reflecting an
abstract line changes its orientation word from `o` to
`complement(reverse(o))`, and of course transposes its two-end tensor.  That
identity is only spatial relabelling.  Opposite reversal read from the other
end gives `reverse(o)`, which is the comparison killed by (6.4).

The smallest viable repair is therefore not a scalar six-state matrix.  At a
turn it must retain separately at least the three boundary functions

```text
1,       1_(both arm modules selected),
         1_(both endpoint simples selected),                       (6.7)
```

because

```text
K_source = 1 + q 1_(arms),
K_sink   = 1 - 1_(arms) + q 1_(endpoints).                         (6.8)
```

Equivalently, retain the forbidden-cover deletion channel and the
forced-boundary contraction channel of (3.2) until after neighboring factors
are coupled.

## 7. Exact remaining gap

Theorem 1 and (3.2) give a genuine compositional framework, but reversal does
not preserve its scalar local tensors.  A proof of Gentle OP still needs one
of the following independent mechanisms:

1. a coupled identity showing that the decorated channel defects in (6.8)
   cancel after contraction with all neighboring gentle factors; or
2. an enlarged occurrence-decorated state with a non-singular local reversal
   transform and a proof that all overlap/equality tensors are invariant
   under that transform.

Asserting either cancellation for every maximal-string network would itself
imply Gentle OP and is therefore target-strength.  The present note does not
assume it.

## Proposed ledger changes

- Add a `proved/agent` row for Theorem 1: exact maximal-string inverse-limit
  descent for representation-finite string algebras, with local systems
  defined using ambient `Fac(add -)` and no tree hypothesis.
- Add a `proved/agent` row for the full-overlap boundary contraction (2.2) and
  conditional decorated Horn recurrence (3.2).
- Record the exact `A3` fork kernels (4.3)--(4.5) and the crossing contraction
  (5.5), whose finite expansion reproduces the known profile (5.7).
- Add a dead end: no invertible fixed six-state zeta/Möbius (or arbitrary
  two-sided) gauge can implement local opposite reversal; the sink/source
  turn tensors have ranks 6 and 3 over `Q(q)`.  Future transfer must retain
  deletion/forbidden-cover and contraction/forced-boundary channels or enlarge
  the state.
- Precision on (6.7): the three displayed functions are the dimension-three
  linear span of the four separate sink/source deletion and contraction
  channels.  The rank argument rules out invertible gauges on the scalar
  six-state tensor; it does not rule out a different nonlinear or compressed
  two-channel repair.
