# Marked-theta and acyclic-unfolding return theorems

Date: 2026-08-05T10:17:40+09:00
Agent: codex

## Status and scope

The statements below are `proved/agent`.  They close two finite-dimensional
ordinary realizations of the Pagoda marked-cell pattern as Extension
Conjecture candidates.  They are constructional no-go theorems, not a
positive result on the Extension Conjecture.

All paths are written in traversal order and all modules are right modules.
The marked vertex is `x` and its simple is `S_x`.

## 1. Every nilpotent marked-theta closure has a return channel

Let the quiver have

```text
a:x->x,  b:x->y,  c:y->x,  p:y->y
```

and fix `n,N>=2`.  In both families impose

```text
a^n=bc,  ab=bp,  pc=ca,  p^N=0.                         (1)
```

These relations are the minimal ordinary marked-cell realization of

```text
d(zeta)=a^n,       d(theta)=[a,zeta].
```

### 1.1 Nonzero reverse pairing

Put

```text
A^+_(n,N)=kQ/(relations (1), cb-p^n).
```

Normal bases for its four Peirce components are

```text
e_xAe_x : 1,a,...,a^(N+n-1),
e_xAe_y : b,bp,...,bp^(N-1),
e_yAe_x : c,pc,...,p^(N-1)c,
e_yAe_y : 1,p,...,p^(N-1).
```

Thus `dim A^+_(n,N)=4N+n`.  Write `P=P_x direct-sum P_y`.  After
`d_1=[a,b]:P->P_x`, the minimal resolution of `S_x` alternates

```text
D = [ a^(n-1)   b ]       E = [ a          b       ]
    [   -c     -p ]           [ -c      -p^(n-1)  ].       (2)
```

The products in (2) vanish by (1) and `cb=p^n`.  Solving separately in the
two ending-vertex components gives

```text
dim ker D=2N+n-1,       dim ker E=2N+1.
```

Since `dim P=4N+n`, these dimensions prove

```text
ker D=im E,   ker E=im D,   ker[a,b]=im D.
```

Every entry is radical, so the resolution is minimal and

```text
dim Ext^i_(A^+)(S_x,S_x)=1                 for every i>=0. (3)
```

When `N<=n`, the presentation with `cb=0` is the same case because
`p^n=0`.

### 1.2 Zero reverse pairing beyond the cutoff

Now assume `N>n` and put

```text
A^0_(n,N)=kQ/(relations (1), cb).
```

Associativity gives `bp^n=p^n c=a^(2n)=0`, and normal bases are

```text
e_xAe_x : 1,a,...,a^(2n-1),
e_xAe_y : b,bp,...,bp^(n-1),
e_yAe_x : c,pc,...,p^(n-1)c,
e_yAe_y : 1,p,...,p^(N-1).
```

Starting after `d_1`, four minimal maps are

```text
D = [ a^(n-1)  b ]       E = [ a       0      ]
    [   -c    -p ]           [ -c   p^(N-1)  ],

F = [ 0   bp^(n-1)  0 ]      G = [ -a  b  0     0      ]
    [ c      0      p ]          [  0  0  p     0      ]
                                  [  c  0  0  p^(N-1)  ]. (4)
```

The normal bases give successively

```text
ker[a,b]=im D,  ker D=im E,  ker E=im F,  ker F=im G.     (5)
```

For example, minimal kernel columns after `D,E,F` are respectively

```text
(a,-c), (0,p^(N-1));
(0,c), (bp^(n-1),0), (0,p);
(-a,0,c), (b,0,0), (0,p,0), (0,0,p^(N-1)).               (6)
```

Let `K=ker G=Omega^6(S_x)`.  In the third coordinate of the domain of `G`,

```text
eta=(0,0,p^(n-1)c,0)
```

lies in `K` and is annihilated by the arrow radical.  It is not in `KJ`:
the third equation in `G` is `pw=0`; an ending-`x` kernel vector has third
coordinate proportional to `p^(n-1)c`, which is killed by `a`, while an
ending-`y` kernel vector has third coordinate proportional to `p^(N-1)`,
which is killed by `c`.  These are the only arrows entering `x`.

Hence `k eta` is a copy of `S_x` which survives in the top of `K`.  A top
functional splits its inclusion, so

```text
Omega^6(S_x) ~= S_x direct-sum L.                         (7)
```

Minimal syzygies preserve direct sums.  Equation (7) therefore gives
`Ext^(6r)(S_x,S_x)!=0` for every `r>=0`.

Together, (3) and (7) close every `n,N>=2` in the two natural nilpotent
closures `cb=p^n` and `cb=0`.

## 2. Unfolding the corner loop onto an acyclic chain still returns

Let the auxiliary corner be the acyclic quiver `y_0 -p-> y_1`.  Add

```text
a:x->x,   b_i:x->y_i,   c_i:y_i->x
```

and impose, for `lambda!=0`,

```text
ab_0=0,       ab_1=b_0p,
c_0a=pc_1,    c_1a=0,
a^2=b_0c_0+lambda b_1c_1,
c_i b_j=0 for every i,j.                                 (8)
```

The algebra is finite dimensional without an extra radical cutoff.

### 2.1 Balanced coefficient

For `lambda=1`, the algebra has dimension fourteen.  With
`P=P_x direct-sum P_0 direct-sum P_1`, the minimal resolution after
`d_1=[a,b_0,b_1]` cycles the matrices

```text
M_0 = [ -a   b_0  -b_1 ]   M_1 = [ -a   b_0   b_1 ]
      [ c_0   0     p   ]         [ -c_0  0     p   ]
      [ c_1   0     0   ]         [ c_1   0     0   ],

M_2 = [ a    b_0   b_1 ]
      [ c_0   0     p   ]
      [ c_1   0     0   ].                                (9)
```

The products `d_1M_0,M_0M_1,M_1M_2,M_2M_0` vanish by (8).  A normal-basis
calculation gives image and kernel dimension seven for each `M_i`, and
`dim ker d_1=7`.  Thus (9) is an exact minimal three-matrix cycle.  Every
positive projective term contains `P_x`, so

```text
Ext^j(S_x,S_x)!=0                         for every j>=0. (10)
```

### 2.2 Unbalanced coefficient

For `lambda!=1`, associativity forces
`(lambda-1)b_0pc_1=0`, hence `a^3=0`.  The kernel of the second differential
has the minimal columns

```text
(a^2,0,0),       (b_0,0,0),       (b_1,p,0).              (11)
```

The first column generates `a^2P_x=k a^2~=S_x`.  It is a direct summand:
the second column can produce the `b_0c_0` coordinate, while the third
produces `(b_1c_1,pc_1,0)`; the nonzero normal coordinate
`pc_1=c_0a` prevents a combination of those columns from producing
`(a^2,0,0)`.  Therefore

```text
Omega^3(S_x) ~= S_x direct-sum U,                         (12)
```

and `S_x` returns every three degrees.

## Structural boundary

The minimal marked-theta architecture now has two exact failure modes:

1. a balanced reverse pairing closes a periodic matrix factorization; or
2. a zero/unbalanced pairing exposes a marked socle class which survives in
   the top of a later kernel and splits off `S_x`.

Changing the nilpotence cutoff, resolving the same loop by ordinary
truncated-Nakayama summands, or replacing it by the clean zero-pairing
acyclic `A_2` chain does not remove this dichotomy.  A live construction must
genuinely couple the early relation blocks so that the marked socle vector
either leaves the kernel or becomes radical.  A nonperiodic parameter-drift
corner and an associative nonzero reverse Morita pairing remain distinct
ways to attempt that.

## Canonical implications

- Close all nilpotent marked-theta algebras `A^+_(n,N)` and `A^0_(n,N)` as
  Extension-counterexample candidates.
- Close the clean acyclic-chain unfolding (8) for every nonzero coefficient.
- Do not infer a positive theorem for unrelated finite-dimensional algebras
  or for the Extension Conjecture itself.
