# When does the first doubling give coordinates in higher rank?

Date: 2026-12-16T16:34:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Take the first map R of the commutator on the open of minimal invertible gates modulo state bases. Allow the value r at infinity to vary. The covector is always relative to r. Let h>0 be the root dimension, n the state dimension, and write

    n = k h+s,      0 ≤ s < h,      e=s(h−s).

**Theorem over every field.** The source of R and the space of doubled gates have the same dimension h²+4hn.

* If s=0, R is birational. Its inverse separates the even and odd parts of a matrix of polynomial columns.
* For k≥1 the generic image is dense in the locus where the tautological subbundle of the graph has degrees −2k and −2k−2 with multiplicities h−s and s. Its codimension in the full target is e. The generic fibre is smooth at its general point, of dimension e. The derivative at a general point of the zero section has **twice** this corank.
* For k=0<s, the generic image has codimension 2e. Both the input and output bundles have the indicated doubled degrees, with the opposite sign for the output. The general fibre is rational of dimension 2e.

Here and below descriptions by a locus specify the closure of the image through a dense open, allowing further open invertibility conditions such as invertibility and minimality of the other double. Such conditions hold at direct sums of delays.

## 1. A count on the projective line

Use [the subbundle description, especially (1) and (7)](2026-12-16-163321-the-odd-part-of-doubling-is-the-poisson-tensor-on-a-space-of-monopoles.md). The source of ordinary maps is irreducible since the minimal invertible matrices are open in an affine space and state bases act freely. A general map has

    S = 𝒪(−k)^{h−s} ⊕ 𝒪(−k−1)^s,        Q ≅ S*.

Indeed both balanced conditions are open by vanishing of H¹ of the respective endomorphism bundles, and direct sums of lengths k and k+1 have both. The cotangent variables form a vector bundle of rank 2hn. For R the subbundle is the pullback of S, so its splitting degrees double wherever R is minimal.

For any proposed splitting S' in degree −2n, subbundle matrices form an open in Hom(S',C) of dimension 2h(2n+h). Two give the same graph precisely up to Aut S'. For the doubled degrees that group has dimension h²+e by counting polynomial homomorphisms. The image stratum has the claimed codimension e in all doubled gates. Infinitesimally a variation of such a matrix inducing zero graph variation factors through an endomorphism of its source, by the defining exact sequence. This calculation also works over nonclosed fields by passing to a geometric point.

If s=0 the columns of the output are all of degree 2k. The ambiguity in choosing them is just a constant change of basis. They decompose as

    j(v)−u J(v),       v=u²,       deg j ≤ k,    deg J < k.

On the dense open where j is a subbundle with Q balanced and gives an invertible gate, the equation K j=p J has a unique solution. Indeed restriction Hom(C,Q)(−1)→Hom(S,Q)(−1) on sections has kernel and cokernel Hⁱ(End Q(−1)), both zero. This recovers the covector. These operations are rational, for instance by choosing a basis over the function field for sections of S'(2k). The argument includes k=0.

## 2. Recovering half of the lost rank away from zero

Suppose k≥1 and 0<s<h. Put a=h−s. We give a point at which the differential has kernel dimension e instead of the 2e of the zero section, which is given by [the Poisson tensor](2026-12-16-163321-the-odd-part-of-doubling-is-the-poisson-tensor-on-a-space-of-monopoles.md#3-the-poisson-tensor-over-any-field). In a neighbourhood where S is balanced the subbundle matrices and compatible lifts (j,J,K) may be used for differential calculations modulo Aut S. For instance S has no first order deformations since H¹(End S)=0.

Use independent low blocks of size a and high blocks of size s. In each block write the input above the output and suppress identity matrices. Take

                     j              p              J                K
    low, degree k    (vᵏ,1)ᵗ        (1,−vᵏ)        (v^{k−1},0)ᵗ     (0,v^{k−1})
    high, k+1        (v^{k+1},1)ᵗ   (1,−v^{k+1})   (0,1)ᵗ           (−1,0).

These satisfy p J=K j. The doubled columns have no common zero in each block. In particular in the high block the entries are u^{2k+2},1−u. Neither an exceptional characteristic nor invertibility of the other double at this particular point is needed for the generic rank calculation.

For an infinitesimal variation fixing the doubled map, the variation of j−uJ is precomposition by an endomorphism of the doubled split bundle. Its even part is absorbed by Aut S. Its odd part can only be u A from the high columns to the low columns, with A a constant a by s matrix. Thus the remaining variations are zero on low columns, and on high columns equal

    δj_high = −v J_low A,         δJ_high = −j_low A.

Follow the low quotient rows L=p_low. They can be continued in any first-order variation since Q is balanced. The equation δL j=−L δj is solved by zero low entries and high entries (0,vᵏ A). Any other solution adds a constant combination of the low quotient rows. Such additions change the next equation by a combination of existing K rows and have no effect on solvability. Differentiating K_low j=L J now requires

    δK_low j_high = vᵏ A

with polynomials of degree ≤k−1 in δK_low. The term K_low δj_high is zero, as is L δJ_high. Since combinations of v^{k+1} and 1 with those degree bounds miss vᵏ, necessarily A=0.

What remains is exactly the freedom to vary K with K j fixed, namely H⁰(End Q(−1)) of dimension e. Thus the rank reaches the dimension of the doubled subbundle stratum, proving density and generic separability there. For clarity, the rank bound comes from the parametrization by all doubled columns modulo their automorphisms. The injective rank calculation on a dense open gives generic smoothness onto the smooth part of the image, also after extension to an algebraic closure. This proves the second assertion.

## 3. Fewer states than inputs

Suppose 0<n=s<h. Generically c is onto and b injective. The strictly proper part of R is

    (b(v−d)⁻¹c−u bP(v−d)⁻¹c)(1−u m(v−d)⁻¹c)⁻¹,           v=u².

It annihilates the constant (h−s)-plane ker c and has image in the constant s-plane im b. Thus it factors through a matrix from E/ker c to im b. Choose bases there and write c=c₀ π and b=ι b₀ using the quotient and inclusion. The smaller formula uses m₀=π m and the same P. Since b₀ is an isomorphism one always solves the smaller moment for Z₀. The strictly proper part does not involve the smaller r, which can be fixed to zero on a nonempty open where W is invertible. This follows also by using graph translations at infinity.

Consequently the smaller problem is exactly the balanced case of §1 with s states and s inputs. Generically the smaller matrix has full rank over the function field, so both constant planes are recovered. Returning to the original problem the only freedoms are lifting m₀ through π and extending Z from im b to E using Z b=[d,P]+c m. They give two affine spaces of dimension e. Invertibility is open and holds on a nonempty open by using direct sums of delays. The smaller subbundle and quotient are generically balanced of degrees −2 and 2 respectively, by the birational case. Adding the two constant summands gives the claimed splittings. Counting the two planes, the value at infinity and the smaller based map gives dimension 2e+h²+4s²=h²+4hn−2e.

The geometric defect off the zero section is thus sensitive both to the remainder of n modulo h and to whether there is at least one full block of h states.
