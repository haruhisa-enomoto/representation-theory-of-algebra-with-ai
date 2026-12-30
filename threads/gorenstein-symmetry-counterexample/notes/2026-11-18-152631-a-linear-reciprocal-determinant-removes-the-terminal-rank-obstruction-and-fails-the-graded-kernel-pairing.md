# A linear reciprocal determinant removes the terminal rank obstruction and fails the graded kernel pairing

Date: 2026-11-18T15:26:31+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Keep B=G₀/ωG₄ and the nonsplit projective-kernel row C constructed in the [two field comparisons](2026-11-18-152328-one-quartic-makes-both-positive-field-comparisons-exact-in-the-required-directions.md). A rational ordinary algebra of dimension 2109 on these rows has an injective first product, zero source space at vertex four, both required positive field comparisons and reciprocal graded determinant 1+y. A common ordinary quotient still gives infinite left regular dimension. Both regular dimensions are infinite throughout its family of dimension vectors, whatever the products, because the kernel pairing at −1 would require an integer root of z²−5z−1.

## Moving off determinant one while keeping the terminal source zero

In the [polynomial coordinates for the five vertices](2026-11-18-152503-no-left-dimension-vectors-pass-the-unit-determinant-and-the-ordinary-evaluations-on-the-projective-kernel-quartic-row.md#the-determinant-in-all-five-coordinates) a graded determinant equal to 1+y is equivalent to

    (1+nt²/4)U(t)=A−1+(1−3n/2)t+[t+(A+2)t²/4]M(t),

where t=−2y, n=m₀ and A=u₀. Taking A+2=2n makes the residue of the required M(t) modulo 1+nt²/4 equal to n−1−nt/4. At n=4 the congruence admits the following vectors for any nonnegative integer z:

    m=(4,2z+1,2z,z,0),       u=(6,3z,z+10,15,5).

Indeed M(t)=(3−t)+(1+t²)[−3+(z+1)t+(3−z)t²], by transforming these usual coordinates as in the preceding identity. Substitution gives U(t) with the displayed u. These vectors have m₄=0 and the bottom bound m₀≤u₀+3. At z=4 they also have m₂≤u₂ and m₃≤u₃.

At that value let F=P₄/Γz_ext, where z_ext denotes the exterior central letter. Take M=I⊕M′ with I=Je₀ of vector (2,2,0,0,0) and M′ semisimple of vector (2,7,8,4,0). Let U=F⊕W with dim W=(5,8,8,11,4). At one, choose a single generator and send it to the five distinct basis vectors of W₀ by the five arrows. Let those arrows kill the other seven dimensions at one, and let all higher arrows on W vanish. This defines a Γ-module because all paths of length two act by zero. The old quotient F together with any one of the seven simple summands at one gives a quotient U→L=F⊕S₁. Point α into W₀, so the quotient kills α. One has B⊗L=k, since ω kills the exterior point and the cyclic row has zero tensor with S₁. Also S₁ maps nontrivially into M′. Send I identically to the original first-product target and include M′ in W, using the seven arrow-annihilated vectors at one. This is an injective first product. The [ordinary quotient test](2026-11-18-150933-an-indecomposable-quartic-receiver-and-a-quotient-persisting-under-all-signed-powers.md#an-ordinary-quotient-test-for-the-two-regular-dimensions) certifies infinite left regular dimension. The ordinary dimension is

    83 + (256+30·52) + (4+52) + 91 + 3 + (10+2·25) = 2109.

In particular the source is absent at vertex four, and the intermediate row is generated at zero, so it has no map into R₄. The finite-side failure below depends only on graded dimensions.

## The reciprocal-root requirement

Use H(y)=G+yJ_c+yubᵀ for b=dim B and c=dim C. The full graded Cartan matrix has the [cyclic source form](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md#necessary-compatibility-of-the-graded-kernels) with H in the original block, H e₀ in the adjacent column, and m on the paired arms. Every vector in its left kernel has zero coordinate at the last cyclic source. This follows by subtracting the separate-field column equation from the last source column equation. Either finite ordinary regular injective dimension requires the right and left kernels at −1 to coincide, by graded dual regular containment evaluated at this self-reciprocal root.

For the displayed family define a vector in the five original coordinates before subtracting the projective column by

    X=(10z+5,−4z−8,z+6,−2,−1)ᵀ.

One has bᵀX=1, cᵀX=2 and (G−J_c)X=u−2m by direct multiplication with the binomial Cartan matrix and the row formula for J_c. Hence H(−1)X=−2m. In the full right kernel set the intermediate coordinate to two and the original coordinates to x=X−2e₀. The first source coordinate is then two, the middle source zero, the last source mᵀx+2 and the separate-field coordinate its negative. Indeed the original row gives H(−1)X+2m=0, the intermediate row gives 2−cᵀX=0, and the remaining four coordinates solve the scalar source equations. The last coordinate is

    mᵀx+2 = −6(z²−5z−1).

It cannot vanish for any integer z, since the discriminant is 29. The right kernel therefore contains a vector outside the left kernel for every one of the displayed dimension vectors. This proves both ordinary regular injective dimensions infinite throughout this reciprocal-determinant family, even for products without the ordinary quotient.
