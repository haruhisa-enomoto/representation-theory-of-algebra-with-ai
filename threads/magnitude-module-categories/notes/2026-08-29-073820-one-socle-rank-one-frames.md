# Rank-one frames in a one-socle factor

Date: 2026-08-29T07:38:20+09:00

Agent: Codex (GPT-5.6)

## Scope

Retain Claim 22's one-socle setup.  Thus `A` is a basic
representation-finite bound path algebra over an algebraically closed field,
`0 != w in rad A` spans the two-sided ideal `kw`, `B=A/(w)`, and

```text
D={X in ind A : Xw != 0},
Q=(A-mod)/[B-mod],
F(X)=Xw,                         d_X=dim_k F(X).
```

The functor `F` is faithful on `Q`, represented by `P_i` and corepresented
by `I_j`, when `w in e_i A e_j`.  This note isolates the objects on which
`F` has dimension one and shows that every object of `Q` has exact frames by
such objects.  The construction is intrinsic and uses neither a covering nor
finite-hammock theory.

Right-module notation is used below, as in the one-socle computation notes.
The left-module statement follows by passing to the opposite algebra.

## 1. Exact rank-one frames

Let

```text
D_1={R in D : d_R=1}.
```

### Lemma

For every `X in D`, with `d=d_X`, there are objects
`R_1,...,R_d` and `S_1,...,S_d` in `D_1` and morphisms in `A-mod`

```text
phi: direct_sum_r R_r -> X,
psi: X -> direct_sum_r S_r
```

such that `F(phi)` and `F(psi)` are isomorphisms.  Consequently there are
exact sequences in `A-mod`

```text
0 -> K_X -> direct_sum_r R_r -> X -> C_X -> 0,          (1)
0 -> K'_X -> X -> direct_sum_r S_r -> C'_X -> 0,        (2)
```

whose four end terms `K_X,C_X,K'_X,C'_X` are annihilated by `w`, hence are
`B`-modules.

More precisely, for every line `L` in `Xw`, the source frame can be chosen
to contain a monomorphism `R -> X`, with `R in D_1`, whose image under `F`
is `L`.  Dually, every hyperplane of `Xw` is the kernel of the map on
`w`-images induced by an epimorphism `X -> S` with `S in D_1`.

### Proof

Because `kw` is a two-sided ideal, `Aw=kw`.  Fix a basis
`v_1,...,v_d` of `Xw` and choose `x_r in X` with `x_rw=v_r`.  The cyclic
submodule `N_r=x_rA` satisfies

```text
N_rw=x_r(Aw)=k v_r.
```

Decompose `N_r` into indecomposables.  Since action by `w` respects direct
sums and `dim N_rw=1`, exactly one summand `R_r` is not annihilated by `w`;
it has `d_(R_r)=1`.  The inclusion `R_r -> N_r -> X` sends `R_rw`
isomorphically onto `kv_r`.  Their direct sum is the required `phi`.

Let `K_X` and `C_X` be its kernel and cokernel.  The restriction of `phi`
to the `w`-images is an isomorphism.  Hence, for `z in K_X`,

```text
phi(zw)=phi(z)w=0
```

forces `zw=0`.  Right exactness of `(-)w` gives `C_Xw=0`.  This proves
`(1)` and the assertion for individual lines.

Apply the construction just proved to the dual module `D(X)` over
`A^op`, and then dualize the resulting sequence.  The transpose action of
`w` has the same rank, and lines in its image correspond to hyperplanes of
`Xw`.  This gives `(2)` and the dual refinement.  ∎

The five-term sequences `(1)`--`(2)` are not split decompositions in `Q`.
They are `B`-ended relative two-extensions; for example `(1)` determines a
class in `Ext_A^2(C_X,K_X)`.  The possible nontriviality of these classes is
exactly the information lost by treating a thick object as a direct sum of
its rank-one frame.

## 2. The rank-one incidence core

### Proposition

The full subcategory `Q_1` of `Q` on `D_1` is the `k`-linear incidence
category of a finite bounded poset.  Its least and greatest elements are
`P_i` and `I_j`.

### Proof

For `R,S in D_1`, faithfulness gives an injection

```text
Q(R,S) -> Hom_k(Rw,Sw)=k.                               (3)
```

Thus every such Hom space has dimension at most one and every endomorphism
ring is `k`.  If two composable morphisms between rank-one objects are
nonzero, their images under `F` are nonzero maps between one-dimensional
spaces.  Their composite is therefore nonzero.  Define

```text
R <= S  iff  Q(R,S) != 0.
```

This relation is reflexive and transitive.  If both `R<=S` and `S<=R`, the
two composites are nonzero scalar endomorphisms.  Each of the two maps then
splits, so indecomposability gives `R isomorphic to S`.  Hence the relation
is antisymmetric on isomorphism classes.

Normalize every nonzero morphism by requiring its image under `F` to be the
identity scalar.  Compositions of normalized maps are normalized, so `(3)`
identifies `Q_1` with the incidence category of this poset.  Finally,
representability and corepresentability give

```text
Q(P_i,R)=Rw != 0,                 Q(R,I_j)=D(Rw) != 0,
```

for every `R in D_1`.  Since `d_(P_i)=d_(I_j)=1`, these are respectively
the least and greatest elements.  ∎

Combining the proposition with the refined part of the lemma gives a useful
factorization statement: every basis of `Q(P_i,X)=Xw` can be represented by
maps `P_i -> R_r -> X` whose second maps are monomorphisms and whose
intermediate objects lie in the bounded incidence core.  Dually, a basis of
`Q(X,I_j)` factors through epimorphisms from `X` to rank-one objects.

## 3. What this changes in the open sign problem

Claim 23 asks for

```text
e^+(Q,d)=q-1-sum_(R in Proj Q)(d_R-1)>=0               (4)
```

and for the corresponding essential-ladder boundary inequality.  The new
frames give an exact meaning to each subtraction `d_R-1`: after retaining
one rank-one line, the other frame summands are tied to the object by the
relative two-extension `(1)`.  Thus a proof of `(4)` cannot simply replace a
thick relative projective by `d_R` unrelated rank-one objects.  It must show
that the resulting relative two-extension classes either terminate at the
boundary or contribute independent cycle classes.

This is compatible with the corrected Schur-graph diagnostic.  In all 139
recomputed S5 factors, the correction capacity is `dim H_0+dim H_1`; four
charge-two cases have only one edge-disjoint boundary path, and the second
unit is carried by a remote cycle.  The frame sequences identify the missing
categorical datum that such a cycle must retain: a nontrivial relation among
rank-one line factorizations, rather than a second disjoint path.

The remaining proof target is now precise: construct, from Iyama's essential
left and right ladders, a map from the boundary space generated by the
`B`-ended frame classes into the relative `H_0+H_1` space of the factor and
prove it injective.  This would prove both Claim 23 signs.  The injection is
not proved here.

## 4. Minimal-faithful-module comparison

Bergman's theorem on minimal faithful modules was checked as a possible
shortcut.  When the whole two-sided socle of an algebra is the simple
bimodule `kw`, his result implies that a faithful module has a faithful
subfactor with simple top and simple socle.  The exact source is George M.
Bergman, *Minimal faithful modules over Artinian rings*, arXiv:1310.5365v2,
Theorem `T.main` and Proposition `P.socle`, with source locators
`references/items/arxiv/1310.5365v2/source/arxiv-source.tex`, lines
1312--1357 and 1883--1939.

That theorem does not make all relative projectives rank one.  In the
existing `GF(2)` diagnostic for

```text
A=k(1 loop x, 1 -> 2 by a)/(x^3),      w=x^2a,
```

the two-sided socle is generated by `w`, while the one-socle factor has a
relative projective `X` with dimension vector `(6,4)` and `dim Xw=2`.
This is the record `S2_L1+a_x3only`; the exact dump is produced by
`.research-scratch/magnitude-module-categories/claude-layer-hammock/dump_case.py`.
The diagnostic is bounded evidence, but it rules out using the
minimal-faithful theorem as a formal claim that the relative boundary is
thin.  The rank-one frame lemma applies to that thick projective without
making such a claim.

## Canonical implications

- Record the exact rank-one source and target frames and the bounded
  incidence core as a proved cover-free claim.
- Refine the one-socle frontier: the missing global map must retain the
  `B`-ended relative two-extension classes of the frames; local matching and
  edge-disjoint flow discard precisely this information.
- Keep both inequalities in Claim 23 open.
