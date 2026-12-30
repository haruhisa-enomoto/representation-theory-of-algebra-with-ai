Date: 2026-07-12 18:17 JST
Agent: codex
Type: proof

# Corank 4: independent acyclic audit and the marked-hook inclusion--exclusion reduction

This is progress in the approved codex corank-4 campaign.  It uses the
factor-ladder theorem independently audited in
`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md` and
audits the new stratum results in
`2026-07-12-1757-claude-kill-structure-and-j2-theorem.md` and
`2026-07-12-1809-claude-j1-acyclic-typology.md`.  As throughout those notes,
`D` is the deleted four-set, `P_D=D\cap P`, and a rooted set is **killed** if
some factor-ladder dies before reaching `P_D`.

## 1. Marked mesh hooks

A **marked right hook** in a rooted four-set `D` is a triple of distinct
members

```text
x -> u -> w,        tau(w)=x,
N^-(u) cap D = {x}, N^-(w) cap D = {u}.                 (H)
```

The mesh at `w` supplies the first arrow from the second one: equivalently,
the two consecutive arrows are the mesh hook based on the intrinsic arrow
`x -> u`.

**Lemma H0 (a mark kills).**  Every rooted `D` containing (H) is killed.

Proof.  The ladder starting at `w` begins

```text
Y_0=w,  Y_1=u,  Y_2=(theta-bar(u)-tau-bar(w))_+=(x-x)_+=0.
```

It therefore dies without meeting a deleted projective (in particular `w`
cannot itself be projective because `tau(w)` is defined). ∎

## 2. Acyclic hook theorem

**Theorem H1.**  Let `D` be a rooted four-set whose induced arrow digraph is
acyclic.  Then `D` is killed if and only if it contains a marked right hook.

Proof.  Lemma H0 is the reverse implication.  For the forward implication,
strata `|P_D| >= 3` cannot be killed: with three projectives the sole
nonprojective is covered at its first nonzero ladder layer.  In stratum 2,
the direct two-nonprojective ladder calculation gives

```text
D={P,P',y,z},  tau(z)=P,  in_D(y)={P},  in_D(z)={y};
```

acyclicity removes the back-arrow alternative.  Thus `(P,y,z)` is (H).

It remains to reproduce the stratum-1 calculation, rather than assume the
new note.  Write `D={P,a,b,c}` and take a dead `w`.  Its ancestor cone has
size at least 3.  If it has size 3, say `P -> u -> w`, then

```text
Y(w): w, u, (P-tau(w))_+;
```

so death is equivalent to `tau(w)=P`, and `(P,u,w)` is (H).  The fourth
vertex lies outside this cone and does not change the run.

If the cone has size 4, a dead endpoint cannot have two independent
projectively fed channels: at layer 2 their two copies of `P` precede a
subtraction of multiplicity at most one, leaving `P`.  With three
nonprojectives, the only other acyclic two-feeder shape has one feeder below
the other; its layer 2 is `{P}+{u}-tau(w)`, and each possible internal value
of `tau(w)` leaves a projective either at that layer or the next (tau
injectivity excludes subtracting the same projective twice).  Hence the
feeding cone is the single-fed chain

```text
P -> u1 -> u2 -> u3,
in_D(u1)={P}, in_D(u2)={u1}, in_D(u3)={u2}.
```

The ladder of `u3` reaches `P` unless `tau(u3)=u1` or `tau(u2)=P`.
In the first case `(u1,u2,u3)` is (H); in the second `(P,u1,u2)` is (H).
The other internal tau values are excluded by a loop, acyclicity, or tau
injectivity.  This exhausts the four vertices. ∎

This independently reproduces the logical content of the acyclic `j=1`
typology (the `F-A` and `F-CHAIN` families) and the acyclic part of `J2`.
As an adversarial check, I exhaustively enumerated the induced four-vertex
digraph/internal-tau possibilities satisfying loop-freeness, tau
injectivity, the internal mesh equations, and Lemma D; every acyclic killed
pattern obeyed H1.  This check is diagnostic only and is not used above.

## 3. Multiplicity and the rigid overlap

Let `m(D)` be the number of marked right hooks in an acyclic rooted
four-set.

**Lemma H2.**  If `D` is acyclic, then `m(D)<=2`.  Moreover `m(D)=2` if and
only if, after relabelling,

```text
D={P,u1,u2,u3},
in_D(u1)={P}, in_D(u2)={u1}, in_D(u3)={u2},
tau(u2)=P, tau(u3)=u1.                                (B)
```

Proof.  The stratum-2 hook uses both nonprojectives and is unique.  In
stratum 1, the cone-size-3/sibling family has one hook: a second sibling
hook with the same tau target is forbidden by tau injectivity, while a
multi-fed sibling cannot be a hook endpoint.  In the full-chain family the
only possible hook endpoints are `u2` and `u3`, with precisely the two tau
equalities displayed in (B).  Thus there are at most two, and both occur
exactly in (B). ∎

Consequently, writing `K_4^ac` for the number of acyclic rooted killed
four-sets, `W_4^ac` for their marked-hook incidence count, and `B_4^ac` for
the number of rigid double configurations (B), one has the exact
inclusion--exclusion identity

```text
K_4^ac = W_4^ac - B_4^ac.                              (IE-H)
```

This is the useful unstratified organization: a boundary hook
`P -> y -> tau^{-1}P` may take either a spectator projective (the `j=2`
family) or a rooted nonprojective fourth vertex (the `j=1` sibling/chain
families).  Thus the previously observed `j=2`/`j=1` compensation is built
into one marked incidence rather than being paired after separate formulas.

## 4. Exact remaining gaps

Theorem H1 is deliberately only acyclic.  Abstract mesh-consistent cyclic
patterns can have quantitative ladder cancellation at a multi-fed
tau-fixed vertex without any mark (H); AR-realizability is therefore
load-bearing in any extension.  The realized cyclic residue must either be
shown to satisfy the hook theorem by a complete AR-quiver exhaustion, or be
added as an explicit correction.

Even after that extension, the campaign still needs reversal of the marked
incidence and its overlap:

```text
W_4(Gamma)=W_4(Gamma*),   B_4(Gamma)=B_4(Gamma*).
```

The tempting pointwise swap across a hook is not valid on arbitrary
translation quivers.  It must not be promoted without an AR-realizability
argument or a genuine aggregate wall-orbit proof.  This is now the focused
counting wall; (IE-H) is not claimed as completion of the target.

## Proposed ledger changes

None applied without owner instruction.  If later recorded as intermediate
progress: add Theorems H1/H2 and (IE-H) to the corank-4 frontier, with the
cyclic hook-exhaustion and the two reversal identities explicitly open.
