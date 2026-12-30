# Hereditary stress test and the tau-transport parenthesis target

Date: 2026-08-30T13:19:19+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal representation-finite category and use the
three-arm type `(p_X,q_X)` from Claim 45.  This note records a substantially
larger exact diagnostic, a sharper transport formulation of the open block
inequality, and a precise limitation of the sectional `D4` recurrence.  It
does not prove the universal transport statement.

## 1. Every orientation of the hereditary branching diagrams

The durable verifier now includes every orientation of

```text
D4,D5,D6,D7,D8,E6,E7,E8.
```

These give 472 labelled hereditary Dynkin algebras.  Together with the 131
positive-definite incidence algebras, the 75 earlier bound-path algebras, and
the 70 tested cyclic/monomial `S5` algebras, the exact scope is now

```text
terminal states                 748
tau-orbits                    4,836
cyclic tau-orbits                49
maximal three-arm blocks        622.
```

There is no failure of orbitwise mono or epi balance, finite-orbit prefix or
suffix balance, the one-block property, block prefix or suffix balance, or
strict positivity of a nonempty block.  The block lengths range from 2 to 14
and the minimum combined surplus remains one.  In particular, none of the
472 new hereditary states has a three-arm mesh at numerical equality.

The exact command and conventions remain

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

with the QPA Python binding, right modules over `GF(2)`, left-to-right path
composition, and uncapped knitting.

## 2. Cross-level transport gaps

Write a linearly ordered three-arm block as

```text
(p_1,q_1),...,(p_L,q_L)
```

and define the cross-level transport gaps

```text
d_i=q_i-p_(i+1),                 1<=i<L.                (1)
```

They separate the surplus exactly:

```text
sum_(i=1)^L(q_i-p_i-1)
 =q_L-p_1-L+sum_(i=1)^(L-1)d_i.                        (2)
```

The enlarged verifier found no negative `d_i`.  More sharply, every initial
gap word on a linearly cut block satisfies

```text
d_1+...+d_r>=r-1,                1<=r<L.                (3)
```

Thus a full-persistence transition `d_i=0` behaves like an opening
parenthesis: it must be compensated by an earlier transition with at least
two units of transport loss.  This formulation is closer to the actual arm
transport than monotonicity of `p_i` or `q_i`, both of which is false.

For reference, on the eight allowed types the mono colour also has the compact
form

```text
m(p,q)=1_(q>0)-min(p,2),
```

and the epi colour is its dual

```text
e(p,q)=m(3-q,3-p).
```

These formulas make the branching interpretation explicit: a level with no
left mono arm opens a packet, while a level with at least two left mono arms
closes one.

## 3. What Liu's five-arrow lemma already controls

Between two adjacent levels, a continuing arm gives the five-arrow chain

```text
tau X' -> Y' -> X' -> tau^(-1)Y' -> tau^(-1)X'.
```

An arm counted by `p_(i+1)` but not by `q_i` is precisely a mono first arrow
and an epi last arrow after the indices are aligned.  Liu's Lemma 2.1 then
says that the two adjacent three-arm meshes must contain a projective and an
injective boundary middle term.  Consequently `d_i>=0` is already forced on
every boundary-free transition.  The unresolved local task is to show that
the projective/injective substitutions cannot create an aggregate negative
gap and, globally, that the zero gaps satisfy `(3)`.

Locator: Shiping Liu, *Degrees of Irreducible Maps and Semi-Regular
Components of Auslander-Reiten Quivers*, PhD thesis, 1991, Lemma 2.1, thesis
pages 54--55; local derivative
`references/derived/text/liu-1991-thesis-ar-components.txt`, PDF pages 58--59.

## 4. The sectional D4 recurrence is not sufficient by itself

The left or right star of a three-arm mesh is a sectional `D4` subsection.
For the orientation with three arms pointing into the centre, let the arm and
central lengths be

```text
(b_1,b_2,b_3;c),                 a=b_1+b_2+b_3-c.
```

Bautista's Proposition 2.7 specializes over an algebraically closed field to

```text
b'_j=c-b_j+s_j,
c'=c-a+s_0+s_1+s_2+s_3,          s_j>=0,                (4)
```

where the correction is the dimension vector of a projective representation
of the oriented `D4` quiver.  If the next central mesh has exactly the three
translated arms, then `s_0=0`.

Formula `(4)` is genuine cover-free structure, but its projective correction
cone is too large to imply the parenthesis inequality.  For example,

```text
a=2,       (b_1,b_2,b_3)=(3,3,1),       c=5
```

has type `(2,3)`.  Taking `(s_1,s_2,s_3)=(4,4,0)` and `s_0=0` gives

```text
(b'_1,b'_2,b'_3;c')=(6,6,4;11),
```

again of type `(2,3)`.  The same construction can be iterated.  Therefore
the `D4` Coxeter recurrence alone permits an arbitrarily long negative mono
word; the finite Auslander--Reiten boundary and no-hook restrictions are
load-bearing.

Locator: Raymundo Bautista, *Sections in Auslander-Reiten quivers*, LNM 832
(1980), Proposition 2.7, printed pages 89--93; local derivative
`references/derived/text/bautista-sections-ar-quivers.txt`, PDF pages 16--20.

## 5. Next exact proof target

The leading cover-free target is now the following arm-transport lemma.

1. On every adjacent three-arm pair, `q_i>=p_(i+1)`.
2. On every linearly cut block, the gap word satisfies `(3)` and its dual.
3. A tau-orbit cannot leave a three-arm block and later re-enter it.
4. The endpoint cases make `(2)` strict for every nonempty block.

Liu supplies the boundary-free part of item 1.  Brenner's elementary no-hook
composition-length argument and the representation-finite no-sectional-
bypass theorem are the plausible mechanisms for items 2--3.  Unlike the
sectional Coxeter recurrence, these statements see projective and injective
ends of the continuing arm tracks.

Even if this proves strict terminal balance, the rejection equality lift
remains a separate open theorem.

## Canonical implications

- Enlarge Claim 45's exact scope from 278 to 748 terminal states.
- Add transport-gap nonnegativity and the prefix condition `(3)` to the
  leading diagnostic target.
- Retain sectional `D4` recurrence as an auxiliary calculation, not as a
  stand-alone proof route.
