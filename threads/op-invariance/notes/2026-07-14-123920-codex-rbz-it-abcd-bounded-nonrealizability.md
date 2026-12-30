Date: 2026-07-14T12:39:20+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry; occurrence-current conservation

# The `R=b+z` core has no unvalued A--D completion on at most eight vertices

## 1. Outcome

I independently audited the strict double-middle theorem in
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`
and then exhausted its connected unvalued Igusa--Todorov A--D completions on
six, seven, and eight vertices.

The direct core and length arguments survive the audit.  In the strict sector,
the residual `R=b+z` forces

```text
a->u,       u->b,z,       b,z->x,       x->u,
tau(b)=a,   tau(x)=u,     tau(z)=x,      tau(u)=y outside D,
```

with complete dying word

```text
b,u,x,b+z,u,0.
```

The only internal optional return is `b->a`; the formal return `z->a` is
impossible.  Ambient additivity forces

```text
ell(x)=e_u+e_b+e'_x+e_z>0.                         (1.1)
```

The exact completion search finds:

```text
no unvalued A--D completion on n <= 8 vertices.      (1.2)
```

Thus any actual split realization of the strict core has at least nine
indecomposables.  This is bounded nonrealizability, not a general exclusion of
the packet.

## 2. Independent audit of the core and length theorem

Put `D={a,u,b,x,z}`.  The residual identity and mesh incidence first give

```text
y=tau(u) outside D,
N_D^-(b)={u},       N_D^-(x)={b,z}.
```

Every displayed ladder member is nonprojective, so rootedness makes `a` the
unique projective in `D`.  Since `N_D^+(a)=N_D^-(b)={u}`, rootedness of `z`
forces `u->z`: the alternative `b->z` is a transitive triangle with
`b->x`, and `x->z` is the excluded reverse/fixed boundary.  Hence

```text
theta_D(b+z)=2u.
```

If `tau(x)!=u`, the next two layers contain an uncancelled copy of the
projective `a`.  Thus `tau(x)=u`.  The next layer is

```text
(x-tau(z))_+,
```

and every value other than `tau(z)=x` repeats the ordered state `(u,x)`.
Termination therefore forces the displayed word in Section 1.  A directed-pair
audit leaves only `b->a,z->a` as formal returns.

Writing capital letters for composition lengths, the four almost-split
equalities are

```text
Y+U=A+X+e_u,
A+B=U+e_b,
U+X=B+Z+Y+e'_x,
X+Z=U+e_z.
```

Their sum gives (1.1).  The projective defect at `a` is

```text
A=1+Y+epsilon_b B+epsilon_z Z+e_a.
```

Substitution into the `z` equality makes `epsilon_z=1` impossible, while
the positive formal solutions for `epsilon_b=0,1` in the source note check
correctly.  I therefore regard the induced core, the outside budget, and the
exclusion of `z->a` as independently reproved.  The face-sign calculation in
the source note also checks: omitting `x,b,z` gives the three positive hook
faces `(a,u,b),(u,z,x),(u,b,x)`, while the full support is hookless.

## 3. Two corrections needed before the bounded search was complete

The first scratch enumeration had two omissions and one overly strict orbit
rule.

1. Only `a` is forced projective.  The outside vertex `y=tau(u)` may itself be
   nonprojective.  Consequently the optional tau domain is

   ```text
   {y} union {genuinely new vertices},
   ```

   not just the genuinely new vertices.
2. The strict five-core is loop-free, but an actual AR completion may have an
   irreducible loop at an outside vertex.  The genuine lollipop control already
   warns against a global loop ban.  Outside loops are therefore retained;
   only core loops and the exact R7 arrow `y->u=tau(u)->u` are forbidden.
3. If an arrow-equality orbit contains the optional return `b->a` together
   with a required edge, then `b->a` is forced.  Such an orbit must not be
   rejected as inconsistent.

After these repairs the independent enumerator and the coordinator's scratch
enumerator give the same tau-orbit counts through `n=8`.

There is also a useful six-vertex clarification.  Although (1.1) formally
allows `y` to occur in `e_b` or `e_z`, translation incidence gives

```text
y->b  iff  b->u,
y->z  iff  z->u.
```

Both right-hand arrows violate the strict core.  The arrow `y->u` is R7
forbidden and the forced `y->x` is explicitly omitted from `e'_x`.  Thus `y`
cannot itself supply the compulsory free boundary, and a seventh vertex is
necessary even before A--D.

## 4. Why the equality-orbit enumeration is exhaustive

For a fixed partial injection `tau`, the unvalued translation-quiver axiom is
the Boolean equality

```text
[s->v]=[tau(v)->s]                                  (4.1)
```

for every nonprojective target `v` and every source `s`.  Taking the
equivalence closure of (4.1) partitions all `n^2` ordered pairs into arrow
orbits.  Choosing one bit for every allowed orbit enumerates every arrow set
satisfying translation incidence, with no independent arrow left over.

The tau enumeration is equally exhaustive.  The four core values are fixed:

```text
tau(u)=y, tau(b)=a, tau(x)=u, tau(z)=x.
```

Every subset of `{y}` and the new vertices is used as the remaining domain,
and every injection from that subset to the unused images is enumerated by
permutations.  The vertex `a` is omitted because it is forced projective.
After orbit closure, the program rejects exactly a forbidden core arrow, a
core loop, `y->u`, a missing required edge, failure of the compulsory boundary,
or disconnected padding.  All survivors go to the independently audited
`it_abcd_ok` checker.

## 5. A projective-boundary theorem and the eight-vertex large stratum

There is one `n=8` tau extension with no optional tau-domain vertex.  Its
arrow-orbit cube has `2^23` assignments, but none needs enumeration.  More
generally:

> **Projective-boundary exclusion.**  If `y` is projective, no projective
> outside vertex can occupy any of the four free boundary positions in (1.1).

Indeed the required arrows `u->y->a` and projective defect give

```text
Y>=U+1,       A>=Y+1.
```

The first mesh equality then gives

```text
U-X=A-Y+e_u>=1,       hence U>X.                    (5.1)
```

If a projective `q` feeds `u,b,x,z`, mesh rotation gives a predecessor of
`q` equal respectively to `y,a,u,x`.  In every case its length `Q` satisfies
`Q>X`.  But the corresponding summand in (1.1) gives `X>=Q`, a contradiction.

When the optional tau domain is empty, `y` and both new vertices are
projective, so this theorem excludes all `2^23` assignments.  It also gives a
structural constraint beyond the bounded run: whenever `y` is projective, the
compulsory boundary must be carried by a nonprojective outside vertex.

## 6. Exact bounded run

The permanent experiment is

```text
experiments/op-invariance/c5_rbz_it_abcd_bounded.py
```

with paired artifacts

```text
data/op-invariance/c5_rbz_it_abcd_n_le_8.json
results/op-invariance/c5_rbz_it_abcd_n_le_8.md.
```

Official command:

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_it_abcd_bounded.py --write
```

The exact counts are:

| `n` | tau extensions | core-inconsistent | admissible | assignments length-excluded | orbit assignments tested | no boundary | disconnected | exact A--D tests | fail A | accepted |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 2 | 1 | 0 | 8 | 8 | 0 | 0 | 0 | 0 |
| 7 | 13 | 6 | 7 | 0 | 4,259 | 272 | 0 | 3,987 | 3,987 | 0 |
| 8 | 73 | 26 | 47 | 8,388,608 | 400,702 | 3,152 | 16,536 | 381,014 | 381,014 | 0 |

Every candidate reaching A--D fails condition A.  The run took 4:03.80 and
used 42,516 KB maximum resident memory.  This proves only (1.2); it is not
evidence that larger completions cannot occur.

## 7. Exact Igusa--Todorov scope and the field distinction

The checked source is Igusa--Todorov, *A numerical characterization of finite
Auslander--Reiten quivers*.  In
`references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt`,
the Euler recurrence is at lines 90--104, the valued translation-quiver axioms
at 120--128, condition D at 169--172, and Main Theorem 2.1 at 218--233.
The theorem says that a finite modulated translation quiver is the AR quiver of
a representation-finite artin algebra exactly when its underlying valued
quiver satisfies A--D.

For the present campaign, unvaluedness is load-bearing, not cosmetic.
`references/derived/hammock-axioms/text/igusa-todorov-characterization.txt`
defines the trivial `k`-modulation of an unvalued translation quiver at lines
83--94.  The realization proof constructs a finite-dimensional `k`-Auslander
algebra at lines 363--390 and recovers the representation-finite algebra and
its modulation at 419--422.  Therefore an unvalued A--D hit can be given the
trivial modulation over a chosen algebraically closed field `k`; after basic
Morita replacement it would be a realization in the campaign's exact field
setting.

A general nontrivially valued A--D hit would certify an artin-algebra
realization, but not automatically a split realization over an algebraically
closed field.  Conversely, over an algebraically closed field all residue
division algebras are `k`; the two valuations of an irreducible space agree,
and condition D then makes every finite-type arrow unvalued.  Thus restricting
this realizability test to unvalued completions loses no algebra in the stated
campaign scope.

The A--D theorem certifies existence of an algebra; it does not by itself give
a convenient bound-quiver presentation.  A future hit would still need an
explicit profile/current certificate if used to refute corank-five equality.

## 8. Current gate

Actual realizability remains open from nine vertices onward.  A full `n=9`
orbit cube has billions of assignments and should not be exhausted.  The next
reasonable discriminator is a sharply declared dense-tau stratum (few free
arrow orbits), or an occurrence-current proof pairing the compulsory outside
arm.  A separate scan of the 20 complete source-star tilted-`D4` algebras and
their dual meshes found no occurrence in 40 rank-11/12 controls; this is a
targeted diagnostic only and is not used in (1.2).

## Proposed ledger changes

- Record the double-middle core and length theorem as independently reproved by
  codex on 2026-07-14.
- Add the projective-boundary exclusion in Section 5 as `proved/agent`.
- Record the exact bounded result as `verified-computationally`: no connected
  unvalued A--D completion of the strict `R=b+z` core exists for `n<=8`, with
  the exact scope and artifacts in Section 6.
- Keep actual realizability for `n>=9`, the outside-arm Q/S allocation, and
  universal corank five open.
