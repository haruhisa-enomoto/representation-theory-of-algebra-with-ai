Date: 2026-07-13 00:15 JST
Agent: codex
Type: handoff

# Corank-four clipped chain gate: exact rectangle, active-flow form, and the ambient collision obstruction

This note attacks only the nonperiodic chain-to-chain residue isolated in
`2026-07-12-2224-codex-periodic-d5tau-and-exact-chain-residue.md`.  It starts
from that Codex state and does not use the later Claude corank-four completion
claims.  The outcome is a sharper reduction and a literature audit, **not** a
proof of the two completion identities or of corank four.  No genuine AR
counterexample to the identities was found.

## 1. Exact decorated rectangle

Let the hook and satellite chain sigma-orbits have occurrence words

```text
beta_e=(y_{e+1}->y_e),       0<=e<L,
gamma_f=(x_{f+1}->x_f),      0<=f<M,
tau(y_e)=y_{e+2},            tau(x_f)=x_{f+2}.
```

For a Q descent event, the marked satellite arrow is

```text
q_Q=(y_{L-2}->y_L)=gamma_f
```

at decorated hook occurrence `e=L`.  Its Lemma-DR component is the diagonal

```text
(gamma_f,L), (gamma_{f-2},L-2), ... .                 (1)
```

Consequently:

- if `L` is even and `f>=L-2`, (1) reaches occurrence `2` and is the through
  row `T`;
- otherwise it first reaches `gamma_0` or `gamma_1`, and is respectively
  `A_0` or `A_1` (the subscript is `f mod 2`).

On the S side, after transposing its arrows into the original orbit space, the
mark is

```text
q_S=(y_0->y_2)=gamma_g
```

at occurrence `e=2`, and its forward component is

```text
(gamma_g,2), (gamma_{g+2},4), ... .                   (2)
```

It is through when it reaches `e=L`; otherwise it terminates at
`gamma_{M-2}` or `gamma_{M-1}`, giving `B_0` or `B_1`.  Reversal of the
satellite word crosses the wall labels:

```text
gamma_0 <-> gamma_{M-1},       gamma_1 <-> gamma_{M-2}.
```

Thus the desired strict completion really is the parity-refined statement

```text
#A_0=#B_1,                    #A_1=#B_0.              (3)
```

This derivation uses decorated occurrences throughout.  Repeated bare modules
do not collapse two cells of the rectangle.

## 2. Equivalent odd-strand flow formulation of the scalar residue

There is a useful coarser description which exposes what strict completion
must prove.  Decompose the vertices into components of the partial permutation
`tau`.  Call such a component **active** if it contains an ascent arrow

```text
z -> tau(z).
```

Two mesh rotations propagate this arrow along every defined translate in that
tau-component.

For every odd chain sigma-orbit `O=(y_0,...,y_L)` with `L>=5`, form a directed
edge

```text
[the tau-component containing y_{L-1}]
       ---> [the tau-component containing y_1].       (4)
```

The left endpoint contains the projective wall and the right endpoint contains
the injective wall.  Since `L` is odd,

```text
Q mark d_Q=(y_{L-4}->y_{L-2}) exists
    iff the target of (4) is active,

S mark q_S=(y_0->y_2) exists
    iff the source of (4) is active.                  (5)
```

For even `L`, the two marked positions lie in the same tau-component, and
mesh rotation already carries one ascent mark to the other.  Hence the entire
remaining scalar nonperiodic burden can equivalently be written

```text
sum_{T active} indeg_{G_odd}(T)
  = sum_{T active} outdeg_{G_odd}(T),                 (6)
```

where `G_odd` consists of the eligible odd sigma chains (4).  The two rows in
(3) refine (6) by the two satellite-wall parities.  Equation (6) is still a
target-strength gap, not a proof, but it isolates the desired theorem as a
zero-flux law for the ascent-active tau-components rather than an unspecified
"spiral pairing."

## 3. The folded lollipop is the minimal nontrivial warning

In the 16 fixed genuine meshes of
`data/op-invariance/ladder_law_full_verification_v1.json`, the only clipped
chain-to-chain descent event occurs in `lollipop_dual`.  Its hook and satellite
are the same folded occurrence word

```text
[4,2,6,4,5,6,1,5],       L=M=7.
```

The Q event is an `A_0` component

```text
(gamma_0,3), (gamma_2,5), (gamma_4,7),                (7)
```

whereas the reversed S event, read in the original rectangle, is the `B_1`
component

```text
(gamma_2,2), (gamma_4,4), (gamma_6,6).                (8)
```

Both sides contribute one, so this is not a counterexample.  It does show why
the missing proof cannot say that the two marks lie in the same DR component:
(7) and (8) are distinct decorated components, even though the folded word
reuses bare vertices and satellite arrows.  Any completion operation must pass
between components while retaining their decorated multiplicities.

A scratch scan also rebuilt the first 150 rows of the established gentle
census in three batches.  Every computed ordered `D5tau` matrix agreed with
its dual; the nonzero events outside the lollipop control in those batches had
cyclic satellite orbits and therefore belonged to the already proved periodic
sector.  This scan produced no permanent data/result pair and is mentioned
only as the exact scope of the counterexample search, not as a recorded
computational theorem.

## 4. What Lemma AO gives, and what it does not

Lemma AO (`2026-07-12-2025-codex-ascent-overhang-lemma.md`) proves a genuine
strict AR fact: an aligned alternative ascent branch cannot terminate as an
injective at the far wall; an overhang arrow must exist.  Applied to a clipped
rectangle, this is the necessary **existence** input for continuing across a
satellite wall.

It does not establish all of the following additional assertions needed for
(3):

1. the forced overhang belongs to an eligible `D5tau` component at the crossed
   wall, rather than to another ambient branch;
2. that component is unique as a decorated occurrence component;
3. different `A_r` components cannot collide with the same `B_{1-r}` component
   after a fold or an identification of ambient modules;
4. every `B_{1-r}` component is obtained (surjectivity);
5. if the ordered-orbit refinement is desired, the hook and satellite orbit
   labels are preserved with their actual multiplicities.

Call these five assertions together the **ambient clipped-ladder collision
lemma**.  This is the exact remaining hypothesis behind the proposed strict
completion.  Merely reflecting the displayed strip proves none of (1)--(5).

## 5. Literature audit: why the attractive tools stop at this gate

Ringel--Vossieck, *Hammocks*, Corollary 2, proves that the opposite of an
abstract finite left hammock is again a left hammock with the same hammock
function (`references/derived/text/ringel-vossieck-hammocks.txt`, lines
101--130).  Corollary 5 gives a nondegenerate source--sink composition pairing
in its mesh category (same file, lines 195--213).  These are highly suggestive
for (6), but they do not embed the abstract opposite hammock back into the same
ambient AR quiver.  The two-orbit rectangle here is generally neither a full
predecessor-closed hammock nor vertex-simple.  In particular, the theorem does
not identify (7) with (8), or control which ambient branches are identified
when a completion is glued back into `Gamma_A`.

Iyama's invertible ladders do retain direct-sum multiplicities and reverse a
complete ladder: see *tau-Categories I*, Section 6 and Proposition 6.2
(`references/derived/text/iyama-tau-categories-i.txt`, lines 1107--1170 and
1239--1265), and the Nakayama-pair diagram in *tau-Categories II*, Section 2.1
(`references/derived/text/iyama-tau-categories-II.txt`, lines 499--540).
This offers a plausible route to collision control.  To apply it, however, one
must first prove that a clipped decorated component is a specified direct
summand of the relevant essential ladder and that inversion sends that summand
to the crossed endpoint component.  Iyama's recursion controls the complete
objects/radical layers; it does not canonically label ambient DR components,
and its positive-part/truncation steps may combine several branches.  Proving
the required summand identification and absence of mixing is precisely the
ambient collision lemma above, not a consequence that can simply be cited.

## 6. Verdict

- No genuine AR counterexample to (3) was found.
- The lollipop confirms both identities in the one available clipped battery
  case, but refutes a same-component or bare-vertex reflection proof.
- Lemma AO supplies existence of an overhang, not uniqueness, collision
  control, or decorated surjectivity.
- Abstract hammock opposition and invertible-ladder reversal remain promising
  techniques, but neither presently closes the ambient collision lemma.
- Therefore `#A_0=#B_1`, `#A_1=#B_0`, B4 balance, and corank four remain open.

## Proposed ledger changes

None without owner instruction.  If this reduction is later recorded, retain
the two completion identities and corank four as `open`; cite the active-flow
form (6) and the lollipop components (7)--(8) as the exact handoff, not as a
proof.
