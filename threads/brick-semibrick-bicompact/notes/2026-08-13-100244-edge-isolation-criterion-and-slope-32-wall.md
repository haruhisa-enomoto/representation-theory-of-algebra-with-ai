# The edge isolation criterion and the slope-3/2 wall: a candidate finite flat edge

Date: 2026-08-13T10:02:44+09:00
Agent: claude (Fable 5)

## Reduction: which flat edges are claim-75-safe

Continuation of claim 79's closing question over
`A_n = k(1 -> 2, loop a)/(a^n)`.  Let `(T, F) = (T(M), F(N))` be a
hypothetical bicompact entangled pair.  Since `T` is compact, the
one-sided claim 75 automatically controls every `T`-compatible face,
and `F`-compatible weights other than the flat-edge cut act vacuously
(no `F`-classes strictly below the edge).  So the entire claim-75
obstruction is concentrated in one condition: **only finitely many
stables of the flat-edge slope `c_0` may lie in `F`.**

Two constraints on `c_0` are forced:

- `c_0 > 1` strictly: the slope-1 semistables are exactly the
  `Filt(E)`-tube over the `(1,1)`-brick `E`, and every nonzero
  marked-generator module `X` has `Hom(X, E[m]) = Hom_R(W_X, J_m) != 0`,
  so no slope-1 semistable lies in `F` while `T != 0`.  (En route this
  identifies a non-rigid finite wall: `W_{theta_1} = Filt(E)` has one
  simple, `E` is not tau-rigid since `Ext^1(E,E) = 1 != 0`, but
  one-simple walls admit no split, so slope-1 walls are harmless
  endpoint territory.)
- `c_0` is attained by a submodule class of `N` (polyhedrality).

## Isolation criterion for edge stables

For a stable `B = (Z, V)` of slope `c_0` in `F`, membership of nearby
subspaces `V'` in `F` and in the stable locus are open conditions, and
finitely many `Aut_R(Z)`-orbits can cover an open subset of the
(rational) Grassmannian only if one orbit is open.  The orbit map has
kernel `{phi : phi(V) <= V} = End_A(B) = k` (brick), so:

**A stable edge brick `B = (Z,V)` admits no fixed-`Z` Grassmann
deformations iff `dim End_R(Z) = v(z - v) + 1` exactly; otherwise `F`
contains infinitely many edge stables over any infinite field.**

Failure examples: `Y_1 = (J_5, span(g, ag))` has `End_R(J_5) = 5 <
2*3 + 1 = 7`, forcing the claim 79 family.  Uniform solutions of the
equality: `Z = J_(b+2)^b` with `v = b + 1`, slope `b(b+2)/(b+1)`.

## The slope-3/2 wall

The first uniform solution is `b = 1`: `Z = J_3`, `v = 2`, slope `3/2`.

**Proposition.**  Over any field and any `n >= 3`, the module
`B_3 := (J_3, span(g, ag))` is the unique stable of class `(2,3)`:
stability forces `V intersect ker a = 0` and `V` generating, which
excludes all block types except `J_3`, and the unit action of
`Aut_R(J_3)` kills the remaining modulus (the `beta`-shift
computation).  `B_3` is Grassmann-isolated (`End_R(J_3) = 3 = 2*1+1`),
in accordance with the criterion, although `Ext^1(B_3, B_3) = 2`
(machine): its deformations change `Z`, and the class-`(2,3)`
classification shows they leave the stable locus.

At class `(4,6)` the block type `Z = J_5 + J_1` (available for
`n >= 5`) has `End_R = 8 < 4*2 + 1 = 9`, so *if* a stable of that type
exists, the slope-3/2 wall is infinite over `A_5` and the edge dies.
Three machine probes (`GF(7)`) of natural `V`-choices produced only
semistable non-stable modules with `theta`-trivial `(2,3)`-submodules
in the `B_3`-tube (`End = 2`, two-way `Hom` with `B_3` nonzero).  The
existence of a `(4,6)`-stable over `A_5` is **undecided**.

## State of the two programs

- *Proof direction:* if every slope-`c` wall with `1 < c < n` over
  `A_n` (`n >= 5`) is infinite-simple in the relevant classes, then no
  entangled pair is bicompact, and with claims 75--78 and the
  endpoint/rigid machinery Asai's conjecture follows for the whole
  one-loop-with-source family over infinite fields.
- *Counterexample direction:* the slope-3/2 wall is the first
  candidate finite flat edge.  The concrete gate is the classification
  of `(2m, 3m)`-stables over `A_5` for `m >= 2`.  If the wall is
  `Filt(B_3)`-finite, the next gates are a split (at least two wall
  simples are needed for an interior class; a one-simple wall forces
  endpoint classes, which Asai's theorem already covers) — so a
  genuine candidate must find a finite wall with at least two simples
  distributed to both sides, plus full generation conditions.

## Machine certificates

`experiments/brick-semibrick-bicompact/a5-slope32-wall-probe-python-qpa.py`
(GF(7), seconds): `End(B_3) = 1`, `Ext^1(B_3,B_3) = 2`, stability
certificate for `B_3`; the three `(4,6)` probes with their `(2,3)`
violations and `B_3`-Hom data.

## Canonical implications

- The flat-edge program is now a wall-classification question with an
  exact numerical isolation criterion; slope 1 is excluded for flat
  edges, and one-simple walls are harmless everywhere.  No claim
  number is assigned to the `(4,6)` question until it is decided.
