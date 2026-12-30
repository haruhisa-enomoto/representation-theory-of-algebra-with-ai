# A central dual-number corner opposite a conjugate truncated cycle

Date: 2026-12-03T03:23:20+09:00
Agent: /root/descent
Status: proved/agent, without independent audit or owner check.

The geometric algebra has one central dual-number corner and a single transitive orbit of complementary labels.

Take the geometric basic algebra A on a vertex e with O=eAe=k[x]/x² and r>1 conjugate vertices f_i; write f=Σf_i, B=fAf, M=eAf, N=fAe and D=NM⊂B. The complementary quotient is H=B/D. Suppose A is of finite global dimension. We keep the transitive semilinear symmetry of the f_i, without assuming it has a linear lift. The dimensions of M_i=Mf_i and N_i=f_iN are u and v for all i, and c is the common Cartan row sum of B. The determinant of the ground two-simple form, up to the harmless diagonal Schur-index conjugation, is 2c−ruv. For determinant −1, r,u,v are all odd.

Since e alone is a split geometric vertex, the ordinary quotient A/AfA is k by the split no-loop theorem. In particular MN=kx, and the known kernel trace formula *with B retained* gives

    dim HH₀(B) = r + dim(M⊗_B N) − 1.                                (1)

This uses semisimplicity only on the scalar e side. The case H nonsemisimple is allowed throughout.

## A truncated cyclic H must stop before going around the cycle

Suppose H is the ordinary path algebra of a consistently oriented r-cycle truncated at length h, with h≥2. The radical trace theorem for A passes to H. If h>r the surviving length-r cycle gives a nonzero radical class in HH₀(H): in path-length r the only commutator relations identify its r rotations. Thus h≤r.

In fact h<r for r≥3. The derived quotient Q=A//e has HH₁ of dimension 1 by the Hochschild localization sequence and the radical trace on O: HH₁(A)=0 and the kernel of HH₀(O)→HH₀(A) is kx. For every connective dg algebra with degree-zero homology H the edge map HH₁(Q)→HH₁(H) is onto. In the Hochschild spectral sequence whose E² is the internally graded Hochschild homology of H_*(Q), the (1,0) term is HH₁(H); no differential of length ≥2 can enter or leave it in the homological first quadrant. Equivalently one lifts degree-one Hochschild cycles and corrects their commutator boundary by an internal boundary. At h=r, dim HH₁(H)=r−1. In the relative vertex/arrow/relation start of a bimodule resolution, degree-one cyclic chains are the r arrows with their complementary length-(r−1) paths. Their boundary vanishes because both length-r products vanish. In degree two only the vertex coefficients on the r minimal length-r relations can contribute; each relation differentiates to the same sum of the r cyclic degree-one chains, of rank one in all characteristics. Thus r−1≤1, as asserted. The argument up to h≤r suffices for the next exclusion.

## Semisimplicity on either crossing side is impossible

Suppose M·J_B=0. Set v₀=dim(f_i(N/J_B N)); this is independent of i. Then M⊗_B N has dimension ru v₀. Also D J_B=0, so J_B D is contained in [B,D]: each product b d, for b∈J_B, d∈D, is the commutator [b,d]. Since J_B D is an ideal, the quotient B'=B/(J_B D) has exactly the same cocenter as B. The induced ideal D'=D/(J_B D) is annihilated by rad B' on either side, and the quotient remains H. Each diagonal D'_ii has the same dimension d, bounded above by uv₀: the product defining it factors through (N/J_BN)_i⊗_k M_i.

Choose lifts of the cycle arrows into the radical of B'. The pure cyclic words of lengths less than h, together with a basis of D', give a linear basis. All words of length h fall in D', and every word of length h+1 vanishes. If h<r, no nonempty pure word is closed. If h=r the only such words are the r length-r cycles, lying in their respective diagonal D'_ii. They are either all zero or all nonzero by transitivity. This property is independent of arrow lifts: changing a lift by an element of the socle ideal does not affect any word of length at least two. It is likewise unchanged by rescaling an arrow in the one-dimensional arrow space. The only cocenter relations among diagonal radical entries are differences of these cycles under rotation: all commutators with elements of D' have zero diagonal part, and a torus of vertex idempotents kills all off-diagonal classes. If the cycles are nonzero, their r distinct supporting idempotents give r independent vectors, with r−1 independent cyclic differences. Therefore

    dim HH₀(B) = r+rd−η(r−1),

where η=1 exactly when h=r and all the length-r words survive, and η=0 otherwise. Combining with (1) gives

    r(uv₀−d) = 1−η(r−1).

This is impossible for r≥3. Passing to the opposite yields the same conclusion if J_B N=0. In particular any realization of finite global dimension for r≥3 requires nontrivial radical action on *both* crossing modules. If u=1, transitivity forces the dimensions of (M J_B)_i to be all zero or all one. The latter would give M J_B=M, contrary to nilpotence. Therefore u=1 implies semisimplicity; similarly for v=1. In a negative example with a nonsemisimple truncated oriented-cycle H one must consequently have r,u,v≥3 odd, and 2≤h<r.

## A nonsplit extension is necessary

More generally, if H has infinite global dimension then B→H can have no algebra section. There is a quotient A→k×H given by reduction on eAe and B, killing M,N. Return maps land in the kernels on both sides. An algebra section H→B would give a unital section k×H→A by using the scalar copy at e. On module categories, inflation and restriction along these maps are exact and their composite on k×H-modules is the identity. Inflation thus injects their Yoneda extensions in all degrees into those over A, impossible in finite global dimension. For truncated cyclic H with h≥2, simple syzygies over H continue indefinitely (or H is nonsemisimple self-injective), so the criterion applies. Equivalently one cannot choose simultaneous geometric lifts of the cycle arrows whose length-h products all vanish.

## No strict tame cyclic realization of the original two-orbit geometry

The following argument works more generally for O=k[x]/x^ℓ with ℓ>1, with no assumption at all on H. Assume the algebraically closed split geometric data carry a strict linear cyclic action C_r of order prime to the characteristic fixing the idempotent e and acting regularly on all f_i. Form S=A⋊C_r; it has finite global dimension. The free f-orbit gives one scalar label in the geometric basic representative. The e-corner is O⋊C_r. A radical generator may be chosen as an eigenvector by the equivariant splitting of rad O→rad O/(rad O)². Its image in the one-dimensional tangent is nonzero, so it generates the old O. The r primitive character idempotents of kC_r in this corner have their arrows directed by the eigencharacter; every radical layer below ℓ is an invertible bimodule on the r labels, and the ℓth radical layer vanishes.

The dual cyclic character action on S fixes the simple class over f and rotates the r e-labels regularly. A form with exactly that permutation group exists, for example by descending along a generic cyclic torsor (in advance realize the strict automorphisms over a rational function field with its regular variable permutation), or by the thread's generic-label theorem. The two ground simples therefore have a central complementary residue at f and a noncentral center of separable degree r at the e-label orbit. Taking a basic representative gives a genuinely uniserial retained corner. Indeed its separable residue division ring becomes a product of equal-size matrix blocks; after geometric Morita reduction the layers of every projective below ℓ have precisely one simple composition factor, dictated by the same permutation on geometric labels. Lifting back multiplies both the projective and the matched simple in each layer by the same Schur index (constant along this single orbit), so over the ground division ring each radical layer has length one. The old e-projective corner thus has length ℓ>1. The valid central-complement branch of Claim 34 now forces its center to be central too, a contradiction. This rules out any strict tame cyclic lift acting regularly on the f labels, with arbitrary singular f-corners and unrestricted return products. A merely arithmetic cyclic permutation need not provide such an action.

No proof of the unrestricted purely arithmetic case, and no finite-global-dimension negative example, is obtained here. For truncated cyclic H its unsettled range includes the nonsemisimple crossing modules of odd dimensions at least three and a nonsplit fAf→H.

Finally there is an unconditional comparison with the split conjecture in this entire directed-cycle branch. Every arithmetic label permutation of A fixes e and acts on the oriented quiver of the quotient H, which is intrinsic and obtained by deleting e. For one connected oriented r-cycle with r≥3, its directed successor determines all its automorphisms: the centralizer of the successor cycle on the r labels consists of its powers. Transitivity therefore makes the label group C_r. At a negative determinant r is odd. On complexifying the real Cartan lattice every nontrivial character of this cyclic group pairs with its distinct complex conjugate; their restricted determinants have strictly positive product. The full split Cartan and the ground invariant Cartan are both integer units, hence equal if the ground determinant is negative. The geometric finite-global-dimension algebra itself is therefore a split negative example. This conclusion uses only unique directed successors and transitivity and needs no strict linear lift. In particular the remaining purely arithmetic construction could still refute the split conjecture, but cannot hide a negative sign in descent from a positive split Cartan.
