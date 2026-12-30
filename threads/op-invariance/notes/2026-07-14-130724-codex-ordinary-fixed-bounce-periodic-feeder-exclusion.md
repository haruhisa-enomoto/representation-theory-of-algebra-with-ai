Date: 2026-07-14T13:07:24+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Ordinary fixed bounces are excluded by the periodic-feeder theorem

## 1. Outcome

The ordered two-wall phase obstruction in
`2026-07-14-124806-codex-fixed-f-marker-final-checkpoint.md` has empty
actual-AR support.  More strongly, an ordinary four-support fixed bounce

```text
C={P,c,a,v},
P projective,       P->a,
a<->c<->v,          tau c=c,       tau v=a,
P-/->v
```

cannot occur in the AR quiver of a representation-finite algebra over an
algebraically closed field.

The reason is the already proved projective-feeder exclusion for a nonfixed
periodic 2-cycle partner of a tau-fixed vertex.  I independently rechecked
both of its length branches below.  The period-at-least-three branch is the
lemma called R9 in the corank-four lineage; the period-two branch is R11,
proved in
`2026-07-12-2156-codex-period2-depthone-exclusion.md` and independently
audited in
`2026-07-12-2212-codex-period2-depthone-independent-audit.md`.

Consequently every projective-wall contact word used in the fixed marker
problem is identically zero.  For two wall chains of lengths `m,n`,

```text
sum_i f_i q_i = sum_i f_i q_(i+n-m) = 0.             (1.1)
```

Thus equality of the two cross-correlations is true, but vacuously; no
phase telescope or ordered two-wall transition complex is needed.  The
conditional five-state marker table remains a correct formal local role map,
but none of its rows can sit over an ordinary actual-AR fixed-bounce face.

Primitive `F_sus` is not removed: there the root path is subdivided
`P->z->a` and the forbidden chord `P->a` is absent.  Its strict nonprojective
rise/fall current remains part of the campaign.

## 2. The projective periodic-feeder theorem

Let `u` be tau-fixed and let `x` be a distinct nonfixed vertex with
`u<->x`.  Suppose a projective `P` has an arrow `P->x`.

Mesh rotation keeps every defined translate of `x` a 2-cycle partner of
`u`.  No such translate can be projective: a projective in a 2-cycle is
injective by the strict-wall 2-cycle theorem
`2026-07-12-1859-codex-strict-wall-two-cycles-impossible.md`, whereas a
translate in the image of `tau` is noninjective.  Dually the orbit cannot
end at an injective in the other direction.  Finiteness therefore makes the
partner orbit periodic, of some period `r>=2`.

### 2.1 Period at least three

Write the orbit as `x_0,...,x_(r-1)` with
`tau x_i=x_(i+1)` and relabel so that `P->x_1`.  Put

```text
U=ell(u),       X_i=ell(x_i).
```

The mesh at `x_1` and the projective defect at `P` give

```text
X_1+X_2 >= U+ell(P) >= U+1+X_2,
```

so `X_1>=U+1`.  The mesh at `x_(r-1)` contains `u`, hence

```text
X_(r-1)+X_0>=U.
```

All orbit members occur in the fixed mesh at `u`.  Since the three displayed
members are distinct when `r>=3`,

```text
2U >= sum_i X_i
   >= X_(r-1)+X_0+X_1
   >= 2U+1,
```

a contradiction.  Extra middle summands or arrow multiplicities only
strengthen the inequalities.

### 2.2 Period two

Write the two partners as `v,w`, with

```text
tau u=u,       tau v=w,       tau w=v,
u<->v,         u<->w,         P->w.
```

Mesh rotation gives `v->P`.  If `P` is injective, projective defect,
injective codefect, and the meshes at `w,u` give

```text
ell(P)>=1+ell(v),       ell(P)>=1+ell(w),
ell(v)+ell(w)>=ell(u)+ell(P),
2ell(u)>=ell(v)+ell(w),
```

which is impossible.

Otherwise follow the wall chain

```text
P=P_0,...,P_m=I,       tau P_k=P_(k-1).
```

The bridge alternates

```text
v->P_k->w  (k even),       w->P_k->v  (k odd).       (2.1)
```

Let `E` and `O` be the sums of the even and odd wall lengths.  The two
partner meshes and the fixed mesh give

```text
E<=V+W-U<=U,       O<=V+W-U<=U.                      (2.2)
```

If `m>=2` is even, the projective and injective wall defects put
`1+V` and `1+W` in `E`, contradicting (2.2).  If `m>=3` is odd, the
projective defect first gives `W>=U+1`; the disjoint pairs
`(P_(k-1),P_k)` for odd `k` each have total length at least `W`, so
`E+O>=2W>2U`, again contradicting (2.2).  Only `m=1` remains.

For that depth-one bridge, retain all arrow multiplicities and all extra
middle terms.  The four almost-split sequences have the exact form

```text
0->v->P^rho + u^alpha + E0->w->0,
0->w->u^beta + I^rho + F0->v->0,
0->u->v^alpha + w^beta + H0->u->0,
0->P->w^rho + G0->I->0.                              (2.3)
```

Projective and injective defects applied to (2.3) force

```text
alpha=beta=rho=1,       W>U>V.
```

Eliminating the four exact `K_0` identities then gives the positive module
identity

```text
[v]=[E0]+[F0]+[H0]+[G0],
V=ell(E0)+ell(F0)+ell(H0)+ell(G0).                    (2.4)
```

The standard rotation audit is short and has no hidden disjointness
assumption.  A summand of `G0` is either projective and longer than `V`, or
its translate shares the projective radical with `v` and again forces its
length to exceed `V`; hence `G0=0`.  Tau rotation pairs every summand of
`E0` with a summand of `F0` and then back into `E0`; the intervening mesh
contains `w`, so two slots whose combined length is at most the budget `V`
would have combined length at least `W>V`.  Thus `E0=F0=0`.

Now (2.4) says `ell(H0)=V`, while the remaining `K_0` identities and the
projective defect give `U>=2V+1`.  Every summand of `H0` and its translate
stay in the `H0` budget after the displayed alternatives are excluded by
tau-injectivity and their already fixed multiplicities.  Its mesh contains
`u`, forcing `U<=2V`, the final contradiction.

This rechecks the load-bearing R11 proof with arbitrary extra middles and
multiplicities.  It is unrelated to the later refuted Lemma X''' about a
different periodic descent feeder.

## 3. Application to the fixed-bounce core

Return to the displayed core in Section 1.  The vertices `a,v,c` are
distinct and `tau v=a`.

First, `a` cannot be projective.  It lies in the image of `tau` and is
therefore noninjective, while the 2-cycle `a<->c` would make a projective
`a` injective by the strict-wall theorem.  Hence `tau a` is defined.

Successive mesh rotations of `a<->c`, using `tau c=c`, keep every translate
of `a` a 2-cycle partner of `c`.  The orbit cannot meet a wall by the same
strict-wall argument and is therefore periodic.  Its period is not one:
if `tau a=a`, then `tau a=tau v` and injectivity would give `a=v`.
Thus `a` is a member of a nontrivial periodic partner orbit of the fixed
vertex `c`.

The arrow `P->a` is now exactly the projective feeder excluded in Section 2.
This proves that the ordinary fixed bounce is not actual-AR realizable.  The
dual argument excludes the ordinary S fixed bounce with an injective wall.

Equivalently, for every fixed center and nonfixed partner orbit,

```text
f_i=[P->x_i]=0
```

for every projective wall `P` and every `i`; dually all aligned injective
wall contacts vanish.  Formula (1.1) follows before any occurrence quotient,
so folds and multiple exposed faces cannot restore a two-wall state.

## 4. Consequences for the corank-five fixed sector

1. The wall-switch states `001,101` from the 12:42/12:48 notes are
   conditionals on an impossible ordinary F face.  The same is true of
   `000,010,100`: the five-state table is a formal role table, not a
   nonempty actual-AR component.
2. The formal singleton words used in the 12:48 checkpoint do not witness a
   realizability gap.  They violate the periodic-feeder theorem already at
   their first projective contact.
3. A projective subdivider `z` in an `F_sus` display is also impossible,
   because `z->a` would be the same forbidden projective feeder.  This
   strengthens the earlier statement that such a marker would expose a
   lifted ordinary F face.
4. Strict primitive `F_sus` with nonprojective `z` survives.  Its root uses
   `P->z->a` with `P-/->a`, so Section 2 does not apply.  Center contacts,
   collision folds, and the already proved strict rise/fall current remain
   separate boundary questions.
5. The exclusion is support-uniform but only removes one exceptional fixed
   morphology.  It neither proves corank five nor triggers escalation to
   full OP.

No nonsectional-bypass argument is used.  The proof uses actual almost-split
sequences, positive composition length, wall defect/codefect, and tau
injectivity, so it does not infer actual realizability or nonrealizability
from a formal isolated word.

## Proposed ledger changes

- Remove the ordered two-wall phase correlation from the live T2 gate: every
  ordinary fixed-F wall contact is excluded by the periodic-feeder theorem,
  so both correlations vanish.
- Add the ordinary fixed-bounce nonrealizability theorem as `proved/agent`,
  with the period-at-least-three and period-two feeder proofs independently
  rechecked here.
- Retain the 12:42/12:48 five-state table only as a conditional formal role
  map, not as an actual-AR occurrence package.
- Keep strict nonprojective primitive `F_sus`, its collision/center
  boundaries, the paired nonfixed zipper, the double-middle outside arm, and
  universal corank five open.
