# Durable claims: computational Ringel--Zhang template

### 1. Ringel--Zhang's six-dimensional semi-Gorenstein witness

Status: proved/literature

Statement: Let `k` be a field, let `q in k^*` have infinite multiplicative
order, and put

```text
Lambda(q)=k<x,y,z>/
  (x^2,y^2,z^2,yz,xy+q*yx,zx-xz,zy-xz).
```

For the three-dimensional left module `M(alpha)` with basis `v,v',v''` and
actions

```text
xv=alpha*v',  yv=v',  zv=v'',
xv'=yv'=zv'=xv''=yv''=zv''=0,
```

both `M(q)` and its algebra dual `M(q)*=Hom_Lambda(M(q),Lambda)` are
semi-Gorenstein-projective. The module `M(q)` is not torsionless and hence is
not Gorenstein-projective. Every syzygy of `M(q)` and `M(q)*` is
three-dimensional and indecomposable, while `M(q)**` is three-dimensional
and decomposable.

Evidence: Claus Michael Ringel and Pu Zhang, *Gorenstein-projective and
semi-Gorenstein-projective modules*, arXiv:1808.01809v2, theorem in source
lines 210--223; algebra and module presentation in lines 1162--1229;
parameter-shift sequence and left semi-Gorenstein proof in lines 1332--1360;
algebra-dual formula and proof in lines 1415--1421 and 1462--1476.

Dependencies: none

### 2. QPA reproduction over Q with q=2 through degree 12

Status: verified-computationally

Statement: Encode the left `Lambda(2)`-modules from claim 1 as right modules
over `Lambda(2)^op` in QPA. The QPA Python engine verifies that the algebra
has dimension six; `M(2)` has dimension three and is indecomposable; and the
evaluation `M(2)->M(2)**` has a one-dimensional kernel and two-dimensional
image. Moreover `M(2)**` is isomorphic to `Omega M(1)` and splits explicitly
as the evaluation image plus the one-dimensional simple module.

For every `1 <= n <= 12`, QPA verifies

```text
Omega^(n-1) M(2)       is isomorphic to M(2^n),
Ext^n(M(2),Lambda(2))  = 0,
Omega^(n-1) M(2)*      is isomorphic to M(2^(2-n))* ,
Ext^n(M(2)*,Lambda(2)_right) = 0.
```

Every module in these two prefixes is three-dimensional and indecomposable;
the next syzygy on each side was checked, and the thirteen tested syzygies in
each prefix are pairwise non-isomorphic. This is an exact finite statement and
does not computationally establish all-degree vanishing.

Evidence:
- [`2026-07-21-213545-qpa-reproduction.md`](notes/2026-07-21-213545-qpa-reproduction.md)
- [`ringel-zhang-q2-depth12-qpa.md`](../../results/ringel-zhang-computation/ringel-zhang-q2-depth12-qpa.md)
- `ringel-zhang-q2-depth12-qpa.json`
- [`verify-template-qpa.py`](../../experiments/ringel-zhang-computation/verify-template-qpa.py)

Dependencies: ringel-zhang-computation:1 for identification with the
Ringel--Zhang notation and unrestricted source theorem
