# Self-extensions for pairs of reduced hypersurface cones

Date: 2026-11-18T10:40:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. Independent and owner checks are outstanding.

Let k be finite of characteristic two, R = k[x_1,…,x_r]/(x_1²,…,x_r²) with r ≥ 3, and H = Ext_R^*(k,k) = k[t_1,…,t_r]. Let f,g be nonconstant irreducible homogeneous forms over k. Write X_f for a finite representative of the stable cone of f:k → k[deg f], and use analogous notation for g. Let Λ have diagonal entries R,R and off-diagonal any finite separately projective R-R-bimodule F.

Suppose the first vertex module of M is stably a nonempty finite direct sum of shifts of X_f, and the second is stably a nonempty finite direct sum of shifts of X_g. Then Ext_Λ^n(M,M) is nonzero for arbitrarily large n, for every structure map. The degrees, multiplicities and shifts on the two sides are independent. This tests a proper-support family left open by the [generic cyclic restriction](2026-11-18-103404-generic-cyclic-restrictions-in-triangular-algebras.md).

## The lengths after cutting by the two equations

Use the two actions constructed in the linked note. Denote their polynomial rings by A,B, let S = A ⊗ B, let T = F ⊗_R -, and put W(U,V)_n = stable Hom(TU,V[n]) for n ≥ 0. These spaces form a finite module on either polynomial side. Long exact sequences of graded S-modules below are used in high degrees. Truncation errors have finite length and disappear at all primes under consideration.

Set W_1 = W(X_f,k), W_2 = W(X_f,X_g). Applying stable Hom to the triangle for f in the first variable displays W_1, up to degree shifts, as an extension of a kernel and a cokernel of the action of f on W(k,k). Hence some power of f kills W_1, including its bounded initial degrees after increasing the power. Its dimension as an S-module is at most r-1 by finiteness over A. Applying the target triangle next displays W_2 as an extension of a kernel and a cokernel of multiplication by g on W_1. Thus W_2 has dimension at most r-1, and powers of both f and g annihilate it.

At any prime P of its support with dim S/P = r-1, the module (W_1)_P has finite length. Indeed P belongs to the support of W_1 by the exact sequence, and that support has dimension at most r-1. After localization and forgetting grading, the two copies of W_1 in each multiplication map differ only by a grading shift. The kernel and cokernel of the endomorphism g therefore have the same length. In particular

    length_(S_P) (W_2)_P = 2 e_P,       e_P ≥ 1.

For the diagonal self-extensions take T to be the identity and put g=f. Multiplication by f on H is injective in positive degrees, so stable Hom(X_f,k[*]) is a shift of H/(f) in high degrees. Its two H-actions agree by centrality. Multiplication by f on this tail is consequently zero. The second triangle gives two shifted copies of H/(f) as the subquotients of the self-extension tail of X_f. Its leading Hilbert coefficient, in units of n^(r-2)/(r-2)!, is 2 deg f. The corresponding answer for X_g is 2 deg g. This calculation does not require the second triangle to split.

## Degrees of the two projections

Write d=deg f, d'=deg g, and let m,l be the multiplicities at the two vertices. If self-Ext vanished eventually, the vertex comparisons of the linked note would be bijections in high degrees. The sum of the two self-extension coefficients is 2m²d + 2l²d'. The mixed coefficient must be positive, so W_2 has dimension r-1. Its top primes P contract to (f) and (g) by finiteness. With L_P = Frac(S/P), put

    u_P = [L_P : Frac(A/(f))],     v_P = [L_P : Frac(B/(g))].

Both degrees are finite. A homogeneous prime filtration of W_2 gives its leading coefficient on the first side as Σ_P 2 e_P u_P d. In fact S/P has leading coefficient u_P d by its finite generic rank over the hypersurface ring; its occurrences in the filtration are counted by the localized length. Lower-dimensional factors have lower-order growth. The same coefficient on the second side is Σ_P 2 e_P v_P d'. The mixed group for M has ml copies of that leading coefficient because shifts do not affect it.

Put u = Σ e_P u_P, v = Σ e_P v_P. Equating coefficients on each side yields

    u = m/l + d'l/(dm),       v = l/m + dm/(d'l).

Thus uv = 2 + z + 1/z for z = dm²/(d'l²). If a positive rational and its reciprocal have integral sum, the rational equals one, by writing it in lowest terms. Hence uv=4 and the pair (u,v) is (2,2), (1,4), or (4,1).

## A common operator on the hypersurface rings

Let W be the actual mixed group for M and C = S/ann W. In high degrees W is a sum of shifted copies of W_2, with compatible actions. Its top primes are therefore exactly the P above. The ring C is finite on both polynomial sides (it embeds in the endomorphisms of W on either side). Let C' be its reduced union of top components, and set A'=A/(f), B'=B/(g). Both domains inject into C', which is integral over each of them.

We explain why there is a common positive-degree element on the top components coming from both A' and B', even when the hypersurfaces are not normal. Take the integral closure N of C' in its total ring of fractions, a product of the component normalizations. We use the standard normalization facts for affine graded domains over a field: normalization is module-finite, the grading extends, and homogeneous pieces are finite dimensional. In this setting the finiteness follows from finiteness of normalization for algebras of finite type over a field. The extended grading is the grading of the normalization of an affine cone; equivalently the scaling action lifts by functoriality of normalization. Integrality over a positively graded algebra with finite degree zero precludes negative degrees. We view the finite normalizations of A' and B' diagonally inside N; the inclusions are graded and integral.

If (u,v)=(2,2), the sum of the field degrees of the top components on each side is at most two. On a birational side N is the normalization of the base domain. For a purely inseparable quadratic side every square in N belongs to that normalization. On a separable quadratic or split quadratic side the involution in the total fraction algebra preserves N and its grading, and its invariants are the normalization of the base domain. Grading preservation also follows from the homogeneous trace formula c ↦ Tr(c)-c on a homogeneous generic basis. These involutions generate a finite group G since N is a graded affine algebra over a finite field. Take D = (N^G)². This is a positively dimensional graded domain in both normalized base rings, integral below N by the orbit polynomial and squaring. If u=1 there is just one top component, birational on the A' side. Then N is the normalization of A', and we take D to be the normalization of B' in its own field, embedded in N. The case v=1 exchanges A' and B'. These arguments allow inseparability throughout.

We now descend from the normalizations and also remove the lower components. Any lower minimal prime of C contracts on each polynomial side to a prime strictly containing (f) or (g), respectively: powers of f and g kill W in high degrees, and the bounded piece is supported at the irrelevant ideal. Take the product of these nonzero contraction ideals in each hypersurface domain, using the unit ideal for the empty product. In each normalized domain there is a nonzero homogeneous ideal contained in that product in the original domain. Indeed its conductor into the original domain contains a nonzero homogeneous element, obtained by clearing denominators of finite homogeneous module generators. Multiply the conductor ideal by a nonzero homogeneous element of the product.

Each of those ideals in the normalized domains meets D nontrivially by integrality of domains. Take the product of homogeneous elements in their intersections, of positive total degree after multiplying by an element of D if necessary. It is a common nonzero element in A' and B' vanishing on the lower components. Lift it homogeneously to a in A and b in B. The actions on W differ by a nilpotent element of C. After taking a common power of two, they agree on W and their residues in the two hypersurface domains remain nonzero.

Apply the equality to the stable class of the structure map. It gives elements in the kernels of the vertex comparisons in arbitrarily large degrees by taking powers. These elements are nonzero: a polynomial with nonzero residue modulo f acts nontrivially on stable Hom(X_f,k[*]) in arbitrarily high degrees by the description as a shift of H/(f); the same holds on shifts and after any positive power. The argument on the target uses g. This contradicts the required injectivity.

## Canonical implications

The one-equation modules for two integral reduced hypersurfaces are excluded as a pair of vertex modules in every rank r ≥ 3. The length argument uses both vertex modules' cone presentations and their multiplicities. It does not classify arbitrary modules with the same support, nor does it apply as stated to thickenings defined by powers of an equation. The finite-field conjectures remain open. No computational certificate or data output is used.
