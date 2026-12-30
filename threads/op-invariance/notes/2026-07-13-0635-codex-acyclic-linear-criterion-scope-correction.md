Date: 2026-07-13 06:35 JST
Agent: codex
Type: correction

# Scope correction: the acyclic linear criterion is proved in AR/strict-factor scope, not for every synthetic TQ

## 0. Correction

This note corrects the theorem scope in
`2026-07-13-0625-codex-acyclic-tq-linear-green-and-e1-audit.md` before
handoff.  Its computation, sectional-diamond counterexample, direct-sum
statement, and ordered E1 audit are unchanged.  The claimed proof of the
pure translation-quiver implication

```text
ladder coverage  =>  positive linear wall vector
```

used a circular strictness step and does not establish that implication for
an arbitrary synthetic acyclic translation quiver.

The corrected theorem is:

> **Theorem AG-AR (acyclic AR linear criterion).**  Let `A` be a basic
> representation-finite algebra over an algebraically closed field whose AR
> quiver is acyclic.  For `D subset ind A`, define the triangular vector
> `g_D` exactly as in the 06:25 note: old projective defect one, new factor
> projective defect zero, and the factor mesh recurrence elsewhere.  Then
>
> ```text
> ind A - D is quotient-closed
>    iff g_D(x)>0 for every x in D.                    (AG-AR-Q)
> ```
>
> Dually, submodule closure is equivalent to positivity of the reversed
> injective-wall solve.

For an arbitrary finite acyclic translation-incidence quiver, the following
one-sided implication is proved:

```text
g_D>0  =>  D is ladder-covered.                        (AG-pure-one-side)
```

The converse in pure TQ scope is only verified computationally on the exact
36,083,120 subset-side scope, not proved.

## 1. The circular step

The 06:25 note took

```text
c(x)=sum_(P old deleted projective) dim C_D(P,x)>0
```

from ladder coverage.  Evaluation of a right tau-sequence gives

```text
c(x)-c(theta x)+c(tau x)
  = dimension of the kernel of Hom(P,tau x)->Hom(P,theta x) >=0.     (1.1)
```

At a nonprojective vertex, Iyama's definition of a **right additive**
function requires equality, not merely nonnegativity.  Equality in (1.1) is
exactly the monicity/strictness issue one was trying to prove.  Therefore
Theorem XBA `(4)=>(3)` cannot be invoked from coverage alone in a generic
mesh category.  The 06:25 Sections 1.2 and the pure scope of its Theorem AG
must be read as withdrawn.

This is not a computational defect: the program compares the two predicates
literally and still reports zero misses.  It is a proof-scope defect.

## 2. Proof of the corrected AR theorem

Fix `D`, put `K=ind A-D`, and let

```text
C_D=(mod A)/[add K].
```

Because the ambient AR quiver is acyclic, the factor Euler system is
topologically triangular and has a unique solution with the prescribed old
projective defects.

### Quotient closure implies `g_D>0`

By the independently audited factor-ladder law, quotient closure is
equivalent to every factor ladder reaching an old deleted projective.  More
importantly for the present step, quotient closure makes `add K` right
rejective.  Iyama's factor/rejectivity theorem makes `C_D` right strict; a
finite artinian right strict tau-category is strict.  The exact handedness
and source passages were audited in
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md` and used again
in the proof of the ambient principal-cone criterion
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md`.

In the strict factor, the first map in every right tau-sequence is monic.
Consequently

```text
c(x)=sum_(P old deleted projective) dim C_D(P,x)
```

satisfies the exact mesh equations, with defect one at old projectives and
zero at new projectives.  Acyclic triangular uniqueness gives `c=g_D`.
The ladder law gives `c(x)>0` for every `x`, hence `g_D>0`.

### `g_D>0` implies quotient closure

If `g_D>0`, no selected nonprojective can have zero internal middle.  The
linear equations therefore make `g_D` a positive **right additive**
function: equality holds at every factor nonprojective; factor-projective
defects are zero or one.  Iyama Theorem XBA `(4)=>(3)` makes `C_D` strict.

In a strict artinian factor, the old-projective Hom-length vector satisfies
the same triangular system, so it equals `g_D`.  Positivity says that every
factor object receives a nonzero morphism from an old deleted projective.
Iyama's radical-layer formula then says every factor ladder hits the old
wall.  The factor-ladder law gives quotient closure.  This proves
`(AG-AR-Q)`; the opposite algebra proves the S statement.

## 3. What remains true in pure TQ scope

The second half of the preceding proof does not use ambient module
rejectivity.  For the mesh category of any finite acyclic TQ, a positive
triangular vector is a right additive function, hence forces strictness and
ladder coverage.  Thus `(AG-pure-one-side)` is valid.

The missing converse can be isolated exactly:

> **Pure strictness gap.**  If every old-wall ladder in a finite acyclic
> factor mesh category is covered, must the factor be right strict?

A positive answer proves the full pure criterion.  This is weaker-looking
than profile equality but is not supplied by the Hom nonvanishing argument:
the kernel term (1.1) is the obstruction.  The exhaustive binary and
multiplicity-two computations found no counterexample, so this is a concrete
next structural question rather than a refutation.

The reversal-invariant profile theorem remains still further away: even in
AR scope, after `(AG-AR-Q/S)` one must prove equidistribution of positive
right- and left-wall supports.  No such bijection is claimed here.

## 4. Unchanged certified work

The following parts of the 06:25 note remain valid without modification:

1. exact agreement of linear and ladder predicates on 36,083,120
   subset-side checks, now status `verified-computationally` in pure scope;
2. the six-vertex sectional-path diamond counterexample and its minimal
   `n<=5` audit;
3. direct-sum profile multiplicativity and the corollary for disjoint unions
   of one-tau-component systems;
4. A3/D4 handedness controls;
5. the exhaustive ordered E1 audit: 184,608 defined raw matrices, 48,947
   CBHR matrices, 5,520 A0--A4 matrices, and eight positive-additive/H1-H2
   matrices, all equal, with only two non-CBHR undefined raw cases.

## Proposed ledger changes

None without owner instruction.  If this work is recorded, cite this
correction together with the 06:25 note and enter only:

1. `(AG-AR-Q/S)` as `proved/agent`;
2. `(AG-pure-one-side)` as `proved/agent`;
3. the pure converse as `verified-computationally` on the exact stated scope,
   not proved;
4. the sectional-path shortcut as refuted and the ordered E1 census at its
   exact scope.
