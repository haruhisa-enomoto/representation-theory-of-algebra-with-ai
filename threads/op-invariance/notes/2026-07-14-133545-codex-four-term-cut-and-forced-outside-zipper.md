Date: 2026-07-14T13:35:45+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; mechanism-guided realization/refutation

# Four-Term cut and the forced outside zipper of the strict `R=b+z` core

## 1. Outcome and scope

Consider the strict double-middle core from
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`:

```text
D={a,u,b,x,z},        y=tau(u) outside D,

a->u,  u->b,z,  b,z->x,  x->u,
tau(b)=a,  tau(x)=u,  tau(z)=x,
```

where `a` is projective and all other vertices of `D` are nonprojective.
This note proves a much sharper form of its compulsory outside boundary.

1. The free predecessor position at `x` is impossible, not merely bounded:

   ```text
   E'_x=0,      hence N^-(x)={b,z,y}.                 (1.1)
   ```

   The load-bearing input is the Bautista--Brenner Four-Term theorem.
2. The vertex `y` is nonprojective.  Consequently

   ```text
   q:=tau(y)
   ```

   exists, is outside `D`, and is the **unique** outside predecessor of `u`:

   ```text
   y->q->u->y,       E_u=q.                           (1.2)
   ```

3. The formerly optional return `b->a` is impossible by a genuine sectional
   bypass.  The same argument excludes `b->q,z->q`.  The displayed
   three-cycle in (1.2) has no other arrow to or from `D`.
4. If `E_b,E_z` denote the remaining outside predecessor sums, with every
   middle-term occurrence retained, the scalar boundary formula upgrades to
   the exact Grothendieck-group identity

   ```text
   [x]=[q]+[E_b]+[E_z].                               (1.3)
   ```

   This is a composition-factor-vector identity.  It is not an unweighted
   assertion about the number of outside vertices.
5. There are at most two `b`-arm occurrences and at most two `z`-arm
   occurrences.  Every carrier is noninjective; a `z`-arm carrier is also
   nonprojective.  No carrier occupies two positions.  The `z` arms, when
   present, are exactly the two possible labelled inverse translates

   ```text
   c_b=tau^(-1)b,       c_z=tau^(-1)z.                (1.4)
   ```

These conclusions do not exclude the core in arbitrary size.  They replace
four unstructured boundary positions by one forced cyclic `u` arm, zero `x`
arms, and two finite labelled families at `b,z`.  The projective/nonprojective
status of `q`, the possible two-carrier `b` fork, outside contacts into `q`,
and the final rooted-set allocation remain open.

## 2. The vector boundary identity

Let `E_u,E_b,E_z` be the direct sums of all outside predecessors at
`u,b,z`, respectively, counted with their almost-split multiplicities.  Let
`E'_x` be the corresponding sum at `x` after omitting the forced predecessor
`y`.  The four ambient almost split sequences give, in `K_0(mod A)`,

```text
[y]+[u]=[a]+[x]+[E_u],
[a]+[b]=[u]+[E_b],
[u]+[x]=[b]+[z]+[y]+[E'_x],
[x]+[z]=[u]+[E_z].                                   (2.1)
```

Adding the four right differences cancels every core class except `[x]`:

```text
[x]=[E_u]+[E_b]+[E'_x]+[E_z].                        (2.2)
```

Taking composition length recovers the old formula

```text
X=e_u+e_b+e'_x+e_z.                                  (2.3)
```

The vector version is useful for scope control.  Each individual occurrence
summand `Q` satisfies `[Q]<=[x]` coefficientwise and `Q<=X` in length, but
neither (2.2) nor (2.3) says how many occurrences there are.  In particular,
before the overlap exclusions below, one underlying vertex meeting two meshes
would occur twice in (2.2).

Let `epsilon` mark the return `b->a`, and let `E_a` be the remaining radical
summands of the projective `a`, after omitting `y` and the possible `b`.
Projective defect and the first equation in (2.1) give

```text
A=1+Y+epsilon B+e_a,
U-X=1+epsilon B+e_a+e_u>0.                            (2.4)
```

Thus

```text
U>X>=Q                                                 (2.5)
```

for every outside boundary occurrence `Q`.

## 3. Bautista--Brenner removes the `x` arm

The exact literature input is Bautista--Brenner, *On the number of terms in
the middle of an almost split sequence*, Lecture Notes in Mathematics 903
(1981), 1--8, DOI `10.1007/BFb0092980`.  Proposition 4 says that an
irreducible map

```text
A -> direct_sum_(i=1)^n B_i
```

between the indicated indecomposable terms has `n<=4`; if `n=4`, one `B_i`
is projective-injective and `A` is neither projective nor injective.  The
checkable extraction is
`references/derived/text/bautista-brenner-four-terms.txt`, lines 445--468.
Applied to a minimal left almost split map, the `B_i` are exactly the middle
summands of the corresponding almost split sequence, with multiplicity.

Suppose a free `x`-arm carrier `c` existed:

```text
c->x,        c!=y.
```

Mesh rotation across `tau(x)=u` gives `u->c`.  If `c` were projective, the
irreducible map `u->c` could not be an epimorphism (an epimorphism onto a
projective splits), so it would be a proper monomorphism and `C>U`.  But `c`
is a summand of `E'_x`, so (2.5) gives `C<=X<U`, a contradiction.  Hence `c`
is nonprojective.

The almost split sequence ending at `x` already has the three distinct
middle summands

```text
b, z, y.
```

Neither `b` nor `z` is projective, because their translates are defined, and
`y` is noninjective because `y=tau(u)`.  The fourth summand `c` is
nonprojective.  Thus none of the four is projective-injective, contradicting
Proposition 4.  An additional summand or multiplicity would already contradict
`n<=4`.  This proves (1.1).

The argument counts almost-split middle summands, not merely distinct arrow
labels.  In the present algebraically closed finite-type setting the AR
valuation is trivial, but the conclusion would still survive a repeated
summand because repetition only increases `n`.

## 4. Status and multiplicity of the other arms

For a carrier `c->v`, mesh rotation gives the paired arrow shown below:

| position | outside arrow | paired arrow |
|---|---|---|
| `u` | `c->u` | `y->c` |
| `b` | `c->b` | `a->c` |
| `z` | `c->z` | `x->c` |

Every such carrier is noninjective.  Here is the exact length audit.

- If an injective `c` fed `u`, then the irreducible map `c->u` would be a
  proper epimorphism, so `C>U`, contrary to `C<=X<U`.
- If an injective `c` fed `z`, then `C>Z`.  But the last equation in (2.1)
  gives

  ```text
  Z=(U-X)+e_z>e_z>=C,
  ```

  again a contradiction.
- Suppose an injective `c` fed `b`.  Then `c->b` is a proper epimorphism, so
  `C>B`.  The irreducible map `a->c` cannot be an epimorphism onto the
  injective `c`, hence is a proper monomorphism and `A<C`.  The `b` mesh now
  gives

  ```text
  A+B=U+e_b>=U+C>2C,
  ```

  whereas `A+B<2C`, impossible.

The only general fact used here about irreducible maps is that in a module
category they are monomorphisms or epimorphisms: factor through the image and
use irreducibility.  A monomorphism from an injective or an epimorphism onto a
projective splits, which determines the direction at the two walls.

A `z`-arm carrier is also nonprojective.  Indeed, if `x->c` ended at a
projective `c`, it would be a proper monomorphism and `C>X`, contrary to
`C<=e_z<=X`.  Therefore every `z` carrier is neither projective nor
injective.

Proposition 4 now gives the sharp occurrence bounds.

- The mesh ending at `u` contains `a,x` and at most one outside carrier.  If
  it contained two, there would be four middle terms.  The terms `a,x` and
  both outside carriers are respectively noninjective, nonprojective, and
  noninjective, so none is projective-injective.
- The mesh ending at `b` contains `u` and at most two outside carriers.  Four
  terms are impossible even before inspecting the middle summands, because
  Proposition 4 would require its source `tau(b)=a` to be neither projective
  nor injective, while `a` is projective.
- The mesh ending at `z` contains `u` and at most two outside carriers.  Four
  terms would have no projective-injective middle summand, because `u` and
  every `z` carrier are nonprojective.

Thus the unweighted occurrence bounds are

```text
number(u-arms)<=1,      number(b-arms)<=2,
number(x-arms)=0,       number(z-arms)<=2.             (4.1)
```

These are occurrence bounds; a possible overlap is addressed in Section 7.

## 5. `y` is nonprojective and the `u` arm is forced

I independently rechecked the R10 descent-tube proof in
`2026-07-12-2121-codex-r10-audit-period2-gap.md`, Section 1 (also consolidated
in `2026-07-13-1947-codex-rank4-corank4-consolidated-proof.md`).  R10 says:
if

```text
A_0=P,  A_i=tau^(-i)P,  A_1->A_0,
```

is a projective-to-injective descent chain, then `A_2` cannot have an extra
nonprojective predecessor `w`, distinct from `A_0,A_3`, whose translate lies
outside `{A_0,A_1,A_2,w}`.  Its proof retains all extra middle summands and
uses the two projective/injective wall defects, so it applies to the ambient
AR quiver rather than only an induced pattern.

If `y` were projective, take

```text
A_0=y,       A_1=u,       A_2=x,       A_3=z.
```

The first two inverse translates exist because `u=tau(x)` and
`x=tau(z)`, so the eventual injective wall has depth at least three.  The
descent arrow is `u->y`.  At `A_2=x`, the vertex `b` is an extra middle:

```text
b->x,        b notin {y,z},       b nonprojective,
tau(b)=a notin {y,u,x,b}.
```

This is exactly the R10 predicate and is impossible.  Therefore `y` is
nonprojective.

Put

```text
q=tau(y).
```

The arrow `u->y` rotates to `q->u`.  Since `tau(u)=y`, it rotates once more
to `y->q`.  Injectivity of `tau` excludes `q=a` and `q=x`, because
`tau(b)=a` and `tau(z)=x`; the strict core arrows exclude every other member
of `D`.  Hence `q` is an outside `u`-arm carrier.  By the at-most-one result
in Section 4 it is the unique one, proving (1.2).  Since `q=tau(y)`, it is
automatically noninjective, although it may still be projective.

Combining this with (2.2) and (1.1) gives the promised vector identity

```text
[x]=[q]+[E_b]+[E_z],                                  (5.1)
X=Q+e_b+e_z.                                          (5.2)
```

## 6. The sectional-bypass cleanup

The literature input is Crawley-Boevey--Happel--Ringel, *A bypass of an
arrow is sectional*, Arch. Math. 58 (1992), 525--528.  Proposition 2 says
that in a representation-finite AR quiver no arrow has a sectional bypass;
see
`references/derived/text/crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt`,
lines 103--133.  This is the corrected direction: no nonsectional bypass is
excluded.

The possible return `b->a` has the alternate path

```text
b->x->u->y->a.                                        (6.1)
```

It is sectional:

```text
tau(u)=y!=b,       tau(y)=q!=x,
```

and `a` is projective.  The first/last interior labels are also distinct, so
(6.1) is a sectional bypass in the precise CBHR sense.  Hence

```text
b not-> a.                                            (6.2)
```

The already proved projective-defect argument gives `z not->a`.

Similarly, for `t=b,z`, a hypothetical arrow `t->q` would have the bypass

```text
t->x->u->y->q.                                        (6.3)
```

The first two sectional checks are the same.  At the last step, either `q`
is projective or `tau(q)!=u`: equality would contradict injectivity of `tau`
against `tau(x)=u`, since `q!=x`.  Thus (6.3) is sectional and

```text
b,z not-> q.                                          (6.4)
```

This explicit check is important; the long lollipop warns that an
uninspected long path may instead be nonsectional.

The remaining arrows between `q` and the displayed core are also forced
absent:

- `q->b,z` give the transitive triangles through `q->u->b,z`;
- `q->x` is excluded by (1.1);
- `a->q` and `x->q` are mesh-equivalent to `q->b` and `q->z`;
- `u->q` is the transitive chord of `u->y->q`;
- `q->a` is the transitive chord of `q->a->u` against `q->u`;
- `q->y` would make a 2-cycle with `y->q`; the fixed-member lemma cannot be
  satisfied because `tau(y)=q` and injectivity forbids `tau(q)=q`.

Consequently the induced arrows between `q` and `D union {y}` are exactly

```text
y->q,       q->u,       u->y.                         (6.5)
```

An arbitrary further outside predecessor of `q` is not excluded.  Thus
(6.5) is a clean `R=0` interior contact, with those additional outside arrows
retained as its next boundary rather than silently discarded.

With (6.2), projective defect sharpens to

```text
U-X=1+e_a+Q.                                          (6.6)
```

## 7. Disjoint arm roles and the exact `z` labels

One carrier cannot feed both `u` and `b` or both `u` and `z`, because the
corresponding chord completes the transitive triangle

```text
c->u->b       or       c->u->z.
```

Now let `c` be a `z`-arm carrier.  Section 4 makes `c` nonprojective, so put
`t=tau(c)`.  The paired arrow `x->c` rotates to `t->x`.  By (1.1),

```text
t in {b,z,y}.
```

The value `t=y=tau(u)` would force `c=u` by injectivity, contrary to `c`
being outside `D`.  Hence

```text
tau(c) in {b,z}.                                      (7.1)
```

There is at most one carrier of each label.  Write them, when defined, as

```text
c_b=tau^(-1)b,       c_z=tau^(-1)z.                  (7.2)
```

If `tau(c)=b`, then an additional `b` role would force `a->c`, which by mesh
incidence is equivalent to the now forbidden return `b->a`.  If
`tau(c)=z`, the same assertion would force the already excluded `z->a`.
Therefore a `z` carrier is never also a `b` carrier.  Together with the two
transitive-triangle exclusions, every outside vertex occupies exactly one
of the remaining arm roles.

The final unweighted and weighted forms are consequently different but now
unambiguous:

```text
unweighted arm occurrences = 1 + m_b + m_z,
0<=m_b<=2,       0<=m_z<=2,                           (7.3)

[x]=[q]+sum_(i=1)^(m_b)[s_i]+sum_(t in T_z)[c_t],     (7.4)
T_z subset {b,z}.
```

No carrier is repeated in (7.4).  Equality (7.4) still weights each carrier
by its full composition-factor vector; it does not say that the summands
have equal lengths or equal coefficient weight in the corank count.

## 8. Literal occurrence-current transition table

Because every carrier is noninjective, each has an inverse translate.  The
resulting arrow paths give the following exact labelled transport skeleton.
Signs in this table are the hook inclusion-exclusion signs

```text
+ faces, - consecutive/spaced pair edges, + triple corner.              (8.1)
```

They are occurrence signs.  Root access, an underlying-vertex collision, or
an extra outside predecessor must still be imposed before projecting to an
unweighted five-set.

| arm | exact labelled path | multiplicity | raw signed packet |
|---|---|---:|---|
| forced `u` arm | `y->q->u->y` | exactly 1 | if `q` is nonprojective, the two labelled windows `(y,q,u),(q,u,y)` have face signs `+,+` and their consecutive edge sign `-`; the repeated vertex `y` is an explicit collision.  If `q` is projective, the first middle hits the wall and `(q,u,y)` is the outgoing positive hook. |
| `b` arm `s` | `a->s->b->r_s`, `tau(r_s)=s` | at most 2 | for nonprojective `s`, two positive consecutive hook faces and one negative `C` edge give `2-1=1`; projective `s` is the corresponding wall transition, with outgoing hook `(s,b,r_s)`. |
| `x` arm | none | 0 | zero by the Four-Term theorem. |
| `z` arm `c_t` | `t->x->c_t->z->r_t`, `t=b,z`, `tau(r_t)=c_t` | at most one for each `t` | three labelled face positions carry `+,+,+`, their two consecutive edges `-,-`, the spaced edge `-`, and the triple corner `+`.  For `t=b`, the existing return `z->x` changes the hook word `111` to `011`; its total signed change is zero by the proved cross-rail Stokes table.  For `t=z`, the first and fourth occurrence labels coincide, so this is a collision/fold, not an unlabelled `W_3` set. |

The `b`-arm path is rooted at the projective `a` after the competing
predecessors are omitted.  The `u` and `z` rows can instead lose root access
when the very vertex omitted to expose the hook is the entrance from `a`.
Thus (8.1) is the requested literal neighboring-packet transition, but not a
claim that every raw face is a rooted killed five-set.

The forced `u` row is the clean `R=0` contact in the corrected single-hook
table.  A projective `q` is its immediate wall repair.  For nonprojective
`q`, further outside predecessors of `q` are the next contact boundary.  The
two `z` rows are the existing interlocked/collision corridor, now with their
only possible translate labels `b,z`.  Hence the compulsory outside arm
introduces no new anonymous morphology; the remaining issue is the rooted
and signed assembly of these finitely labelled transitions.

## 9. Exact hypotheses for realization searches

A mechanism-guided completion search using this note may impose all of the
following, but no stronger wall conclusion:

```text
distinct vertices: a,u,b,x,z,y,q;

tau(u)=y, tau(b)=a, tau(x)=u, tau(z)=x, tau(y)=q;
a is projective; y is nonprojective; q is noninjective but may be projective;

required arrows:
a->u, u->b,z, b,z->x, x->u,
u->y, y->a,x,q, q->u;

N^-(x)={b,z,y};
N^-(u)={a,x,q};

forbidden displayed arrows include:
b->a, z->a, b,z->q,
q->a,b,x,y,z, a->q, x->q, u->q;

at most two outside predecessors at b and at most two at z;
every such carrier is noninjective;
z carriers are nonprojective and have tau-label b or z;
no outside carrier occupies two of the u,b,z roles;

[x]=[q]+[E_b]+[E_z] in K_0 and X=Q+e_b+e_z in length.
```

The theorem does **not** say that `q` is projective, that at most one `z`
arm exists, that a `b` arm is nonprojective, or that the displayed pattern is
itself realizable.  Outside loops are not globally banned; a loop at a
nonprojective displayed carrier is ruled out only when translation incidence
and the no-`tau(w)->w` condition do so, while a projective wall must be checked
by its projective defect.

## 10. Remaining gate

The general actual-AR nonrealizability of the strict core remains open.  The
remaining literal component is now narrow:

1. decide the projective/nonprojective wall of the forced `q=tau(y)` cycle
   and transport any further outside predecessor of `q`;
2. allocate the at-most-two rooted `b` zippers, including their possible
   shared-fork multiplicity;
3. compactify the two labelled `z` corridors at their collision/injective
   walls; and
4. project the occurrence signs in Section 8 to rooted five-sets without
   replacing the vector/length budget by an unweighted shortcut.

No broad `n=9` enumeration is needed for these conclusions.

## Proposed ledger changes

- Add at `proved/literature` the exact Bautista--Brenner Four-Term input and
  at `proved/agent` its application `E'_x=0` with the arm multiplicity bounds
  (4.1).
- Add at `proved/agent` the independently checked R10 consequence that `y`
  is nonprojective and the resulting forced unique arm `q=tau(y)`, together
  with the exact vector identity `[x]=[q]+[E_b]+[E_z]`.
- Record the CBHR sectional-bypass exclusions `b not->a` and
  `b,z not->q`, the disjoint arm-role theorem, and the exact `z` labels
  `tau(c) in {b,z}`.
- Replace the four-position outside-arm gate by the finite occurrence table
  in Section 8.  Keep actual realizability, the possible two-`b` fork,
  projective status/further contacts of `q`, collision/wall compactification,
  and rooted set-level signed assembly open.
