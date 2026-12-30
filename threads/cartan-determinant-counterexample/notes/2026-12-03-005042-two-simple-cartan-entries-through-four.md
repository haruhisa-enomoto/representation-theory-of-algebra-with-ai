# Two simples and a diagonal Cartan entry at most four

Date: 2026-12-03T00:50:42+09:00
Agent: /root (cubic inequality and sign), /root/dg (monomial resolutions, Hochschild and Tor dimensions, independent cubic sign argument), /root/wild (Frobenius case)
Status: proved/agent, without independent audit or owner check.

Let A be a split basic finite-dimensional algebra of finite global dimension over any field, with two simples. If either diagonal Cartan entry is at most four, det C(A)=1. Equivalently, every negative split two-simple example would have both diagonal entries at least five. The implication holds at arbitrary global dimension. Over an algebraically closed field the split basic assumption amounts to taking a basic Morita representative.

Here a diagonal entry is the dimension of the corresponding primitive corner. The [uniserial theorem](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md) and the [square-zero theorem](2026-12-03-003133-square-zero-corners-of-dimension-at-most-four.md) cover every split local algebra of dimension at most three, and the uniserial and square-zero cases in dimension four. The remaining dimension-four algebras have layers (1,2,1). A nonsingular multiplication form on the first layer gives the [four-dimensional Frobenius case](2026-12-03-004554-traces-of-regular-modules-at-a-four-dimensional-frobenius-corner.md). For a rank-one form the proportional-factor case violates the truncated-polynomial trace bound, as shown in the same note. It remains to treat

    O=eAe=k⟨x,y⟩/(x²,y²,yx),     z=xy.

We give the details for this corner. Scalar extension to the algebraic closure preserves finite global dimension, splitness and the composition matrix. Write N=fAe, M=eAf, f=1−e. Since [O,O]=kz and HH₀(O) has dimension three, the [semisimple-quotient kernel formula](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md) gives dim K=2 for K=ker(N⊗_O M→fAf), and dim fAf=dim(N⊗_O M)−1.

## Ordinary Tor and the determinant

Let ΩN=(xO)^a⊕k^b, ΩM=(Oy)^c⊕k^d for minimal covers on the right and left. These are all possibilities: the radical of a right free module is acted on only by the square-zero operator y, and that of a left free module only by x. Set t=dim Tor₁ᴼ(N,M), g=ad+bc and B=bd. Left multiplication by x makes O and Oy free over k[x]/(x²). Restrict the minimal cover sequence of M to this subalgebra. Its free middle and the displayed syzygy imply that M has d size-one blocks under x: over the dual numbers the projective-cover kernel of a simple is simple, and a nonminimal free cover adds only free summands to the kernel. Hence dim(M/xM)=(dim M+d)/2. The right module xO≅O/xO has projective resolution with differential left multiplication by x in every positive degree, so xO⊗_O M=M/xM and dim Tor₁ᴼ(xO,M)=d.

If the two projective covers have ranks p,q then dim N=4p−2a−b, dim M=4q−2c−d. Tensoring the right cover with M gives dim(N⊗_O M)=p dim M−a(dim M+d)/2−bq+t. Also dim Tor₁ᴼ(k,M)=c+d by minimality, so dim Tor₂ᴼ(N,M)=ad+b(c+d)=g+B. The determinant is therefore

    det C(A)=4(t−1)−2g−B.                                              (1)

For the derived quotient D=A//e its homology in degrees 0,1,2,3 has dimensions 1,2,t,g+B respectively.

## The two Hochschild dimensions

The quadratic monomial bimodule resolution of O in degree i uses O⊗Wᵢ⊗O where Wᵢ has basis yʲxⁱ⁻ʲ, 0≤j≤i. These are the words all of whose adjacent pairs are forbidden. For a direct exactness check, fix a whole word and cut it into a nonzero left path, an i-letter middle word, and a nonzero right path (outer empty paths allowed). The bimodule differential moves the two end letters of the middle word outward with the alternating signs, whenever still allowed. If the word has forbidden junctions, an admissible cut exists only when they form a single uninterrupted run. In that case all interior junctions of the middle are forbidden and all forbidden junctions must lie inside it or on its two boundaries. There are four cuts, obtained by taking the two sides of each end junction independently, in the usual three-term exact square (1,2,1). This also holds for a single forbidden junction, with middle lengths 0,1,2. If there are no forbidden junctions, the augmented complex consists of cuts between successive letters and the edges between successive cuts, the augmented chain complex of an interval. Other words have zero terms. This proves exactness word by word.

After the Hochschild trace, the differential on c|l₁…lᵢ is c l₁|l₂…lᵢ+(−1)ⁱ lᵢ c|l₁…lᵢ₋₁. The chain dimensions through degree three are 4,8,12,16. The image in degree zero is kz. The image in degree one has basis y|x+x|y, z|x, z|y, together with x|x and y|y if 2≠0 in k. The image in degree two has basis y|xx−x|yx, y|yx−x|yy, z|xx, z|yx, z|yy. Thus both HH₁(O) and HH₂(O) have dimension 2 off characteristic two and 4 in characteristic two. Localization gives these as dim HH₂(D) and dim HH₃(D), respectively.

## The cubic restrictions

Set Y=H₁(D), Z=ker(Y⊗Y→H₂(D)), let S⊂Y⊗Y be swap-invariant tensors and put s=dim(Z∩S). Write P=N/NJ, U=M/JM. Cyclic trace K→J/J² is onto by the diagonal commutator argument in the [Frobenius note](2026-12-03-004554-traces-of-regular-modules-at-a-four-dimensional-frobenius-corner.md), which uses only [O,O]⊂J²; hence it is an isomorphism. Reverse multiplication on the two outer tops gives coefficient matrices μ₁,μ₂:P→U* for x,y modulo J². For a trace-dual basis of Y write hᵢ:U*→P for its top tensors, so tr(hᵢμₐ)=δᵢₐ. In the normalized derived quotient model a product of two degree-one classes projects in P⊗(J/J²)⊗U to hᵢμₐhⱼ in coordinate a. Any boundary projects to zero: outer bar products land in module radicals and an inner bar product lands in J². Hence every z'=Σzᵢⱼ yᵢ⊗yⱼ∈Z satisfies Σzᵢⱼhᵢμₐhⱼ=0 for each a. As for a square-zero corner, a square relation on h would force (hμₐ)²=0 and both linear traces zero, so Z contains no nonzero square.

Write b₁ for the rank of the graded bracket of Y with itself. In total degree two the normalized strictly unital minimal Hochschild complex gives dim HH₂(D)=2+t−b₁. Off characteristic two this yields b₁=t≤3 and s=3−t because the quadratic graded commutators span S before projection. In characteristic two it gives b₁=t−2≤1. Moreover every symmetric relation has zero diagonal coefficients: multiply its matrix equation by μₐ and take the ordinary trace. Symmetric cross terms cancel in pairs and tr((hᵢμₐ)²)=tr(hᵢμₐ)² in characteristic two. This gives zₐₐ=0. Thus every symmetric relation lies in the one-dimensional alternating subspace of S, and s=1−b₁=3−t in this characteristic too. In particular t≤3.

The space of cyclic tensors in Y⊗Z is zero. Indeed for dim Y=2 the difference of a cyclic cubic and its transposition is alternating, hence zero, including in characteristic two by examination of repeated letters. All such tensors are fully symmetric. A nonzero such tensor would have one or two independent contractions in Z∩S, forcing a square there: in rank one this is immediate, and in rank two their projective line meets the conic of binary squares. Therefore the free cubic commutator map Y⊗Z→Y^⊗³, given by subtracting a cyclic rotation, is injective. Inside free cubic words [Y,Y²] has dimension four. If the rank of quadratic multiplication is r, the portion of [Y,H₂(D)] from products has dimension at most 4−2(4−r), and the t−r primitive quadratic generators add at most 2(t−r). Write b₂ for the resulting bracket rank. Thus b₂≤2t−4.

Finally the [degree-three normalized Hochschild calculation](2026-12-03-002850-cubic-hochschild-classes-at-a-square-zero-corner.md) gives dim HH₃(D)=g+B−b₂+t−b₁+s. Here H₃/[Y,H₂] gives the first two terms. In bar length one the chain group has dimension 4+t, the outgoing rank is b₁, and the incoming rank is 4−s. Higher operations do not enter since the sole possible length-two source has a strict unit in its first slot. In either characteristic the stated values give b₂=g+B+1−t. Therefore

    g+B ≤ 3t−5.

If the determinant were −1, (1) would imply 2g+B=4t−3. Substitution gives B≤2t−7<0, a contradiction. Unimodularity now gives +1. At positive sign the same argument forces t=3, b=d=1 and a+c=3: B is odd and B≤2t−5. This last condition is necessary; existence is not needed for the theorem.

In particular a negative split basic two-simple algebra must have total dimension at least 24. If its diagonal entries are a≤d and its crossing dimensions u,v then uv=ad+1. For a+d≥13 the sum u+v is at least 13, since ad≥5·8. For a+d=10,11,12 the possibilities for ad+1 are respectively 26, 31, and 36 or 37. Minimizing u+v among their positive factor pairs gives the unique matrix of total dimension 24 up to interchanging vertices, namely ((5,6),(6,7)). This identifies the first remaining dimension numerically; it supplies no finite-global-dimension realization of that matrix.
