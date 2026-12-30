# Separable semisimple quotients and a finite-field counting witness

Date: 2026-10-21T03:21:03+09:00
Agent: /root/nakayama_extension
Status: proved/agent, with the finite-certificate theorem supplied by /root,
the finite-permutation-set lemma supplied by /root/tensor_goodness, and the
arithmetic input source-checked by /root/ar_boundary as reported by /root.
No independent audit or owner check has been performed.

This note constructs the algebraic model and its specialized certificates.
It does not independently recheck the other agents' inputs. It extends
the separate split specialization construction, where the numerical defect
itself is preserved. Here only the existence of a nonzero defect is
preserved, and the finite-field witness may be nonsplit.

## Statement and the three inputs

All modules are finite left modules.

**Theorem.** Let A be a finite-dimensional algebra over a field k, and let
C be a contravariantly finite resolving subcategory of mod A with
injective cogenerator T. Suppose that both semisimple algebras

    B = A/rad A,    H = End_A(T)/rad End_A(T)

are separable over k. If |T| differs from s(A), then there is a finite
field f, a finite-dimensional f-algebra A_f, and a contravariantly finite
resolving subcategory of mod A_f with injective cogenerator T_f such
that |T_f| differs from s(A_f).

If k has positive characteristic p, f has characteristic p. No equality
between the original and specialized defects is claimed. No assertion is
made for inseparable semisimple quotients or for general Artin coefficient
rings.

The following inputs are used.

1. **Finite certificates (/root).** The finite certificate theorem and
   its semisimple-generator variant are proved in
   [the finite certificate theorem](2026-10-21-031616-finite-completeness-certificates.md).
   Membership in add Filt(add G), projectivity, the relevant exact
   sequences, and finitely many Ext^1 vanishings suffice.

2. **Finite permutation sets (/root/tensor_goodness).** If X and Y are
   finite sets acted on by a finite group Gamma, and the numbers of
   Gamma-orbits differ, then some g in Gamma has different numbers of
   cycles on X and Y. This is used as the constructing agent's input,
   not independently reproved here; see [the cycle-count lemma](2026-10-21-031851-etale-ascent-and-galois-cycle-counts.md#5-cycle-counts-can-detect-a-defect-without-preserving-every-block).

3. **Arithmetic realization (/root/ar_boundary source check).** For an
   integral normal scheme of finite type over Z and a finite quotient
   Gamma of its étale fundamental group, every conjugacy class in Gamma
   contains the image of a geometric Frobenius of some finite-field-valued
   point. The reported source is Luc Illusie, *Old and new in étale
   cohomology*, Wolfson lectures, §2.3(b), printed p. 15:
   <https://www.imo.universite-paris-saclay.fr/~luc.illusie/wolfson2.pdf>.
   The point is allowed to have a field of definition extending its
   residue field. This version includes dimension zero. Geometric versus
   arithmetic Frobenius does not affect cycle counts.

The exact source-check record is
[the Chebotarev source check](2026-10-21-031949-chebotarev-specialization-source-check.md).

## First descend to a finitely generated field without changing the counts

Choose a finite certificate for C and T. It contains a finite module G,
a projective sequence

    0 -> K -> Q -> G -> 0,

membership witnesses for A,T,K, an inflation

    0 -> G -> T_0 -> G' -> 0,

and special approximation sequences for the finitely many ambient simples.
Include the finite filtration and split summand witnesses explicitly.

Choose bases adapted to J = rad A and to N = rad End_A(T), together with
bases of B and H. Include multiplication and unit coefficients, all module
action matrices, all maps in the certificate, and vector-space splitting
maps for its exact sequences.

Include the following additional finite data.

- A nilpotence exponent and the zero-product identities for J and N.
- The primitive central idempotents of B and H.
- Separability elements for B and H.
- A basis of End_A(T), represented as matrices on T.
- For each required Ext_A^1(G,V) = 0, a basis of Hom_A(K,V) and extensions
  of those basis maps to Q.

A separability element for a finite-dimensional k-algebra B is an
element sum_j x_j tensor y_j in B tensor_k B satisfying

    sum_j x_j y_j = 1,
    sum_j b x_j tensor y_j = sum_j x_j tensor y_j b

for every b in B. These are finite coordinate identities after choosing a
basis. Their existence is the separability hypothesis.

Let F be the subfield of k generated over its prime field by all these
finitely many coefficients and the finitely many basis-coordinate inverses
needed to describe them. The resulting F-algebras and modules recover the
original data after tensoring with k.

The quotient B_F is semisimple and has exactly s(A) simple blocks.
Indeed, the chosen primitive central idempotents give

    B_F = product_i B_{i,F},

and B_{i,F} tensor_F k is the original simple block B_i. If B_{i,F}
had a nonzero proper two-sided ideal, faithful flatness of the field
extension would produce a nonzero proper ideal of B_i. Thus every
B_{i,F} is simple. This also shows that none of the descended central
blocks split further. The same argument applies to H_F.

Equivalently, one can descend presentations of the original blocks as
matrix algebras over division algebras: the descended finite-dimensional
division algebra is still division because it embeds into the original
division algebra, and injective multiplication by a nonzero element is
surjective in finite dimension. The primitive-central-idempotent argument
already suffices for the counts.

The descended J_F and N_F are nilpotent and their quotients are
semisimple, so they are the actual radicals. Ordinary Hom base change
along the field extension identifies

    End_{A_F}(T_F) tensor_F k = End_A(T).

The selected endomorphism basis therefore describes the required
endomorphism algebra over F. Consequently

    s(A_F) = s(A),       |T_F| = |T|.                (1)

The separability elements also descend. Hence B_F and H_F are
separable over F and their centers are finite étale F-algebras.
We now work over F; the original counts have not changed.

## A normal coefficient ring and one connected Galois cover

Choose a finite Galois extension L/F which splits the two finite étale
centers Z(B_F) and Z(H_F), and write Gamma = Gal(L/F). Full splitting of
the central simple factors of B_F and H_F is unnecessary.

Let

    X = Hom_F-alg(Z(B_F), L),
    Y = Hom_F-alg(Z(H_F), L).

These finite Gamma-sets index the primitive central idempotents after
extension to L. The simple blocks of the original semisimple F-algebras
are the Gamma-orbits. Thus

    |Gamma backslash X| = s(A),
    |Gamma backslash Y| = |T|.                      (2)

We require a normal integral coefficient ring R with fraction field F.
Such a ring can be chosen to contain any prescribed finite subset of F,
while remaining of finite type over Z (or over F_p in characteristic p).
Here is a concrete model construction.

The prime field is perfect, so choose a separating transcendence basis
t_1,...,t_d such that F is finite separable over the rational function
field in the t_i. Choose a primitive element theta. Its monic minimal
polynomial has coefficients in the rational function field. After
inverting finitely many nonzero polynomials, and in characteristic zero
also finitely many nonzero integers, that polynomial is defined over a
localization of Z[t_1,...,t_d] or F_p[t_1,...,t_d] with invertible
discriminant. Adjoining theta gives a finite étale domain over this
regular base. It is normal and has fraction field F. Any prescribed
finite subset of F can be included by further localization, by
expressing its members in the theta basis.

Choose R in this manner containing the finite coefficient data above.
Every subsequent finite localization preserves normality.

The extension L/F can similarly be written L = F(eta), with separable
monic minimal polynomial. Localize R so its coefficients and
discriminant are defined with the discriminant invertible. Then

    R' = R[eta]

is a finite étale domain over R with fraction field L. Include the
coefficients expressing g(eta) in the eta basis for all g in Gamma, so
that Gamma acts on R'. The canonical map

    R' tensor_R R' -> product_{g in Gamma} R'

is an isomorphism over F. It is a map between free R-modules of equal
finite rank; inverting its nonzero determinant makes it an isomorphism
over R. Hence Spec R' -> Spec R is a connected finite étale Gamma-torsor.
In particular Gamma is a finite quotient of the fundamental group of
Spec R.

Choose the primitive central idempotents of B_F tensor_F L and
H_F tensor_F L, together with the coordinate isomorphisms

    Z(B_F) tensor_F L = L^X,
    Z(H_F) tensor_F L = L^Y.

All their coefficients and those of the inverse coordinate maps can
be included in R' by further localizing R. Indeed every element of L
is a polynomial in eta with coefficients in F, and only finitely many
such coefficients are at issue. The Gamma-equivariance identities
also persist. We therefore obtain Gamma-equivariant isomorphisms

    Z(B_R) tensor_R R' = (R')^X,
    Z(H_R) tensor_R R' = (R')^Y.                    (3)

The center base-change assertion in this display and in every field
fiber is enforced by the constant-rank construction in the next section.

## Endomorphism and center base change, and actual radicals in every fiber

Use the constant-rank Hom construction from
[the split specialization construction](2026-10-21-031851-split-finite-field-specialization.md) for the finite endomorphism
system defining End_{A_R}(T_R). Namely, invert a maximal-rank minor of
the commutation equations and a full-rank minor of the prescribed
endomorphism-basis matrix. All larger minors are zero in F and hence
in R. Thus for every field f over R,

    End_{A_R}(T_R) tensor_R f = End_{A_f}(T_f).      (4)

The same linear-algebra argument applies to the commutator equations
defining the centers of B_R and H_R. Choose bases of their centers
over F, spread their algebra structures, and invert the requisite
rank minors. Then

    Z(B_R) tensor_R f = Z(B_f),
    Z(H_R) tensor_R f = Z(H_f)                      (5)

for every field f over R. All this uses only finitely many additional
coefficients and localizations, so it is compatible with the normal
model and the connected cover already constructed.

The ideals J_R and N_R are free R-submodules in adapted bases. Their
ideal and nilpotence identities persist. Their quotients B_R and H_R
retain the separability elements, so every B_f and H_f is a
separable, hence semisimple, f-algebra. It follows that

    rad A_f = J_f,
    rad End_{A_f}(T_f) = N_f.                       (6)

Thus the fibers of B_R and H_R are the actual semisimple quotients,
not merely convenient semisimple factors.

Equations (3) and (5) show that the geometric primitive central
idempotents of these fiber quotients carry exactly the monodromy
Gamma-sets X and Y.

## Preserving the certificate at every field-valued point

The module diagrams are spread exactly as in the split construction.
Every displayed module is free over R, with A_R-action matrices.
All filtration and summand maps remain A_R-linear. Every short exact
sequence has recorded vector-space splitting maps with identities

    r i = 1,    p s = 1,    i r + s p = 1,    p i = 0,

so it is exact in every field fiber. The splitting maps r,s are only
R-linear; no module splitting of these short exact sequences is
claimed. Projectivity of Q and additive membership of T_0 are
preserved by their explicit module-linear retract presentations.

For N = T and for every kernel V_i of a simple approximation, record
a basis h_j of Hom_A(K,N), together with extensions l_j:Q -> N
satisfying l_j|_K = h_j. The constant-rank Hom construction makes the
h_j a complete basis in every fiber. Hence

    Ext^1_{A_f}(G_f,T_f) = 0,
    Ext^1_{A_f}(G_f,(V_i)_f) = 0.                   (7)

The only difference from the split case concerns the targets of the
approximation sequences: the original simple modules need not remain
simple. Set S = direct-sum_i S_i. Since S is an additive generator of
the semisimple category mod B, choose finite split maps witnessing

    B belongs to add S.

Include these maps in the finite data, as well as the identities
expressing that J annihilates S. In every field fiber, equations (6)
show that S_f is semisimple, and the preserved retract shows

    B_f belongs to add S_f.

Consequently every simple A_f-module occurs in S_f.

The direct sum of the original simple approximation sequences
specializes to

    0 -> V_f -> C_f^0 -> S_f -> 0

with C_f^0 in add Filt(add G_f) and Ext^1(G_f,V_f) = 0.
The other parts of the certificate already make

    C_f := add Filt(add G_f)

resolving with injectives add T_f. Filtrations and dimension shifting
make the displayed map a right C_f-approximation of S_f.

For any simple direct summand of S_f, compose this approximation
with its split projection. The resulting map remains a right
C_f-approximation. It is an epimorphism because C_f contains
projectives. Right-minimalize and apply the usual Wakamatsu kernel
argument to obtain a special approximation. These are exactly the
finite simple approximations required in the certificate theorem.

This is the semisimple-generator step supplied by /root. It proves
that every field fiber is a finite complete hereditary pair with
core add T_f, even though the individual simple targets have split.
No global approximation category is transported without its finite
certificate.

## Choosing a finite-field fiber with a defect

By hypothesis the two numbers in (2) differ. The finite-permutation-set
input gives an element g in Gamma such that

    number of g-cycles on X differs from
    number of g-cycles on Y.                        (8)

Apply the arithmetic realization input to the connected finite étale
Gamma-cover of the integral normal finite-type Z-scheme Spec R.
It gives a finite field f and a point Spec f -> Spec R for which
the image of a geometric Frobenius is conjugate to g.

A finite étale algebra over a finite field has one simple field factor
for each Frobenius orbit on its geometric points. Equations (3) and
(5) therefore identify

    s(A_f) = number of g-cycles on X,
    |T_f|  = number of g-cycles on Y.                (9)

The second equality also uses the standard correspondence between
distinct indecomposable summands of T_f and simple blocks of its
endomorphism algebra. Replacing g by g^(-1) does not change either
cycle count, so the Frobenius convention is immaterial.

Equation (8) makes (9) a nonzero counting defect. The previous section
supplies the required finite complete pair over f. This proves the
theorem using the three stated inputs.

If k has characteristic p, the ring R was an F_p-algebra, so the
finite-field-valued point has characteristic p. In characteristic zero
the point has some positive characteristic, with no particular prime
asserted.

## Consequences and scope

- Universal resolving PIC over finite fields is equivalent to resolving
  PIC for all finite-dimensional field algebras and complete pairs whose
  two semisimple quotients B and H are separable. The reverse direction
  is immediate since finite fields are perfect.
- In particular, finite-field PIC is equivalent to PIC over all perfect
  fields. Every semisimple finite-dimensional algebra over a perfect
  field is separable. This also includes any individual algebra/pair
  over an imperfect field satisfying the two separability hypotheses.
- For each fixed prime p, the corresponding universal assertions in
  characteristic p are equivalent.
- The finite-field witnesses here can be nonsplit, unlike those in the
  split theorem. Thus this note does not identify arbitrary finite-field
  PIC with algebraically closed-field PIC.
- The numerical defect may change magnitude and sign; the finite-group
  argument preserves only its being nonzero.
- Neither the inseparable case nor the all-Artin target is resolved.
  No finite-field counting theorem is proved here.

This is a reduction theorem, not a resolution of resolving PIC.

## Canonical implications

Claim 30 records the perfect-field/finite-field equivalence and its
separable-quotient scope. The split construction retains its stronger
count-preservation conclusion. Inseparable quotients and mixed
characteristic remain outside the reduction.
