# Rank-three top-radical coupling

Date: 2026-07-26T11:55:42+09:00
Agent: codex, with an independent audit by internal agent
`top_bimodule_attack`
Status: proved/agent

## Result

Let `A` be a split-basic algebra with three simple modules,

```text
gldim(A)<=3,   det C(A)=-1,
```

in the genuinely new branch of Claim 181.  Thus its ordinary quiver is
strongly connected, its left- and right-projective Loewy-maximum sets
`M_L,M_R` are nonempty and disjoint, and every peak complementary minor is
at most `-2`.

Put `J=rad A`, `L=LL(A)`, and

```text
T=J^(L-1),
t_(r,l)=dim_k e_r T e_l,
R_(s,j)=number of arrows s -> j.
```

Then

```text
T=direct sum_(r in M_R, l in M_L) e_r T e_l.       (1)
```

The same top bimodule is constrained in three different ways:

1. a peak self-relation has to be absorbed by the socle of the third
   projective term;
2. every arrow from a right peak to a left peak buries a copy of the top
   radical in a second syzygy;
3. removing `T` changes the Cartan determinant by their exact pairing:

```text
det C(A/T)
  =-1-sum_(r in M_R, l in M_L) t_(r,l) R_(r,l).    (2)
```

In particular, if `M_L union M_R` contains all three vertices, then the sum
in (2) is positive and `A/T` has infinite global dimension.  Thus an actual
counterexample in this vertex-covering subbranch would have to be a
finite-global-dimension socle repair of an explicitly singular quotient.

## Peak self-relations reach the third term

For the minimal left-projective resolution of `S_s`, write

```text
Q_q(s)=direct sum_j (Ae_j)^(B_q(s,j))
```

and put

```text
sigma_(r,j)=[soc(Ae_j):S_r].
```

For `l in M_L`, let

```text
b_l=B_2(l,l)=dim_k Ext_A^2(S_l,S_l)>0.
```

Every entry of the minimal differential `Q_2(l)->Q_1(l)` is radical.
It therefore kills the top Loewy layer of each of the `b_l` copies of
`Ae_l`, giving

```text
(T e_l)^(b_l)
  contained in ker(Q_2(l)->Q_1(l))
  =image(Q_3(l)->Q_2(l)).                           (3)
```

The last differential is injective.  Its inverse image of (3) is a
semisimple submodule of `soc Q_3(l)`.  Terminal Loewy ascent excludes every
left-maximum projective from `Q_3(l)`, so for every `r in M_R`,

```text
b_l t_(r,l)
  <=sum_(j notin M_L) B_3(l,j) sigma_(r,j).         (4)
```

In particular `pd_A S_l=3`.  Dually, a right peak has right projective
dimension three.  The zero third-Betti rows and columns of Claim 181, the
rank-two bound-three theorem, and deletion of a projective-dimension-one
simple give the crossed pattern

```text
l in M_L: (left pd,right pd)=(3,2),
r in M_R: (left pd,right pd)=(2,3).                 (5)
```

## Returning arrows are buried in second syzygies

For every vertex `s`, minimality of `Q_1(s)->Ae_s` gives

```text
J^(L-1)Q_1(s)
 =direct sum_(l in M_L) (T e_l)^(R_(s,l))
 contained in Omega^2(S_s).                        (6)
```

Every simple constituent on the left is an `S_r` with `r in M_R`.
By (5), `pd_A S_r=2`, whereas `pd_A Omega^2(S_s)<=1`.  Such a simple
cannot split from `Omega^2(S_s)`, so in fact

```text
J^(L-1)Q_1(s) contained in J Omega^2(S_s).          (7)
```

If `s in M_R`, then `Q_3(s)=0`; hence
`Q_2(s)->Omega^2(S_s)` is an isomorphism.  Claim 181's cross-peak Euler
zero also gives `B_2(s,l)=0` for `l in M_L`.  Pulling (6) back into the
socles of the permitted projective summands yields, for every `r in M_R`,

```text
sum_(l in M_L) R_(s,l)t_(r,l)
 <=sum_(j notin M_L) B_2(s,j)sigma_(r,j).           (8)
```

These are module-theoretic capacity inequalities, not merely Euler-form
conditions.  For example, if `M_R={r}` and `M_L` consists of the other two
vertices, then (4) forces

```text
e_r soc(Ae_r) != 0.                                (9)
```

The opposite assertion holds when `M_L` is the singleton.

## Coupling to the singular peak repair

Delete a left peak `l`, put `f=1-e_l`,

```text
Gamma=fAf,   M=fAe_l.
```

The singular peak-repair theorem gives

```text
M[-1] isomorphic to M^(b_l)
```

in `D_sg(Gamma)`.  For every right peak `r`, restrict the resolution of
`S_r` to `Gamma`.  Its third term is zero and its second term contains no
`Ae_l`, while its first term contains `Ae_l` with multiplicity `R_(r,l)`.
After the projective terms are killed,

```text
S_r[-1] isomorphic to M^(R_(r,l))                  (10)
```

in `D_sg(Gamma)`.

If `l` is the unique left peak, set

```text
q=sum_(r in M_R) t_(r,l)R_(r,l).
```

Equations (1) and (10) give

```text
(T e_l)[-1] isomorphic to M^q,
[M/(T e_l)]=(1+q)[M] in K_0(D_sg(Gamma)).           (11)
```

The same integer `1+q` is the absolute value in the determinant formula
(2).  This is the precise coupling between the negative determinant repair
and its top radical layer.

## Determinant of the top-socle quotient

Let `N` be the matrix supported on `M_R x M_L` with
`N_(r,l)=t_(r,l)`.  Then

```text
C(A/T)=C(A)-N.
```

Because `M_L` and `M_R` are nonempty disjoint subsets of a three-element
set, one of them is a singleton and `rank N<=1`.  Factor `N=uv'`.  Claim
181 gives, for `r in M_R,l in M_L`,

```text
(C(A)^(-T))_(r,l)=-R_(r,l).                        (12)
```

The matrix determinant lemma now gives

```text
det(C(A)-N)
 =det C(A)(1-v'C(A)^(-1)u)
 =-1-sum_(r,l)t_(r,l)R_(r,l),
```

which proves (2).

If `M_L union M_R` is all three vertices, strong connectivity supplies an
arrow crossing from `M_R` to `M_L`.  Since one peak set is a singleton and
every relevant row or column of `T` is nonzero, the corresponding summand in
(2) is positive.  Hence `|det C(A/T)|>=2`, which is incompatible with finite
global dimension.

If both peak sets are singletons and the third vertex is nonmaximal, equality
`det C(A/T)=-1` remains possible precisely when there is no direct arrow from
the right peak to the left peak.  The argument does not show that global
dimension descends to `A/T`.

## Canonical implications

- Every rank-three bound-three counterexample in the disjoint-peak branch
  must satisfy the terminal-socle capacities (4) and (8).
- When the peak sets cover the vertices, the top-radical quotient is
  necessarily singular with determinant at most `-2`.
- The remaining singleton/singleton case must couple the two exact singular
  peak repairs through a third, nonmaximal vertex; inverse-Cartan signs alone
  no longer see the obstruction.
