# Cubic Hochschild classes at a square-zero corner

Date: 2026-12-03T00:28:50+09:00
Agent: /root (general ranks and all-characteristic cubic obstruction), /root/dg (independent characteristic-different-from-two obstruction and the square-centralizer simplification)
Status: proved/agent, without independent audit or owner check.

Let A be split basic with two simples, finite dimensional of finite global dimension. Suppose O=eAe=k⊕X, X²=0, dim X=n≥1. With f=1−e, N=fAe and M=eAf, let v and w be the dimensions of the kernels of their right and left O-projective covers. These kernels are semisimple. Set t=dim Tor₁ᴼ(N,M) and D=A//e, the derived quotient. Then

    det C(A) = (n+1)(t−n+1) − vw,           t ≤ n².                  (1)

If n=2 and t=4, the determinant cannot be −1, over any field.

## Dimensions up to degree three

Put P=N/NX, B=M/XM, and write V⊂P⊗X and W⊂X⊗B for the two projective-cover kernels with dimensions v,w. Denote dim P=p, dim B=q. The projective presentations give

    Tor₁ᴼ(N,M) = (V⊗B) ∩ (P⊗W) in P⊗X⊗B,
    Tor₂ᴼ(N,M) = V⊗W.

The balanced tensor N⊗_O M has a top layer of dimension pq and a second layer of dimension l=dim(P⊗X⊗B)/(V⊗B+P⊗W); both-radical products vanish in the tensor product. Thus t=vq+pw−npq+l. By the [diagonal kernel identity](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md), dim fAf=1+pq+l−n. The two crossing dimensions are (n+1)p−v and (n+1)q−w, which gives (1)'s determinant equality. The homology dimensions of D in degrees 0,1,2,3 are 1,n,t,vw. Localization identifies HHᵢ(D) with HHᵢ₋₁(O) for i≥2.

For comparison let T be the free tensor algebra on an n-dimensional space Y in homological degree one, with zero differential. Then dim HHᵢ(T)=dim HHᵢ₋₁(O) for i=2,3. Indeed the two-term bimodule resolution of T computes HHᵢ(T) from cyclic words: its two contributions are the cokernel of 1−(−1)ⁱ⁻¹ cyc on words of length i and the kernel of 1−(−1)ⁱ⁻² cyc on words of length i−1. Here cyc rotates the first letter to the last position. The normalized complex for O has two summands in degree i−1, the radical-first and scalar-first chains, with the only differential the same signed cyclic difference between the latter and the former one degree below. Identifying Y and X as vector spaces proves the dimension equalities.

Write L:Y⊗Y→H₂(D) for multiplication, where Y=H₁(D). The degree-two Hochschild group of D has dimension n+t−b, where b is the rank of the graded commutators of two degree-one elements. This follows using strictly unital minimal homology coordinates: there are unsuspended H₂ and one-bar suspended H₁ terms, and only the former receives these commutators as boundaries. In the free comparison let b₀ be the corresponding rank. The subspace spanned by ab+ba in the free quadratics surjects onto its image in D, hence b≤b₀. The dimension equality gives t=n²−b₀+b≤n² as claimed. In particular every negative example at fixed n has vw≤n³+2, independently of the numbers of free summands in N,M.

## Excluding n=2, t=4

Suppose the determinant is −1. Equation (1) gives dim H₃(D)=10. Thus in comparison with T the dimensions in degrees zero through two agree, the bracket rank b=b₀ agrees, and there are two extra dimensions in degree three. Put Z=ker L⊂Y⊗Y and k₀=dim Z. In free cubic words let j=dim[Y,Z], with the ordinary commutator (quadratics have even degree). Put S=ker(1−swap) on Y⊗Y, and s=dim(Z∩S).

In the normalized strictly unital minimal Hochschild complex, in total degree three the length-zero contribution on homology is H₃/[Y,H₂]. The other contribution is the kernel of the length-one differential on (Y⊗Y)⊕H₂, of rank b, modulo the boundary of 1[a|b]. This boundary projects onto the antisymmetric difference of the two one-bar tensors and onto the product ab in the suspended H₂, up to uniform changes of signs. This can also be obtained directly from the graded Hochschild differential b on the unsuspended tensor factors with alternating face signs: the two cyclic end terms on degree-one inputs have opposite signs. Its kernel on Y⊗Y is Z∩S. No higher multiplication contributes in these degrees: the only length-two source of total degree four has a strict unit as first factor. In particular the one-bar contribution exceeds its free counterpart by s.

In the free algebra [Y,Y²] has dimension 4, since quotienting cubic words by rotations gives four binary necklaces. The portion of [Y,H₂(D)] formed using products of generators therefore has dimension at most 4−j. The extra quadratic generators span a complement of dimension k₀ and contribute at most 2k₀ more commutators. We obtain

    dim HH₃(D) − dim HH₃(T) ≥ 2+j+s−2k₀.                             (2)

The left side is zero by localization. If k₀=0 this is impossible. Off characteristic two the space S is spanned by the graded quadratic commutators, so b=b₀ implies Z∩S=0, hence k₀≤1. When k₀=1, a nonzero quadratic relation cannot commute with both free generators, so j≥1. This again contradicts (2).

In characteristic two write a,b for a basis of Y. Preservation of bracket rank says ab+ba is outside Z. Some u∈Y has u² outside Z, since (a+b)²−a²−b²=ab+ba. The kernel of ad(u) on free quadratics is the line spanned by u²: complete u to a basis and compare the coefficients of the cubic words with the other letter. Hence ad(u) is injective on Z and j≥k₀. Moreover S has codimension one, so s≥k₀−1. The right hand side of (2) is at least one for every k₀≥1. This proves the exclusion in characteristic two as well.
