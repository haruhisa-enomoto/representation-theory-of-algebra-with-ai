# Perfect-residue Artin counting witnesses specialize to finite rings

Date: 2026-10-21T03:34:49+09:00
Agent: `/root/tensor_goodness` (construction); `/root` (canonical integration).
Status: proved/agent, using the previously recorded finite-certificate
theorem, Witt-coordinate facts, finite-group cycle lemma, and Chebotarev
input with their existing provenance. Not independently audited or
owner-checked. No novelty claim.

All modules are finite left modules. A finite ring below means a ring
whose underlying set is finite; it need not be an algebra over a field.

## Statement

**Theorem.** Let A be an Artin algebra over a commutative Artin ring R whose
residue fields are perfect. Let C be a contravariantly finite resolving
subcategory of mod A with injective cogenerator T. If

```text
|T| != s(A),
```

then there is a finite ring A_f and a contravariantly finite resolving
subcategory of mod A_f with injective cogenerator T_f such that

```text
|T_f| != s(A_f).
```

More precisely, if R is local of residue characteristic p>0 and A has
characteristic p^n, the witness can be taken to be a finite
W_n(f)-algebra for a finite field f of characteristic p, with
characteristic p^n. Only the nonvanishing of the counting defect is
preserved; its magnitude and sign need not be preserved.

Consequently universal resolving PIC for finite rings is equivalent to
resolving PIC for all Artin algebras admitting a commutative Artin base
with perfect residue fields.

This is a reduction theorem. It proves neither finite-ring PIC nor
unrestricted Artin PIC. In particular, imperfect residue fields remain
outside the theorem.

## Inputs and provenance

1. The finite-certificate theorem and its semisimple-generator variant are
   constructed by `/root` in
   [Finite completeness certificates](2026-10-21-031616-finite-completeness-certificates.md)
   (claim 29).
2. The existing Witt-coordinate and coefficient-ring inputs are recorded
   in
   [Artin-base coefficient and Witt-coordinate inputs](../../ringel-brick-chain-filtrations/notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md),
   Sections 2–3 and Sources. They use the Cohen structure theorem and
   Hazewinkel, *Witt vectors. Part 1*, arXiv:0804.3888v1, Sections 5.9,
   5.14, 6.20, 6.23 and 7.1. We use those recorded facts rather than
   independently auditing that argument.
3. The center-model construction is the one supplied by
   `/root/nakayama_extension` in
   [Separable finite-field reduction](2026-10-21-032103-separable-finite-field-reduction.md).
   Only its ordinary field-algebra/finite-étale-center construction is
   needed here; the mixed-characteristic exact-module argument is new.
4. The finite-group cycle-count lemma is by `/root/tensor_goodness`,
   following the observation proposed by `/root`. The precise Chebotarev
   input was source-checked by `/root/ar_boundary` in
   [Checked Chebotarev input](2026-10-21-031949-chebotarev-specialization-source-check.md).
   Its source is Illusie, *Old and new in étale cohomology*, §2.3(b),
   printed p. 15. Finite-field-valued points, rather than only their
   underlying closed points, are allowed.

The new argument is the finite encoding of exact and Hom diagrams for
nonfree truncated Witt modules.

## 1. Reduction to a truncated Witt coefficient ring

The central idempotents of the local decomposition of R decompose A, C
and T. Indeed every component of an object of C is a direct summand and
belongs to C; conversely finite sums of objects in the component
categories belong to C. Resolving closure and right approximations
restrict to each component. The total defect is the sum of the component
defects. A nonzero total defect therefore has a nonzero local component.

Assume first that R is local, with perfect residue field k of positive
characteristic p. The Cohen coefficient-ring construction supplies a
central coefficient map

```text
W(k) -> R
```

inducing the identity on k. Its composition with R→A factors through
W_n(k), where p^n is the characteristic of A. Every finite R-module,
hence every certificate module, has finite length over W_n(k): an
R-composition series has factors k, which are simple over W_n(k).
Thus A is a finite W_n(k)-algebra, without any freeness assumption.

For k perfect, W(k) is a discrete valuation ring with uniformizer p.
Put W=W_n(k). Every finite W-module has a decomposition

```text
M = direct-sum_(a=1)^r W/(p^{l_a}),
             1 <= l_a <= n.                           (1)
```

Fix one such decomposition for every module used below. Its W-length is
sum_a l_a.

If the local residue characteristic is zero, R has a coefficient field k,
and A is finite-dimensional over that perfect field. The previously
recorded field reduction already produces a finite-field witness.
Thus it suffices to prove the positive-characteristic coefficient-ring
case. It includes equicharacteristic p by taking n=1.

## 2. All structural identities have finitely many Witt coordinates

Write W_l(k)=W(k)/(p^l), with exactly l Witt coordinates. Its ring
operations are given by universal integer polynomials, and truncation
W_n(k)→W_l(k) discards coordinates.

A W-linear map M→N is specified by the images of the cyclic generators
in (1). If the generator has annihilator p^a, its image must be killed by
p^a. These are finitely many equations in truncated Witt coordinates.
One may lift each matrix entry to W_n(k), for example by appending zero
coordinates. No assertion that this lift is a ring homomorphism is used.
The generator relations make the resulting map independent of the
chosen lift.

Choose cyclic W-generators of A, their multiplication coefficients and
an expression for 1. Its W-bilinear multiplication is specified by
finitely many coordinates. Well-definedness, associativity and the
unit identities are equations on triples or pairs of generators.
An A-action on a fixed W-module is likewise specified by action matrices
satisfying the annihilator, multiplication and unit equations.
A-linearity of maps and equality of composites are finite equations.

All these equations are polynomial equations over F_p after writing the
finitely many Witt coordinates. Their validity over k consequently
persists under any specialization of those coordinates to a field f of
characteristic p. We will use only perfect fields f, eventually finite
fields, so that W_n(f)/(p^l)=W_l(f) and the cyclic module types in (1)
have the same prescribed lengths.

The parameter ring itself need not be perfect. We do not assert that
W_n of that ring is a discrete valuation ring, that its cyclic modules
have the same length theory, or that a family over it is flat. The
argument specifies coordinate identities and verifies their consequences
in the perfect-field fibers.

## 3. Finite Smith witnesses preserve exact sequences

Consider a W-linear map f:M→N, and write the cyclic lengths of N as
b_1,...,b_r. Choose a lift F of its matrix to a matrix over W, with one
column for each cyclic generator of M. Then coker f has the free
presentation

```text
W^{r+number of generators of M} --H_f--> W^r
                                      -> coker f -> 0,

H_f = [ diag(p^{b_1},...,p^{b_r}) | F ].                (2)
```

The domain relations of M require no additional columns: well-definedness
has already been imposed, and the image of f is generated by the chosen
generator images.

The ring W is a principal ideal ring. Choose invertible row and column
matrices U,V which put H_f into Smith form. Include U,V, their inverse
matrices, and the equality

```text
U H_f V = [diag(p^{e_1},...,p^{e_r}) | 0],
                  0 <= e_j <= n,                       (3)
```

in the finite coordinate data. A zero diagonal entry is represented by
p^n; an entry 1 by p^0. Then

```text
coker f = direct-sum_j W/(p^{e_j}),
length_W(coker f) = sum_j e_j.                         (4)
```

For every perfect-field specialization the inverse-matrix identities
and (3) remain valid over W_n(f). Therefore the cokernel lengths in (4)
are unchanged. This device does not require a diagonalization of f by
automorphisms of its possibly nonfree source and target.

For every short exact sequence in the certificate,

```text
0 -> M --u--> N --v--> L -> 0,                         (5)
```

record the identity vu=0 and Smith witnesses for u and v. In every
perfect-field fiber, v is still onto since its cokernel has length zero.
Also

```text
length(im u_f)
  = length(N_f)-length(coker u_f)
  = length(M_f).
```

Thus u_f is injective. The inclusion im u_f⊆ker v_f and equality of
their lengths imply equality. Hence (5) remains exact.

The same method preserves an isolated injection, using its cokernel
length, and an isolated surjection. All split summand and inverse maps
are preserved directly by their polynomial identities.

## 4. Hom spaces can be certified without assuming base change

Fix two finite A-modules M,N, with their chosen cyclic W-decompositions.
Let F_{M,N} be the W-module of arbitrary choices of images in N for the
cyclic generators of M. Thus, if M has r cyclic generators,

```text
F_{M,N}=N^r.
```

There is a W-linear map

```text
D_{M,N}:F_{M,N} -> Z_{M,N}                             (6)
```

to a finite direct sum of copies of N, with the following components:

* the annihilator conditions p^{l_a}x_a=0 for the image of each generator
  of M;
* the equations h(a_j m_a)=a_j h(m_a), for all chosen cyclic generators
  a_j of A and m_a of M.

The latter are linear equations in the unknown images x_a, using fixed
lifts of the known action coefficients. On elements satisfying the
annihilator conditions they are precisely the A-linearity equations.
Therefore

```text
ker D_{M,N}=Hom_A(M,N).                                (7)
```

This description is valid over every perfect-field fiber, by the same
generator argument.

For each Hom space that will be needed, choose cyclic decompositions
of H=ker D_{M,N} and I=im D_{M,N}, and include the maps

```text
0 -> H --h--> F_{M,N} --q--> I -> 0,
I --j--> Z_{M,N},       D_{M,N}=j q,                    (8)
```

where j is injective. Apply the Smith-witness construction to these
exact and injective diagrams. Then (8) remains exact with j injective
in every perfect-field fiber. Equations (6)–(8) give

```text
H_f = Hom_{A_f}(M_f,N_f)                               (9)
```

through the specified inclusion of matrices. In particular there are
no new Hom maps in such a fiber.

Only finitely many Hom spaces need this treatment.

First, apply it to (T,T). Record composition and identity coefficients
of E=End_A(T) in its chosen cyclic W-decomposition, compatibly with the
matrix inclusion in End_W(T). Those identities and (9) give an actual
algebra equality

```text
E_f=End_{A_f}(T_f)                                     (10)
```

in every perfect-field fiber.

Second, fix the projective presentation in the finite certificate,

```text
0 -> K -> Q -> G -> 0.
```

For each of the finitely many modules V for which Ext_A^1(G,V)=0 is
required, apply (8) to Hom_A(K,V). For each cyclic generator of that
Hom module, choose an extending A-map Q→V. Record its A-linearity
equations and its restriction identity. In each fiber these extending
maps still extend a generating set of Hom_{A_f}(K_f,V_f), by (9).
Consequently

```text
Hom_{A_f}(Q_f,V_f) -> Hom_{A_f}(K_f,V_f)
```

is onto. Since the sequence remains exact and Q_f is projective,
Ext^1_{A_f}(G_f,V_f)=0.

Projectivity of Q_f is certified by chosen split inclusion and retraction
maps between Q and a finite direct sum of copies of A. No flatness,
Hom-basechange theorem, or higher Ext test is assumed.

## 5. The finite complete-pair certificate

Choose the certificate of claim 29 for C,T. Use its
semisimple-generator variant: it suffices to choose one special
approximation of

```text
B=A/J(A)
```

rather than separate approximations of each simple. This module is an
additive generator of the semisimple module category.

Include all finite filtration and split-summand witnesses, the projective
presentation of G, the inflation into add T, and the special
approximation of B. Apply Sections 2–4 to all their maps and exact
sequences and to the finitely many required Hom/Ext tests.

Thus every perfect-field fiber will satisfy the certificate once B_f is
known to be the actual semisimple quotient of A_f. We now ensure this
and simultaneously control the count on the injective side.

Let

```text
J=J(A),     E=End_A(T),     N=J(E),     H=E/N.
```

Both B and H are killed by p, because p is nilpotent and central. They
are finite-dimensional semisimple k-algebras, and are separable since
k is perfect.

Record cyclic W-decompositions of J,N and the exact sequences

```text
0 -> J -> A -> B -> 0,
0 -> N -> E -> H -> 0.                                (11)
```

The underlying W-modules of B,H have only length-one summands. Record
their quotient algebra structures, the ideal identities for J,N, and
nilpotence exponents. Record separability elements for the k-algebras
B,H, expressed in their ordinary k-bases.

All the identities in (11), including exactness, persist by the preceding
construction. The separability-element identities are ordinary
polynomial identities over the residue field. Hence, in every
perfect-field fiber, B_f and H_f are separable and therefore semisimple.
The nilpotent ideals J_f,N_f are consequently the actual radicals:

```text
J(A_f)=J_f,
J(End_{A_f}(T_f))=N_f.                                (12)
```

The second identity uses the actual endomorphism identification (10).
Thus B_f is the required semisimple generator, and claim 29 gives a
contravariantly finite resolving category

```text
C_f=add Filt(add G_f)
```

with injective core add T_f. All its modules and approximation witnesses
are finite.

## 6. Descending the coordinates and retaining the defect somewhere

Take the finitely many Witt coordinates used in Sections 2–5, as well
as the ordinary residue-field coordinates of the algebra structures,
separability elements and primitive central idempotents of B,H.
Let F⊆k be the finitely generated field over F_p containing them.
The residual algebras B,H descend to separable F-algebras B_F,H_F with

```text
s(B_F)=s(B)=s(A),     s(H_F)=s(H)=|T|.                 (13)
```

For the count assertion, include the original primitive central
idempotents. Each resulting factor over F becomes a simple algebra
over k. A nonzero proper two-sided ideal over F would remain nonzero
and proper under that faithfully flat field extension. Hence the
descended factor is already simple. The argument applies to both
algebras.

Choose an integral normal F_p-algebra S of finite type, with fraction
field F, containing all the finitely many coordinates and necessary
inverses. Every recorded Witt identity is a finite system of polynomial
identities in those coordinates. Since S embeds into k, identities
valid at the original coordinates are identities in S. They therefore
hold at every field-valued point of Spec S. In particular, all
finite-field-valued fibers satisfy Sections 2–5.

The use of F here is only for the ordinary residue algebras B_F,H_F and
their centers. There is no need to make W_n(F) into a coefficient DVR
or to construct a complete pair over W_n(F); F need not be perfect.

Apply the previously recorded finite-étale-center construction to
B_F,H_F. After further finite localization of S, a connected finite
étale Galois cover S'→S with group Gamma trivializes their centers.
Let X,Y be the corresponding geometric central-factor sets. Their
Gamma-orbit counts are those in (13).

The construction preserves center base change, by the ordinary
constant-rank commutator equations on the k-vector-space algebras B,H.
It follows that, for a finite-field-valued point of Spec S whose
Frobenius image is g∈Gamma,

```text
s(A_f) = number of g-cycles on X,
|T_f|  = number of g-cycles on Y.                       (14)
```

Indeed (12) identifies the actual semisimple quotients, and the simple
factors of a finite étale center over a finite field correspond to its
Frobenius orbits.

The original defect is nonzero, so the Gamma-orbit counts of X,Y differ.
The finite-group cycle lemma supplies an element g with different
cycle counts. The recorded Chebotarev input supplies a
finite-field-valued point with that Frobenius conjugacy class.
Equation (14) then gives a nonzero defect, while Section 5 gives the
finite complete pair.

Finally A_f is a finite module over the finite ring W_n(f), so its
underlying set is finite. The cyclic W-length type of A was fixed in
Section 1 and is unchanged. If A had characteristic exactly p^n, this
type contains a length-n summand, so p^{n-1}A_f is nonzero. Since A_f
is unital, its characteristic is therefore exactly p^n.

This proves the theorem.

## Consequence and limits

Every finite ring is an Artin algebra over a finite commutative ring,
for instance its image of Z, whose residue fields are finite and hence
perfect. Thus finite-ring PIC is a special case of the stated
perfect-residue Artin assertion. The theorem proves the converse
implication by transferring a hypothetical counterexample.

This construction retains the mixed characteristic: it does not tensor
the certificate with the residue field and does not convert a
mixed-characteristic ring into a field. It preserves a finite list of
exact and Hom diagrams through explicit witnesses, then reconstructs
the finite complete pair from claim 29. It does not specialize every
object of the original resolving category.

Imperfect residue fields would require a different coefficient-ring
coordinate argument or another transfer construction. Nothing here
proves that such a reduction is impossible.

## Canonical implications

Claim 30 now also reduces resolving PIC over Artin bases with perfect
residue fields to resolving PIC over finite rings, with characteristic
p^n preserved for a local base of positive residue characteristic.
The stronger field and split-field reductions remain available.
Neither finite-ring counting nor the imperfect-residue case is resolved.
The new theorem retains its constructing-agent provenance and has not
been independently audited or owner-checked.
