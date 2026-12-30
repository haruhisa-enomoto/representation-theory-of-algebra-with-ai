# Rank-two terminal Ext diamond

Date: 2026-07-28T21:06:01+09:00
Agent: codex
Status: proved/agent

## Outcome

Let `A` be a nonsemisimple finite-dimensional split-basic algebra with
exactly two simple modules and finite global dimension `g`. The two simple
projective dimensions on each module side are not merely bounded by `g`:
they are exactly

```text
{g,g-1}.
```

The last three Betti matrices contain a forced diamond of positive entries.
For the determinant-`-1` hunt this replaces the former
`sum_g (g-3)^2` terminal-degree cover by exactly one tuple for each possible
value of `g`.

## Conventions

For left modules let `P_j` cover the simple `S_j`; for right modules let
`R_i` cover the simple `T_i`. Put

```text
E_n(i,j)=dim_k Ext_A^n(S_i,S_j).
```

Thus `E_n(i,j)` is the multiplicity of `P_j` in degree `n` of the minimal
resolution of `S_i`, and the corresponding right Betti matrix is `E_n^T`.

By Claim 8, the two projective Loewy lengths are distinct on each side. Let

```text
l = index of the shorter left projective P_l,
r = index of the shorter right projective R_r,
t=1-l,   s=1-r.
```

Claim 44's terminal-support theorem gives

```text
supp E_g={(r,l)}.
```

## Terminal-predecessor lemma

Suppose a nonzero terminal term in a finite minimal left projective
resolution is `P_l^m`, where `P_l` is the shorter projective. Its predecessor
must contain the longer projective `P_t`.

Indeed, the terminal differential is an injection

```text
P_l^m -> rad Q.
```

If `Q` contained only copies of `P_l`, and `L=LL(P_l)`, then the injection
would kill the nonzero submodule `J^(L-1)P_l^m`, because its image would lie
in

```text
J^(L-1)rad Q=J^LQ=0.
```

The same lemma holds for right modules.

## Consecutive simple projective dimensions

In row order `(r,s)` and column order `(l,t)`, there are integers
`m,x,y>0` and `a>=0` such that

```text
E_g     = [[m,0],[0,0]],
E_(g-1) = [[a,x],[y,0]].
```

Moreover,

```text
pd_A(S_r)=g,       pd_A(S_s)=g-1,
pd_(A^op)(T_l)=g,  pd_(A^op)(T_t)=g-1.
```

If `g>=2`, then the opposite corner one degree earlier is also positive:

```text
E_(g-2)(s,t)>0.
```

To prove this, apply the lemma to the terminal term `P_l^m` in the
resolution of `S_r`. It gives `E_(g-1)(r,t)>0`. Ext transpose then shows
that `T_t` has projective dimension at least `g-1`; terminal support says
that it is below `g`, so it is exactly `g-1`. Applying the right-hand lemma
to the resolution of `T_l` similarly gives
`pd_A(S_s)=g-1` and `E_(g-1)(s,l)>0`. The terminal terms for `S_s` and
`T_t` again avoid the longer projectives, giving the zero at `(s,t)` in
degree `g-1`. A final application of the lemma to `S_s` gives the positive
degree-`g-2` corner.

The proof also covers `g=1`: the forced degree-zero entries imply
`r=t` and `s=l`, and the two non-top simples are projective.

## Quantitative terminal relay

Assume `g>=2` and write

```text
m=E_g(r,l),       x=E_(g-1)(r,t),
y=E_(g-1)(s,l),   z=E_(g-2)(s,t).
```

For `L=LL(P_l)`, put

```text
u_k=[J^(L-1)P_l:S_k],    v_k=[J^L P_t:S_k].
```

Restricting the two terminal injections to the last radical layer of
`P_l` gives, for each `k`,

```text
m u_k <= x v_k,       y u_k <= z v_k.
```

On the right, define `u'_k,v'_k` analogously from the shorter `R_r` and
longer `R_s`. Then

```text
m u'_k <= y v'_k,     x u'_k <= z v'_k.
```

These inequalities are the forced terminal degrees of Claim 13's
all-stage radical-filtration packing. In particular they give direct
componentwise floors on the three arms `x,y,z`.

## Determinant-minus-one consequences

Claim 10 says that every left and right simple in the rank-two
determinant-`-1` branch has projective dimension at least three. Hence the
consecutive-dimension theorem gives `g>=4`. For any search bound `G` and
certified global-dimension floor `g_0`, the exact terminal tuples are

```text
(g,g-1,g,g-1)
```

after placing the two entries according to `(r,s)` and `(l,t)`, with

```text
max(4,g_0) <= g <= G.
```

Their number is therefore

```text
max(0,G-max(4,g_0)+1).
```

For example, the former floor-five, bound-six cover has two tuples rather
than thirteen.

If `g=4`, the shorter left and right projectives have different indices.
Indeed, if `r=l`, then `s=t`; at `(s,t)` the terminal diamond has
`E_4=E_3=0` and `E_2>0`. Looplessness gives `E_1(s,s)=0`, so the Euler
entry is

```text
(C^(-T))_(s,s)=1+E_2(s,s)>0,
```

contradicting the negative diagonal of
`C^(-T)=[[-d,c],[b,-a]]`. Thus the two Loewy orders are opposite, recovering
the orientation used by the global-dimension-four screen.

## Canonical implications

- Strengthen Claim 44 from unique top support to the full terminal diamond
  and exact consecutive simple projective dimensions.
- Enumerate one terminal degree tuple per possible global dimension in
  Route 1.
- Retain the componentwise terminal relay inside the existing Claim 13
  packing system; it is a mathematical consequence, not a separate solver
  approximation.
