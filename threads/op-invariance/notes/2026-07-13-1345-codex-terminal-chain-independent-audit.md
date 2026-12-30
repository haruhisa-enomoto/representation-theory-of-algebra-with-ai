Date: 2026-07-13 13:45 JST
Agent: codex
Type: proof

# Independent audit of the terminal walk-chain peeling theorem

## Verdict

The theorem and proof in
`2026-07-13-1340-codex-terminal-walk-chain-peeling-theorem.md` pass an
independent audit in the stated **directed-peelable** scope.  Over an
algebraically closed field, if the maximal hereditary walk-lines form the
ordered chain

```text
W_1 --H_1-- W_2 --H_2-- ... --H_(r-1)-- W_r,
```

the two overlaps incident with each middle line are vertex-disjoint, and at
every recursive junction the old and new exterior arrows are

```text
old -> z -> new
```

with that turn killed, then

```text
R_Q(A;q)=R_S(A;q)
 = product_i [|W_i|+1]!_q / product_i [|H_i|+1]!_q.       (0.1)
```

The load-bearing extension beyond the two-walk theorem is correct: the
outgoing-cut rows at `H_1` are invisible to the **whole residual chain**, not
only to the next hereditary line.  Consequently the valid
source-deletion-support theorem composes with a continuation-valued gate
lemma.  The proof does not use the false generic braid/carrier composition
superseded in the earlier parabolic-gate notes.

The directed attachment hypothesis is essential to this proof.  It ensures
that the leaf `W_1` is the entering line at `H_1`; an arbitrary choice of the
opposite local sense would require a separate mirrored or two-boundary
parabolic lemma.  No such broader assertion is made in the 13:40 theorem.

## 1. String and walk-cover scope

At each junction there are three arms.  The two allowed continuations are
the old-overlap continuation in `W_i` and the overlap-new continuation in
`W_(i+1)`; the old-new turn and its inverse string word are forbidden by the
single monomial relation.  Thus the maximal strings are precisely the
displayed `W_i`.

The underlying quiver is a tree.  A reduced string walk on a tree cannot
repeat an edge, so there is no band and only finitely many strings.  Hence
the algebra is representation-finite, every indecomposable is the thin
interval on a subpath of some `W_i`, and

```text
ind W_i intersect ind W_(i+1)=ind H_i,
ind W_i intersect ind W_j=empty for |i-j|>1.              (1.1)
```

The disjointness of `H_(i-1)` and `H_i` inside a middle line excludes triple
intersections.  It also ensures that every module on `W_j`, `j>=3`, has
support disjoint from `H_1`.  These are exactly the facts later used in the
gluing and continuation arguments; no unproved claim that all string-algebra
walk covers have this form is being made.

## 2. Fiber-product gluing is direct-sum safe

Put `U=W_1`, `H=H_1`, and let `B` be the residual chain.  A map between an
interval on `U` and an interval in `B` has vertexwise image supported on
`H`: later lines are disjoint from `U`, while `U` and `W_2` meet exactly in
`H`.  Its image, viewed as an `H`-module, decomposes into interval modules.

Suppose quotient-closed systems `C_U` and `C_B` agree on `ind H`, and let

```text
direct sum_(s) X_s ->> Y                                  (2.1)
```

be an epimorphism with every `X_s` in their union.  If `Y` lies on `U`,
replace every component coming from a `B`-source by its image.  Each
indecomposable image summand is a quotient of that source, hence belongs to
`C_B`; it is an overlap module, so agreement puts it in `C_U`.  Equation
`(2.1)` is now an epimorphism from `add C_U`, and quotient closure gives
`Y in C_U`.  The same argument with the sides exchanged handles a target in
`B`.  This proves, for arbitrary finite direct sums,

```text
L_Q(A)=L_Q(U) times_(L_Q(H)) L_Q(B).                      (2.2)
```

Restriction in the other direction is valid because each line/subchain
module, map, and vertexwise epimorphism remains the same ambient module,
map, and epimorphism.  Thus no single-indecomposable quotient surrogate is
being used.

For `E in L_Q(H)`, define

```text
Sigma_B(E)={T subset ind B-ind H : E union T in L_Q(B)}.  (2.3)
```

A leaf state `C` with literal restriction `F=C intersect ind H` contributes

```text
q^|C| sum_(T in Sigma_B(F)) q^|T|.                        (2.4)
```

The exponent has no overlap correction because `T` omits `ind H`.

## 3. Continuation gate invisibility

Write the oriented overlap as `z_1,...,z_e`, with `z_1` the junction, and
put

```text
D_eta={[i,j]:i>1 and z_i -> z_(i-1)},
B_eta=ind H-D_eta.                                        (3.1)
```

Every prefix `P_j=[1,j]` lies in `B_eta`.  I checked the two map claims used
in the continuation lemma.

First,

```text
Hom(D_eta, ind B-ind H)=0.                                (3.2)
```

For a crossing interval on `W_2`, the morphism equation at the outgoing
left cut `z_i->z_(i-1)` kills the component at `z_i`, and the identity maps
on the common connected support propagate the zero.  Pure exterior
intervals are disjoint.  Intervals on `W_j`, `j>=3`, are also disjoint from
`H` by `(1.1)` and the disjoint-interface hypothesis.

Second, a crossing interval `X` on `W_2` has the canonical quotient

```text
X ->> P_j=[1,j]                                           (3.3)
```

obtained by killing its exterior arm.  This is a quotient for arbitrary
internal arm orientations because the fixed boundary arrow is
`z_1->exterior`.  Every map from `X` to an `H`-module factors through
`(3.3)`.  Pure exterior and later-line modules have no map to `H`.

Now let `E,E' in L_Q(H)` agree on `B_eta` and fix `T` as in `(2.3)`.  If a
crossing `X in T` has `P_j` absent, both `E union T` and `E' union T` fail
quotient closure.  If all such prefixes are present, every map from
`add T` to an overlap target factors through `add E` and through `add E'`;
the already quotient-closed overlap systems therefore handle every joint
epimorphism to an overlap target.  For an exterior target, `(3.2)` removes
the whole `D_eta` contribution to its trace, so the traces generated by the
two unions are identical.  Target membership outside `H` is the same set
`T`.  Hence the two unions are simultaneously quotient-closed and

```text
Sigma_B(E)=Sigma_B(E').                                  (CGI)
```

This targetwise trace argument explicitly includes quotients of arbitrary
direct sums.

## 4. SDL, grading, and induction

After equiorienting the leaf exterior arm toward `H`, let `w` be its ORT
label and write its length-additive left-parabolic decomposition as

```text
w=tilde(u)x,
u in S_(e+1),  x in ^J S_(|W_1|+1).                      (4.1)
```

I independently checked the relevant source-deletion proof chain in
`2026-07-13-1630-codex-sdl-ar-heap-proof.md`,
`2026-07-13-1632-codex-sdl-source-and-pseudoline-audit.md`, and
`2026-07-13-1635-codex-sdl-adversarial-self-audit.md`.  Pulling an erased
source pseudoline past a stationary overlap root uses a braid only in the
AR-heap order `A,H,B`; the interval exact sequences order the triple this
way exactly at an outgoing `L` cut.  Repeated deletion introduces no new
mutable row because every cut in the equioriented entering arm is `R`.
Thus, for the literal leaf restriction `F_w` and the overlap ORT state
`E_u`,

```text
F_w intersect B_eta=E_u intersect B_eta.                 (SDL)
```

Combining `(SDL)` with `(CGI)` gives literal continuation equality

```text
Sigma_B(F_w)=Sigma_B(E_u).                               (4.2)
```

The ORT complement degree splits as

```text
|C_w(W_1)|=|E_u|+(Delta-ell(x)).                         (4.3)
```

Substitution into `(2.4)` therefore yields

```text
R_Q(A;q)
 = ([|W_1|+1]!_q/[|H_1|+1]!_q)
   sum_u q^|E_u| sum_(T in Sigma_B(E_u))q^|T|
 = ([|W_1|+1]!_q/[|H_1|+1]!_q) R_Q(B;q).                (4.4)
```

The first factor is the palindromic complementary-length polynomial of the
type-`A` parabolic quotient.  The second equality uses the ORT bijection
`u <-> E_u` for `H` and is an ordinary enumeration of `L_Q(B)`, not an
OP-strength residual identity.

The same-`w` preprojective-ideal/split-map proof in
`2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md` preserves
both `|C_w|` and the complete literal restriction to `H` when only internal
leaf-arm arrows are changed.  Since `(2.4)` is an arbitrary functional of
that restriction, `(4.4)` holds for all allowed internal leaf orientations.

Deleting `W_1` leaves another terminal walk chain with the same directed
attachment convention.  Iterating `(4.4)` proves the Q formula `(0.1)`.

## 5. Opposite-side audit and exact scope

In the literal opposite, the local zero turn becomes

```text
original new -> z -> original old.
```

Ordering the opposite walk-lines as

```text
W_r^op,...,W_1^op
```

therefore restores the same old-entering/new-leaving convention at every
junction.  Terminality, overlap sizes, and disjointness are unchanged.
Applying the proved Q formula to this reversed chain and using module
duality gives

```text
R_S(A;q)=R_Q(A^op;q)=R_Q(A;q).                           (5.1)
```

No self-opposite identification or pointwise Q/S bijection is used.

The proof does not cover a chain with arbitrary local attachment senses,
intersecting consecutive interfaces, a branching nerve, triple overlaps,
self-overlaps, or cycles.  In particular, it proves a genuine directed
multi-walk sector of the uncrossed nerve formula, not the whole row-24
conjecture.

## Proposed ledger changes

None without owner instruction.  If the terminal walk-chain theorem is
recorded, the independent audit supports status `proved/agent`; cite the
13:40 theorem, this audit, the valid SDL proof/audits, and the terminal
full-fiber wash.  Keep arbitrary-sense and branching multi-walk assembly
open.
