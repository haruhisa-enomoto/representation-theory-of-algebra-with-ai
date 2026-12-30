# Exact type-A half-cancellation exchange bound

Date: 2026-07-21T03:00:59+09:00
Agent: codex
Type: proof
Strand: EXT-MUT

## 1. Statement and conventions

Let `Q` be an arbitrarily oriented path on `1,...,n`, let `A=kQ`, and
identify its indecomposable modules with interval modules `[a,b]`.  Let `Z`
be image-closed, let `X in sp(Z) union si(Z)`, and put `D=Z-X`.  As in Claim
62, define the genuinely new uncoloured recruit set

```text
G_X(Z)=(sp(D) union si(D))-((sp(Z) union si(Z))-{X}).          (1.1)
```

For every orientation and every field,

```text
|G_X(Z)| <= floor((n-1)/2)                    for n>=5.       (1.2)
```

The bound is sharp in every rank `n>=5`, by Claim 62's alternating-turn
family.  Thus

```text
max_(Q,Z,X) |G_X(Z)| = floor((n-1)/2),         n>=5,          (1.3)
```

where the maximum ranges over all orientations of `A_n` and all half
cancellations.  The value in `A_4` is the exceptional value `2`; its
doubly-extreme equality cases are precisely the equioriented local
configuration and its dual.

The proof has two parts.  A q-only or s-only deletion has at most two genuine
recruits.  A doubly extreme deletion satisfies `n>=2|G_X(Z)|`, and equality
is impossible outside the equioriented `A_4` configuration.

We use the orientation convention

```text
e_i=R: i->i+1,                     e_i=L: i+1->i.
```

For intervals `U=[u,v]`, `V=[r,s]`, the oriented Hom rule is

```text
Hom(U,V)!=0
iff supp(U) meets supp(V) and
    (u<r => e_(r-1)=L) and (r<u => e_(u-1)=R) and
    (v>s => e_s=R)     and (s>v => e_v=L).                  (1.4)
```

Every nonzero map has the overlap interval as image.  If the supports are
nested, the map is epic when `V subset U` and monic when `U subset V`.

## 2. One-sided deletion: endpoint anchoring

Assume first

```text
X in sp(Z)-si(Z).                                           (2.1)
```

Only the q-coordinate changes.  Let `Y` be a genuine q-recruit and put
`C=D-Y`.  Claim 61 gives a relative irreducible map

```text
f:X->Y                                                     (2.2)
```

in `add Z`, and Claim 62 makes the two supports nested.  Since a proper
nested interval map has no nonzero map in the reverse direction,
`Hom(Y,X)=0`.

The inactive-side law and genuineness give

```text
X in Cogen D,                         Y in Cogen(Z-Y).
```

The second membership has no `X`-component because `Hom(Y,X)=0`, hence
`Y in Cogen C`.  Choose a monomorphism `Y->C_Y` with `C_Y in add C`.
Replacing every `Y`-component of a monomorphism `X->C_0 direct-sum Y^t`
by this monomorphism preserves the joint kernel, so

```text
X,Y in Cogen C.                                             (2.3)
```

Moreover `Y notin sp(Z)` gives

```text
Y in Gen(C union {X}).                                      (2.4)
```

### 2.1. Mixed-corner lemma

Suppose, toward a contradiction, that both endpoints of `supp Y` differ
from those of `supp X`.  Write `X=[a,b]`, `Y=[c,d]` and define

```text
L=[min(a,c),min(b,d)],       R=[max(a,c),max(b,d)].          (2.5)
```

Both are proper mixed corners and `f` factors nontrivially through each.
Let `F_f` be the intervals `W`, distinct from `X,Y`, through which `f`
factors.  Irreducibility implies

```text
C intersect F_f=empty.                                      (2.6)
```

By construction `C` is also disjoint from `{X,Y}`; this is needed in the
cover-transfer argument below.

We claim that (2.3)--(2.6) imply

```text
L,R in Gen(C union {X}) intersect Cogen C.                  (2.7)
```

For the inner case `a<c<=d<b`, the map is epic and (1.4) gives

```text
e_(c-1)=L,             e_d=R,
L=[a,d],               R=[c,b].                             (2.8)
```

The maps `X->L,R` are epic, so `X` q-covers every source of both mixed
corners.  Their sink covers transfer from the sink covers of `X,Y` as
follows:

| root | sink `t` | transfer a cover of |
|---|---:|---|
| `[a,d]` | `t<c` | `X` |
| `[a,d]` | `c<=t<=d` | `Y` |
| `[c,b]` | `c<=t<=d` | `Y` |
| `[c,b]` | `d<t` | `X` |

In an overlap row the Hom rule transfers the cover directly.  In the first
wing row, a map `X->I` can fail to restrict to `[a,d]->I` only if `I`
extends to the right of `d`.  Since `I` contains `t<c`, the two fixed arrows
in (2.8) then give `I->Y`, so `I in F_f`.  The last wing row is the reflected
argument.  Because `C` avoids `F_f`, every required `C`-cover transfers.
This proves (2.7) in the inner case.

For the outer case `c<a<=b<d`, the map is monic and

```text
e_(a-1)=R,             e_b=L,
L=[c,b],               R=[a,d].                             (2.9)
```

Every sink of either mixed corner is a sink of `Y`, and shortening `Y` at
one end preserves its maps to the chosen `C`-covers by (2.9).  Hence `C`
s-covers both mixed corners.  Their source covers transfer by

| root | source `t` | transfer a cover of |
|---|---:|---|
| `[c,b]` | `t<a` | `Y` |
| `[c,b]` | `a<=t<=b` | `X` |
| `[a,d]` | `a<=t<=b` | `X` |
| `[a,d]` | `b<t` | `Y` |

The overlap rows are covered directly by `X`.  In the first wing row, if
`I->Y` does not restrict to `I->[c,b]`, then `I` extends to the right of
`b`.  Since it also contains `t<a`, (2.9) gives `X->I`, whence `I in F_f`.
The final row is dual.  Again (2.6) removes exactly the possible failures,
proving (2.7).

Since `Z=Gen Z intersect Cogen Z`, equation (2.7) puts both mixed corners in
`Z`.  Either one gives a nontrivial factorization of the relative
irreducible `f`, a contradiction.  Therefore:

```text
Every genuine q-recruit in a q-only deletion shares exactly one support
endpoint with X.                                             (2.10)
```

### 2.2. At most one per endpoint

Two intervals nested with `X` and sharing the left endpoint are linearly
ordered by their right endpoints.  If `Y=[a,r]`, `Y'=[a,r']`, `r<r'`, then
(1.4) gives a factorization between the two maps from `X`: for two inner
intervals it is `X->Y'->Y`; for an inner and an outer interval it is again
`X->Y'->Y`; for two outer intervals, the direction of `e_r` selects either
`X->Y->Y'` or `X->Y'->Y`.  Thus both maps cannot be relative irreducibles.
There is at most one recruit at the left endpoint and, dually, at most one
at the right endpoint.  Since the inactive-side law gives
`si(D)=si(Z)`, every genuinely new uncoloured extreme is one of these
q-recruits.  Hence

```text
|G_X(Z)|<=2                         when X is q-only.         (2.11)
```

Vector-space duality proves (2.10)--(2.11) for s-only deletion.

## 3. Doubly extreme deletion: the span bound

Assume now

```text
X in sp(Z) intersect si(Z).                                 (3.1)
```

Let `G_q` and `G_s` be the genuinely new q- and s-recruits and put
`m=|G_q|+|G_s|`.  They are disjoint: simultaneous recruitment would give
nonzero maps in both directions between `X` and a distinct indecomposable,
contradicting directedness of type A.

### 3.1. Ordered support structure

For `Y in G_q`, the relative irreducible `X->Y` cannot be monic, since
`X` is split injective in `Z`.  It is therefore epic, and `Y` is a proper
quotient subinterval of `X`.  Dually every `Y in G_s` is a proper submodule
subinterval of `X`.

Two q-supports are disjoint.  If two quotient intervals overlap, the image
of the diagonal map `X->Y direct-sum Y'` is the thin interval on their
union.  If this union is proper in `X`, it belongs to `D` and its projection
onto a proper contained recruit is a nonsplit epimorphism, contradicting
split projectivity in `D`.  If the union is `X`, the diagonal is a nonsplit
monomorphism `X->Y direct-sum Y'`, contradicting split injectivity of `X`.
The dual argument makes two s-supports disjoint.

Same-colour supports cannot even be adjacent.  Adjacent quotient intervals
would require their common boundary edge to be both `R` and `L`; the
submodule case is dual.  A q-support and an s-support cannot contain one
another: if `S subset Q`, the composite `S->X->Q` is a nonsplit mono from
the s-recruit into an object of `D`, and if `Q subset S`, it is a nonsplit
epi onto the q-recruit.

Order all recruit supports by left endpoint:

```text
J_i=[l_i,r_i],             L_i=r_i-l_i+1,       1<=i<=m.
```

The preceding facts give simultaneous strict order

```text
l_1<...<l_m,                         r_1<...<r_m.             (3.2)
```

Among any three successive intervals, two have the same colour.  Their gap
and (3.2) imply

```text
l_(i+2) >= r_i+2 = l_i+L_i+1.                              (3.3)
```

### 3.2. Short intervals and exterior defects

A genuine q-recruit cannot be an injective `A`-module, since then it would
already be split injective in `Z`; dually a genuine s-recruit is not
projective.  An internal quotient subinterval of `X` with one sink is the
ambient indecomposable injective at that sink: all vertices of the interval
point to it, and the two quotient cuts point outward.  Dually, an internal
submodule subinterval with one source is projective.

Every interval of length at most two has one source and one sink.  Only
`J_1` can share the left endpoint of `X`, and only `J_m` can share the right
endpoint.  Consequently

```text
L_i>=3                              for 2<=i<=m-1.           (3.4)
```

If `L_1<=2`, then `J_1` must share the left endpoint of `X`; its
noninjectivity or nonprojectivity forces an ambient vertex immediately to
the left of `X`.  Put `delta_L=1` in this case and zero otherwise.  Define
`delta_R` dually from `L_m<=2`.  With

```text
H=r_m-l_1+1,
```

we have

```text
n>=H+delta_L+delta_R.                                      (3.5)
```

### 3.3. Parity inequalities

Assume `m>=2`; the case `m<=1` is harmless.  If `m=2k+1`, iterating (3.3)
on odd and even indices gives

```text
H >= sum_(i odd) L_i+k,
H >= sum_(i even) L_i+k+1.                                 (3.6)
```

Using (3.4),

```text
H>=2m-5+L_1+L_m,                       H>=2m-1.             (3.7)
```

If neither endpoint is short, the first bound is at least `2m+1`; if both
are short, the second bound plus the two exterior vertices is at least
`2m+1`; if exactly one is short, the second plus its exterior vertex is at
least `2m`.  Hence `n>=2m`.

If `m=2k`, the parity iterations give

```text
H>=sum_(i odd)L_i+k,                   H>=sum_(i even)L_i+k,
H>=2m-3+max(L_1,L_m).                                      (3.8)
```

If exactly one endpoint is short, (3.5)--(3.8) give `n>=2m+1`; if neither
is short, they give `n>=2m`; if both are short, they give `n>=2m`, with
equality possible only when both endpoint intervals are singletons.  Thus

```text
n>=2m                                                       (3.9)
```

for every doubly extreme deletion.

### 3.4. Equality

Suppose `n=2m`.  Equality in the preceding estimates leaves only three
patterns:

1. `m` odd: one endpoint interval is a singleton, the other has length
   three, and every internal interval has length three;
2. `m` even: both endpoint intervals and all internal intervals have length
   three;
3. `m` even: both endpoint intervals are singletons and all internal
   intervals have length three.

All recurrence and endpoint inequalities are equalities.

In case 1, reflect if necessary so that the first three supports are

```text
[a,a],                  [a+1,a+3],                  [a+2,a+4].
```

Their colours alternate.  If they are `q,s,q`, the middle internal
submodule is nonprojective and therefore has two sources, with word `RL`;
but the left boundary cut of the final quotient requires the first of these
edges to be `L`.  For `s,q,s`, the middle quotient has two sinks and word
`LR`, while the final submodule cut requires `R`.  Both are contradictions.

In case 2, the support hull is the entire ambient path and the first two
length-three intervals begin one vertex apart with opposite colours.  If
the first is q-coloured, absence of an exterior predecessor and
noninjectivity force two sinks, so its first edge is `L`, whereas the left
submodule cut of the next interval requires `R`.  The reversed colouring is
dual.

In case 3 with `m>=4`, the first three supports have the same form as case
1, giving the same contradiction.  For `m=2`, the two recruits are adjacent
singletons, `X` is the edge between them, and one forced exterior vertex
lies on each side.  The three arrows are all `R` or all `L`.  This is exactly
the equioriented `A_4` configuration.

Therefore `n=2m` is impossible for `n>=5`, and

```text
|G_X(Z)|=m<=floor((n-1)/2)             for n>=5             (3.10)
```

whenever `X` is doubly extreme.

## 4. Exact maximum and checks

For `n>=5`, the right side of (1.2) is at least two.  Thus the one-sided
bound (2.11) and the doubly-extreme bound (3.10) prove (1.2) in all cases.
Claim 62 constructs `floor((n-1)/2)` genuine recruits in every such rank,
proving (1.3).

The old exhaustive source/sink-cover census through `A_6` and solver-optimal
MILP computation through `A_9` become independent checks rather than a
dependency of the upper bound.  Their sequence

```text
0,0,1,2,2,2,3,3,4
```

agrees with the theorem.  The proof is field-independent.

## Canonical implications

- Add the one-sided endpoint theorem, doubly-extreme span theorem, and exact
  type-A maximum as Claim 64.
- Close the rank-bound part of O10.  The remaining mutation-profile problem
  is the finer classification of attainable coloured profiles and the
  first-layer minimalization problem in arbitrary type.
- Replace the open/computational wording in the project foundations by the
  exact theorem, retaining the finite census only as an independent check.
