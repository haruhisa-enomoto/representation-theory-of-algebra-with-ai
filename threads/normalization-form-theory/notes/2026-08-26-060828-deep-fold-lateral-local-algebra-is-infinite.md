# The deep fold lateral local algebra is representation-infinite

Date: 2026-08-26T06:08:28+09:00
Agent: codex
Status: proved/agent

## Proposition 167

Write products from left to right.  Over any algebraically closed field, let
`Lambda_lat` be the three-object algebra with arrows

```text
r:b→b,  e:b→x,  l:x→b,  d:z→x,  a:x→z
```

and relations

```text
le=lre=lr²=r²e=r³=dlr=ad=da=0,       el=r².       (167.1)
```

Then `dim Lambda_lat=14`, and `Lambda_lat` is
representation-infinite in every characteristic.

This is the local algebra expected when an outside object is joined in both
directions to a nonbase point of a completed fold, after claim 66 has killed
the external product through the base loop.  The proposition is only the
local obstruction; deriving it from every lateral morphism is separate.

## 1. Normal basis

The rewrite `el→r²`, together with the eight zero words in `(167.1)`, is
terminating and confluent.  Its complete nonzero normal basis is

```text
Lambda_lat(b,b): 1,r,r²       Lambda_lat(x,x): 1
Lambda_lat(z,z): 1             Lambda_lat(b,x): e,re
Lambda_lat(x,b): l,lr          Lambda_lat(z,x): d
Lambda_lat(z,b): dl            Lambda_lat(x,z): a
Lambda_lat(b,z): ea,rea.                               (167.2)
```

Thus the dimension is `14` over every field.

## 2. A uniform indecomposable of length 31

The certificate records a right module `M` of dimension vector

```text
(dim M_b,dim M_x,dim M_z)=(13,11,7).                    (167.3)
```

Its five action matrices have respectively `11,7,13,2,5` nonzero entries,
all in `{1,-1}`.  Direct integral multiplication verifies `(167.1)`.

An endomorphism is a triple of square matrices commuting with those five
actions.  The resulting integral system has `463` equations in `339`
unknowns.  It has:

- `277` unit pivots under integral elementary elimination, with zero
  remainder;
- a complete `62`-element integral kernel basis with coefficients in
  `{0,±1}` and one private unit coordinate for every basis vector;
- one common scalar on all `31` diagonal positions; and
- `98` possible off-diagonal positions whose directed support is acyclic.

These assertions survive reduction modulo every prime.  In a topological
order every endomorphism is one common scalar plus a strictly triangular
matrix.  The scalar-zero endomorphisms therefore form a nilpotent ideal, so
`End(M)` is local and `M` is indecomposable over every field.

## 3. The length criterion

Bongartz's theorem says that an indecomposable non-simple module of length
`n` forces one of length `n-1`; iterating from `(167.3)` gives an
indecomposable of length `30`.  On the other hand, a representation-finite
algebra of dimension `14` has no indecomposable of length

```text
max(2·14,30)=30.
```

The precise source is K. Bongartz, *Indecomposables live in all smaller
lengths*, arXiv:0904.4609v2: the smaller-length theorem is at TeX lines
36--38, the naive finite-type criterion at lines 76--83, and the refined
bound at lines 1963--1965.  Hence `Lambda_lat` is
representation-infinite.

## Exact verification

The deterministic command

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_lateral_obstruction.py
```

was run under Python `3.12.11` and SymPy `1.14.0`.  The full expected output
and software manifest are in
`results/normalization-form-theory/deep_fold_lateral_obstruction.md`.

## Canonical implications

- Admit `(167.1)` as a characteristic-free lateral-fold obstruction.
- The remaining human step is to force this quotient when the fold-to-outside
  Hom is nonzero and there is no direct outside-to-base relative arrow.
- A direct outside-to-base arrow remains a separate two-branch local case;
  it should be handled by the small affine occurrence diagrams rather than by
  enlarging `(167.1)`.
