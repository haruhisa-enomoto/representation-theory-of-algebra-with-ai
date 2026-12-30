Date: 2026-07-11 18:24 JST
Agent: codex
Type: proof

# Purely inseparable scalar extension is a marked restriction, not orbit descent

## Outcome

Purely inseparable scalar extension has an exact structure which is different
from the finite-Galois orbit theorem.

Let `K/k` be finite purely inseparable, let `A` be a finite-dimensional
`k`-algebra, and put `B=K tensor_k A`.  For every indecomposable `A`-module
`M`, there is a unique indecomposable isomorphism type `iota(M)` over `B` and
an integer `m_M>=1` such that

```text
K tensor_k M = iota(M)^m_M.                              (0.1)
```

Different indecomposable `A`-modules give different `iota(M)`.  If

```text
E_0=iota(ind A) subset ind B,
```

then scalar extension identifies the two closure operators of `A` with the
closure operators of `B` **induced on the marked subset** `E_0`:

```text
iota(cl_Q^A(C)) = cl_Q^B(iota(C)) intersect E_0,
iota(cl_S^A(C)) = cl_S^B(iota(C)) intersect E_0.          (0.2)
```

No representation-finiteness hypothesis on `B` is needed.  Thus, when `A` is
representation-finite,

```text
R_Q(A;q)=sum_(U subset E_0, cl_Q^B(U) intersect E_0=U) q^|U|,
R_S(A;q)=sum_(U subset E_0, cl_S^B(U) intersect E_0=U) q^|U|. (0.3)
```

This is the precise radicial analogue of orbit descent.  It is also a precise
counterexample engine, but not an OP proof: ordinary OP for `B` says nothing
about the two induced profiles on `E_0`.

Two controls show that the distinction is load-bearing.

1. If `L=k(u)`, `u^d=a`, is monogenic purely inseparable of degree
   `d=p^e`, then

   ```text
   L tensor_k L = L[epsilon]/(epsilon^d).
   ```

   The division algebra `A=L` has one indecomposable and profile `[2]_q`,
   whereas its scalar extension has `d` indecomposables and profile
   `[d+1]_q`.  The marked set `E_0` contains only the regular length-`d`
   module, and (0.3) recovers `[2]_q`.
2. For

   ```text
   k=F_p(s,t),  L=k(s^(1/p),t^(1/p)),
   ```

   one has

   ```text
   L tensor_k L = L[epsilon,eta]/(epsilon^p,eta^p).
   ```

   It has the representation-infinite two-loop radical-square-zero algebra
   as a quotient.  Hence purely inseparable scalar extension can take the
   representation-finite division algebra `L` to a representation-infinite
   algebra.

There is nevertheless a sharp positive first-contact result for genuinely
mixed residue fields.  For the one-arrow species

```text
T_d = [ k  L ]
      [ 0  L ],             d=[L:k],                    (0.4)
```

the finite purely inseparable cases are exactly the valued types `A2`, `B2`,
and `G2`.  Their profiles are

```text
d=1: R_Q=R_S=[2]_q[3]_q,
d=2: R_Q=R_S=[2]_q[4]_q,
d=3: R_Q=R_S=[2]_q[6]_q.                               (0.5)
```

For a minimal purely inseparable extension `L=k(u)`, `u^p in k`, this covers
`p=2,3`; for `p>=5`, (0.4) is representation-infinite.  Thus the first
inseparable source attachment compensates exactly rather than producing an OP
defect, and higher prime degree hits the finite-type wall before a profile
exists.

The proofs below are independent of the committed finite-Galois/Brauer
descent theorem.  That theorem is used only as a contrast: separable base
change splits blocks into orbits, whereas radicial base change thickens one
block and can create new indecomposables.

## 1. Isotypy under a radicial extension

### Theorem 1.1 (radicial isotypy)

Let `K/k` be a finite purely inseparable extension and let `M` be an
indecomposable finite-dimensional right `A`-module.  Then (0.1) holds.

### Proof

Put

```text
E=End_A(M),       J=rad E,       D=E/J,
```

so `D` is a finite-dimensional division algebra over `k`.  Hom base change
gives

```text
End_B(K tensor M)=K tensor_k E.                         (1.1)
```

Let `Z` be the center of `D`.  Since `Spec K -> Spec k` is finite radicial,
its base change

```text
Spec(K tensor_k Z) -> Spec Z
```

is a universal homeomorphism.  The Artinian ring `R=K tensor_k Z` therefore
has exactly one prime, hence is local.  Let `n` be its nilpotent maximal ideal
and `F=R/n`.  Since `D` is central simple over `Z`,

```text
(K tensor_k D)/n(K tensor_k D) = F tensor_Z D          (1.2)
```

is a simple Artinian algebra.  It follows that `K tensor D` has exactly one
simple Artinian factor modulo its radical.

The ideal `K tensor J` in `K tensor E` is nilpotent.  Combining this with
(1.2) shows that the semisimple quotient of the algebra in (1.1) again has
exactly one simple factor.  If

```text
K tensor M = direct-sum_i X_i^m_i
```

is its Krull--Schmidt decomposition, then the semisimple quotient of its
endomorphism algebra is the product of one simple Artinian factor for each
distinct `X_i`.  There can therefore be only one distinct isomorphism type.
This proves (0.1).  Notice that the multiplicity can be greater than one; no
claim that `K tensor E` remains local is being made.  ∎

### Proposition 1.2 (the marked type is injective)

The assignment `M |-> iota(M)` is injective on isomorphism classes.

### Proof

Suppose

```text
K tensor M = X^a,       K tensor N = X^b.              (1.3)
```

Then

```text
K tensor M^b = X^(ab) = K tensor N^a.                  (1.4)
```

We include the needed Noether--Deuring argument.  If `K/k` is nontrivial
purely inseparable, then `k` is imperfect and hence infinite.  An isomorphism
in (1.4) is an invertible element of

```text
K tensor_k Hom_A(M^b,N^a).
```

Choose a `k`-basis `f_1,...,f_r` of this Hom space.  The determinant of
`sum t_i f_i`, regarded as a polynomial over `k`, is not the zero polynomial,
because it is nonzero at the coefficients of the isomorphism over `K`.  Since
`k` is infinite, it is nonzero at some point of `k^r`.  Thus `M^b` and `N^a`
are already isomorphic over `A`.  Krull--Schmidt forces `M` and `N` to be
isomorphic.  The trivial extension `K=k` is immediate.  ∎

## 2. Exact induced Fac and Sub closures

For `C subset ind A`, write `iota(C)={iota(M):M in C}`.  Finite-dimensional
Hom base change and flatness give

```text
K tensor Tr_C(N)=Tr_(add iota(C))(K tensor N),          (2.1)
K tensor Rej_C(N)=Rej_(add iota(C))(K tensor N).        (2.2)
```

Here `Tr` is the sum of the images of **all** maps from arbitrary finite
direct sums of the selected modules, and `Rej` is the joint kernel of all
maps to them.  Equation (2.2) follows by choosing finite bases of the Hom
spaces and base-changing the resulting one joint evaluation map.

If `K tensor N=iota(N)^m`, then a positive direct sum of copies of `iota(N)`
is generated by `iota(C)` exactly when one copy is, and it embeds in a sum of
`iota(C)` exactly when one copy does.  Faithful flatness in (2.1)--(2.2)
therefore gives

```text
N in Fac_A(add C) <=> iota(N) in Fac_B(add iota(C)),
N in Sub_A(add C) <=> iota(N) in Sub_B(add iota(C)).    (2.3)
```

Intersecting the two closures upstairs with the injectively marked set `E_0`
proves (0.2), and hence (0.3).  This proof uses full direct-sum closure on
both sides; there is no single-module quotient or submodule shortcut.

### Corollary 2.1 (a precise sufficient descent regime)

If every indecomposable `B`-module occurs as `iota(M)` for some
`M in ind A`, then scalar extension gives rank-preserving lattice
isomorphisms on both sides.  In that special no-new-types regime,

```text
OP(A) <=> OP(B).                                       (2.4)
```

The field control in the Outcome shows that surjectivity is highly
nonautomatic, even when both algebras are representation-finite.

## 3. Uniform central inseparability is invisible

There is a second elementary but useful elimination.

### Proposition 3.1

Let `L/k` be finite and let `A` be a finite-dimensional `L`-algebra, viewed
also as a `k`-algebra by restriction of scalars.  Its finite-dimensional
module category, indecomposable set, Fac/Sub closure lattices, and rank
profiles are literally unchanged.

### Proof

The field `L` lies centrally in `A` with the same identity.  Hence every
unital `A`-module automatically has its `L`-vector-space structure, and every
`A`-linear map is automatically `L`-linear.  A module is finite-dimensional
over one field exactly when it is finite-dimensional over the other.  The
underlying ring and all epimorphisms, monomorphisms, direct sums, and
isomorphism classes are therefore the same.  ∎

Consequently a counterexample cannot come merely from forgetting a common
purely inseparable central field.  It must involve genuinely mixed scalar
structures across the vertices (or a noncentral division-ring phenomenon).

## 4. The mixed one-edge finite-type wall

Let `L/k` be a finite field extension of degree `d` and consider `T_d` in
(0.4).  A right module is a triple

```text
(V,X,f),       V in mod k, X in mod L,
f:V -> X a k-linear map,                              (4.1)
```

where the adjoint `V tensor_k L -> X` is the structure map.  The algebra is
hereditary.  Its rank-two valued Cartan matrix and a symmetrizer are

```text
C = [ 2  -d ],       T=diag(d,1),
    [ -1  2  ]
```

so the determinant of the symmetric matrix `CT` is `d(4-d)`.  The
hereditary-artin classification therefore gives

```text
T_d representation-finite <=> d<=3.                  (4.2)
```

The exact literature input is M. Auslander, I. Reiten, S. O. Smalo,
*Representation Theory of Artin Algebras*: hereditary artin algebras are of
finite representation type exactly for valued Dynkin quivers at
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 14242--14655; symmetrization, the Tits form, and positive-definite
characterization are at lines 14754--14940.  The calculation of `CT` above
specializes those exact statements and does not assume a perfect base field.

For a monogenic purely inseparable extension of degree at least four, the
infinite-type wall can also be seen without classification.  Write

```text
L=k(u),       u^d in k,       d=p^e>=4,
U_t=span_k{1,u+t u^2},        t in k^times.            (4.3)
```

Let `Z_t=(k^2,L,f_t)`, where the image of `f_t` is `U_t`.  An isomorphism
`Z_t -> Z_s` would give `lambda U_t=U_s` for some `lambda in L^times`.
Since `1 in U_t`, write

```text
lambda=A+B(u+s u^2).
```

For `d>=5`, comparison of the `u^3,u^4` coefficients in
`lambda(u+t u^2)` gives

```text
B(s+t)=0,       Bst=0.
```

If `B=0`, comparison of the `u,u^2` coefficients gives `s=t`; if `B!=0`,
then `s=-t` and `st=-t^2=0`, impossible for `t!=0`.  When `d=4`, necessarily
`char k=2`; `u^4` is scalar, the `u^3` coefficient first gives `s=t`, and
the `u,u^2` coefficients then give `B=0`.  Thus `Z_t` and `Z_s` are
isomorphic only for `s=t`.  The same calculation with `s=t` shows

```text
End_(T_d)(Z_t)=k,
```

so these are infinitely many pairwise nonisomorphic bricks.  This directly
certifies the wall for every monogenic purely inseparable degree `d>=4`.

## 5. Degree two: the `B2` compensation chain

Assume `char k=2` and

```text
L=k(u),       u^2 in k,       [L:k]=2.
```

Besides the two simples

```text
S_0=(k,0),       S_1=(0,L),
```

the indecomposables are

```text
X_1=(k,L; image k),
X_2=(k^2,L; image L).                                 (5.1)
```

For completeness, a spanning `k`-subspace `U subset L^b` can be reduced as
follows.  Choose `b` elements of `U` which are an `L`-basis, use them to put
`k^b subset U`, and write `L=k+ku`.  Then

```text
U=k^b + uW
```

for a `k`-subspace `W subset k^b`; a `GL_b(k)` change of basis splits this
as copies of the two subspaces in (5.1).  Kernels and old cokernels split off
copies of `S_0,S_1`.  This proves the list.

A morphism between mixed objects is multiplication by a scalar `lambda in L`
whose restriction carries the displayed source subspace into the target
subspace.  Taking sums of the images of **all** such maps gives the Q chain

```text
empty
 < {S_0}
 < {S_0,X_2}
 < {S_0,X_2,X_1},                                    (5.2)
```

with `S_1` an independent toggle.  The step `X_1 -> X_2` uses two maps from
two copies of `X_1` whose scalar parameters form a `k`-basis of `L`; it is
exactly a direct-sum generation step.

The joint kernels give the S chain

```text
empty
 < {S_1}
 < {S_1,X_1}
 < {S_1,X_1,X_2},                                    (5.3)
```

with `S_0` an independent toggle.  Hence both profiles are

```text
(1+q)(1+q+q^2+q^3)=[2]_q[4]_q.                       (5.4)
```

## 6. Degree three: the `G2` compensation chain

Assume `char k=3` and

```text
L=k(u),       u^3=a in k,       a notin k^3.
```

Let `delta:L->L` be the nonzero `k`-derivation

```text
delta(u)=1,       delta(u^2)=2u,       delta^3=0.
```

There are exactly six indecomposables:

```text
S_0=(k,0),      S_1=(0,L),
X_r=(k^r,L; image span_k{1,u,...,u^(r-1)})  (r=1,2,3),
Y=(L,L^2; v |-> (v,delta v)).                         (6.1)
```

Alternating reflection at the two vertices gives the six positive `G2`
dimension vectors

```text
(1,0),(0,1),(1,1),(2,1),(3,1),(3,2),                 (6.2)
```

and then leaves the positive cone; the hereditary reflection equivalences
therefore prove completeness of (6.1).  The explicit models are
indecomposable.  For the only non-obvious one, every endomorphism of `Y` is
uniquely

```text
beta(v)=c v,
A_c = [ c          0 ],       c in L,
      [ delta(c)   c ]
```

because `1,delta,delta^2` are `L`-linearly independent operators.  Thus
`End(Y)=L`.

Here is the complete `k`-dimension table of Hom spaces.  Rows are sources and
columns are targets.

```text
       S0 S1 X1 X2 X3  Y
S0      1  0  0  0  0  0
S1      0  3  3  3  3  6
X1      1  0  1  2  3  3
X2      2  0  0  1  3  0
X3      3  0  0  0  3  0
Y       3  0  0  3  6  3.                            (6.3)
```

It follows directly by solving

```text
A f_source = f_target beta                              (6.4)
```

using the bases `1,u,u^2` and `1,delta,delta^2`.  Summing the component
images of bases of the spaces in (6.3), rather than testing one map, gives
exactly the Q chain

```text
empty
 < {S_0}
 < {S_0,X_3}
 < {S_0,X_3,X_2}
 < {S_0,X_3,X_2,Y}
 < {S_0,X_3,X_2,Y,X_1},                              (6.5)
```

with `S_1` an independent toggle.  Stacking the same matrices in the other
direction and taking their joint kernels gives exactly the S chain

```text
empty
 < {S_1}
 < {S_1,X_1}
 < {S_1,X_1,Y}
 < {S_1,X_1,Y,X_2}
 < {S_1,X_1,Y,X_2,X_3},                              (6.6)
```

with `S_0` an independent toggle.  These statements include all multi-source
traces and all multi-target joint kernels: equivalently, the only minimal
Q implications are the transitive chain

```text
X_1 -> Y -> X_2 -> X_3 -> S_0,
```

and the only minimal S implications are

```text
X_3 -> X_2 -> Y -> X_1 -> S_1.
```

Consequently

```text
R_Q(T_3;q)=R_S(T_3;q)
 =(1+q)(1+q+q^2+q^3+q^4+q^5)
 =[2]_q[6]_q.                                         (6.7)
```

This is the first genuinely inseparable `G2` source attachment.  The
derivation module `Y` is the nilpotent-thickness object absent from the split
`A2` calculation, and it is absorbed at opposite positions in the two chains.

## 7. Consequence for the OP campaign

The inseparable loophole is neither a hidden Galois orbit nor an immediate
counterexample.

1. Common central purely inseparable scalars do not change the module
   category at all.
2. Pure scalar extension sends each old indecomposable to one isotypic type,
   but may create many additional types or even leave finite representation
   type.  The exact invariant is the induced closure system on `E_0`, not the
   full upstairs profile.
3. The first mixed-field edges allowed by finite type are `B2` and `G2`; both
   satisfy OP by the direct chain calculations (5.2)--(6.7).  A minimal pure
   edge of prime degree at least five is representation-infinite.

Thus any imperfect-field counterexample must use a genuinely nonhereditary
coupling of a `B2/G2`-valued edge to the rest of the algebra, a noncentral
division-residue effect, or a marked radicial subsystem `E_0` whose induced Q
and S profiles differ.  Ordinary OP after scalar extension cannot rule this
out, and the p-basis-rank-two example shows that an algebraic closure need not
remain in the conjecture's representation-finite domain.

This remaining statement is not renamed as a lemma: equality of the two
induced profiles in (0.3) for every radicial form would imply precisely the
unresolved imperfect-field part of OP and is target-strength.

## Adversarial audit

1. **Direct sums:** (2.1) uses full trace; (2.2) uses the full joint
   evaluation.  The decisive `X_1 -> X_2` and analogous `G2` implications
   genuinely use multiple copies.
2. **Right-module convention:** the triples are right modules for the matrix
   algebra displayed in (0.4).  The S calculation is by joint kernels, not by
   relabelling Q.
3. **No perfect-field extrapolation:** the proof of Theorem 1.1 uses the
   radicial one-prime property and explicitly allows a nonsemisimple tensor
   product of residue fields.
4. **No finite-type extrapolation:** (4.2) is an exact valued-Cartan theorem;
   the explicit brick family independently certifies the monogenic wall.
5. **Equivalent-strength filter:** (0.3) is recorded as the exact remaining
   marked identity/counterexample engine, not as progress toward a global OP
   proof by itself.

## Proposed ledger changes

1. Add the radicial isotypy and marked-restriction theorem (0.1)--(0.3) as
   `proved/agent`, explicitly noting that `A_K` may be representation-infinite
   and that ordinary OP upstairs does not imply the marked identity.
2. Record the two exact obstruction controls: monogenic `L tensor_k L` gives
   a Nakayama thickness chain, while p-basis rank two gives a
   representation-infinite two-loop quotient.
3. Add the uniform-central-scalar elimination, Proposition 3.1.
4. Add the exact purely inseparable rank-two controls: `B2` has profile
   `[2][4]`, `G2` has profile `[2][6]`, and a minimal pure edge of prime
   degree at least five is outside finite type.
5. Do not claim a general imperfect-field OP theorem.  The remaining locus is
   a nonhereditary mixed `B2/G2` coupling, a noncentral residue division
   phenomenon, or a mismatched marked induced closure system.
