Date: 2026-07-13 04:40 JST
Agent: codex
Type: proof

# Independent audit of the trivially valued corank-four extension and the B2 right-module boundary

## 0. Verdict

I adversarially checked the two possible hidden field uses in
`2026-07-13-0436-codex-valued-corank4-scope-and-b2-obstruction.md`:

1. whether loop-freeness was being smuggled into “trivial valuation”; and
2. whether the coefficient-one assembly still needed scalar residue fields
   or split mesh relations.

Both checks pass.  I also independently rechecked the handedness of the
right-module description of the `F_2/F_4` triangular algebra and every
factorization needed to identify its two almost-split sequences.

Thus the following theorem and obstruction are certified.

> **Trivially valued C4.**  If `A` is a basic representation-finite
> finite-dimensional algebra over any field and every AR arrow has valuation
> `(1,1)`, then
>
> ```text
> [q^(|ind A|-4)]R_Q(A;q)=[q^(|ind A|-4)]R_S(A;q).
> ```

> **Sharp proof obstruction.**  Over the finite perfect field `F_2`, the
> `B_2` species in Section 3 has a rooted deleted four-set containing an
> underlying marked hook which is nevertheless ladder-good.  Hence the
> existing proof cannot be extended to genuinely valued species by erasing
> the valuations.

The second assertion is not a counterexample to C4 or OP.

## 1. Loop-freeness is automatic

Let `f:X->X` be an irreducible endomorphism in a finite-length module
category.  Factor it through its image:

```text
X ->> im(f) >-> X.
```

By irreducibility, either the epimorphism is a split monomorphism or the
monomorphism is a split epimorphism.  In the first case the epimorphism is an
isomorphism, so `f` is monic; in the second the monomorphism is an
isomorphism, so `f` is epic.  A monic or epic endomorphism of a finite-length
module is an isomorphism.  This contradicts the definition of irreducible,
which excludes split isomorphisms.

Therefore an AR quiver of an Artin algebra has no loop, over every base
field, independently of its valuations.  Theorem C4-TV does not need a
separate no-loop hypothesis.

## 2. Why `(1,1)` is exactly the multiplicity hypothesis

For indecomposables `X,Y`, the valued AR quiver has one underlying arrow
`X->Y` exactly when the irreducible bimodule `Irr(X,Y)` is nonzero.  ARS
VII.1 Proposition 1.3 identifies the two valuation coordinates with:

```text
mult_X(minimal-right-almost-split middle ending at Y),
mult_Y(minimal-left-almost-split middle starting at X).
```

The exact local source is
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 11405--11418; mesh rotation transposes these two coordinates at lines
11420--11468.

Consequently valuation `(1,1)` gives precisely one copy of every displayed
predecessor in every right mesh and one copy in the rotated mesh.  There is
no additional “parallel underlying arrow” datum: a higher-dimensional space
of irreducibles would enlarge at least one valuation coordinate and violate
the hypothesis.

Nontrivial vertex division rings do not create another coefficient in the
closure test.  Iyama's recursion is performed in the split Grothendieck
monoid of objects:

```text
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+.
```

The factor-category theorem retains the full restricted AR species, and the
radical-layer theorem says that a deleted projective is reached exactly when
its object multiplicity is positive.  The value of its simple functor at the
projective is a positive-dimensional division-ring vector space, so it can
change dimension but cannot change vanishing.  See Iyama I, local extraction
lines 1400--1452, and Iyama II, local extraction lines 395--498.

This checks each possible use of modulation in the assembly:

- Theorem L sees actual object multiplicities; `(1,1)` makes its four-vertex
  recursion the checker's coefficient-one recursion.
- Theorem R, E0, raw B4, and the decorated E1 grids use only the underlying
  arrow incidence and partial translation.
- The hook satellite count is ordinary vertex-set inclusion--exclusion once
  the coefficient-one hook law is known.
- CBHR and the no-sectional-cycle theorem are statements about irreducible
  arrows in Artin module categories, not about chosen scalar mesh bases.
- Lemmas C/D/X and R9--R11 use composition length and actual middle
  multiplicities.  Under `(1,1)` their displayed equalities are exactly the
  audited ones; extra residue-division-ring dimensions never enter.
- The cyclic checker is used only in the safe direction: every actual
  induced four-pattern satisfies its necessary incidence/length filters,
  and zero abstract survivors violate the coefficient-one hook law.  It
  does not assume that an unmodulated mesh category realizes every pattern.

Thus no scalar splitting or equality `End(X)/rad=k` remains after trivial
valuation is assumed.  That stronger equality is merely a convenient
sufficient condition for `(1,1)`, via ARS VII.2 Proposition 2.2 and
Corollary 2.3 (local lines 11761--11792).

## 3. Independent right-module and almost-split audit of the B2 species

Put

```text
k=F_2,       K=F_4,
Lambda = [[K,K],[0,k]],
```

with the usual `(K,k)`-bimodule `K` in the upper-right corner.  Let `e_1,e_2`
be the diagonal idempotents.  For a **right** module `M`, set

```text
X=M e_1,       Y=M e_2.
```

Then `X` is a right `K`-space, `Y` a right `k`-space, and multiplication by
`e_1 Lambda e_2=K` is exactly a `k`-linear map

```text
f:X tensor_K K -> Y,
```

or simply `f:X->Y`.  Hence the triple convention in the preceding note has
the correct right-module orientation.  The indecomposable projectives are

```text
e_1 Lambda=(K,K,id)=P,
e_2 Lambda=(0,k)=Q.
```

Choose `omega^2=omega+1` and `lambda(a+b omega)=b`.  With

```text
U=(K,k,lambda),       W=(K,0),
```

direct enumeration gives the following Hom cardinalities (row = source,
column = target):

|  | `Q` | `P` | `U` | `W` |
|---|---:|---:|---:|---:|
| `Q` | 2 | 4 | 2 | 1 |
| `P` | 1 | 4 | 4 | 4 |
| `U` | 1 | 1 | 2 | 4 |
| `W` | 1 | 1 | 1 | 4 |

In particular

```text
End(Q)=End(U)=k,       End(P)=End(W)=K,
```

so all four objects are indecomposable.

For

```text
pi=(id_K,lambda):P->U,
```

the kernel is `Q`.  Every map to `U` which is not a retraction factors
through `pi`:

- `Hom(P,U)` is indexed by `K` and comes from `End(P)=K`;
- `Hom(Q,U)` is indexed by `k` and lifts because `lambda:K->k` is onto;
- the only non-retraction in `End(U)=k` is zero;
- `Hom(W,U)=0`.

The stabilizer equation `pi h=pi` in `End(P)` has only `h=1`, so `pi` is
right-minimal.  Therefore

```text
0->Q->P->U->0                                           (3.1)
```

is almost split.

For the second sequence take

```text
g:U^2->W,       g_X=[1,omega],       g_Y=0.
```

Its `K`-kernel is generated by `(omega,1)`.  On that kernel the structure
map is

```text
z |-> (lambda(omega z),lambda(z)):K->k^2,
```

whose matrix in the bases `(1,omega)` is invertible, so `ker g=P`.  For
factorization:

- a pair of maps `U->U` supplies coefficients in `k^2`, and
  `{1,omega}` spans every element of `Hom(U,W)=K`;
- `Hom(P,U)=K`, so every map `P->W` factors through even one component;
- maps `Q->W` vanish, and the only non-retraction `W->W` is zero.

If an endomorphism matrix `H in M_2(k)` satisfies `[1,omega]H=[1,omega]`,
`k`-linear independence forces `H=1`; hence `g` is right-minimal.  Thus

```text
0->P->U^2->W->0                                         (3.2)
```

is almost split.  This independently confirms

```text
theta(U)=P, tau(U)=Q,       theta(W)=2U, tau(W)=P,
```

and the transposed valuations `(1,2)` on `P->U` and `(2,1)` on `U->W`.

The normal-form proof in the preceding note shows these are all
indecomposables.  I reran

```text
bash tools/uv-run python experiments/op-invariance/valued_b2_hook_boundary.py
```

after adding explicit right-minimal stabilizer checks.  It reproduced the
Hom table, both factorization tables, the two exact kernels, and the factor
ladder

```text
W, 2U, P.
```

The paired JSON and Markdown output agree with the rerun.

## 4. Final scope statement

The exact clean scope proved by the present mechanism is therefore:

```text
arbitrary ground field + representation-finite + every AR valuation (1,1).
```

Loop-freeness is automatic.  Neither algebraic closure nor split residue
division rings are separately needed once `(1,1)` is assumed.  Conversely,
finite and perfect ground fields alone permit `(1,2)/(2,1)` valuations and
already invalidate the marked-hook gate.  General valued C4 remains open.

## Proposed ledger changes

None without owner instruction.  If the preceding note is recorded, cite
this note as the independent hidden-hypothesis and right-module audit of both
Theorem C4-TV and the finite-field species boundary.
