Date: 2026-07-17T17:05:38+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-zero-flux
Strand: Coxeter/mesh injectivity
Related strands: representation-directed-green-duality, killed-green-duality, mesh-pivots

# Graded OP for representation-directed algebras: proof synthesis

## The theorem

Let `A` be a basic finite-dimensional representation-directed algebra over
an algebraically closed field.  Then the quotient-closed and
submodule-closed additive subcategories of `mod A` have the same rank
enumerator.  Equivalently, if `N=|ind(mod A)|`, then

```text
R_Q(A;q)=R_S(A;q).
```

More precisely, there is a finite simple graph `Delta`, a Coxeter system
`W=W(Delta)` (possibly infinite), and a reduced word `R` of length `N`
spelling an element `w_A in W` such that

```text
R_Q(A;q)=R_S(A;q)=sum_(u <= w_A) q^(N-l(u)).               (0.1)
```

Here `<=` is Bruhat order.  Quotient-closed subcategories correspond to
complements of the greedy-left reduced supports of the elements
`u<=w_A`; submodule-closed subcategories correspond to complements of the
greedy-right supports.  Thus the resulting graded bijection is

```text
Gamma_0 - left_R(u)  |->  Gamma_0 - right_R(u).            (0.2)
```

The Coxeter group in (0.1) need not be finite.  For example, the
radical-square-zero linear Nakayama algebra on five simples produces the
affine `D4` orbit graph.  Only the principal interval `[e,w_A]` is finite.

The detailed ingredients were proved separately in the notes cited below.
This note checks their interfaces, removes the last global-embedding import,
and records the resulting unconditional chain.

## 1. Intrinsic orbit ladders

Let `Gamma` be the Auslander--Reiten quiver of a connected
representation-directed algebra.  It is finite and acyclic, every
nonprojective mesh has nonzero middle, and it has no multiple arrows by
ASS, *Elements I*, Proposition IV.4.9.  The translation pairing partitions
the arrows into finite alternating ladders.  Each ladder has a unique
representative

```text
x -> p
```

whose head `p` is projective.

There is neither a loop nor a pair of parallel ladders between two
`tau`-orbits.  For the parallel case, suppose `x->p` and `y->p` are the
terminal representatives and `y=tau^(-d)x`, `d>=1`.  Nonzero middles give a
path `x -> ... -> y`.  Since `tau^(-1)x` exists, translation incidence
applied inversely to `x->p` gives `p->tau^(-1)x`.  Hence

```text
p -> tau^(-1)x -> ... -> y -> p
```

is an oriented cycle, a contradiction.  A loop is excluded in the same
way.  Thus the orbit graph `Delta` is simple.

If its two adjacent orbits are indexed from their projective ends, their
unique ladder has, after a shift, precisely the arrows

```text
a_r -> b_r -> a_(r+1)
```

whenever the displayed vertices exist.  The union of the two orbits is
totally path-ordered; its binary occurrence word alternates except for
possible initial and terminal constant runs.  In particular:

- equal or adjacent orbit labels are path-comparable;
- between consecutive occurrences `tau z,z`, the occurrences of every
  adjacent label are exactly the middle terms of the mesh ending in `z`;
- if such a middle is missing, the whole adjacent orbit lies on one side of
  that mesh window.

These local statements replace every use of the earlier global embedding
assumption `[SI]`.  No globally consistent height around a cycle of the
orbit graph is required.  The full proof is
`2026-07-17-165322-local-two-orbit-ladders-remove-global-si.md`.  The
independent note
`2026-07-17-165403-intrinsic-two-orbit-ladder-removes-si.md` audits the
downstream uses; it is a second account of the same theorem, not a separate
advance.

## 2. The split word and graded `gamma1`

Choose any linear extension of the arrow order of `Gamma`, and label a
vertex by its `tau`-orbit.  The resulting mesh word is `R`.  Incomparable
vertices have distinct nonadjacent labels, so changing the linear extension
only commutes adjacent commuting generators.  All Coxeter data below are
therefore order-independent.

Let `D` be a set of deleted vertices and suppose its old-label subword is
reduced.  Split every old `tau`-orbit at vertices outside `D`; the maximal
selected runs are the new labels.  Connect two run labels exactly when an
inherited AR arrow joins them, and call the resulting graph `Delta_D` and
word `R_D^split`.

The intrinsic ladder theorem supplies the two local inputs in
`2026-07-17-160743-split-orbit-reduction-interval-alternating-frontier.md`:

1. `R_D^split` is reduced in `W(Delta_D)`.  First use the complete blow-up
   graph and map every split generator to its old generator; length cannot
   drop because its image is the old reduced `D`-word.  Every nonactual
   blow-up edge joins two occurrence blocks which are separated in the
   ladder order, so the separated-edge lemma deletes it without destroying
   reducedness.
2. `R_D^split` is interval-alternating and its local word-mesh matrix is the
   principal AR mesh:

   ```text
   K_(R_D^split)(t)=K_DD(t).                               (2.1)
   ```

For an interval-alternating reduced word `Q`, put

```text
beta_r=s_(i_1)...s_(i_(r-1))(alpha_(i_r)).
```

All `beta_r` are positive roots.  Their heights give a positive right
additive function on the local word mesh.  If `p<q` are consecutive
occurrences of `i`, interval alternation and the inversion-root telescope
give the exact vector mesh identity

```text
beta_p+beta_q=sum_(p<r<q, i_r--i) beta_r.                  (2.2)
```

At a first occurrence `q` the right boundary defect is

```text
beta_q-sum_(a in last prior neighbors) beta_a
 = alpha_i + sum_(earlier nonlast neighbor r) beta_r,      (2.3)
```

which has strictly positive height.  Iyama's right-additive-function
theorem for `pr Gamma` then makes the finite mesh category strict.  Its
homogeneous mesh resolutions give

```text
H_Q(t) K_Q(t)=I,
K_Q(t)^(-1)=H_Q(t) in Mat(N[t]).                           (2.4)
```

The full proof, including the translation-pairing correction, is in
`2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md` and
`2026-07-17-163806-interval-word-translation-pairing-proof-completion.md`.
Combining (2.1)--(2.4) proves, coefficientwise in the mesh grading,

```text
gamma1:  D reduced  =>  G_D(t):=K_DD(t)^(-1)>=0.           (2.5)
```

The converse interval theorem in
`2026-07-17-163658-interval-word-reducedness-iff-mesh-positivity.md` says
that an interval-alternating word is reduced exactly when its local mesh
inverse is nonnegative.  Applied to `D=Gamma_0`, it also proves that the
full mesh word `R` is reduced, because `K_R^(-1)=H` is the nonnegative Hom
matrix.

## 3. Killed-Green rows and the other two gamma statements

Put

```text
G_D=K_DD^(-1),             N_D=K_(D^c,D) G_D.             (3.1)
```

In reading order `K` is upper unitriangular.  The row-transport automaton
computes `-N_D[u,-]` for `u outside D`: it starts with the simple root of
the orbit of `u`, performs a mesh reflection at a deleted vertex, and zeros
the corresponding coordinate at an undeleted vertex.  The intrinsic ladder
theorem proves the only geometric facts needed by that recursion: a mesh
predecessor is the last occurrence of its orbit, and a missing neighbor lies
entirely on one side.

Compare a transport run with the honest Coxeter root walk which reflects at
every deleted position.  At a kept-zeroing event `e`, let `c_e` be the
honest coefficient which is erased.  At a missing-middle event `p`, let
`d_p` be the sum of the missing honest neighbor coefficients.  Linearity
gives the exact event expansion

```text
phi_u(x)=honest_u(x)
          -sum_(e<x) c_e phi_e(x)
          -sum_(p<x) d_p phi_p(x).                        (3.2)
```

If the honest walk cancels at a deleted position `x`, it is a positive root
before `x`, its post-reflection output is `-1`, and no missing-middle event
can occur before `x`: a nonzero missing coordinate would either never have
started or would be frozen nonzero forever, both incompatible with ending at
the simple root of `x`.  Thus (3.2) becomes

```text
phi_u(x)=-1-sum_e c_e phi_e(x),       c_e>0.              (3.3)
```

This identity proves the two remaining sign statements.

- If `D` is reduced but not leftmost, the Coxeter exchange criterion gives
  an unused canceling start `u`.  In (3.3), either some `phi_e(x)<0`, hence
  `N_D[e,x]>0`, or every event term is nonnegative, hence
  `N_D[u,x]>=1`.  Therefore

  ```text
  gamma2-forward: D reduced and not leftmost => N_D has a positive entry.
  ```

- If `D in F={D:G_D>=0}` is nonreduced, Coxeter exchange gives a deleted
  internal start `z` canceling at `x in D`.  Now
  `phi_z(x)=G_D[z,x]>=0`.  Equation (3.3) forces some event
  `phi_e(x)<0`, hence `N_D[e,x]>0`.  Therefore

  ```text
  gamma3: D in F and nonreduced => N_D has a positive entry.
  ```

For the reverse half of `gamma2`, suppose `D` is reduced and leftmost.  For
every `u outside D`, let `D_(>u)` be the deleted positions after `u` and put

```text
E_u={u} union D_(>u).
```

Leftmostness says the root walk from `u` through `D_(>u)` does not cancel,
so `E_u` is reduced.  By `gamma1`, `G_(E_u)>=0`.  Block inversion gives

```text
G_(E_u)[u,D_(>u)]=-N_(D_(>u))[u,-]=-N_D[u,-]>=0.          (3.4)
```

Thus `N_D<=0`.  Together with the forward implication,

```text
gamma2: for reduced D, N_D<=0 iff D is leftmost.          (3.5)
```

The full event proof is in the deliverable cited by
`2026-07-17-144406-claude-g4-gamma2-gamma3-proved-ladder-residue.md`.
The signs, time indices, row identifications, and the use of (3.4) were
independently checked in this synthesis round.  The former `W0''` ladder
residue is obsolete because (2.5) supplies the whole inverse, not merely its
first row.

## 4. From the gamma statements to closure

The principal-pivot closure criterion (claim 93) is now used in the deleted
set convention.  Let `D` be the complement of an additive subcategory and
put

```text
M_D=[e_i : i notin D | K e_j : j in D].                  (4.1)
```

In the order `(D^c,D)`,

```text
M_D = [ I  K_(D^c,D) ],
      [ 0    K_DD    ]

M_D^(-1) = [ I  -N_D ],
            [ 0   G_D ].                                 (4.2)
```

The Hom-order proof of claim 93 says that `D^c` is quotient-closed exactly
when `M_D^(-1)>=0`; equivalently,

```text
D is Q-good  iff  G_D>=0 and N_D<=0.                      (4.3)
```

The transpose predicate describes submodule closure.  Equations
(2.5), (3.3), and (3.5) now give

```text
D Q-good  iff  D is a leftmost reduced support in R.      (4.4)
```

Indeed, a reduced leftmost `D` passes (4.3); a reduced nonleftmost `D`
fails by `gamma2-forward`; and a nonreduced `D in F` fails by `gamma3`
(while a nonreduced `D` outside `F` already fails).

Apply the same theorem to `A^op`.  Its AR quiver reverses the reading word,
and its mesh matrix is `K^T` after reversing the order.  Greedy-left support
in the reversed word is greedy-right support in `R`.  Hence

```text
D S-good  iff  D is a rightmost reduced support in R.     (4.5)
```

For each element spellable by a reduced subword of `R`, greedy-left and
greedy-right give unique reduced supports of the same cardinality.  Since
the full word `R` is reduced and spells `w_A`, the Coxeter subword theorem
identifies the spellable elements with the Bruhat interval `[e,w_A]`.
Taking complements changes support length `l(u)` to subcategory size
`N-l(u)`.  This proves (0.1), (0.2), and graded OP.

Disconnected algebras follow by applying the connected result to each
factor; both closure enumerators and the Bruhat formulas multiply.

## 5. Audit status and superseded gaps

The proof uses no global embedding of a sectionless directed AR component in
`Z Delta`.  The local ladder theorem is enough, and the abstract
counterexample in
`2026-07-17-165841-global-si-not-implied-by-local-translation-axioms.md`
shows why the stronger global statement should not be silently inferred.

The following earlier open items are therefore superseded:

- the `[SI]` source pin and sectionless holonomy problem;
- the `W0''` first-row ladder case;
- further slide-existence or mask-classification conjectures.

The result remains `proved/agent` until owner checking.  Its literature
inputs are ASS IV.4.9 (no multiple AR arrows), Iyama's mesh-category and
right-additive-function theorems, standard Coxeter exchange/subword theory,
and the Zwara Hom-order input already pinned in claim 93.

## Proposed ledger changes

- Record graded OP for basic representation-directed finite-dimensional
  algebras over an algebraically closed field as `proved/agent`.
- Record the sharper formula (0.1) and the greedy-complement bijection (0.2),
  allowing the orbit Coxeter group to be infinite.
- Consolidate the two intrinsic-ladder notes as one theorem; remove `[SI]`
  and `W0''` from the open dependency list.
- Promote graded `gamma1`, `gamma2`, and `gamma3` and the resulting
  `Q-good=leftmost`, `S-good=rightmost` dictionary at this scope.
- Do not synchronize the ledger or claim catalog until the other live
  campaign coordinator has stopped writing.
