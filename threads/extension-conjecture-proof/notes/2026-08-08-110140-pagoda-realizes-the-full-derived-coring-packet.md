# The Pagoda example realizes the full derived-coring packet

Date: 2026-08-08T11:01:40+09:00
Agent: codex
Type: literature-grounded realization obstruction

## Statement

Work over an algebraically closed field of characteristic zero and fix
`n>=2`.  Booth's `n`-Pagoda NCCR has the form

```text
R=k[u,v,x,y]/(uv-(x+y^n)(x-y^n)),
N=(u,x+y^n),
Lambda=End_R(R direct-sum N).
```

Let `e` be the vertex corresponding to `R`, let `p=1-e`, and let `S` be
the simple at `p`.  Then all of the following hold simultaneously:

```text
Ext_Lambda^i(S,S) ~= k       for 0<=i<=3,
Ext_Lambda^i(S,S) = 0        for i>3,
B=Lambda/Lambda e Lambda ~= k[xi]/(xi^n),
Q=Lambda /^L Lambda e Lambda,
C=B tensor_Lambda^L B.
```

Here `S` is perfect over `Q`; `C` is a perfect `B^e`-complex with minimal
free ranks `(1,1,1,1)`; and `C` carries the genuine counital derived
`B`-coring structure coming from the ordinary idempotent quotient
`Lambda -> B`.  Thus the complete derived packet used in claims 1--2 --
not merely the ranks, the balancing homotopy, or a candidate finite
complex -- already realizes the zero-Euler Pagoda pattern.

The only Extension-Conjecture hypothesis missing from this example is
finite dimensionality over `k`: `Lambda` is module-finite over the
three-dimensional algebra `R`, and is infinite-dimensional as a
`k`-vector space.  Consequently no argument based only on the dg quotient
`Q`, the derived coring `C`, its minimal ranks, and the local algebra `B`
can prove the finite-dimensional Extension Conjecture.  Such an argument
must use a property that distinguishes ordinary finite-dimensional
idempotent realizations from the Pagoda NCCR.

## Literature input

Booth gives the Pagoda quiver and relations and a four-term minimal
resolution of `S` with one copy of the marked projective in degrees
`0,1,2,3`; he records the self-Ext Hilbert series
`1+t+t^2+t^3`.  The exact locator is Matt Booth, *The Derived Contraction
Algebra*, arXiv:1911.09626, TeX lines 3262--3287.

The same source computes the derived quotient as the free nonpositive dga

```text
Q ~= k<xi,zeta,theta>,
|xi|=0, |zeta|=-1, |theta|=-2,
d xi=0, d zeta=xi^n, d theta=[xi,zeta],
```

and identifies `H^0(Q)=k[xi]/(xi^n)`; see TeX lines 3366--3378.  The
derived quotient's fuller minimal `A_infinity` model is given at lines
3388--3410.

The cross-thread record
[`phantom-counterexample:P37`](../../phantom-counterexample/LEDGER.md)
also proves that the natural central Artinian slices do not preserve the
bounded self-Ext pattern: their exact self-Ext dimensions are

```text
dim Ext^(2r)(S,S)=dim Ext^(2r+1)(S,S)=(r+1)^2.
```

That slicing theorem is not needed for the realization statement, but it
confirms that finite-dimensionality is the load-bearing missing input.

## Proof of the derived consequences

The quotient computation also follows directly from Booth's quiver: after
killing the other vertex and all incident arrows, the remaining loop is
`m` and the relation at the marked vertex becomes `2m^n=0`, hence
`B~=k[m]/(m^n)` in characteristic zero.

Apply claims 1 and 2 to the ordinary algebra `Lambda` and its idempotent
`e`.  Their proofs do not require `Lambda` to be finite-dimensional once
the displayed finite projective resolution and quotient are present.
Booth's self-Ext calculation makes `S` perfect over `Q`, and the standard
bimodule restriction gives a finite minimal `B^e`-model of `C` whose rank
in degree `i` is `dim Ext_Lambda^i(S,S)`.  The restriction/extension
adjunction supplies the counital derived-coring structure.

Finally, `e Lambda e` contains the endomorphisms of the `R` summand and is
isomorphic to `R`.  Since `R` is infinite-dimensional over `k`, so is
`Lambda`.  This is exactly where the example leaves the conjecture's
scope.

## Boundary exposed

Claim 18 showed that a perfect Pagoda complex and a coherent square-zero
balancing homotopy are insufficient.  The present observation is stronger:
even the actual dg quotient and actual derived coring are insufficient in
the absence of ambient finite dimensionality.

The viable one-loop routes are therefore reduced to ordinary Artinian
realization constraints: nilpotence in the complementary corner, the
finite loop-power filtration, or the exact relation between the two bridge
bimodules.  A generic coring or descent invariant shared by the Pagoda NCCR
cannot close the conjecture.

## Canonical implications

- The zero-Euler pattern occurs with the full derived-quotient and
  derived-coring structures over an ordinary, but `k`-infinite, algebra.
- Ambient finite dimensionality is a logically indispensable input to any
  proof that starts from claims 1--2.
- The known central Artinianization restores an infinite self-Ext tail, so
  the remaining problem is a genuinely noncentral finite realization
  theorem.
