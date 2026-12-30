Date: 2026-07-11
Agent: codex
Type: proof

# Controlled Galois descent: an orbit-weighted OP test

## Result in one line

There is a rigorous finite-field descent regime in which indecomposable modules
over a nonsplit form are exactly Galois orbits of split indecomposables, and
quotient/submodule-closed subcategories are exactly invariant closed sets.  In
that regime the descended rank polynomial is **not** the ordinary split rank
polynomial: it is the invariant-set polynomial weighted by the number of
selected module orbits.

The first nonhereditary test, the quadratic arm-folding form of
`Aus(k(1 -> 2 <- 3))`, survives:

\[
 R_Q(A;q)=R_S(A;q)
 =1+4q+9q^2+16q^3+24q^4+30q^5+32q^6
   +30q^7+24q^8+16q^9+9q^{10}+4q^{11}+q^{12}.
\]

This is a controlled positive test, not a proof route for general OP.  The
ordinary equality over a splitting field does not by itself imply the required
orbit-weighted equality.

## 1. Setup and the exact descent hypothesis

Let `K/k` be a finite Galois extension with group `G`.  Let `B` be a
finite-dimensional `K`-algebra equipped with a semilinear action of `G` by
algebra automorphisms.  Thus

\[
 g(\lambda b)=g(\lambda)g(b),\qquad g,h\in G,
\]

and the action satisfies the group law.  Put

\[
 A=B^G.
\]

Ordinary Galois descent for finite-dimensional vector spaces, applied also to
the multiplication and unit of `B`, gives

\[
 K\otimes_k A\xrightarrow{\sim}B. \tag{1.1}
\]

The group acts on `mod B` by semilinear twists; write `{}^gX` for the twist of
a right `B`-module `X`, and

\[
 G_X=\{g\in G:{}^gX\simeq X\}.
\]

The useful controlled hypothesis is the following strong one:

> **(Brick-split)** `B` is representation-finite and
> `End_B(X)=K` for every indecomposable right `B`-module `X`.

It is stronger than absolute indecomposability, but it is exactly what the two
computations below certify.  It avoids silently suppressing Schur indices,
projective stabilizer representations, or multiple forms.

## 2. Indecomposables are Galois orbits over finite fields

### Theorem 2.1 (finite-field brick-orbit descent)

Assume that `k` and `K` are finite fields and that (Brick-split) holds.  Then
there is a canonical bijection on isomorphism classes

\[
 \operatorname{ind}A
 \longleftrightarrow
 G\backslash\operatorname{ind}B. \tag{2.1}
\]

If the orbit of `X` is `O_X` and `H=G_X`, the corresponding indecomposable
`A`-module `M_{O_X}` is characterized by

\[
 K\otimes_kM_{O_X}
 \simeq \bigoplus_{Y\in O_X}Y. \tag{2.2}
\]

In particular, every split summand occurs with multiplicity one.

### Proof: existence and the stabilizer obstruction

Choose isomorphisms

\[
 u_h:{}^hX\longrightarrow X\qquad(h\in H).
\]

Because `End_B(X)=K`, their failure to satisfy the descent cocycle is scalar:

\[
 u_h\,{}^hu_\ell=c(h,\ell)u_{h\ell},
 \qquad c(h,\ell)\in K^\times.
\]

The class `[c]` lies in `H^2(H,K^×)`.  This is the precise obstruction which
one may not omit in a general orbit argument.  Here

\[
 H^2(H,K^\times)=\operatorname{Br}(K/K^H)=0, \tag{2.3}
\]

because finite fields have trivial Brauer group.  After rescaling the `u_h`,
they satisfy the cocycle condition.  The usual induced object

\[
 N_X=\bigoplus_{gH\in G/H}{}^gX
\]

therefore has a `G`-descent datum and descends, by (1.1), to an `A`-module
`M_{O_X}` satisfying (2.2).

Its endomorphism algebra has split semisimple quotient

\[
 \operatorname{End}_B(N_X)/\operatorname{rad}
 \simeq K^{G/H}. \tag{2.4}
\]

The radical in (2.4) is `G`-stable.  Galois descent is exact on semilinear
vector spaces, so its descended ideal is nilpotent and the descended quotient
is the transitive étale algebra `K^H`, hence a field.  The ideal is therefore
the radical downstairs.  Thus `End_A(M_{O_X})` is local and `M_{O_X}` is
indecomposable.

### Proof: uniqueness of the descended form

Two descent data on `N_X` differ by a class in

\[
 H^1(G,\operatorname{Aut}_B(N_X)). \tag{2.5}
\]

Put `E=End_B(N_X)`.  By (2.4), the algebraic group `E^×` is connected: its
quotient by `1+rad E` is the split torus `(G_m)^{G/H}`, while `1+rad E` is
connected unipotent.  A chosen descent datum makes `E^×` the scalar extension
of a connected algebraic group over the finite field `k`.  Lang's theorem
annihilates its absolute `H^1`, and hence also the relative `K/k` cocycles:

\[
 H^1(G,E^\times)=1. \tag{2.6}
\]

So the form in (2.2) is unique.  On a fixed brick this specializes to ordinary
Hilbert 90, `H^1(H,K^×)=1`.

The same argument applies to arbitrary finite direct sums of orbit sums: their
endomorphism-unit groups still have products of general linear groups as
reductive quotients and connected unipotent kernels.  Consequently their
descents are the corresponding finite direct sums of the `M_O`.  This
additive-level uniqueness is used in Proposition 3.1.

### Proof: every indecomposable arises and multiplicity is one

Let `M` be indecomposable over `A`, and put

\[
 E_M=\operatorname{End}_A(M),\qquad
 L=E_M/\operatorname{rad}E_M.
\]

The finite division algebra `L` is a finite field.  Since `K/k` is separable,

\[
 \operatorname{rad}(K\otimes_kE_M)
 =K\otimes_k\operatorname{rad}E_M,
\]

so

\[
 \frac{\operatorname{End}_B(K\otimes_kM)}{\operatorname{rad}}
 \simeq K\otimes_kL. \tag{2.7}
\]

Write `k=F_q`, `K=F_{q^d}`, and `L=F_{q^e}`.  The right side of (2.7) is a
product of `gcd(d,e)` copies of `F_{q^{lcm(d,e)}}`.  On the other hand, by
(Brick-split), the semisimple endomorphism quotient of a Krull--Schmidt
decomposition of `K\otimes_kM` is a product of matrix algebras over `K`.
Comparing with the product of fields in (2.7) shows two things:

1. every matrix size is one, so every split indecomposable occurs with
   multiplicity one;
2. every field factor equals `K`, so `e` divides `d`.

The factors are indexed by the `k`-embeddings `L -> K`, on which `G` acts
transitively.  Hence the indecomposable summands of `K\otimes_kM` form one
`G`-orbit.  The uniqueness just proved identifies `M` with the corresponding
`M_{O_X}`.  This proves Theorem 2.1.  ∎

## 3. Closed subcategories descend exactly

For a full additive subcategory `C` of `mod A`, let `Phi(C)` be the set of
indecomposable summands of all `K\otimes_kM` with `M in C`.  Theorem 2.1 gives a
bijection

\[
 \left\{\text{full additive subcategories of }\operatorname{mod}A\right\}
 \longleftrightarrow
 \left\{G\text{-invariant subsets of }\operatorname{ind}B\right\}. \tag{3.1}
\]

### Proposition 3.1

Under the hypotheses of Theorem 2.1, (3.1) restricts to lattice isomorphisms

\[
 \mathcal L_Q(A)\simeq\mathcal L_Q(B)^G,
 \qquad
 \mathcal L_S(A)\simeq\mathcal L_S(B)^G. \tag{3.2}
\]

### Proof

Scalar extension is exact and faithfully flat, so it preserves and reflects
epimorphisms and monomorphisms.

The only nonformal direction is worth spelling out because it is exactly the
"direct sums, not single modules" trap in the ledger.  Suppose an
indecomposable `X` is a quotient of a finite direct sum `P` of selected split
indecomposables.  If `f:P -> X` is the epimorphism, form

\[
 \bigoplus_{g\in G}{}^gf:
 \bigoplus_{g\in G}{}^gP
 \longrightarrow
 \bigoplus_{g\in G}{}^gX. \tag{3.3}
\]

Translation of the summand labels gives (3.3) a canonical `G`-descent datum.
It therefore descends to an epimorphism between finite direct sums of the
orbit-modules `M_O`.  The target contains `M_{O_X}` as a direct summand.  Thus
quotient closure downstairs forces the whole orbit of `X` to be selected.

Conversely, scalar-extending an epimorphism downstairs gives an epimorphism
whose source lies in the additive category generated by the selected invariant
set.  Quotient closure upstairs contains the target and every indecomposable
summand of it.  Faithful flatness then reflects the selection downstairs.
The proof for submodules is the same with (3.3) replaced by a monomorphism. ∎

### Corollary 3.2 (the correct rank formula)

The rank of a descended subcategory is the number of selected module orbits.
Consequently

\[
 R_Q(A;q)=
 \sum_{U\in\mathcal L_Q(B)^G}q^{|U/G|},\qquad
 R_S(A;q)=
 \sum_{U\in\mathcal L_S(B)^G}q^{|U/G|}. \tag{3.4}
\]

This isolates the conceptual obstruction to a naive descent proof of OP:
`R_Q(B)=R_S(B)` records neither which closed sets are `G`-fixed nor the orbit
weight `|U/G|`.  An **equivariant strengthening** of split OP would be needed.
That strengthening may fail even when ordinary split OP holds, so (3.4) is also
a controlled counterexample-search mechanism.

## 4. Exact quadratic tests

The paired certificate is

- `experiments/op-invariance/galois_orbit_profile_probe.py`;
- `data/op-invariance/galois_orbit_profile_probe.json`;
- `results/op-invariance/galois_orbit_profile_probe.md`.

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py
```

Conventions are right modules over `GF(4)`.  The nontrivial element of
`Gal(GF(4)/GF(2))` is `lambda -> lambda^2`; it is composed with the indicated
diagram involution.  QPA constructs the twist from the full arrow matrices and
then identifies it by `IsomorphicModules`; the permutation is not inferred
from dimension vectors alone.  The complete direct-sum Fac and joint-kernel
Sub Horn systems are used.

The Horn systems were computed over `GF(2)`, but their use over `GF(4)` is
certified rather than assumed.  In each row the GF(2) and GF(4) enumerations
have the same pairwise-distinct dimension vectors, and every enumerated module
over either field has one-dimensional endomorphism algebra.  Hence every
GF(2)-module remains indecomposable after scalar extension and, by equality of
the complete counts, exhausts the GF(4) list.  Hom base change

\[
 K\otimes_k\operatorname{Hom}(X,Y)
 \simeq\operatorname{Hom}(K\otimes_kX,K\otimes_kY)
\]

then transports both the spanning-image Fac criterion and the joint-kernel Sub
criterion exactly.

### 4.1 Hereditary D4 control

Take the center-source quiver

\[
 0\longrightarrow1,\qquad0\longrightarrow2,\qquad0\longrightarrow3
\]

and interchange leaves `1,2`.  The semilinear twist has nine orbits on the
twelve split indecomposables.  Every split indecomposable has endomorphism
dimension one over `GF(4)`.  Both invariant orbit-weighted profiles are

\[
 [1,3,5,7,8,8,7,5,3,1], \tag{4.1}
\]

with `48` closed subcategories.

### 4.2 The nonhereditary fork Auslander form

Use the six-vertex presentation

\[
\begin{array}{c}
1\xrightarrow{a_1}5,\quad
2\xrightarrow{a_2}1,\quad
2\xrightarrow{a_3}3,\quad
3\xrightarrow{a_4}5,\quad
5\xrightarrow{a_5}4,\quad
5\xrightarrow{a_6}6,\\[2mm]
a_1a_6=0,\quad a_4a_5=0,\quad
a_2a_1=a_3a_4,\quad a_2a_1a_5=0.
\end{array}
\]

It is QPA's presentation of `Aus(k(1 -> 2 <- 3))`; the final length-three
relation is redundant.  The involution is

\[
 1\leftrightarrow3,\quad4\leftrightarrow6,
 \qquad
 a_1\leftrightarrow a_4,\quad
 a_2\leftrightarrow a_3,\quad
 a_5\leftrightarrow a_6. \tag{4.2}
\]

It preserves the ideal: the first two zero relations are exchanged, the
binomial changes sign, and

\[
 a_2a_1a_5\longmapsto a_3a_4a_6
 =a_2a_1a_6=a_2(a_1a_6)=0.
\]

Thus Frobenius composed with (4.2) is an actual semilinear algebra involution,
and its fixed algebra is an actual `GF(2)`-form by (1.1).

There are `18` split indecomposables, all bricks over `GF(4)`.  The exact
zero-based action is

\[
 (0\ 2)(3\ 5)(6\ 8)(9\ 10)(12\ 13)(15\ 17), \tag{4.3}
\]

with the other six indices fixed, hence twelve descended indecomposables.  The
ordinary split profile is nonpalindromic,

\[
 [1,6,21,55,115,202,305,402,469,487,452,375,277,181,103,50,20,6,1],
\]

but the invariant orbit-weighted Fac and Sub profiles agree and are the
palindromic polynomial displayed at the start of this note.  There are `200`
closed subcategories on either side.

## 5. Adversarial audit and assessment

1. **Direct-sum closure:** Proposition 3.1 explicitly orbit-symmetrizes an
   arbitrary epimorphism/monomorphism from a finite direct sum.  The computation
   uses the exact multi-source Horn systems.
2. **Side conventions:** all computations use right modules.  The Sub side is
   independently computed by joint kernels; it is not obtained by relabelling
   the Fac side.
3. **No circular proof claim:** (3.4) is a reduction to a genuinely stronger
   equivariant equality, not a proof of that equality.  Ordinary split OP does
   not close the gap.
4. **No pointwise Q/S bijection is claimed:** (4.3) is the Galois action within
   each of the two closure lattices, not a matching between Fac and Sub objects.
5. **Scope:** exactly two theoretically selected order-two actions were tested.
   No empirical generalization is promoted.
6. **Descent obstructions are exposed:** outside the brick finite-field regime,
   `H^2` stabilizer obstructions, Schur indices/multiplicities, and `H^1` form
   ambiguity can all destroy the orbit dictionary.

My assessment is that this is a mathematically clean **refutation engine**, but
not presently a promising general proof engine.  It converts any diagram
action into a sharp orbit-weighted test on a split Horn system, so one mismatch
would yield a genuine nonsplit counterexample after the descent hypotheses are
certified.  The fork Auslander action is a serious first nonhereditary control
and it survives exactly; the next useful move would be a different symmetric
non-radical-square-zero algebra whose invariant Fac/Sub families are visibly
less constrained, not a wider census.

## Proposed ledger changes

None without owner instruction.  If the owner accepts this as progress, add a
scoped `proved/agent` statement for Theorem 2.1, Proposition 3.1, and formula
(3.4), plus a `verified-computationally` statement for exactly the two
`GF(4)/GF(2)` involutions in Section 4.  Do not record an OP theorem for a new
class: the computation is two instances only.
