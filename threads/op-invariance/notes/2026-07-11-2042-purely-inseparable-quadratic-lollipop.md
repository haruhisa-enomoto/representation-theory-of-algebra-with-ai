Date: 2026-07-11 20:42 JST
Agent: codex
Type: proof

# The purely inseparable quadratic lollipop: a finite `B`-flag family

## Outcome

Let `L/k` be a purely inseparable quadratic field extension.  Thus
`char(k)=2`; choose `u in L` with

```text
L=k(u),                 u^2=a in k,                 a notin k^2.
```

For `m>=1`, put

```text
C_m=L[x]/(x^m),         S=C_m/(x)=L,

          [ k   S ]
A_m =     [ 0  C_m ].                                (0.1)
```

These are the valued analogues of the split lollipops
`0-a->1`, `ax=0`, `x^m=0`.  The conclusions are as follows.

1. `A_m` is representation-finite for **every** `m`.  Its indecomposable
   right modules are

   ```text
   S_0;
   U_r, X_r, Z_r                         (1<=r<=m);
   W_rs                                  (1<=r<s<=m),                 (0.2)
   ```

   with explicit models below.  Hence

   ```text
   |ind A_m|=(m+1)^2-m(m-1)/2.                              (0.3)
   ```

   In particular the counts are `8` for `m=2` and `13` for `m=3`.
2. Exact full-direct-sum trace and joint-kernel calculations give

   ```text
   R_Q(A_2;q)=R_S(A_2;q)
     =[4]_q[6]_q
     =1+2q+3q^2+4q^3+4q^4+4q^5+3q^6+2q^7+q^8,             (0.4)

   R_Q(A_3;q)=R_S(A_3;q)
     =[4]_q[8]_q(1+q^3)
     =1+2q+3q^2+5q^3+6q^4+7q^5+8q^6+8q^7
        +7q^8+6q^9+5q^10+3q^11+2q^12+q^13.                (0.5)
   ```

   Thus OP holds for both algebras over every purely inseparable quadratic
   extension, and by duality the same polynomials equal `R_Q(A_m^op;q)` in
   these two scopes.
3. The degree-three analogue is already at the finite-type wall when
   `m>=2`: its radical-square-zero quotient has the affine valued chain
   `(3,1)-(1,1)`.  More generally, for a field extension of degree `d`, the
   algebras (0.1) are representation-finite exactly when

   ```text
   m=1 and d<=3,        or        m>=2 and d<=2.            (0.6)
   ```
4. The factorizations in (0.4)--(0.5) are the Poincare quotients
   `P(B_3)/P(A_1)` and `P(B_4)/P(A_2)`.  This does **not** promote to an
   all-`m` profile theorem here.  The socle-flag functor is nonexact, and the
   actual Q/S closure posets are neither the corresponding parabolic weak
   nor Bruhat orders.  Only representation-finiteness and the list (0.2) are
   asserted for arbitrary `m`; the profile theorem is exactly `m=2,3`.

The exact verifier and its paired outputs are

```text
experiments/op-invariance/purely_inseparable_lollipop_probe.py
data/op-invariance/purely_inseparable_lollipop_probe.json
results/op-invariance/purely_inseparable_lollipop_probe.md
```

Run from the repository root with

```text
bash tools/uv-run python experiments/op-invariance/purely_inseparable_lollipop_probe.py
```

## 1. From lollipop modules to a quadratic subspace in an `L`-flag

A right `A_m`-module is a triple

```text
M=(V,Y,f),

V in mod k,       Y in mod C_m,
f:V tensor_k L -> Y,                                  (1.1)
```

or, by adjunction, a `k`-linear map

```text
f_hat:V -> soc(Y).                                    (1.2)
```

If `K=ker(f_hat)`, a `k`-linear complement to `K` splits (1.1) as

```text
S_0^(dim K) direct-sum (V/K,Y,f_bar),
S_0=(k,0,0).                                          (1.3)
```

Thus every mixed indecomposable has injective `f_hat`, and it is a pair

```text
(Y,U),             U=f_hat(V) subset soc(Y)            (1.4)
```

with `U` a `k`-subspace.

Write

```text
U_r=C_m/(x^r),
Y=direct-sum_(r=1)^m U_r^(n_r).
```

The socle carries the descending length flag

```text
F_j(Y)=soc(Y) intersect Y x^(j-1)
      =soc(direct-sum_(r>=j) U_r^(n_r)),

soc(Y)=F_1(Y) >= F_2(Y) >= ... >= F_m(Y).             (1.5)
```

For a homomorphism `g:U_r->U_s`, the induced map on socles can be nonzero
exactly when `r<=s`, and in that case it can be an arbitrary `L`-scalar.
Consequently restriction to socles gives a surjection

```text
Hom_Cm(Y,Y') -> Hom_L-flags(F(Y),F(Y')).              (1.6)
```

This proves both that `Aut_Cm(Y)` induces the full parabolic preserving
(1.5) and that every flag morphism lifts.

There is a small but load-bearing radical point.  Let `I(Y)` be the ideal of
endomorphisms of `Y` which kill `soc(Y)`.  If `g in I(Y)` and `h` is any
endomorphism, then `1-hg` induces the identity on `soc(Y)`.  An endomorphism
of a finite-length module which is injective on the socle is injective: a
nonzero kernel would have nonzero socle contained in `soc(Y)`.  It is
therefore an automorphism.  Hence

```text
I(Y) subset rad End_Cm(Y).                             (1.7)
```

Applied to triples, (1.6)--(1.7) show that isomorphisms lift and that a pair
(1.4) is indecomposable exactly when its flagged-subspace representation is
indecomposable.  The flag dictionary is therefore exact for isomorphism
classes and indecomposability, even though it is not an exact functor of
abelian categories.

## 2. The valued `B_(m+1)` classification

The flagged-subspace problem in Section 1 is the injective-map locus in the
hereditary species

```text
       (2,1)       (1,1)             (1,1)
  *  --------  1  -------  2  ...  --------  m,       (2.1)
```

where the division ring at `*` is `k`, those at `1,...,m` are `L`, the
first adjoint is the `k`-map `V->F_1`, and the remaining arrows are the
inclusions `F_(j+1)->F_j`.  Its valued graph is Dynkin `B_(m+1)`.

The hereditary-artin reflection/root classification applies over the
original field: a valued Dynkin species is representation-finite and its
indecomposables are the positive-root representations.  An exact local
reference for the hereditary-artin/Dynkin equivalence is
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 14242--14655; uniqueness by composition vector and the root
description are in the continuation around lines 14656--14940.

The positive `B_(m+1)` roots satisfying the injectivity conditions are
exactly

```text
(1;0,...,0),
(0;1^r,0^(m-r)),
(1;1^r,0^(m-r)),
(2;1^r,0^(m-r)),
(2;2^r,1^(s-r),0^(m-s))        (1<=r<s<=m).           (2.2)
```

Here the coordinate before the semicolon belongs to the `k`-vertex.  The
remaining positive roots, precisely the `A_(m-1)` roots supported on
vertices `2,...,m`, fail injectivity at their first nonzero chain vertex.

The roots in (2.2) have the following concrete lollipop models.  Let `e_r`
denote a fixed generator of `soc(U_r)`.

```text
S_0:       V=k,    Y=0;
U_r:       V=0,    Y=U_r;
X_r:       V=k,    Y=U_r,            im(f_hat)=k e_r;
Z_r:       V=k^2,  Y=U_r,            im(f_hat)=k e_r+k u e_r=L e_r;
W_rs:      V=k^2,  Y=U_r+U_s,        im(f_hat)=k e_r+k(u e_r+e_s).
                                                               (2.3)
```

For completeness, the only non-obvious indecomposability check is `W_rs`.
An endomorphism of its flagged `L^2`, in the ordered basis `(e_r,e_s)`, has
the triangular form

```text
h(e_r)=alpha e_r+gamma e_s,       h(e_s)=delta e_s.
```

Preserving `k e_r+k(u e_r+e_s)` forces, uniquely,

```text
alpha=p+q u,       gamma=q,       delta=p+q u,        p,q in k. (2.4)
```

The correspondence `p+qu |-> h` respects multiplication (the lower entry
is the `u`-coefficient of `p+qu`) and identifies `End(W_rs)` with the field
`L`.  The flag endomorphism rings of `S_0,U_r,X_r,Z_r` have residue fields
`k,L,k,L`, respectively.  Thus every displayed model is indecomposable;
root uniqueness identifies it with the corresponding positive-root module.

Thus (2.3) is a complete indecomposable list.  Counting it gives

```text
1+3m+binom(m,2)=(m+1)^2-m(m-1)/2,                    (2.5)
```

which proves (0.2)--(0.3) and representation-finiteness for every `m`.

### The exact degree-three wall

For comparison let `[L:k]=d` and `m>=2`.  In the radical-square-zero
quotient `A_m/J^2`, the nonisolated component of the separated hereditary
species is

```text
       (d,1)          (1,1)
  *  --------  1^-  --------  1^+.                   (2.6)
```

Its Cartan matrix has determinant

```text
det [ 2  -d   0 ]
    [ -1  2  -1 ]  = 6-2d.                           (2.7)
    [ 0  -1   2 ]
```

For `d=3` this is affine, and for `d>3` it is indefinite.  The usual
separated-representation transfer can be seen directly here.  A
representation `(V,W,phi)` of (2.6) which is mixed and indecomposable has
epic `phi`; otherwise its semisimple cokernel splits off.  Regard
`ker(phi)` inside the radical of the projective cover `P(V)` over
`A_m/J^2`.  Then `P(V)/ker(phi)` is indecomposable, and two such quotients
are isomorphic only when the separated representations are: reduction on
the top identifies their kernel orbits.  Thus the infinitely many mixed
indecomposables of the affine/indefinite species inject into
`mod(A_m/J^2)`.  That quotient, and therefore `A_m`, is
representation-infinite.  For `d=1,2`, the same flag argument as above gives
types `A_(m+1)` and `B_(m+1)`.
When `m=1`, the graph has one edge and is finite exactly for the valued
types `A_2,B_2,G_2`, namely `d<=3`.  This proves (0.6).

## 3. Exact universal Fac/Sub calculation for `m=2,3`

### 3.1 Why one symbolic field proves every radicial quadratic case

The certificate works over

```text
k_0=F_2(t),              L_0=k_0(u)/(u^2-t).          (3.1)
```

This is not merely a generic example.  In an arbitrary case write `u^2=a`.
If `a` were algebraic over `F_2`, it would lie in a finite field.  Frobenius
is an automorphism of that finite field, so `a` would already be a square in
`k`, a contradiction.  Therefore `a` is transcendental over `F_2`, and

```text
F_2(t) -> k,              t |-> a                     (3.2)
```

is injective.  Moreover

```text
L_0 tensor_(k_0) k = k(u)=L.                          (3.3)
```

All modules in (2.3) are scalar extensions of the displayed universal
modules.  Their Hom spaces are kernels of finite matrices, so flat base
change gives

```text
Hom_(A_m)(M,N)
  = k tensor_(k_0) Hom_(A_m,0)(M_0,N_0).              (3.4)
```

The image spans used by traces and the row spaces used by joint kernels also
base-change.  Thus every rank decision made over (3.1) is identical over
the arbitrary pair `L/k`.  This is the reason the certificate proves the
field-uniform statements (0.4)--(0.5).

### 3.2 Full trace and full joint kernel

For two modules `(V,Y,f)` and `(V',Y',f')`, a morphism is a pair

```text
(b,g),
b:V->V' k-linear,       g:Y->Y' C_m-linear,
g f=f'(b tensor 1).                                      (3.5)
```

The verifier writes every `L`-entry of `g` uniquely as `p+u q`, imposes

```text
g x=x g,                 g f=f'b,                       (3.6)
```

and computes a `k_0`-basis of the exact nullspace.  For a selected family
`C` and target `N`, it then tests

```text
N in Fac(add C)
 iff sum_(M in C, h in basis Hom(M,N)) im(h)=N          (3.7)
```

componentwise over `k_0` and `L_0`.  On the Sub side it stacks bases of all
maps in the other direction and tests

```text
N in Sub(add C)
 iff intersection_(M in C, h in basis Hom(N,M)) ker(h)=0. (3.8)
```

Equations (3.7)--(3.8) are exactly the all-direct-sums trace and joint-kernel
criteria.  For example, already at `m=2` the Q calculation has the genuinely
binary implication

```text
{U_2,X_1} -> X_2,                                      (3.9)
```

so a single-generator quotient test would be wrong.  The JSON records every
Hom dimension, every closed mask, and every inclusion-minimal full-trace or
zero-joint-kernel premise.

For `m=2`, the 24 closed sets on each side have rank vector

```text
[1,2,3,4,4,4,3,2,1]=[4]_q[6]_q.                      (3.10)
```

For `m=3`, the 64 closed sets on each side have rank vector

```text
[1,2,3,5,6,7,8,8,7,6,5,3,2,1]
 =[4]_q[8]_q(1+q^3).                                  (3.11)
```

This proves (0.4)--(0.5).

## 4. Why the parabolic-looking answer is not yet an all-`m` theorem

The degrees in (3.10)--(3.11) equal the number of roots in
`B_(m+1)\A_(m-1)`, and

```text
P(B_(m+1))/P(A_(m-1))
 =[2]_q[2m+2]_q product_(j=2)^m (1+q^j).              (4.1)
```

Formula (4.1) specializes to both answers above.  The object classification
does not, however, identify the closure systems with a parabolic Coxeter
order.  The simplest obstruction is the epimorphism

```text
U_2 ->> U_1,                                           (4.2)
```

whose induced map on socles is zero.  Thus the flag functor forgets exactly
the top information which the Q trace needs; dually it does not preserve the
relevant kernel data either.

The exact inclusion-poset counts make the failure visible:

| `m` | Q covers | S covers | parabolic weak covers | parabolic Bruhat covers |
|---:|---:|---:|---:|---:|
| 2 | 39 | 42 | 20 | 50 |
| 3 | 122 | 138 | 48 | 162 |

So neither Q nor S is the weak or Bruhat parabolic quotient, even though all
four ranked sets have the same Poincare polynomial in these cases.  Proving
(4.1) for every `m` would require a new trace/joint-kernel recurrence, not
just the `B`-root dictionary.  No such theorem is claimed in this note.

## Adversarial audit

1. **Direct sums:** Fac uses the sum of all Hom-basis images and Sub the joint
   kernel of all Hom-basis maps.  The binary rule (3.9) is retained.
2. **Field scope:** the calculation is over a universal radicial quadratic
   field, and (3.2)--(3.4) prove faithful transfer to every `L/k` in scope.
   No finite or separable surrogate is used.
3. **Completeness:** the indecomposable list comes from all positive
   `B_(m+1)` roots satisfying the injectivity conditions; the omitted roots
   are exactly the tail `A_(m-1)` subsystem.
4. **Side:** everything is computed for right modules.  Q is full trace, S is
   joint kernel, and only then is ordinary vector-space duality used to read
   `R_S(A_m)=R_Q(A_m^op)`.
5. **No extrapolation:** representation-finiteness and (0.2) hold for every
   `m`; the OP profiles are proved only for `m=2,3`.  Matching a parabolic
   polynomial twice is not treated as an all-`m` proof.

## Proposed ledger changes

1. Record the arbitrary-`m` representation-finiteness and complete
   indecomposable classification (0.2)--(0.3) for the purely inseparable
   quadratic lollipop.
2. Record the exact field-uniform OP profiles (0.4)--(0.5) for `m=2,3`, with
   the paired exact certificate.
3. Record the exact degree-three wall (0.6): attaching one further Loewy
   flag vertex to a `G_2` edge produces an affine separated quotient.
4. Do not promote the parabolic quotient (4.1) beyond `m=2,3`; record the
   nonexact flag obstruction and cover-count mismatch as the reason.

## Correction audit: the non-elementary `B`-species enumeration

The citation in Section 2 needs a scope correction.  ARS Theorem 6.3(b), as
stated in the cited OCR, gives the positive-root bijection for an elementary
`k`-algebra; our hereditary species has residue division rings `k,L,...,L`
and is not elementary over `k`.  Its classification does **not** use that
theorem.  Here is a direct replacement using only the arbitrary-artin
Coxeter results.

Let `H_m` be the hereditary species (2.1), oriented

```text
* -> 1 <- 2 <- 3 <- ... <- m.
```

Write a composition vector as `d=(d_0;d_1,...,d_m)`, where `d_0` is the
dimension over `k` and the remaining coordinates are dimensions over `L`.
The simple reflections of its symmetrizable valued Cartan matrix act by

```text
(sigma_0 d)_0 = 2d_1-d_0,
(sigma_i d)_i = d_(i-1)+d_(i+1)-d_i       (1<=i<=m),   (C.1)
```

with all other coordinates fixed and `d_(m+1)=0`.  Define the following
finite set of positive vectors:

```text
Phi_m = {
  e_0,
  T_pq=(0;0^(p-1),1^(q-p+1),0^(m-q))             (1<=p<=q<=m),
  X_r =(1;1^r,0^(m-r))                            (1<=r<=m),
  Z_r =(2;1^r,0^(m-r))                            (1<=r<=m),
  W_rs=(2;2^r,1^(s-r),0^(m-s))                    (1<=r<s<=m)
}.                                                        (C.2)
```

Direct substitution in (C.1) shows that the signed set

```text
Phi_m union (-Phi_m)                                  (C.3)
```

is stable under every `sigma_i`.  This is only an interval-endpoint check:
the `T_pq` are the ordinary type-`A` intervals; `sigma_0` exchanges the
appropriate `X/Z` boundary vectors; and the other reflections shorten,
extend, or move the `1/2` break in a `W_rs`.  Notice also that

```text
|Phi_m|=1+m(m+1)/2+m+m+binom(m,2)=(m+1)^2.            (C.4)
```

Now use the arbitrary-artin results in ARS, not Theorem 6.3.  Theorem 5.4
(`...artin-algebras.ocr-pymupdf.txt`, lines 14558--14655) makes `H_m`
representation-finite because its valued graph is Dynkin.  Proposition 2.2
and Corollaries 2.3--2.4 (lines 13426--13592) say, for an arbitrary
hereditary artin algebra, that:

1. `c[M]=[DTr M]` for an indecomposable nonprojective `M`;
2. every indecomposable in finite type is preprojective; and
3. two indecomposables with the same composition vector are isomorphic.

For an acyclic hereditary species the Coxeter transformation `c` is, up to
the harmless convention of inversion, the product of the simple reflections
along an admissible sink sequence.  Here one may take

```text
1, 0, 2, 3, ..., m.                                   (C.5)
```

This identity also follows immediately by multiplying the triangular
Cartan matrices in the definition `c[P_i]=-[I_i]`; it uses no equality of
residue-field lengths.  In the displayed orientation the indecomposable
projective composition vectors are

```text
[P_0]=X_1,             [P_j]=T_(1,j)  (1<=j<=m),      (C.6)
```

all belonging to `Phi_m`.  If `M` is any indecomposable `H_m`-module,
preprojectivity and Proposition 2.2 give

```text
[M]=c^(-a)[P_i]                                         (C.7)
```

for some `a>=0` and `i`.  Equations (C.3), (C.5), and (C.6) imply that
`[M]` lies in `Phi_m` (rather than `-Phi_m`, since it is positive).

Finally impose the injectivity conditions defining the flag locus.  A tail
interval `T_pq` with `p>1` has a nonzero space mapping into zero at its first
left boundary, so it is excluded.  The vector `e_0` is the separately split
simple `S_0`.  The remaining vectors are exactly

```text
T_(1,r), X_r, Z_r, W_rs,                              (C.8)
```

and the explicit modules (2.3) realize all of them.  Their
indecomposability was checked directly after (2.3); arbitrary-artin
Corollary 2.4 now shows that any flag-locus indecomposable having one of
these vectors is isomorphic to that model.  This proves completeness of
(0.2) without invoking the elementary-algebra root theorem.

Thus the mathematical conclusions of the note and all computational
artifacts are unchanged.  Only the route justifying completeness is
corrected: use (C.1)--(C.8) plus ARS Proposition 2.2/Corollary 2.4 and
Theorem 5.4, not ARS Theorem 6.3(b).

For an entirely explicit orbit check, choose the convention in which
`c^(-1)` applies the reflections successively in the operational order

```text
sigma_m, sigma_(m-1), ..., sigma_2, sigma_0, sigma_1.
```

Substitution in (C.1), inducting on the moving interval endpoint, gives

```text
{c^(-a)[P_i] : 0<=i<=m, 0<=a<=m}=Phi_m,
c^(-(m+1))[P_i]=-[P_i]                    (0<=i<=m).  (C.9)
```

For example the `P_0` row is

```text
X_1, X_2, ..., X_m, e_0,
```

and the other rows successively contain the `T`, `W`, and `Z` vectors in
(C.2); the rows are disjoint because (C.9) lists `(m+1)^2=|Phi_m|`
positive vectors before their negatives.  Thus (C.9) is the promised direct
reflection/Coxeter enumeration for this modulation, rather than an appeal
to an elementary-algebra positive-root theorem.

The individual rows in (C.9) can be written without ellipses.  Besides

```text
c^(-a)[P_0]=X_(a+1)  (0<=a<m),       c^(-m)[P_0]=e_0,
```

the row starting at `P_j=T_(1,j)`, `1<=j<=m`, is

```text
c^0[P_j]                    =T_(1,j),
c^(-a)[P_j]                 =W_(a,a+j)       (1<=a<=m-j),
c^(-(m-j+1))[P_j]           =Z_(m-j+1),
c^(-(m-j+1+b))[P_j]         =T_(b+1,b+m-j+1) (1<=b<=j-1).   (C.10)
```

Every `X`, `Z`, `W`, and interval `T` in (C.2), as well as `e_0`, occurs
once in (C.10) and the `P_0` row.  Applying (C.1) once at each step verifies
the displayed formulas and then sends the last positive vector to the
negative of the starting projective.  This supplies the elementary
induction behind (C.9).
