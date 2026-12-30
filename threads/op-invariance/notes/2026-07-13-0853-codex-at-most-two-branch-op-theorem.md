Date: 2026-07-13 08:53 JST
Agent: codex
Type: proof

# OP for acyclic multiplicity-free AR quivers with at most two branching meshes

## 0. Outcome

The Euler--fan campaign now gives a new algebra class theorem, not only a
packet identity.

> **Two-branch TQ theorem.**  Let `Gamma` be a finite acyclic exact
> multiplicity-free marked translation quiver.  Assume:
>
> 1. every nonprojective mesh is nonempty;
> 2. the full vertex set is covered by both factor ladders;
> 3. there is no transitive triangle;
> 4. `Gamma` has a positive additive function with strict projective and
>    injective wall defects (A5);
> 5. at most two meshes have more than one predecessor.
>
> Then the deleted-set factor-ladder polynomials of `Gamma` and its reversal
> agree.  Equivalently, its complete factor-ladder profile is reversal
> invariant.

The algebra consequence is the following convenient field version.

> **Two-branch AR theorem.**  Let `A` be a basic representation-finite
> finite-dimensional algebra over an algebraically closed field.  Suppose
> its AR quiver is acyclic and multiplicity-free and at most two almost-split
> sequences have decomposable middle term.  Then
>
> ```text
> R_Q(A;q)=R_S(A;q).                                      (0.1)
> ```

This strictly advances the one-branch theorem of the 07:11--07:18 notes.
The hereditary `D_4` packet is the mandatory first two-branch control.

The proof is an assembly of independently proved local identities plus the
reduced-core classification.  The difficult adjacent packet is closed in
two different ways: its abstract order-four flux is an exact reversal
coboundary, while A5 shows that the fourth-moment sector cannot occur in an
actual AR quiver.  The surviving one- and three-rail sectors have exact
closed formulas.

General OP remains open.  In particular this theorem does not cover three or
more branching meshes, oriented cycles in the AR quiver, multiple arrows,
or valued non-split meshes.

## 1. Zero and one branching mesh

If every mesh is singleton, the singleton/PI hybrid theorem applies (with
no PI-supported nonsingleton mesh).  Equivalently, this is the zero-branch
specialization of the one-branch assembly.

If exactly one mesh branches, the normalized one-branch tensor theorem

```text
2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md,
2026-07-13-0715-codex-one-branch-nt-independent-symbolic-audit.md
```

gives the result.  Its load-bearing identity is coefficientwise after the
central wall normalization: if the PI activation product is `X`, then

```text
L_Q=XK_Q+tR_Q,
K_Q/r^q_Q=K_S/r^q_S,
R_Q/r^q_Q=R_S/r^q_S.                                    (1.1)
```

Ordinary singleton sigma strings supply the same rooted-star factors on the
two sides, and `|P|=|I|` balances the remaining free roots.

It remains to prove the theorem when exactly two meshes branch.

## 2. Exhaustion by the reduced two-branch core

Let the branching meshes end at `b_1,b_2`, with

```text
a_j=tau(b_j),                    N_j=pred(b_j).           (2.1)
```

The reduced-core proposition and its wall-sharing clarification are in

```text
2026-07-13-0750-codex-reduced-two-branch-core-and-third-motif.md,
2026-07-13-0753-codex-reduced-core-flux-clarifications.md,
2026-07-13-0754-codex-remote-serial-flux-correction.md.
```

Following the finite sigma strings through the two marked fan occurrences
gives exactly four mutually exclusive interaction types:

```text
(i)   separated packets (possibly with inert wall data);
(ii)  common projective-injective wall roots;
(iii) one reciprocal overlapping rail;
(iv)  one or more uniformly ordered serial rails.        (2.2)
```

A common arm or common contracted wall root is PI.  A reciprocal overlap
cannot coexist with a common arm or a separated serial rail: exact incidence
and the no-transitive-triangle hypothesis give the exclusions.  Serial rails
all have the same order by acyclicity.  Thus `(2.2)` is an actual exhaustion,
not a list of examples.

We now apply the proved identity for each row.

## 3. Separated and shared-wall packets

The complete proof is

```text
2026-07-13-0830-codex-nonadjacent-two-branch-assembly.md
```

with its mandatory endpoint correction

```text
2026-07-13-0833-codex-endpoint-hook-normalization-correction.md.
```

In the separated case, after ordinary sigma factors are removed, the two
central tensors are disjoint.  Multiplying their two normalized identities
`(1.1)` and using `|P|=|I|` proves the result.

Shared wall roots are not independent copies in the two packets.  If `S`
is the complete activation product for the shared PI roots and `E_j` the
exclusive PI product at packet `j`, the exact central sum is

```text
S E_1E_2K_1K_2
 +t(E_1K_1R_2+E_2K_2R_1)
 +t^2R_1R_2.                                             (3.1)
```

Every term of `(3.1)` is normalized-symmetric by `(1.1)`.  Restoring one,
rather than two, wall factors for each shared root gives the same outside
power on Q and S.  This proves rows `(i)` and `(ii)` of `(2.2)` with arbitrary
legal one-sided boundary decorations.

## 4. Reciprocal overlap

Write the reciprocal core as

```text
a -> u -> b -> d,             tau(b)=a,       tau(d)=u,  (4.1)

pred(b)={u} disjoint_union X,
pred(d)={b} disjoint_union Y.                            (4.2)
```

The full classification and transfer proof are in

```text
2026-07-13-0847-codex-a5-reciprocal-full-boundary.md.
```

A5 first eliminates the apparently natural connector row

```text
u projective,                   b injective.              (4.3)
```

Indeed the two branch sums and the strict wall defects force one exclusive
arm on each side and then the contradictory inequalities

```text
f(a)+f(b)>f(u)+f(d),
f(u)+f(d)>f(a)+f(b).                                    (4.4)
```

The surviving connector has `u` nonprojective and `b` noninjective.  Exact
incidence and positivity force

```text
a in P,       d in I,       X subset I,       Y subset P. (4.5)
```

The two exclusive fans are uniform.  Up to reversal, `X` is a nonempty PI
fan and `Y` is exactly one projective-noninjective arm.

More strongly, before imposing this last A5 specialization, the entire
wall-completed four-parameter boundary has polynomial

```text
F_R(c,v;d,w)
 =[B(c,v),S(c,v)]
   [ -tr   r^2 ] [B(d,w)]
   [  r^2  -r  ] [S(d,w)],                               (4.6)
```

where `r=1+t`, `c,v` count PI/I-only first arms, and `d,w` count PI/P-only
second arms.  The kernel in `(4.6)` is symmetric, so reversal is immediate.
The exact Boolean derivation also shows coefficientwise that every promoted
tail/successor wall is free on the side where it is peeled.  The normalized
sigma completion of Section 7 below therefore restores arbitrary singleton
continuations.  This proves row `(iii)` of `(2.2)`.

## 5. Remote serial rails

Suppose the first branch precedes the second but their endpoints are not
adjacent.  Full coverage forces an old injective cut after the first fan and
an old projective cut before the second fan.  More precisely, every common
rail is

```text
x_j -> b_1 -> s_j -> a_2 -> y_j,
b_1 in I,                         a_2 in P.               (5.1)
```

The full-coverage proof that no longer interval survives is

```text
2026-07-13-0832-codex-remote-interval-full-coverage-strengthening.md.
```

If another nonprojective vertex `t` occurred before the projective cut, the
full-set Q ladder would have layers

```text
t,        s_j,        b_1-b_1=0,                         (5.2)
```

contradicting coverage.  No A5 input is needed here.

At `a_2`, every downstream Q ladder either reaches the old projective wall
or dies before it can inspect the upstream translate.  Dually, `b_1` is the
injective cut for S.  The two complete one-branch Boolean systems therefore
factor after allocating the middle singleton cell to the upstream packet.
Multiplying `(1.1)` proves the remote serial case.  This is Section 4 of the
08:30 note together with the 08:32 strengthening.

## 6. Adjacent serial rails

It remains to treat

```text
b_1=tau(b_2).                                            (6.1)
```

Let `h` be the number of matched through rails.  Put

```text
U=pred(b_1) cap I,             V=pred(b_2) cap P,         (6.2)
```

the unmatched first- and second-fan arms.  The A5 pruning theorem

```text
2026-07-13-0820-codex-a5-adjacent-two-branch-pruning.md
```

uses the exact branch balance

```text
(h-2)f(b_1)=f(tau b_1)+f(b_2)-sum_U f-sum_V f            (6.3)
```

and the matched-rail lower bounds to obtain

```text
h>(h-1)(h-2+|U|+|V|).                                   (6.4)
```

The remaining `h=2` row is ruled out directly by `(6.3)` and the strict wall
defects.  Consequently the only possibilities are

```text
h=3 and U=V=empty,
h=1 with arbitrary legal unmatched boundary arms.        (6.5)
```

For `h=3`, the wall-completed packet is covered by the adjacent two-fan
theorem

```text
2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md,
2026-07-13-0818-codex-adjacent-two-fan-order-four-symbolic-certificate.md.
```

Its symmetric serial bulk minus rejected fan flux is an exact six-count
identity.  The swap numerator divides by `r-1-t` with zero remainder.  An
independent multinomial reconstruction agreed in all 1,134 audited parameter
cases; the formal division, not the bounded check, proves the identity.

For `h=1`, write `alpha` for the inner projective flag and `beta` for the
outer injective flag.  If `c,v` are the PI/I-only first-arm counts and `d,u`
the PI/P-only second-arm counts, the complete wall-ended polynomial is

```text
F_Q=r(1+tr)B(c,v;1-alpha)B(d,u;1-beta),                  (6.6)

B(c,v;s)=r^(c+v)
 +t r^s{r^v(r^(c+v)-1)-v t^2r^(v-1)}.                   (6.7)
```

Reversal swaps the two `B` factors.  The proof and independent derivation
are

```text
2026-07-13-0822-codex-adjacent-full-boundary-enumerator-and-h1-theorem.md,
2026-07-13-1135-codex-one-through-factorization-independent-audit-and-endpoint-gap.md.
```

Thus both rows of `(6.5)` have reversal-invariant wall-completed tensors.

## 7. Sigma completion and the actual two-branch TQ

The packet formulas temporarily promote the first available boundary
occurrences to old walls.  The global normalization which restores the
complete sigma strings is proved in

```text
2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md,
2026-07-13-1220-codex-sigma-endpoint-normalization-scope-correction.md.
```

The correction is load-bearing: the first middle vertex of an external hook
need not itself be projective.  One follows the entire finite singleton
sigma string to its actual wall.

If a promoted source `a` is not projective, full coverage forces every arm
in its fan to be projective.  Hence the wall-completed Q tensor is literally
independent of the selection bit of `a` and factors as `r C_Q`.  Peeling the
coordinate and simultaneously lowering the central Q-wall count preserves
the normalized tensor:

```text
(F_Q^wc/r)/r^(w-1)=F_Q^wc/r^w.                           (7.1)
```

The dual statement holds at a promoted terminal injective coordinate.
Because the fan arrows then have projective targets, the external sigma
orbit shares no arrow copy with a nonlinear mesh.  Its complete rooted-star
factor pairs with the reversed string.  All positive external root degrees
pair, and the remaining degree-zero powers balance by `|P|=|I|`.

The wall-completed packets above have equal central Q/S wall counts, and
their displayed Boolean sums make every peeled occurrence free.  Thus the
normalization applies to the adjacent and reciprocal packets as well as to
the nonadjacent assemblies.  It restores every vertex of `Gamma` without
changing the normalized equality.

Sections 2--7 exhaust the exactly-two-branch case, so the Two-branch TQ
theorem is proved.

## 8. Passage to algebras

Let `A` satisfy the hypotheses of the Two-branch AR theorem.  Its marked AR
quiver has the properties used above:

```text
exact translation incidence,             almost-split sequences;
full Q/S ladder coverage,                 the empty closed subcategory;
no transitive triangle,                   the CBHR exclusion;
A5,                                       the positive dimension function;
at most two branching meshes,             the middle-term hypothesis.
```

Multiplicity-free means that a decomposable almost-split middle is exactly
a mesh with at least two predecessors.  The factor-ladder characterization
is direct-sum safe and identifies good deleted sets with complements of
quotient-closed, respectively submodule-closed, additive subcategories.
Therefore equality of the deleted-size polynomials is equivalent, after
reversing degree, to `(0.1)`.

For a disconnected algebra the argument applies componentwise and the
profiles multiply.  This proves the Two-branch AR theorem.

## 9. Scope and next frontier

The theorem settles a genuine algebra class and the entire order-four gate
inside it.  It does not prove a general two-fan identity without A5: the
arbitrary-`h` unmatched-boundary enumerator remains only computationally
symmetric outside its proved `h=1` and PI-stub sectors.  Nor does it give an
induction on the number of branching meshes.

The next structural target is therefore one of:

```text
three branching meshes and their interaction graph;
a leaf-branch removal theorem preserving normalized fan flux;
the still-open hammock-overlap coupling obligation (X).  (9.1)
```

The claimed chain-hammock solution in the concurrent 11:50 note is invalid
for the reasons in
`2026-07-13-0841-codex-chain-hammock-coupling-correction.md`; in particular
the hereditary `A_3` fork already has a diamond hammock, and the special
FS--L uncorrelatedness theorem cannot be applied to arbitrary overlaps.

## Proposed ledger changes

None without owner instruction.  If later recorded, the Two-branch TQ and
Two-branch AR theorems should be `proved/agent`.  General OP remains open.
