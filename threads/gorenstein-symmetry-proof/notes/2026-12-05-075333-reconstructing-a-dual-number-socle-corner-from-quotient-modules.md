# Reconstructing a dual-number socle corner from quotient modules

Date: 2026-12-05T07:53:33+09:00
Agent: Codex
Status: proved/agent

Let A be a split basic finite-dimensional algebra over a field k with two primitive idempotents e,f. Suppose the left regular socle is supported at e, eAe=R=k[z]/(z²), and N=fAe is nonzero. The diagram below describes every such algebra up to isomorphism. Write S=fAf, M=eAf, Q=S/NM, and D=Hom_k(−,k).

Choose finite right modules C,K,E,U,H over a finite-dimensional split local algebra Q. The data consist of two short exact sequences and an epimorphism of right Q-modules

    0 → E → C → H → 0,        0 → U → K → E → 0,        a:C → U.

Require H≠0 and C⊕K faithful over Q. Write p:C→H for the first quotient. Then the reconstruction has an ideal I of square zero, with quotient and coefficient

    B = [ k  C ],       I ≅ DX ⊗ₖ Y,       X = (k,H;p),  Y = (k,U;a).
        [ 0  Q ]

Here a right B-module (k,H;p) has its two components at e,f and action of C given by p. The quotient A→B has a unital algebra section exactly when the sequence with middle term K splits over Q. In particular every split diagram gives an algebra satisfying Gorenstein symmetry.

## Obtaining the data

The [corner calculation](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md) uses the left socle hypothesis to see that S acts faithfully on M and that multiplication pairs M onto H=DN. More precisely, mn=p₀(m)(n)z gives a surjection p₀:M→H, and Nz=0. Take K=ker p₀, U=zM⊂K, C=M/U, E=K/U. The maps p₀ and multiplication by z factor to give p and a. Every element of NM acts on M by a map M/K→U. Indeed nm acts by x↦p₀(x)(n)zm, and these maps span Hom_k(H,U). Faithfulness identifies NM with this entire space. The S-actions on C,K,N,U all factor through Q. If q kills both C and K, any lift in S acts on M by a map H→U, so it coincides with an element of NM and q=0.

The ideal I=ANA has components kz,U,N,NM. This follows from MN=kz and the description of NM. All products of these components inside I vanish. For instance UN=0 because U⊂K, and N U=0 because Nz=0. Its quotient is B. The four components of DX⊗Y are k, U, DH and DH⊗U. Match them with kz,U,N,NM by z and the rank-one maps above. Multiplication from either side by an element c∈C amounts to p(c) on the left factor or a(c) on the right factor, giving the stated bimodule isomorphism.

## Building the ordinary algebra

Form a vector space M with a filtration U⊂K⊂M, inducing the specified identifications M/U=C and K/U=E. Such an M exists by splitting the two sequences as vector spaces. Let z act as the composite M→C→U→M, which squares to zero. Set N=DH with its left Q-action. Let S consist of pairs (q,T) where q∈Q and T is a k-linear endomorphism of M preserving K and U, restricting on K to right multiplication by q and inducing on C right multiplication by q. Every q has such a lift by vector space splitting since the prescribed actions agree on E. Multiplication is (q,T)(q',T')=(qq',T'∘T). Its kernel over Q consists of the maps H→U, has square zero, and C⊕K faithful implies the action of S on M is faithful. The left R- and right S-actions on M commute by Q-linearity of a. N is an S–R-bimodule via Q on the left and R/(z) on the right.

Use R,M,N,S as the four corners and matrix multiplication with the pairings

    mn = p(m mod U)(n) z,
    nm = (0, x ↦ p(x mod U)(n) a(m mod U)).

The pairings respect both outer actions and are balanced over the middle ring. For the two Morita context identities, (mn)m' and m(nm') are both p(m mod U)(n)a(m' mod U), while (nm)n' and n(mn') are both zero. Thus multiplication is associative. Both diagonal corners are local with residue k, and multiplication modulo the off-diagonal entries and the diagonal radicals gives k×k. The idempotents are primitive and inequivalent. A left socle at f would give a nonzero (n,s)∈N⊕S killed by all M, which faithfulness and surjectivity of p exclude. The construction recovers the original S since both lift spaces above Q have identical kernel Hom_k(H,U); its other components and products are the original ones as well.

## The algebra section

A section may be conjugated by a unit of 1+I to fix e,f: if e' lifts e, the unit e'e+(1−e')(1−e) intertwines the two idempotents. A section fixing e,f gives a copy of Q in S and a stable complement M₀ to U in M. The intersection M₀∩K complements U in K over Q.

Conversely choose a Q-complement K' to U in K and extend it to a vector space complement M₀ to U in M with M₀∩K=K'. For each q, right action by any lift to S has a component M₀→U vanishing on K'. Since M₀/K'=H this component is removed by a unique element of NM. The resulting lifts are exactly those preserving M₀, so form a unital copy of Q. Together with ke and M₀ they give the required section. The [descent theorem for exterior square-zero extensions](2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md) sends any failure in a split extension to B in the same orientation. Its two triangular blocks k and Q are local, and the [component theorem](../CLAIMS.md#10-gsc-reduces-to-the-strongly-connected-blocks-of-the-quiver) gives symmetry for B. This proves the assertion, including U=0, injective U, or projective E.
