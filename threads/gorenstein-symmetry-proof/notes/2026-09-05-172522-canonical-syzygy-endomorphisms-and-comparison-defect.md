# Arbitrary endomorphism rings for canonical syzygies

Date: 2026-09-05T17:25:22+09:00
Agent: codex
Status: proved/agent. Exact supporting computations cover four specified
matrix presentations over `GF(2)` and `Q`. No claim of novelty.

All modules are finite-dimensional right modules over a finite-dimensional
`k`-algebra. Paths multiply in travel order. Mathematical endomorphism
rings use usual composition, `fg=f composed with g`; QPA's map products
apply the left factor first. Syzygies use projective covers. Put
`T=D(A)_A`, `Z_0=A_A`, `I^j=E(Z_j)` and `Z_(j+1)=I^j/Z_j`.
The notation `add(V)` means summands of finite direct sums of `V`.

Under `id(_A A)=2`, the
[canonical test](2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md)
asks whether `U=Omega Z_2` belongs to `add(Omega T)`. The
[previous obstruction](2026-09-05-163951-minimal-syzygy-and-periodic-approximation-obstruction.md)
shows that general presentation and minimal-syzygy properties do not
force this membership. Here we examine lifting endomorphisms of the
actual canonical module through its projective cover.

The result is a general realization theorem: every nonzero finite-dimensional
algebra occurs, up to Morita equivalence, as `End_A(U)` for such a canonical
module over an algebra `A` of global dimension two. There are no nonzero
endomorphisms of this `U` factoring through projectives. In particular,
passing to stable maps does not restrict this realization. A concrete
nine-dimensional example has a nonzero idempotent endomorphism of `U`
that does not lift, even modulo the radical of its endomorphism ring.

All algebras `A` constructed here satisfy GSC. The results obstruct proposed
endomorphism-ring and lifting arguments, not GSC itself.

## 1. The exact obstruction to lifting a syzygy map

Fix projective-cover sequences

```text
0 -> Omega X --i_X--> P_X --p_X--> X -> 0,
0 -> Omega Y --i_Y--> P_Y --p_Y--> Y -> 0.
```

**Lemma 1.** For `h:Omega X->Omega Y`, let

```text
o(h) = delta_X(i_Y h) in Ext^1_A(X,P_Y),
```

where `delta_X` is the connecting map obtained by applying
`Hom_A(-,P_Y)` to the first sequence. Then `o(h)=0` if and only if
there are maps `beta:P_X->P_Y` and `f:X->Y` making the two
projective-cover sequences into a commutative diagram with kernel map `h`.

**Proof.** The relevant exact sequence is

```text
Hom(P_X,P_Y) -> Hom(Omega X,P_Y) --delta_X--> Ext^1(X,P_Y).
```

Thus the obstruction vanishes exactly when `i_Y h` extends to `beta`.
Then `p_Y beta` vanishes on `Omega X` and descends uniquely to a map
`f:X->Y`. Conversely any such diagram gives the extension. QED.

This is a statement about the actual map `h` and the chosen covers. It
does not discard maps factoring through projectives. In the examples
below that subspace is zero, so the same obstruction persists for stable
endomorphisms. The lemma identifies an obstruction group; it does not
assert that finite projective dimension of `T` annihilates the obstruction.

## 2. A family controlled by arbitrary linear operators

Let `W` be an `m`-dimensional nonzero vector space, and choose `r>=1`
linear operators `J_1,...,J_r` on `W`. Use row matrices in a fixed basis.
Take the quiver

```text
1 --a_1,...,a_m--> 2 --b_0,b_1,...,b_r--> 3
```

with relations

```text
a_i b_j = sum_l (J_j)_(i,l) a_l b_0,  1<=i<=m, 1<=j<=r.
```

Call the resulting algebra `A(J)`. Let `R` be the module with dimension
vector `(0,m,m)`, with `b_0` the identity and `b_j=J_j`.
Let `C` be the algebra of linear endomorphisms of `W` commuting with
all the `J_j`, using usual composition, and put `t=dim_k C`.

**Proposition 2.** The following hold over every field:

```text
dim A(J)=4+2m+r,  gl.dim A(J)=2,
I_1=S_1,  Omega I_1=rad P_1=R,
End_A(R)=C.
```

Every endomorphism of `R` factoring through a projective is zero.
The endomorphisms of `R` that lift to its inclusion into `P_1` are
exactly the scalar multiples of the identity.

**Proof.** There are no paths of length three. The relations independently
eliminate the `mr` paths ending in `b_j`, `j>=1`; the paths
`a_i b_0` remain a basis at length two. This gives the stated algebra
dimension. The projective dimension vectors are

```text
P_1: (1,m,m),  P_2: (0,1,r+1),  P_3: (0,0,1).
```

The radical of `P_1` is `R`. Since vertex 1 is a source, `I_1=S_1`.
The projective cover of `R` is `P_2^m`, with kernel `P_3^(rm)`.
It is a minimal cover and `rm>0`, so `pd R=1`. The three simple
projective dimensions are `2,1,0`, which gives global dimension two.
In particular both self-injective dimensions are two.

An endomorphism of `R` has the same linear operator at vertices 2 and 3,
because `b_0` is the identity. The remaining equations say that it commutes
with all the `J_j`, proving the endomorphism-ring assertion.

We have `Hom(R,P_2)=0`. Indeed compatibility with `b_0` makes the
vertex-3 component of such a map supported only in the `b_0` coordinate
of `P_2`. Compatibility with `b_1` then forces the vertex-2 component
to vanish, and hence the entire map. Also `Hom(R,P_3)=0`, using
`b_0`. All maps `R->P_1` are maps into its radical, so
`Hom(R,P_1)=End(R)`. But `Hom(P_1,R)=0`, since `R` is zero at
vertex 1. Consequently any map `R->P->R` with `P` projective is zero.

Finally `End(P_1)=k`. Its restriction to `R` is the scalar operator,
and every scalar operator occurs. This proves the lifting assertion.
QED.

## 3. The actual canonical second cosyzygy

**Theorem 3.** For `A=A(J)`, put

```text
h = t + m((r-1)m + r^2 + 2r - 1).
```

Then `h>0` and

```text
Z_2=S_1^h,  U=Omega Z_2=R^h,
End_A(U) ≅ M_h(C),
End_A(U)/(maps factoring through projectives) ≅ M_h(C).
```

The syzygy map on endomorphism rings is the inclusion

```text
End_A(Z_2)=M_h(k) -> End_A(U)=M_h(C)
```

obtained by replacing each scalar entry by that scalar times `1_C`.
This is also exactly the subalgebra of endomorphisms of `U` lifting
through its projective cover. There is no ambiguity from the choice of
lift in this family.

**Proof.** The injective dimension vectors are

```text
I_1: (1,0,0),  I_2: (m,1,0),  I_3: (m,r+1,1).
```

The socle of `A_A` is `S_3^(m+r+2)`, since the identity arrow
`b_0` rules out a vertex-2 socle in `P_1`, and all arrows from
vertex 2 are independent in `P_2`. Thus

```text
E(A_A)=I_3^(m+r+2),
dim Z_1=(alpha,beta,0),
alpha=m(m+r+2)-1,
beta=(r+1)(m+r+2)-m-1.
```

Applying `Hom(S_1,-)` to `0->A->E(A)->Z_1->0` identifies
`Hom(S_1,Z_1)` with `Ext^1(S_1,A)`. The cover of `S_1` and
Proposition 2 compute this Ext dimension as `t-1`: the map
`Hom(P_1,A)->Hom(R,A)` has one-dimensional image inside a
`t`-dimensional space. Since `Z_1` is zero at vertex 3, its
`S_2`-socle has dimension `beta`. Therefore

```text
E(Z_1)=I_1^(t-1) direct-sum I_2^beta,
Z_2=S_1^(t-1+m beta-alpha)=S_1^h.
```

The formula for `h` follows by substitution. Its bracket is at least two
when `r>=1,m>=1`, so `h>0`.

Projective covers commute with finite sums, giving the cover
`P_1^h->S_1^h` and kernel `R^h`. Proposition 2 also gives the
assertion about maps factoring through projectives, entry by entry.
The endomorphism ring of the cover is `M_h(k)` and its restriction
acts by scalar entries on the `h` copies of `R`. Every endomorphism
of the cover preserves its radical `R^h` and descends to `S_1^h`.
Moreover `Hom(P_1^h,R^h)=0`, which proves uniqueness of lifts and
the description of the syzygy map. QED.

The canonical module therefore always belongs to `add(Omega T)` in
this family, whatever the algebra `C` is. Membership places no Morita
invariant restriction on the ring in the next corollary.

## 4. Realizing every finite-dimensional algebra

**Corollary 4.** For every nonzero finite-dimensional unital `k`-algebra
`B`, there is a split basic algebra `A` with three vertices and global
dimension two such that, for its canonical module `U=Omega Z_2`,

```text
End_A(U) ≅ M_h(B),
End_A(U)/(maps factoring through projectives) ≅ M_h(B)
```

for some positive integer `h`. If `m=dim_k B`, one may choose
`dim A=3m+4` and `h=m^2(2m+1)`.

**Proof.** Take `W=B` and let the operators `J_j` be right
multiplication by the elements of a `k`-basis of `B`. Thus `r=m`.
A linear map commuting with these operators is precisely a right
`B`-module endomorphism of `B_B`, and is left multiplication by its
value at `1`. With usual composition their algebra is `B`. Thus
`C=B` and `t=m`. Apply Theorem 3 and substitute `r=m`. QED.

In particular, Gorensteinness of `A` does not imply Gorensteinness of
`End_A(U)`. For an explicit choice, let

```text
B=k[x,y]/(x,y)^2.
```

Use the basis `1,x,y` and just two operators, right multiplication by
`x,y`. Then `m=3,r=2,t=3`, so `dim A=12`, `h=33`, and
`End_A(U)=M_33(B)`. Both self-injective dimensions of this ring are
infinite. Indeed, writing `S` for the simple `B`-module, one has
`Omega S=S^2`. The projective cover of `D(B)` is `B^2` and its
kernel is `S^3`: the top of `D(B)` has dimension two, the kernel has
dimension three, and it lies in the square-zero radical of `B^2`.
Thus `D(B)` has infinite projective dimension. The algebra `B` is
commutative, so both sides are infinite, and Morita equivalence gives
the same conclusion for `M_33(B)`.

This is not an asymmetry example: `A` has dimensions `2/2` and its
canonical endomorphism algebra has dimensions `infinity/infinity`.
It refutes transferring Gorensteinness to that endomorphism algebra.

## 5. A nonliftable idempotent in the canonical module

Take `m=2,r=1` and `J_1=diag(0,1)`. Explicitly,

```text
A=k(1 --a_1,a_2--> 2 --b,c--> 3)/(a_1 c, a_2 c-a_2 b).
```

Here `C=k times k`, `t=2`, `h=6`. If `R_lambda` has dimension
vector `(0,1,1)`, `b=1,c=lambda`, then

```text
R=R_0 direct-sum R_1,
Z_2=S_1^6,  U=R_0^6 direct-sum R_1^6,
End_A(U)=M_6(k) times M_6(k).
```

The liftable endomorphisms form the diagonal subalgebra
`{(X,X):X in M_6(k)}`. The projection onto `R_0^6` is the
idempotent `(identity,0)`. It is nonzero, proper, and does not lift.
The endomorphism ring is semisimple and has no maps factoring through
projectives. Thus the syzygy map fails to be onto even after quotienting
by its radical or by maps factoring through projectives.

This refutes the proposed intermediate claims that canonical syzygy
endomorphisms always lift, or that the failure of lifting is confined
to radical endomorphisms. It does not refute an argument constructing
only the particular maps needed to factor the identity through `Omega T`.
Indeed that factorization exists here because `R=Omega I_1`.

## 6. The canonical presentation map need not be an approximation

There is a separate obstruction involving the actual horseshoe map, even
though its source belongs to `add(A direct-sum Omega T)`.
Take `m=2,r=1` with the nilpotent Jordan block, so

```text
A=k(1 --a_1,a_2--> 2 --b,c--> 3)/(a_1 c, a_2 c-a_1 b).
```

This is the nine-dimensional algebra of the previous note. Its module
`R` is indecomposable with `End(R)=k[t]/(t^2)`.

**Proposition 5.** For this algebra, any horseshoe construction from the
projective covers in `0->Z_1->I^1->Z_2->0` gives an exact sequence

```text
0 -> R^5 direct-sum P_2 direct-sum P_3^6
  -> R^8 direct-sum P_2^7 --q--> R^6 -> 0.
```

The map `q` is not a right `add(R)`-approximation, hence not a right
`add(A direct-sum Omega T)`-approximation. More precisely, the map
`Hom(R,q)` has six-dimensional image and six-dimensional cokernel.
These assertions hold for every choice of the projective lift in the
horseshoe construction. Appending three maps from `R` to `q` can make
the resulting epimorphism split; three is the minimum number of added
copies of `R`.

**Proof.** The preceding calculations give `I^0=I_3^5`,
`I^1=I_1 direct-sum I_2^7` and `Z_2=I_1^6`.
The injective syzygies, explicitly proved in the previous note, are

```text
Omega I_1=R, Omega I_2=R direct-sum P_2,
Omega I_3=R direct-sum P_3.
```

The module `I_3` is generated at vertex 1. Its quotient `Z_1` is
therefore generated at that vertex as well, and `dim(Z_1)_1=9`.
Thus `P(Z_1)=P_1^9`, while `P(Z_2)=P_1^6` and
`P(I^1)=P_1^15`. The horseshoe projective presentation is already
minimal, so its kernel is `Omega I^1=R^8 direct-sum P_2^7`.

The pullback of `I^0->Z_1` along `P(Z_1)->Z_1` has middle term
`A direct-sum P(Z_1)=P_1^10 direct-sum P_2 direct-sum P_3`.
The projective cover of `I^0` is `P_1^10`; comparing the kernels gives
`Omega Z_1=R^5 direct-sum P_2 direct-sum P_3^6`. Horseshoe now
supplies the displayed exact sequence, regardless of the chosen lift.

Apply `Hom(R,-)`. By Proposition 2, Hom from `R` to `P_2,P_3`
is zero and `dim End(R)=2`. The Hom dimensions of the three terms
are therefore `10,16,12`. Left exactness gives image dimension
`16-10=6` and cokernel dimension `12-6=6`. In particular the map
is not onto, so `q` is not a right `add(R)`-approximation.

For the correction assertion, work over `C=End(R)=k[t]/(t^2)`.
The Hom sequence begins with an injection `C^5->C^8`, followed by
a map `C^8->C^6`. The algebra `C` is self-injective:
the coefficient of `t` in a product gives a nondegenerate associative
pairing identifying `C` with its vector-space dual. The first injection
therefore splits and its cokernel is `C^3`; its embedding into `C^6`
also splits. Hence the cokernel of `Hom(R,q)` is `C^3`.
Choose three representatives in `Hom(R,R^6)` of a `C`-basis of that
cokernel and append them to `q`. The resulting map is onto after
applying `Hom(R,-)`. Since its target is `R^6`, the identity of its
target lifts and the map splits. Conversely, each additional copy of
`R` contributes at most two dimensions to the six-dimensional Hom
defect, so fewer than three cannot suffice. QED.

The quotient `R^6` already lies in `add(Omega T)` and has an identity
factorization through that category. Nevertheless the canonical presenting
map `q` cannot supply it: a factorization of `id_(R^6)` through `q`
would split `q` and make `Hom(R,q)` onto. Thus replacing the search
for splitting maps by this particular canonical epimorphism is invalid.

## 7. Exact checks and the remaining target

The [verification record](../../../results/gorenstein-symmetry-proof/canonical-syzygy-lifting.md)
checks four matrix presentations over `GF(2)` and `Q`. Three use
`m=2,r=1`, with a nilpotent Jordan block, `diag(0,1)`, or zero as the
operator. The fourth uses `m=1,r=2` and two zero operators, checking
the formula beyond the one-operator family.

The verifier also constructs the canonical horseshoe epimorphism in the
nilpotent case, checks its kernel and middle term, and verifies that it
does not split and has the stated Hom defect. It finds three correcting
Hom-basis maps and verifies a section after adjoining those maps.

The verifier reconstructs the canonical cosyzygies, checks the formula
for `h`, the endomorphism dimensions, the absence of projective-factoring
endomorphisms of `R`, and explicit idempotents in the diagonal and zero
cases. It constructs a right `add(R)`-approximation of each actual `U`
and a section, and checks that their composite is the identity. Thus the
positive membership certificate is checked alongside the lifting failure.
The arbitrary-algebra realization and the twelve-dimensional example
in Section 4 are proved above; they are not claims of finite computational
coverage by those eight tests.

The unrestricted step remains to force an identity factorization through
`Omega T` for a canonical `U`, assuming only `pd(T)=2`. The argument
cannot depend on general radical control of nonliftable endomorphisms,
on the canonical presenting epimorphism being an approximation,
or on a Morita invariant restriction on `End_A(U)`: the realization
above leaves that ring unrestricted. The relation between `U`,
`Omega T`, and the specific coresolution maps still needs an additional
argument. GSC remains open in this campaign.

## Canonical implications

- Record the arbitrary endomorphism-ring realization as a reusable
  obstruction applying to the actual canonical syzygy, not just to an
  unrelated test module.
- Retain claim 25's membership target and claim 85's distinct periodic
  approximation obstruction. Neither is subsumed by this realization.
- Record the failure of lifting modulo the radical, the failure of the
  canonical horseshoe map to be a right approximation, and the failure of
  transferring Gorensteinness to the canonical endomorphism ring.
- Keep the owner-directed campaign active and GSC open.
