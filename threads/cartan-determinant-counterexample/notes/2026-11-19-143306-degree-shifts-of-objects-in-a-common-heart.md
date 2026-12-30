# Pure shifts in a common heart reduce a negative source to an ordinary block

Date: 2026-11-19T14:33:06+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Let a k-linear triangulated category with dg enhancement carry a t-structure. Choose finitely many nonzero objects X_i of its heart and integers a_i. Assume the X_i[a_i] are pairwise nonisomorphic split indecomposables, T=⊕X_i[a_i] has finite-dimensional total graded endomorphisms, and Hom(T,T[l])=0 for all l>0. Let K be its augmented connective dg endomorphism model with the indicated primitive vertices and split basic augmentation top. Suspension uses cohomological indexing.

By the heart axiom Hom(X_i,X_j[p])=0 for p<0. Any nonzero such morphism with p≥0 gives a morphism from X_i[a_i] to X_j[a_j] in degree p+a_i−a_j. Connectiveness therefore forces p≤a_j−a_i. In particular all graded maps between different shift levels go from lower to higher level. Within one level b they occur only in degree zero and constitute the ordinary algebra A_b=End_heart(⊕_{a_i=b}X_i). In the Peirce convention using the opposite endomorphism algebra every inequality of directions is transposed; the determinant is the same. Consequently the Peirce Euler determinant of K equals Π_b det C(A_b).

If K is smooth, all A_b have finite global dimension. In fact a minimal strictly unital augmented model on the total cohomology is directed by levels. Its normalized simple bar summand with endpoints in level b has all intermediate vertices in b because letters never decrease the level. Its internal components have degree zero, so operations of arity at least three on such words vanish by degree. The summand is exactly the simple bar for the ordinary A_b. Smoothness and properness make the total simple Tor of K finite, by tensoring a perfect diagonal with the vertex simples on both sides. Each A_b consequently has bounded simple Tor; for a split basic finite-dimensional ordinary algebra this is equivalent to finite global dimension by the minimal simple resolutions.

Thus a negative smooth proper source made this way already contains a negative ordinary finite-global-dimension endomorphism algebra among the objects chosen at one shift. If the X_i are distinct simples of the heart, or pairwise Hom-orthogonal bricks with scalar endomorphisms, every diagonal block is semisimple and the determinant is one even without smoothness. No restrictions on the higher operations or the global dimension of the original heart enter the argument.
