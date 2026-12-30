Date: 2026-07-12 22:12 JST
Agent: codex
Type: proof

# Independent audit: the period-two depth-one exclusion and R11 pass

## Scope and verdict

I audited `2026-07-12-2156-codex-period2-depthone-exclusion.md` from the
almost-split sequences, rather than accepting its conclusion, and also
rechecked the projective-injective and depth-at-least-two reductions on which
its use as R11 depends.  The proof **passes** over an algebraically closed
field.  In particular:

1. all mesh rotations, wall inequalities, and uses of injectivity of `tau`
   have the correct handedness;
2. the multiplicities in the four depth-one almost-split sequences really
   are transported as claimed, and the inequalities force `a=b=r=1`;
3. the `K_0` elimination is an exact positive identity, so the extra-middle
   length budget used later has no hidden cancellation;
4. the arguments eliminating `G`, `E`, `F`, and `H` cover projective walls,
   nonprojective translates, and collisions with every displayed summand;
5. the checker's R11 predicate is exactly an implication of the proved
   obstruction.  It does not impose a stronger induced-subquiver hypothesis
   or discard an AR-realizable period-two case.

Thus the period-two completion of Lemma X' is independently reproved.  This
audit does not promote the full corank-four theorem, whose other gates are
independent.

## 1. Conventions checked

For an indecomposable nonprojective `x`, write

```text
AS(x): 0 -> tau x -> M_x -> x -> 0.
```

Then composition length gives

```text
ell(x)+ell(tau x)=ell(M_x).
```

The multiplicity of an indecomposable predecessor in `M_x` is the arrow
multiplicity.  Since the field is algebraically closed, all residue division
algebras are the base field, so the two valuations agree and a mesh rotation
preserves that ordinary multiplicity.  Also `tau` is a bijection from
nonprojective to noninjective isoclasses, hence is injective on its domain and
no injective is in its image.

For an indecomposable projective `Q`, `rad Q -> Q` is minimal right almost
split, while for an indecomposable injective `J`, `J -> J/soc J` is minimal
left almost split.  Consequently, with multiplicities retained,

```text
ell(Q) = 1 + sum_{x -> Q} mult(x,Q) ell(x),
ell(J) = 1 + sum_{J -> y} mult(J,y) ell(y).             (W)
```

These are the precise wall facts used in the candidate proof.  Every later
inequality results by retaining only displayed summands in these equalities
or in an almost-split middle term.

## 2. The R11 trigger reduces to the stated bridge

Suppose `tau u=u`, `u<->v`, `tau v=w`, `tau w=v`, and a projective `P`
has an arrow `P->w`.  Mesh rotation gives `v->P`.  Rotating the two arrows
at the fixed vertex gives `u<->w`.  Hence the complete forced fragment is

```text
tau u=u, tau v=w, tau w=v,
u<->v, u<->w, v->P->w.                                (B)
```

The periodic vertices are neither projective nor injective.  If `P` is
projective-injective, (W) gives

```text
ell(P)>=1+ell(v),  ell(P)>=1+ell(w),
```

whereas the meshes at `w` and `u` give

```text
ell(v)+ell(w)>=ell(u)+ell(P),
2ell(u)>=ell(v)+ell(w).
```

Thus both `ell(v)` and `ell(w)` are at least `ell(u)+1`, contradicting the
last inequality.

Otherwise follow the finite partial-translation component of `P`:

```text
P_k=tau^{-k}P,  0<=k<=m,
```

where `P_m` is its first injective.  Finiteness and injectivity of `tau`
make this a wall-to-wall path, not a cycle.  Mesh rotation forces

```text
v->P_k->w  (k even),       w->P_k->v  (k odd).         (1)
```

Put `E=sum_{k even} ell(P_k)` and `O=sum_{k odd} ell(P_k)`.  The three
periodic meshes imply

```text
E<=ell(v)+ell(w)-ell(u)<=ell(u),
O<=ell(v)+ell(w)-ell(u)<=ell(u).                       (2)
```

If `m>=2` is even, the wall defects at `P_0` and `P_m` put
`1+ell(v)` and `1+ell(w)` in the same sum `E`, contradicting (2).  If
`m>=3` is odd, the bound at `P_0` first gives `ell(w)>=ell(u)+1`.
For every odd `k`, the mesh at `P_k` contains `w`, so

```text
ell(P_{k-1})+ell(P_k)>=ell(w).
```

There are at least two disjoint such pairs and hence
`E+O>=2ell(w)>2ell(u)`, again contradicting (2).  Therefore the only
remaining case is `m=1`, with

```text
I=tau^{-1}P strictly injective,
v->P->w->I->v.                                        (D1)
```

This independently verifies the reductions cited from
`2026-07-12-2121-codex-r10-audit-period2-gap.md`.

## 3. Multiplicity audit in the depth-one case

Set `U=ell(u)`, `V=ell(v)`, `W=ell(w)`, `p=ell(P)`, and `i=ell(I)`.
Let `r` be the common multiplicity transported around

```text
v->P->w->I->v,
```

and let `a,b` be the two transported multiplicities on the fixed-center
bridges.  Removing every displayed copy from the corresponding middle
terms leaves actual modules `E,F,H,G`, and the four sequences are exactly

```text
AS(w): 0 -> v -> P^r + u^a + E -> w -> 0,
AS(v): 0 -> w -> u^b + I^r + F -> v -> 0,
AS(u): 0 -> u -> v^a + w^b + H -> u -> 0,
AS(I): 0 -> P -> w^r + G       -> I -> 0.             (3)
```

For instance, `P->w` rotates to `v->P`; because `P` is noninjective it
also rotates toward `w->I`, and then to `I->v`.  The two center pairs are
transported in the same way.  Thus no equality of multiplicities in (3)
crosses an unavailable wall.

Writing lower-case letters for total lengths of the extra terms gives

```text
V+W=rp+aU+e,       V+W=bU+ri+f,
2U=aV+bW+h,        p+i=rW+g,                           (4)
p>=1+rV,           i>=1+rV.                            (5)
```

The first equation and (5) yield

```text
W>=aU+(r^2-1)V+r>U.
```

Since `2U>=bW`, this forces `b=1`; then `a>=2` would give `W>2U`
while `2U>=W`, so `a=1`.  Now `2U=V+W+h` and `W>U` imply `U>V`.
Moreover

```text
rp<=V+W-U,  ri<=V+W-U,  p+i>=rW,
```

so `r^2W<=2(V+W-U)<2W`; hence `r=1`.  This checks the full
multiplicity argument without assuming a simply-laced displayed fragment.

## 4. Exact positive budget and elimination of the extras

With `a=b=r=1`, the four `K_0` identities obtained from (3) eliminate to

```text
[v]=[E]+[F]+[H]+[G],
V=e+f+h+g.                                             (6)
```

This is an equality in the free abelian group on the simple classes, with
all four terms on the right represented by genuine modules.  It has no
negative coefficient or virtual cancellation.  Thus every indecomposable
occurrence in an extra term has length at most `V`.  The first and third
equations of (4), together with (5), also give

```text
W>U>V.                                                 (7)
```

The four eliminations now check as follows.

- If `x|G` is projective, `P->x` and (W) give
  `ell(x)>=1+p>V`.  If it is nonprojective, put `x_1=tau x`.
  The arrow `P->x` rotates to `x_1->P`, and the mesh at `x` gives
  `ell(x)+ell(x_1)>=p`.  If `x_1=v`, tau-injectivity gives `x=w`,
  contradicting (7).  Otherwise `v` and `x_1` are distinct radical
  summands of `P`, so `p>=1+V+ell(x_1)` and `ell(x)>=1+V`.
  Therefore `G=0`.

- If `x|E`, the arrows are `v->x->w`.  It cannot be projective by (W).
  For `y=tau x`, rotation gives `y->v` and `w->y`; hence `y|F` after
  excluding the displayed `u` by tau-injectivity and `I` because an
  injective is not in the image of `tau`.  The length budget also makes
  `y` nonprojective.  With `z=tau y`, rotation gives `z->w`, so `z|E`:
  the alternatives `u` and `P=tau I` respectively force `y=u` and
  `y=I`, both already excluded.  The mesh at `y` contains `w`, whence
  `ell(y)+ell(z)>=W`, but these two occurrences lie in `F+E`, whose total
  length is at most `V<W`.  Thus `E=0`.  Conversely every summand of `F`
  is nonprojective and rotates into `E` after the same two displayed-term
  exclusions, so `F=0` as well.

- Now (6) gives `h=V`, while the first and third `K_0` equations give
  `[P]=[u]-[H]`, hence `p=U-V`.  The projective defect yields
  `U>=2V+1`.  For `x|H`, the arrow `u->x` makes a projective `x` too
  long, so let `y=tau x`.  Then `y->u`, and therefore `y` is `v`, `w`,
  or a summand of `H`.  The first alternative forces `x=w`; the second
  forces `x=v`, which would add a second `v` occurrence to the already
  complete multiplicity `a=1`.  In the remaining case both `x,y` have
  length at most `V`, but the mesh at `x` contains `u`, giving
  `U<=ell(x)+ell(y)<=2V`.  This contradicts `U>=2V+1`.

Hence (D1) is impossible.  Notice that the argument did not assume the
extras were disjoint isoclasses: where two occurrences could be isomorphic,
they are still counted as two actual direct-sum slots.  It also explicitly
handles a translate landing on every wall or displayed term.

## 5. R11 and artifact audit

The code predicate for R11 asks precisely for:

```text
tau u=u, u<->v, w=tau v != v, tau w=v,
P projective, P->w.
```

R3/mesh rotation supplies `v->P` and `u<->w`, so this is exactly (B),
not a stronger pattern.  The proof above then exhausts the possibilities
that `P` is projective-injective, lies at the start of a wall-to-wall path
of depth at least two, or has depth one.  Additional arrows, multiplicities,
and external middle summands only enter the nonnegative discarded terms or
the explicitly retained extras.  Therefore `bad11 => unrealizable`, which
is the direction required for a safe checker filter.

I reran both permanent commands:

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

returns

```text
constrained rooted cyclic patterns checked: 5044;
non-terminating excluded (R8): 48; violations: 0
violation isomorphism classes: 0
non-(B) multi-hook patterns: 0
```

and

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py --through-r10
```

returns `5068` checked patterns, `48` nonterminating patterns, `24`
violations, and exactly one violation isomorphism class.  Thus enabling
R11 removes exactly those 24 terminating labelled realizations and no other
checked pattern.  The witness JSON is valid and its intrinsic data are

```text
tau u=u, tau v=w, tau w=v,
u<->v, u<->w, v->P->w,
```

with ladder `v,u,v,0` and no marked hook.  The counts and commands in
`data/op-invariance/cyclic_hook_r11_closure_v1.json`,
`results/op-invariance/cyclic_hook_r11_closure_v1.md`,
`data/op-invariance/cyclic_hook_r2_obstruction_v1.json`, and
`results/op-invariance/cyclic_hook_r2_obstruction_v1.md` all agree with the
reruns.

The zero count certifies the constrained enumeration after R11; using it as
the cyclic hook law still carries the already recorded R1--R10 dependencies.
Nothing here settles the packet or descent/double gates of corank four.

## Proposed ledger changes

If the owner records this scoped progress, mark the period-two completion of
Lemma X' / R11 `proved/agent; independently reproved: codex 2026-07-12`,
citing both the proof note and this audit.  Do not promote corank four on this
basis.
