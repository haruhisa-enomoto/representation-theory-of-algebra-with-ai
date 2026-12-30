Date: 2026-07-11 23:05 JST
Agent: codex
Type: proof

# The quaternion-valued lollipop over `Q`

## Outcome

Let

```text
E=Q(i),                    i^2=-1,
H=(-1,-1)_Q=Q< i,j >/(i^2=j^2=-1,ij=-ji),
C_m=H[x]/(x^m),            x central,

          [ E   H ]
A_m =     [ 0  C_m],
```

where the upper-right bimodule is `{}_E H_{C_m}`, with `E` embedded in
`H` and `x` acting by zero.  All modules below are right modules.

The conclusions are:

1. `A_m` is representation-finite for every `m>=1`.  Its complete list of
   indecomposable modules is

   ```text
   S_0;
   U_r, X_r, Z_r                         (1<=r<=m);
   W_rs                                  (1<=r<s<=m).
   ```

   In particular,

   ```text
   |ind A_m|=1+3m+binom(m,2).
   ```

2. Exact full-direct-sum trace and joint-kernel calculations give

   ```text
   R_Q(A_2;q)=R_S(A_2;q)
     =[4]_q[6]_q
     =1+2q+3q^2+4q^3+4q^4+4q^5+3q^6+2q^7+q^8,

   R_Q(A_3;q)=R_S(A_3;q)
     =[4]_q[8]_q(1+q^3)
     =1+2q+3q^2+5q^3+6q^4+7q^5+8q^6+8q^7
        +7q^8+6q^9+5q^10+3q^11+2q^12+q^13.
   ```

   Thus full OP, not only weak OP, holds for these two quaternion-valued
   lollipops.

The paired exact certificate is

```text
experiments/op-invariance/quaternion_lollipop_probe.py
data/op-invariance/quaternion_lollipop_probe.json
results/op-invariance/quaternion_lollipop_probe.md
```

Run at the repository root with

```text
bash tools/uv-run python experiments/op-invariance/quaternion_lollipop_probe.py
```

The representation-finiteness and indecomposable classification are valid
for every `m`.  The profile statement is proved only for `m=2,3`.  Nothing
here extrapolates the displayed factorization to arbitrary `m`, and this
class result is not a resolution of the campaign target.

## 1. The quaternion algebra and the module-to-flag reduction

The reduced norm on `H` is

```text
N(a+bi+cj+dij)=a^2+b^2+c^2+d^2.
```

It is nonzero on every nonzero rational quaternion.  Hence `H` is a
division algebra, not merely a four-dimensional presentation.  Put
`bar(i)=-i` on `E`; then

```text
H=E direct-sum jE                 as a right E-space,
j z=bar(z) j                      (z in E).
```

A right `A_m`-module is a triple

```text
M=(V,Y,f),
V in mod E,       Y in mod C_m,       f:V tensor_E H -> Y.
```

Since `x` annihilates `H`, the image of `f` lies in `soc_x(Y)`.  Adjunction
identifies `f` with a right-`E`-linear map

```text
f_hat:V -> soc_x(Y).                                      (1.1)
```

An `E`-linear complement to `ker(f_hat)` splits off copies of

```text
S_0=(E,0,0).
```

Consequently every mixed indecomposable has injective `f_hat`; it is
equivalently a pair

```text
(Y,U),                 U=f_hat(V) subset soc_x(Y),        (1.2)
```

where `U` is a right `E`-subspace.

Every finite `C_m`-module is a direct sum of the uniserials

```text
U_r=C_m/(x^r),                         1<=r<=m.
```

For `Y=direct-sum_r U_r^(n_r)`, its socle has the descending flag of right
`H`-spaces

```text
F_t(Y)=soc_x(Y) intersect Yx^(t-1),       1<=t<=m.       (1.3)
```

Restriction to socles gives a surjection

```text
Hom_Cm(Y,Y') -> Hom_H-flags(F(Y),F(Y')).                (1.4)
```

Indeed, between two uniserials every allowed flag entry is an arbitrary
element of `H`, and it lifts by placing that coefficient at the appropriate
power of central `x`.

The kernel of (1.4) is radical.  If an endomorphism `g` kills the socle,
then `1-hg` induces the identity on the socle for every `h`.  An
endomorphism of a finite-length module which is injective on its socle is
injective, hence invertible.  Thus every map killing the socle belongs to
the Jacobson radical.  Applied to the pairs (1.2), this shows that the flag
functor is full, reflects isomorphisms, and has radical kernel.  Idempotent
lifting then gives

```text
(Y,U) indecomposable
 <=> its flagged-subspace representation is indecomposable.  (1.5)
```

## 2. The `B_(m+1)` species and the complete list

The flagged-subspace category in (1.5) is the injective-first-arrow locus
of the hereditary species

```text
       (2,1)       (1,1)             (1,1)
  E  --------> H  <------- H  ...  <------- H.          (2.1)
```

The first edge has valuations `(dim_E H,dim_H H)=(2,1)` and all remaining
edges have valuation `(1,1)`.  Its valued graph is Dynkin `B_(m+1)`, so the
hereditary artin algebra (2.1) is representation-finite.

For completeness, the dimension-vector enumeration does not use an
algebraically-closed root theorem.  Write vectors as

```text
d=(d_0;d_1,...,d_m),
```

with dimensions over `E` at vertex zero and over `H` on the tail.  The
simple reflections act by

```text
(sigma_0 d)_0=2d_1-d_0,
(sigma_t d)_t=d_(t-1)+d_(t+1)-d_t       (1<=t<=m),
d_(m+1)=0.                                                (2.2)
```

The signed set generated from the projective vectors is the following
explicit `B_(m+1)` root set:

```text
e_0,
T_pq=(0;0^(p-1),1^(q-p+1),0^(m-q))          (1<=p<=q<=m),
X_r =(1;1^r,0^(m-r))                         (1<=r<=m),
Z_r =(2;1^r,0^(m-r))                         (1<=r<=m),
W_rs=(2;2^r,1^(s-r),0^(m-s))                 (1<=r<s<=m).
                                                               (2.3)
```

Direct substitution in (2.2) shows that (2.3) together with its negatives
is reflection-stable.  There are `(m+1)^2` positive vectors.  The usual
arbitrary-artin Coxeter argument applies: every indecomposable of a
representation-finite hereditary artin algebra is preprojective, Coxeter
translation acts on composition vectors, and two indecomposables with the
same composition vector are isomorphic.  Starting from the projectives and
iterating the reflections therefore exhausts exactly (2.3).  This is the
same direct Coxeter enumeration as for a valued `B` species; it depends on
the valuations in (2.2), not on commutativity of the residue division
rings.

The first-arrow injectivity condition excludes exactly the tail intervals
`T_pq` with `p>1`.  The surviving `T_(1,r)` are the modules `U_r`.  Together
with `e_0`, the surviving vectors are precisely

```text
S_0, U_r, X_r, Z_r, W_rs.                               (2.4)
```

Here are explicit models.  Let `e_r` be a socle generator of `U_r`:

```text
S_0:       V=E,    Y=0;
U_r:       V=0,    Y=U_r;
X_r:       V=E,    Y=U_r,          im(f_hat)=e_r E;
Z_r:       V=E^2,  Y=U_r,          im(f_hat)=e_r E+e_r jE=e_r H;
W_rs:      V=E^2,  Y=U_r+U_s,
            im(f_hat)=e_r E+(e_r j+e_s)E.              (2.5)
```

These models are indecomposable.  For example, modulo maps killing the
socle, an endomorphism of `W_rs` has triangular flag form

```text
g(e_r)=e_r alpha+e_s gamma,        g(e_s)=e_s delta.
```

Preservation of the last subspace in (2.5) forces, for unique `a,c in E`,

```text
alpha=a+jc,              gamma=c,
delta=bar(a)-j bar(c).                                  (2.6)
```

Every nonzero pair `(a,c)` gives invertible diagonal coefficients in the
division algebra `H`; the flag endomorphism ring is a copy of `H`.  Maps
killing the socle form a radical ideal, so `End(W_rs)` is local.  The same
short check gives residue division rings `E,H,E,H` for the other four
families as appropriate.  Thus all models in (2.5) are indecomposable, and
the uniqueness-by-vector statement identifies them with all survivors of
(2.3).

Every `A_m`-module first splits off its `S_0` kernel as in (1.1), and every
remaining indecomposable occurs in the finite injective locus (2.4).  This
proves representation-finiteness, completeness, and

```text
|ind A_m|=1+3m+binom(m,2).                              (2.7)
```

## 3. Exact full trace and joint kernel

The verifier represents `H` on the rational basis `(1,i,j,ij)`.  It builds
right-`E`-linear source maps and right-`C_m`-linear corner maps, then solves
the exact rational system

```text
g f_source=f_target b                                  (3.1)
```

for a basis of every `Hom_A(M,N)`.  For a selected family `C`, it evaluates

```text
N in Fac(add C)
 <=> sum_(M in C, h in Hom(M,N)) im(h)=N,              (3.2)

N in Sub(add C)
 <=> intersection_(M in C, h in Hom(N,M)) ker(h)=0.    (3.3)
```

Both equalities are checked separately at the `E` and `C_m` vertices over
`Q`.  Hence (3.2) is the trace of arbitrary direct sums and (3.3) is the
full joint evaluation kernel.  No single-indecomposable quotient or
submodule test is used.

### The maximal-nonpremise certificate

The independent radicial-quadratic `B`-type certificate supplies a
candidate finite list of minimal Horn premises.  Its use here is only to
propose the list, not to infer the quaternionic ranks.  For each target
module `N`, the verifier does two exact quaternionic checks:

1. every listed minimal premise generates or cogenerates `N` by (3.2) or
   (3.3);
2. every inclusion-maximal subset which avoids all listed premises fails
   to generate or cogenerate `N`.

This certifies the rule list on **all** subsets.  Generation and
cogeneration are monotone in the selected family.  Any subset which
contains a listed premise generates; any subset avoiding them is contained
in a maximal avoiding subset, which fails by item 2 and therefore cannot
generate.  At `m=3`, the exact converse check consists of 20 maximal Q
nonpremises and 13 maximal S nonpremises.  The JSON lists all of them, as
well as every minimal rule and closed mask.

The resulting profiles are

```text
m=2: [1,2,3,4,4,4,3,2,1],                  24 states/side,
m=3: [1,2,3,5,6,7,8,8,7,6,5,3,2,1],       64 states/side. (3.4)
```

This proves the two polynomial identities in the Outcome.

## 4. Structural interpretation and limits

For both `m=2,3`, the complete quaternionic Q and S Horn systems are
literally the same as those in the radicial quadratic `B`-type model.
Meanwhile every rational Hom dimension is exactly twice the corresponding
dimension over the radicial base field.  Thus the noncommutative Schur
index changes the linear sizes but not the yes/no full-trace and
joint-kernel rules in these two cases.  This is the precise structural
reason the two earlier `B`-type factorizations survive this genuinely
non-split modulation.

This observation is computationally certified only for `m=2,3`.  It is not
an all-`m` modulation-independence theorem, and matching two parabolic-looking
polynomials does not supply one.  The result supplies a hard non-split
arbitrary-field control case, but it neither proves OP/weak OP for all
representation-finite algebras nor produces a counterexample.

## Adversarial audit

1. **Division and field scope:** `H` is proved division by its positive
   rational norm.  The claim is specifically over `Q`, with the displayed
   maximal subfield `E=Q(i)`; no arbitrary quaternion form is inferred.
2. **Completeness:** the list is the entire injective locus of the finite
   `B_(m+1)` species, not merely five exhibited families.
3. **Direct sums:** the certificate uses all Hom-image spans and all joint
   kernels.  The maximal-nonpremise argument certifies every subset by
   monotonicity.
4. **Side:** the calculation uses right modules.  The S profile is computed
   directly, and only afterward may ordinary `Q`-duality identify it with
   the Q profile of `A_m^op`.
5. **No extrapolation:** representation-finiteness and classification hold
   for all `m`; OP is established here exactly for `m=2,3`.

## Proposed ledger changes

- Record the all-`m` representation-finiteness and complete indecomposable
  list for the quaternion-valued lollipop over `Q` as `proved/agent`.
- Record the exact `m=2,3` OP profiles, with the paired verifier, as a
  class-specific `verified-computationally` result supported by the
  classification proof.
- Record the precise robustness observation: the two tested Horn systems
  agree with the radicial quadratic `B` systems while all rational Hom
  dimensions double.  Do not state this beyond `m=2,3`.

## Correction: the flag locus is all-arrows-monic

The phrases “injective-first-arrow locus” in Section 2 and “first-arrow
injectivity condition” before (2.4) are inaccurate.  The flag image of a
mixed lollipop module is the **all-arrows-monic** locus of (2.1):

```text
V -> F_1 <- F_2 <- ... <- F_m
```

has injective map `V->F_1`, and every tail map `F_(t+1)->F_t` is also
injective because the `F_t` form the nested flag (1.3).

With this correction, the root exclusion and the role of `S_0` are as
follows.

- A tail interval `T_pq` with `p>1` has a nonzero space at `p` mapping to
  zero at `p-1`; it therefore fails monicity at that tail arrow.  Exactly
  the intervals `T_(1,r)=U_r` survive among the `T_pq`.
- The roots `X_r,Z_r,W_rs` have the explicit all-arrows-monic models (2.5)
  and are the other mixed survivors.
- The root `e_0` has `V=E` and `F_1=0`, so it is **not** in the monic mixed
  locus.  It represents the kernel summand `S_0`, which was split off
  separately before passing to the injective map (1.1).

Thus the precise replacement for the “surviving vectors” sentence is:

```text
mixed monic survivors:  U_r, X_r, Z_r, W_rs;
separately adjoined kernel summand: S_0=e_0.
```

Likewise, later references to “all survivors,” “the finite injective locus,”
and “the entire injective locus” mean the mixed all-arrows-monic survivors
plus the separately split `S_0`; `S_0` itself is not an object of that monic
locus.  The complete indecomposable list, its count, and every profile and
computational artifact are unchanged.
