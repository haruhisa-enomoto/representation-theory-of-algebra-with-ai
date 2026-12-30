Date: 2026-07-12 14:40 JST
Agent: codex
Type: counterexample

# A valid five-point APR step: root rotation is a braid move, the statewise boundary/submodule identity fails, and its grading survives

## Outcome

A fresh `GF(2)` computation for a five-point incidence algebra gives a valid
APR/Bautista step and settles three questions about the proposed cyclic
induction.

1. The root word really does undergo a Hurwitz rotation

   ```text
   omega=s_i v=v s_j,
   ```

   with the appended generator determined by `v(alpha_j)=alpha_i`.  It need
   not equal the removed generator.  Here `i=1` and `j=2`.
2. The old and reflected PDS models are related by a sequence of 16 ordinary
   Coxeter braid moves.  They are not related by cyclically rotating support
   coordinates: the latter has symmetric difference 1,488.
3. The tempting exact identification

   ```text
   old exceptional quotient boundary
     = reflected submodule-closed sets avoiding E
   ```

   is false.  The two 768-element families have symmetric difference 1,440,
   and no coordinate permutation identifies them.  Their rank profiles are
   nevertheless equal.

The calculation therefore refutes a proposed easy statewise APR induction,
but preserves a weaker graded bridge.  It is not a counterexample to OP or
weak OP.

The durable certificate is

```text
experiments/incidence-op/n5_apr_boundary_braid_certificate.py
data/incidence-op/n5_apr_boundary_braid_certificate.json
results/incidence-op/n5_apr_boundary_braid_certificate.md
```

Run it at repository root with

```text
bash tools/uv-run python experiments/incidence-op/n5_apr_boundary_braid_certificate.py
```

The script reconstructs both module categories in QPA, recomputes every
closed-set family, checks the Weyl calculations and all local braid maps,
and terminates only after all assertions pass.  Module indices below are
zero based.

## 1. The valid APR specimen

Let `A` be the incidence algebra of the poset with Hasse arrows

```text
0 -> 1,   0 -> 2,   0 -> 4,   1 -> 3,   2 -> 3,
```

with the two paths from `0` to `3` identified.  QPA finds 18
indecomposables.  The projective at the leaf `4` is the simple projective

```text
S = module 4,          dim S=(0,0,0,0,1).
```

For `N=TrD(S)`, the direct APR check gives

```text
dim N=(1,1,1,1,0),
(dim Hom(N,P_0),...,dim Hom(N,P_4))=(0,0,0,0,0).              (1.1)
```

Thus this is a valid APR step, unlike the bare commutative-diamond warning
in `2026-07-12-1445-codex-cyclic-apr-pds-equivalence-obstruction.md`.
The tilting module is

```text
T=P_0 direct-sum P_1 direct-sum P_2 direct-sum P_3 direct-sum TrD(S),
```

and the script constructs the reflected algebra `A#` from its endomorphism
algebra with the convention needed for left modules.

The nonexceptional indecomposables are matched by
`F=Hom_A(T,-)`.  In QPA order the map is

```text
0:0, 1:1, 2:2, 3:3, 5:5, 6:6, 7:7, 8:4, 9:9,
10:10, 11:11, 12:12, 13:13, 14:14, 15:15, 16:16, 17:17.      (1.2)
```

The new exceptional simple injective is module `E=8`, with dimension vector
`(0,0,0,0,1)`, while `F(S)=0`.

## 2. Hom words and the actual root transformation

The type-`D5` embeddings stored in
`finite_d_bruhat_interval_battery.json` were audited against all 92 nonzero
Hom pairs.  Exactly the two bases belonging to match 0 admit a Hom-forward
word forced to begin at `S`; both give the same module order

```text
(4,3,1,2,13,0,8,10,11,17,12,15,16,14,6,7,9,5).              (2.1)
```

The two words are

```text
134532154325435423,
135432145324534523.                                          (2.2)
```

For each word, its PDS supports transport statewise to all 1,536
quotient-closed deletion sets of `A`.

Use the first word and write

```text
omega = s_1 v.
```

There is a unique simple root with

```text
v(alpha_j)=alpha_1,
```

namely `j=2`.  Therefore

```text
omega=s_1 v=v s_2,
omega#=345321543254354232.                                  (2.3)
```

The reflected Hom order is

```text
(3,1,2,13,0,4,10,11,17,12,15,16,14,6,7,9,5,8).              (2.4)
```

In epsilon coordinates, the old and new vertex-simple root bases happen to
be the same:

```text
(0,1,0,-1,0), (0,0,0,1,-1), (0,0,0,1,1),
(0,0,1,-1,0), (1,-1,0,0,0).                                 (2.5)
```

The exact root transformation is

```text
root(FX)=s_1 root(X)        for X not isomorphic to S,
root(E)=alpha_1.                                             (2.6)
```

Transforming the target dimension vectors by (2.5) verifies (2.6)
individually, and the resulting roots in order (2.4) are exactly the
inversion roots of `omega#`.

## 3. Braid transport, not cyclic coordinate transport

QuaGroup supplies a 16-move path from `omega` to `omega#`; the JSON records
every changed position and letter.  At every commutation move the local PDS
map is

```text
00->00, 10->01, 01->10, 11->11,                             (3.1)
```

and at every three-braid move it is

```text
000->000, 100->010, 010->100,
110->011, 011->110, 111->111.                                (3.2)
```

The script matches PDS states by their Weyl element and checks at each move
that all support bits outside the braid positions remain fixed.  Thus the
braid transport is context-free and preserves rank.

Literal cyclic support rotation is very different.  Exact counts are

```text
|cyclic(Sort(omega)) symmetric-difference Sort(omega#)| = 1488;
|{old PDS containing position 1}| = 768;
|{new PDS containing position 18}| = 168;
|cyclic(old first half) symmetric-difference new last half| = 888.  (3.3)
```

So a valid APR root rotation does not produce a cyclic coordinate
isomorphism of sorting antimatroids.  The old first-coordinate half becomes
a noncoordinate 768-element family after the braid transport; only 168 of
its states contain the new final coordinate.

As independent statewise checks on the reflected category,

```text
QDel(A#)=Sort(345321543254354232),
SDel(A#)=Sort(232453452345123543)                              (3.4)
```

in the Hom order (2.4) and its reverse, respectively.  Each family has
1,536 states.

## 4. The boundary/submodule identity is false

Let `B` be the family obtained by taking quotient-closed kept sets of `A`
which avoid `S`, then transporting their nonexceptional modules by (1.2).
This is the exceptional boundary family appearing in the direct-sum-safe
APR recurrence.  Let

```text
S_E={submodule-closed kept sets of A# which avoid E}.
```

The exhaustive comparison gives

```text
|B|=|S_E|=768,
|B symmetric-difference S_E|=1440,
|B intersection S_E|=48.                                    (4.1)
```

The least witness is mask `10`, the set of target modules `{1,3}`.  It is
submodule closed and avoids `E`, but is not in the transported exceptional
boundary.

This is not an indexing accident.  For each of the 17 common coordinates,
the certificate records the rank enumerator of states containing that
coordinate.  Fourteen boundary coordinates have no target coordinate with
the same signature.  Consequently no permutation of the common
indecomposables can identify `B` with `S_E`.

## 5. The weaker graded identity survives

Despite (4.1), the two families have the identical subcategory-size profile

```text
[1,4,11,23,39,58,76,90,97,95,85,69,51,34,20,10,4,1,0].       (5.1)
```

Equivalently their common polynomial is

```text
1 + 4q + 11q^2 + 23q^3 + 39q^4 + 58q^5 + 76q^6 + 90q^7
  + 97q^8 + 95q^9 + 85q^10 + 69q^11 + 51q^12 + 34q^13
  + 20q^14 + 10q^15 + 4q^16 + q^17.                         (5.2)
```

The old simple projective `S` is a free coordinate for quotient closure,
and the new simple injective `E` is a free coordinate for submodule closure.
Thus (5.1) also gives the full cross-algebra equality

```text
R_Q(A;q)=R_S(A#;q)                                           (5.3)
```

in this specimen.  Both full profiles are

```text
[1,5,15,34,62,97,134,166,187,192,180,154,120,85,54,30,14,5,1].
                                                                    (5.4)
```

This is evidence for a possible graded APR invariant, not a proof for all
incidence or l-hereditary algebras.  A proof would need a noncoordinate
aggregate mechanism compatible with the braid transport.  The exact
boundary-to-PDS-ascent statement is target-strength by Theorem 2.1 of
`2026-07-12-1445-codex-cyclic-apr-pds-equivalence-obstruction.md`; replacing
it by the graded identity (5.1) is the genuinely weaker remaining option.

## Scope and cautions

- Every module-category assertion in this certificate is computational over
  `GF(2)`.  No field-independence claim is made here.
- The commutative diamond without the extra leaf is useful as a warning
  against Hom-minimal cyclicity, but its candidate simple projective has
  `Hom(TrD(S),A)` nonzero and is not a valid Bautista step.
- The statewise counterexample concerns an auxiliary boundary identity, not
  OP or weak OP.  The rank equality in (5.1)--(5.3) points in the favorable
  direction.

## Proposed ledger changes

- Record as `verified-computationally` over `GF(2)` that the valid five-point
  APR step has root-word rotation
  `134532154325435423 -> 345321543254354232`, realized by 16 local braid
  moves, while literal cyclic PDS support rotation has symmetric difference
  1,488.
- Record as `refuted` the statewise conjecture that the transported
  exceptional quotient boundary equals the reflected submodule-closed
  family avoiding `E`; the symmetric difference is 1,440 and no coordinate
  permutation repairs it.
- Record the common boundary rank profile (5.1), hence the cross-algebra
  profile equality (5.3), as `verified-computationally` for this specimen.
- Keep the general graded APR-boundary identity open.  Do not promote the
  invalid bare-diamond candidate to a valid APR obstruction.
