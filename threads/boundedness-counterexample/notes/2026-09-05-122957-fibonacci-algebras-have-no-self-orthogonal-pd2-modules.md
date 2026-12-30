# Fibonacci algebras have no self-orthogonal modules of projective dimension two

Date: 2026-09-05T12:29:57+09:00
Agent: Codex
Status: proved/agent

## Statement and presentation

Fix any field `k` and an integer `n>=3`. Let `F_n` have vertices `0,1`
and arrows `r_i`, `1<=i<=n`, from `0` to `1` for odd `i` and from `1`
to `0` for even `i`. Impose precisely the quadratic monomial relations

```text
r_i r_j=0 whenever i>j and i-j is odd.
```

Products are in traversal order. Thus a nonzero path has strictly increasing
arrow indices. These are the Fibonacci algebras, with the presentation
fixed here to avoid path-convention ambiguities. They have global dimension
`n` and Loewy length `n+1`.

For every finitely generated right `F_n`-module `N`,

```text
pd N=2  =>  Ext^2(N,N) is nonzero.                         (1)
```

The statement holds also for left modules. In particular, a self-orthogonal
module of projective dimension at most two actually has projective
dimension at most one, and has a classical tilting completion. Such a
module has at most two nonisomorphic indecomposable summands.

This excludes an infinite family of ambient global dimensions from the
projective-dimension-two attack. It does not settle Boundedness for all
modules over any `F_n`, nor for arbitrary presilting complexes.

For the literature identification see Qunhua Liu and Dong Yang,
*Stratifications of algebras with two simple modules*,
[arXiv:1310.3480v1](https://arxiv.org/abs/1310.3480v1), local source
`references/items/arxiv/1310.3480v1/source/arxiv-source.tex`,
lines 523--540 and 604--608. Their unit-multiplicity `A_n` is this
family up to opposite/path convention. Reversing indices and, when
necessary, swapping vertices identifies the opposite with the displayed
family. The argument below proves (1) directly from the presentation;
the literature is used for identification and the ambient global dimension.

## The minimal resolution

Write `a=r_1`, `c=r_2`, `P_i=e_iF_n`, and

```text
K=P_0/aP_1.
```

Multiplication by `a` embeds `P_1` in `P_0`: every nonzero path starting
at vertex one begins with an even index at least two, so prefixing `a`
never introduces a relation. The projectives have Loewy lengths

```text
LL(P_0)=n+1,             LL(P_1)=n.
```

Their longest paths are respectively `r_1...r_n` and `r_2...r_n`.
The longest path of `K` is `r_3...r_n`.

Let `N` have projective dimension two. Suppose first that
`Ext^2(N,N)=0`. The first projective in its minimal resolution embeds
in the radical of the middle projective. Every such radical has Loewy
length at most `n`, so this first projective is `P_1^s` with `s>0`.

Moreover `top N` contains no `S_1`. Indeed, vanishing of second self-Ext
makes `Hom(P_middle,N) -> Hom(P_1^s,N)` surjective. Every map in its
image has image in `rad N`, because the first differential is radical.
If `S_1` occurred in `top N`, projectivity would lift a nonzero map
`P_1 -> top N` to a map `P_1 -> N` whose image is not radical.
This is a contradiction. Thus the resolution has the form

```text
0 -> P_1^s -> P_0^u direct-sum P_1^v -> P_0^t -> N -> 0.   (2)
```

Every radical map out of `P_0` into a projective annihilates `aP_1`.
To check this, its value on the generator of `P_0` is a linear
combination of nontrivial paths ending at vertex zero. The last arrow
of each such path has even index at least two; following it by `r_1`
is a relation. Hence the kernel at the middle term of (2) contains
`(aP_1)^u`, and comparison of dimensions gives `s>=u`.

For the reverse inequality put `z=r_2...r_n` in `P_1`. A radical
endomorphism of `P_1` kills `z`: its last arrow has odd index at least
three, and cannot be followed by `r_2`. A map `P_1 -> P_0`, on the
line `kz`, can have image only in `kaz`. The only path ending at
vertex one that can be followed by `r_2` is `r_1` itself. Injectivity
of the first map in (2), restricted to these `s` independent lines,
therefore forces `s<=u`. It follows that

```text
s=u>0,       ker(P_middle -> P_0^t)=(aP_1)^u,
Omega N = K^u direct-sum P_1^v.                            (3)
```

This derivation of (3) needs only `top N` supported at vertex zero;
the self-Ext assumption above was used to obtain that top condition.

## A constraint from the longest paths

Use the embedding `Omega N -> rad(P_0^t)` and set `z'=r_3...r_n`.
In each `K` summand of (3), the line `kz'` is nonzero. A map
`K -> rad P_0` sends this line into `kacz'`: its value on the
generator of `K` is a sum of nontrivial paths ending at vertex zero,
and the only one which can be followed by `r_3` is `r_1r_2`.

In each `P_1` summand use the nonzero line `kz=kcz'`. As above,
any map `P_1 -> rad P_0` sends it into `kaz=kacz'`. Thus the direct
sum of `u+v` independent lines embeds into a space of dimension `t`.
Consequently

```text
u+v <= t.                                                 (4)
```

Put `alpha=dim_k(P_1 e_1)` and `beta=dim_k(K e_1)`. Since `n>=3`,
the paths `e_1,r_2r_3` belong to `P_1 e_1`, and `r_3` belongs to
`K e_1`. Hence `alpha>=2` and `beta>=1`. Also
`dim_k(P_0 e_1)=alpha+beta`. Write `w=t-u-v>=0`. From (3),

```text
y := dim_k(N e_1)
   = (alpha+beta)t-beta u-alpha v
   = alpha u+beta v+(alpha+beta)w,
y-t >= u > 0.                                             (5)
```

## The nonzero second self-extension

The exact sequence `0 -> P_1 --a--> P_0 -> K -> 0` gives

```text
Ext^2(N,N) = Ext^1(K,N)^u,
dim_k Ext^1(K,N) = y-rank(a:N e_0 -> N e_1).                (6)
```

Multiplication by `a` on `P_0^t` has rank `t`: it kills every
nontrivial path ending at vertex zero, and sends each vertex idempotent
to the corresponding copy of `a`. Its rank on the quotient `N` is
therefore at most `t`. Equations (5)--(6) imply

```text
dim_k Ext^2(N,N) >= u(y-t) >= u^2 > 0,
```

contradicting the assumed vanishing. This proves (1). More precisely,
the displayed lower bound holds for every projective-dimension-two module
whose top is supported at vertex zero; a top containing `S_1` already
gives a nonzero second self-extension by the top argument.

For the left-module assertion, reverse every arrow and then replace its
index `i` by `n+1-i`. Reverse-order relations become the displayed
relations again. When `n` is odd also interchange vertices zero and one.
Thus `F_n^op` is isomorphic to `F_n`, and (1) applies on both sides.

## Verification and the remaining search

The [verification record](../../../results/boundedness-counterexample/fibonacci-pd2.md)
checks the projective lengths and simple resolutions for `n=3,...,8`
over `GF(2)`. For each algebra it constructs
`N=P_0/(r_1r_2)F_n`, checks `pd N=2`, `Omega N=K`, and finds a
nonzero second self-Ext. These are six finite checks of the structural
calculation, not a bounded substitute for the proof above.

On `F_4`, an exact census through module length five has 102
indecomposable types. Adding every indecomposable projective and injective
gives 104 types. Only the two projectives and two injectives are
self-orthogonal; their compatibility graph has just the projective pair
and injective pair. The verifier additionally checks (3)--(4) and the
second-Ext lower bound on every projective-dimension-two type in this
pool whose top is supported at vertex zero.

## Canonical implications

- Catalog claim 64 excludes projective-dimension-two witnesses over every
  Fibonacci algebra `F_n`, `n>=3`, without a module-dimension or field bound.
- The concrete global-dimension-four host
  `k(0 => 1 => 0)/(ca,da,db,bc)`, with forward arrows `a,b` and return
  arrows `c,d`, cannot support the current projective-dimension-two attack.
  No additional Loewy truncation is present; `acbd` is nonzero. In
  particular this host was not among the old Loewy-four algebras.
- Modules of projective dimension at least three over these algebras remain
  open beyond the recorded finite pool. A projective-dimension-two attack
  needs a different algebra, for which the kernel and longest-path
  constraints in (3)--(4) fail. Nonmonomial deformations are a possible
  route, but none has been certified here as a viable host.
