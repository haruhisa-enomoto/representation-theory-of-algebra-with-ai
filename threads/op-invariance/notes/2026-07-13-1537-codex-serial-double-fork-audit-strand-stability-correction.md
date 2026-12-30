Date: 2026-07-13 15:37 JST
Agent: codex
Type: correction

# Mandatory correction: serial strand stability is not proved by the finite smoothing table

## Verdict

The unbounded theorem claimed in
`2026-07-13-1533-codex-serial-double-fork-formula-independent-audit.md`
is **not proved**.  Its Section 3.3 makes an unjustified composition step.
The correct status is:

1. the finite `18`-state local square table, its null relation, and the
   minimal smoothing identities are exact;
2. the deletion channel `[3]!J_X=T_3` is valid for every serial length;
3. the leaf-rotation channel `[4]!J_Y=T_4` is verified entrywise after
   `r=0,1,2` extensions (respectively `18,72,360` exposed row states), but
   its stability under an arbitrary number of inserted serial strands is
   open;
4. consequently the displayed closed formula and graded OP are exact
   computational statements for `0<=r<=3`, not an audited all-`r` theorem;
5. the four exterior arm positions agree in the exact `r=2` control, but
   the four-position class theorem and the transpose argument in Section 5
   of the 15:33 note are conditional on the same missing strand-stability
   lemma.

## The exact gap

The finite identity is

```text
[4]!_q J_Y=T_4                                           (1.1)
```

on the exposed minimal `A_2` boundary, and it remains true in the bounded
extensions just listed.  It is tempting to regard the insertion of an
exterior pseudoline as ordinary precomposition by one common boundary
operator.  That is not automatic.  The new pseudoline crosses wires on the
far side of the exposed `A_2`; those crossings label all new intervals that
span from the serial prefix into the square.  The compressed 18-state
boundary tensor does not visibly remember their complete carrier data.
Therefore equality of the compressed local matrices need not be stable
under strand insertion.

This is not merely a request for nicer exposition.  Deleting the first
serial vertex from the exact `Y`-channel states gives highly nonuniform
fibers.  Already from `r=1` to `r=0` there are nine distinct fiber rank
polynomials rather than a uniform chain `[7]_q`.  Thus the all-`r`
multiplier cannot be justified by a pointwise deletion-fiber argument.
Likewise, conditioning on the two full row states makes the proposed
smoothing identity false; smoothing appears only after the one-vertex row
extensions hidden by the exposed boundary have been summed.

The missing statement must be proved in one of the following genuinely
strong forms:

```text
(a) a strand-stable identity in a faithful weighted 0-Hecke/sorting
    operator representation, including every emitted spanning-root bit;

(b) a parabolic decomposition which evaluates the aggregate Y moment for
    every r without assuming uniform deletion fibers; or

(c) a direct ranked closure-system/rejective equivalence giving
    [4]!J_Y=T_4 for arbitrary serial prefixes.             (1.2)
```

Checking the six local carrier orders or the 18 compressed boundary states
does not by itself establish any of `(1.2)`.

## What remains as a valid reduction

If the strand-stability lemma `(1.1)` is proved for all `r`, then the rest
of the 15:33 calculation is sound.  With the exact column null relation

```text
q^2J_Z+[2]J_X-[3]J_Y=0
```

and the short-fork weights `[3]!(1,q^2,q)`, it gives

```text
qR_Q(A_r;q)=P_4(r;q)-P_3(r;q),                            (2.1)
```

where the already proved two-walk theorem evaluates

```text
P_4(r;q)=[6]_q[r+6]!_q,
P_3(r;q)=[5]_q[r+5]!_q.                                  (2.2)
```

Equations `(2.1)--(2.2)` yield

```text
R_Q(A_r;q)
 =[r+5]!_q([6]_q[r+5]_q+q^4)
 =[r+5]!_q([5]_q[r+6]_q+q^4[r+1]_q).                    (2.3)
```

The normalized minimal-square transpose would then transport the same
open identities to the literal opposite and to the other two arm positions.
Thus `(2.3)` is a sharp conditional target, not lost work; only the
strand-stability input is missing.

## Proposed ledger changes

None.  Do not record the 15:33 all-`r` theorem or four-position theorem.
The certified finite local identities and bounded checks may be cited as a
conditional two-channel reduction; the arbitrary serial leaf-rotation
identity remains open.
