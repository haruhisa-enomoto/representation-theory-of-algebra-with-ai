Date: 2026-07-15T17:17:12+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: full-colon-conservation
Related strands: common-core-pascal-current, signed-incidence, noninvertible-morita-context

# Pairwise product defects and the internal semilattice Morita context both collapse

## Outcome

The first signed/noninvertible fixed-sandwich mechanisms fail for two different
structural reasons.

First, a pairwise product-defect pairing cannot even distinguish all exact
shadows.  This is stronger than failure of the binary predicate `LR=W`.  On
loop core `1991`, the four distinct left shadows indexed by

```text
1985, 1987, 1989, 1991
```

have exactly the same full product subspace against every one of the eight
right shadows.  After deleting the universal top cone points from
`2026-07-15-170823-codex-exact-product-dowker-complexes-are-simplices.md`, the
three non-top rows `1985,1987,1989` remain identical.  Hence no scalar pairing

```text
B_phi(L,R)=phi(LR),
```

even with `phi` allowed to see the embedded product subspace or the defect
`W/LR`, can be nondegenerate.  Mixed D5 core `519186` has the same obstruction
on a much larger scale: only `23/30` distinct full-product profiles occur on
its `42/42` shores.

Second, Möbius diagonalization of the raw union semilattice gives a complete
formal no-go for an internal semilattice Morita index.  The two shadow quotient
algebras are split direct summands supported on the c-fixed and d-fixed exact
states.  Their supports meet only at the common top `K`; their tensor product
has dimension one and every higher Tor vanishes.  Thus the internal context
remembers the already common top and leaves the two complementary ranks
unrelated.  This phenomenon is compatible with the abstract two-coordinate
commuting-closure example having exact counts `2/1`, so it cannot force OP.

There is nevertheless one genuine piece of new leverage.  The first atomic
middle-channel family

```text
(L,R,x) |-> L J_x R,       x in K,
```

restores complete shadow separation on loop `1991`, maximal D4, and mixed D5
`519186`.  It does not do so on crossing, and separation is not conservation.
This is therefore a calculational boundary, not a proof: any surviving
fixed-sandwich index must be higher/nonlocal and retain actual channel
subspaces or additional representation-theoretic labels.  It cannot be a
pairwise scalar character of `LR` or an internal raw-semilattice context.

## 1. Exact pairwise product-profile obstruction

Fix a common core `K` and write

```text
L_A=U J_A,        R_B=J_B V,        W=U J_K V
```

for the exact left and right shadows.  Consider the full product table

```text
P_K(A,B)=L_A R_B subset W.                              (1.1)
```

This table is strictly richer than exact-product compatibility: it retains
the exact stable-morphism subspace in every source-target block.  For any map
`phi` from embedded subspaces below `W` to a field, abelian group, or set, the
row of the induced table `phi(P_K(A,B))` depends only on the full row of
(1.1).  Consequently, two equal rows of (1.1) remain equal after every such
scalarization.  The same applies to any invariant of the embedded quotient
module `W/P_K(A,B)` because `W` is fixed.

The exact GF(2) stable-Hom computation gives:

| core | shadows | distinct full-product profiles L/R | first left duplicate |
|---|---:|---:|---|
| crossing `7961` | `20/20` | `5/5` | `6400,6408,6416,6424` |
| loop `1991` | `8/8` | `5/8` | `1985,1987,1989,1991` |
| maximal D4 `3855` | `16/16` | `9/12` | `3841,3843,3845,3847,3849,3851,3853,3855` |
| mixed D5 `519186` | `42/42` | `23/30` | `492546,492562` |

The listed groups consist of distinct left shadows: full residual recovery
identifies equality of left shadows with equality of their c-closures, and
the table is indexed by distinct exact c-fixed states.  Thus this is not a
duplicate-coordinate artifact.

The two universal cone vertices do not cause the obstruction.  Removing
`L_K` and `R_K` leaves the duplicate loop group

```text
1985,1987,1989
```

and the D5 pair

```text
492546,492562.
```

In fact the larger D5 group containing the top leaves five distinct non-top
left rows

```text
518144,518160,519168,519170,519184
```

with the same cone-reduced full-product profile.  Hence a relative or reduced
Dowker construction does not become separating merely by decorating each
edge with its exact product subspace.

This proves the following scoped no-go.

**Pairwise product-defect obstruction.**  No universal nondegenerate scalar
pairing whose `(A,B)` entry factors through `L_A R_B subset W`, or through the
embedded quotient `W/(L_A R_B)`, exists on exact shadow packets.  Loop core
`1991` already refutes left nondegeneracy after top-cone reduction.

This does not rule out a chain complex whose differentials also use
inclusions among different `L`'s, different `R`'s, or longer multiplication
words.  It rules out pairwise entry data as the complete mechanism.

## 2. Canonical scalar and Möbius contractions also fail

The exact product ideals were subjected to the first canonical signed
contractions.  The ranks over `Q` are:

| core | shores | `dim(LR)` | `dim(W/LR)` | `2^dim(W/LR)` | `mu_P(LR,W)` |
|---|---:|---:|---:|---:|---:|
| crossing `7961` | 20 | 5 | 4 | 5 | 5 |
| loop `1991` | 8 | 4 | 3 | 5 | 5 |
| maximal D4 `3855` | 16 | 5 | 4 | 7 | 6 |
| mixed D5 `519186` | 42 | 16 | 15 | 20 | 17 |

Here `P` is the finite poset of exact product subspaces occurring in (1.1),
ordered by inclusion, and `mu_P(-,W)` is its upper Möbius character.  The
exponential defect ranks are unchanged at bases `3` and `5` on the loop and
D5 controls.  Thus ordinary Euler dimension, a Poincaré-style defect weight,
and the most direct signed incidence character all remain far below the exact
shadow counts.

The full-subspace duplicate theorem of Section 1 is stronger than this rank
table: no alternative scalar character of the same pairwise product entries
can repair the identical rows.

One additional exact observation helps locate the loss.  On all four tested
cores, every cross pair satisfies

```text
L_A intersect R_B = W.                                  (2.1)
```

Therefore the elementary Mayer--Vietoris sequence for `L_A+R_B` has no
variable intersection defect on these controls, and its dimension character
is separable:

```text
dim(L_A+R_B)=dim L_A+dim R_B-dim W.
```

Equation (2.1) is only verified on the named GF(2) cores; no universal
intersection theorem is claimed.

## 3. Möbius diagonalization of the two kernel congruences

There is a field-independent formal description of why raw-semilattice
Möbius theory alone cannot supply the missing index.

Let

```text
F=F_K={R:jR=K},
C={A:cA=A, dA=K},
D={B:dB=B, cB=K}.
```

The raw fiber `F` is a finite join-semilattice under union, and `c:F->C` and
`d:F->D` are surjective join homomorphisms.  For any field `k`, form the
semilattice algebra `kF`, with basis `[R]` and multiplication

```text
[R][S]=[R union S].                                      (3.1)
```

Define

```text
Z:kF -> k^F,
Z([R])_X = 1 if R subset X, and 0 otherwise.              (3.2)
```

This is an algebra map because `R union S subset X` exactly when both
`R subset X` and `S subset X`.  Its matrix is the zeta matrix of `F`, which
is unitriangular after any linear extension.  Hence

```text
kF isomorphic to k^F                                    (3.3)
```

over every field.  Write `p_X` for the primitive coordinate idempotent
corresponding to `X` under (3.3).

The quotient algebra map induced by `c` has support exactly `C`.  Indeed, for
`A in C`, the character of `kC` indexed by `A` pulls back as

```text
1_(cR subset A) = 1_(R subset A),                        (3.4)
```

because `A` is c-closed.  Conversely, if the character indexed by `X in F`
factors through `c`, then `X` and `cX` have the same c-image.  Its value is
one on `X`, so it must be one on `cX`; hence `cX subset X`, and extensivity
gives `cX=X`.  Since `jX=K`, this also gives `dX=K`, so `X in C`.  The d-hand
is identical.

Consequently, with

```text
e_C=sum_(A in C) p_A,       e_D=sum_(B in D) p_B,
```

one has

```text
kC isomorphic to e_C kF,       kD isomorphic to e_D kF.  (3.5)
```

But

```text
C intersect D={K}.                                          (3.6)
```

For if `X` lies in both, c-fixedness from `C` and the equation `cX=K` from
`D` force `X=K`; the common core itself lies in both.  Therefore

```text
e_C e_D=p_K,
e_C kF tensor_(kF) e_D kF isomorphic to k p_K,
Tor_i^(kF)(e_C kF,e_D kF)=0 for i>0.                       (3.7)
```

The Tor vanishing follows already from the split semisimplicity (3.3).  In
particular, the complementary summands `(e_C-p_K)kF` and `(e_D-p_K)kF` are
orthogonal.  The internal noninvertible Morita context sees only the common
top and contains no differential capable of comparing

```text
dim (e_C-p_K)kF=|C|-1,
dim (e_D-p_K)kF=|D|-1.                                   (3.8)
```

The same collapse appears directly on the kernel congruences.  For every
`R in F`,

```text
R  theta_c  cR  theta_d  K,
```

because `d(cR)=dcR=jR=K`.  Thus `theta_c join theta_d` is the universal
congruence and the largest common semilattice quotient is the singleton top.

Ordinary Green theory adds nothing at this level.  A finite semilattice is
commutative and idempotent, and equality of principal ideals forces equality
of their least generators; hence all Green L-, R-, H-, and D-relations are
equality.  Passing to the two quotient semilattices simply restates their
unknown cardinalities.

This theorem does not use the desired equality.  It is compatible with the
two-coordinate abstract commuting-convex-closure witness from
`2026-07-15-143242-codex-common-core-pascal-split-current-and-mobius-obstructions.md`,
whose exact shores have sizes `2/1`.  In that witness (3.6)--(3.7) still give
the same one-dimensional common context.  Therefore no theorem internal to
the unlabelled algebra `kF` and its two quotient maps can force shadow
neutrality without extra representation-theoretic input.

## 4. First higher channel: exact leverage and exact boundary

The product collapse suggests retaining one intermediate coordinate ideal.
For every `x in K`, compute the exact subspace

```text
P_x(A,B)=L_A J_x R_B.                                    (4.1)
```

The family of full subspace-valued profiles has the following separation
counts:

| core | shadows | distinct `(P_x(A,B))_(x,B)` left profiles | distinct right profiles |
|---|---:|---:|---:|
| crossing `7961` | 20/20 | 5 | 5 |
| loop `1991` | 8/8 | 8 | 8 |
| maximal D4 `3855` | 16/16 | 16 | 16 |
| mixed D5 `519186` | 42/42 | 42 | 42 |

Thus the degree-two/atomic-channel data restores precisely the information
lost by pairwise products on the two mandatory deficient controls, loop and
mixed D5.  This is real calculational leverage: it supplies a finite exact
state on which a higher bar or Morita-context differential could act.

It is not yet a conservation law.  Distinct profiles do not give a canonical
pairing, a vanishing Fredholm index, or equal cardinalities.  Moreover the
crossing control shows that the family (4.1) alone is not universally
separating.  Individual scalar dimension matrices have maximum ranks `1` on
loop and D4 and `5` on mixed D5.  A viable higher construction must therefore
retain actual channel subspaces and either add deeper words or a genuine
boundary/AR label; merely summing channel dimensions repeats the scalar loss.

This conclusion is deliberately narrower than the earlier owner-coupled bar
no-go.  It does not assert that every higher complex collapses.  It identifies
the first word length at which the loop/D5 product-profile kernel disappears,
and the crossing case where that word length is still insufficient.

## 5. Verification, scope, and adversarial audit

The permanent verifier is the extended exact-product artifact:

```text
experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
data/op-invariance/fixed_sandwich_shadow_compatibility.json
results/op-invariance/fixed_sandwich_shadow_compatibility.md
```

Run from the repository root:

```bash
uv run python experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
```

The final run completed at `2026-07-15T17:15:43+09:00`; Python
byte-compilation passed.  The script works with exact stable-Hom subspaces over
GF(2), factors all maps through injectives, rechecks ideal idempotence, and
uses exact rational ranks for the displayed scalar matrices.

- The product-profile obstruction is equality of exact embedded stable
  subspaces, not equality only of dimensions or supports.
- Shore equality on the four controls was known before this computation and
  is not used as proof.  Every displayed strict rank is a mechanism no-go.
- The semilattice-algebra theorem is field-independent and formal.  Its
  compatibility with the abstract `2/1` witness prevents reading the
  one-dimensional tensor context as neutrality.
- Equation (2.1) and all channel-profile counts are verified only on the four
  named GF(2) cores.
- Full channel separation on loop/D5 is leverage, not completion.  No weak OP,
  graded OP, or counterexample is claimed.
- The fixed-sandwich reformulation remains active.  The no-go removes pairwise
  product-defect characters and internal raw-semilattice contexts; it points
  to a genuinely higher representation-labelled channel complex.

## Proposed ledger changes

1. Extend row 72/O12 by the pairwise product-defect obstruction: after top-cone
   reduction, loop shadows `1985,1987,1989` have identical full exact product
   profiles, so no scalar `phi(LR)` or invariant of `W/LR` can be a
   nondegenerate universal pairing.  Record the analogous D5 duplicates.
2. Add the exact scalar ranks for product dimension, defect dimension,
   exponential defect, and product-poset Möbius characters on loop `1991` and
   D5 `519186`; all are strictly deficient.
3. Record the field-independent semilattice no-go: Möbius diagonalization makes
   the two quotient algebras direct summands supported on `C,D`, with
   `C intersect D={K}`, tensor context `kp_K`, and no higher Tor.  Green
   relations on the union semilattice are trivial.
4. Keep a higher channel route open: full atomic words `L J_x R` separate both
   shores on loop/D4/D5 but not crossing.  Require an actual channel-subspace
   differential plus further crossing/boundary data; do not replace it by a
   scalar dimension contraction or claim that separation proves balance.
5. Add an adversarial warning that cone reduction plus exact edge labels is
   still not separating: the loop duplicate survives deletion of both maximum
   shadows.
