# Two ungradable resonant sources and an infinite Tor criterion

Date: 2026-11-19T14:37:09+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

All constructions and the infinite Tor proof below work over every field. The auxiliary cyclic tests use characteristic zero. The bimodule convention for an external letter is P_ij=X_i⊗_k Y_j, with X_i left and Y_j right. Matrix coordinates list a source and a target in path order; adopting opposite algebras transposes all matrices without changing the sign.

## The hereditary component and the differential graded algebra

Let B₀ be the path algebra of the five-subspace quiver (five leaves mapping to a central sink), choosing the path convention so its left representations have these arrow maps. Let X have k at each leaf and k² at the center. The five maps send 1 respectively to (1,0), (0,1), (1,1), (1,1), (1,1). An endomorphism preserves three distinct lines in k², hence is scalar and each leaf scalar agrees with it. The representation Euler formula gives χ(X,X)=4+5−10=−1. By heredity dim Ext¹(X,X)=2. For Y=DX one has dim Tor₀(Y,X)=1 and dim Tor₁(Y,X)=2, by the ordinary tensor-Hom duality applied to a projective resolution of X.

Take B a product of copies B_i of B₀, and transport X,Y to X_i,Y_i. We write A for the lower positive B-bimodule and C for the upper B-bimodule. Each B-bimodule P_ij is a brick. One has P_ij⊗_B P_jk≅P_ik since Y_j⊗_{B_j} X_j is one-dimensional. Fix a nonzero identification with k. By tensoring the two hereditary projective resolutions,

    Ext²_{B^e}(P_ij,P_ij) = Ext¹_{B_i}(X_i,X_i) ⊗ Ext¹_{B_j^op}(Y_j,Y_j),

a four-dimensional space. Distinct component pairs have zero Ext. In every example A has one copy of P_ij per specified bottom edge. When C has d copies at that edge, choose any d independent self-Ext² classes as the d components of η:A→C[2]. To choose them without coordinates, fix any bases of the two 2-dimensional Ext¹ factors and take the first d elementary tensors in lexicographic order. Other components of η are zero. All nonzero multiplication coordinates β:A⊗_B A→C are the fixed contraction above followed by the specified inclusion into one copy.

Represent η by a finite 2-extension 0→C→V₂→V₁→A→0 (for instance by pushing out the length-two product projective resolution). Let R have B,V₁,V₂ in homological degrees 0,1,2, with the indicated middle differential and zero differential to B. Use the given actions of B, and multiply two elements of V₁ through their images in A, then β, then C↪V₂. All other products of two positive-degree elements vanish. This is associative, satisfies the Leibniz identity, is finite-dimensional and strictly augmented over B, and has H₁=A,H₂=C.

Put M=(number of C copies)−(number of A copies) blockwise over the components. The matrix determinant lemma applied to the rank-one Peirce matrices [P_ij]=[X_i][Y_j] gives det D_R=det(I−M), since det C_B=1 and the middle contraction [Y_i] C_{B_i}^{−1} [X_i]=χ(Y_i⊗ᴸX_i)=−1. Thus all determinant computations reduce to the small integer matrices below.

## A cycle test over every field

Suppose a directed closed walk of bottom letters repeats periodically. At each junction either the β-product of its specified adjacent letters vanishes, or we mark that junction. Require that marked junctions are isolated in the cyclic sequence, that Tor₁(Y_i,X_i) is nonzero at each marked junction, and that the ordinary tensor Y_i⊗_{B_i}X_i is nonzero at all other junctions. Then R has unbounded Tor between finite ordinary B-modules inflated along R→B, for any η. This applies to specified copies of an external letter and does not require the arrow graph to be simple.

Here is a chain proof. Take a minimal strictly unital model on B⊕A[1]⊕C[2], respecting the semisimple vertex algebra. Transfer using the identity contraction on B and zero homotopy there. Therefore every higher operation on old B inputs alone vanishes. By homological degree, the only other higher operation is m₃ on one A and two B inputs, landing in C. Products involving a C and another positive letter are zero. Projection onto S=B⊕A[1] with square-zero ideal is a strict morphism of these minimal algebras. The finite modules X_i,Y_i have their ordinary B actions and all actions of positive letters and all higher actions equal to zero, via the strict augmentation; these are compatible with transfer.

Cut the walk at an unmarked junction (when there is a single edge and all products vanish, cut anywhere). Take n periods of the resulting linear walk with the right endpoint module Y_i at the beginning and the left endpoint module X_i at the end, isolating the chosen tensor factors. At each marked interior junction insert a normalized one-bar cycle representing a nonzero Tor₁(Y_i,X_i). Such a representative always uses one old radical B letter because the endpoints and B have degree zero. At all other junctions and the two ends choose zero-bar representatives of nonzero ordinary tensor classes. Expanding these factors with the intervening P_ij=X_i⊗Y_j gives a chain in the two-sided R-bar. The old B faces sum to zero separately on each one-bar cycle. Two positive letters can contract only at unmarked junctions, where the product is zero. Two B letters are never adjacent, and a positive letter is never flanked by two B letters, since the marked junctions are isolated. Thus all m₃ faces vanish. The endpoints have no higher faces. The chain is a cycle.

In the bar over S the number and component sequence of bottom letters are preserved. The corresponding summand factors as the tensor over k of the old two-sided B-bars at its cuts, with the suspension from each bottom letter. Künneth identifies our projected class with a tensor of nonzero classes. Hence the R-class cannot be a boundary. Its degree tends to infinity with the number of periods (each bottom letter alone contributes suspended degree two). If simple Tor over R were bounded, the same would hold between these modules by finite composition series over B. Consequently R is singular.

## Three components with reciprocal edges

Take all six oriented edges on {1,2,3} for A. Off diagonal take one P_ij for C at each edge, except that the 12 and 21 blocks each have two copies. Diagonally take C₁₁=2P₁₁, C₂₂=P₂₂ and C₃₃=0. For each three distinct vertices the product along i→k→j maps into the first C_ij copy. At reciprocal junctions choose the following products and set each reversed product to zero:

    1→2→1 ↦ first C₁₁,   1→3→1 ↦ second C₁₁,   2→3→2 ↦ C₂₂.

The small determinant matrix is [[−1,−1,0],[−1,0,0],[0,0,1]] and has determinant −1. No bottom letter has a Hochschild trace over B since its two component supports are disjoint. On the first cyclic chains of two bottom letters, the three reciprocal necklaces map to the three displayed independent diagonal C traces, giving a bijection up to signs. Every reciprocal pair nevertheless satisfies the isolated-junction criterion on its own. Thus R has infinite Tor over every field for every choice of η.

This model admits no positive strict grading with semisimple degree zero. For such a grading pass to an algebraic closure and view the grading torus on the finite dg algebra. It restricts to B. The primitive idempotents of B can be chosen homogeneous in degree zero: its auxiliary degree-zero component is semisimple and maps isomorphically to B/rad B (the positive ideal is nilpotent). After conjugating the fixed primitive idempotents in B, the five arrows of each star are eigenvectors: each arrow block has dimension one and the graph is a tree. Their weights are vertex potential differences, so conjugating the torus action by the inverse diagonal one-parameter family of inner automorphisms removes its action on B. This is again a torus action since the primitive idempotents are fixed by the original action.

Under the corrected action each bottom P_ij has a single weight w_ij by its scalar endomorphisms. The action on Ext²(P_ij,P_ij) arising from the underlying two fixed B-actions is therefore trivial after extracting that scalar. Naturality of the complex extension class η forces the entire multiplicity space of C_ij to have that same weight, since the chosen d components of η are linearly independent. Equivariance of the nonzero products gives w_ij=w_ik+w_kj for each three distinct indices. Thus w_23+w_32=0 (substitute into the equations for w_12 and w_13). The inner weight corrections at any fixed primitive vertex of B₂ and any fixed primitive vertex of B₃ cancel in this sum, and both opposing Peirce blocks in A have nonzero dimension. In the original positive grading their weights were both strictly positive, a contradiction. The same argument obstructs a relative grading strictly positive on the augmentation ideal and nonnegative on B with the arrows homogeneous; it in particular covers gradings trivial on B.

## Seven components with no reciprocal bottom arrows

Use indices mod 7. The bottom edges are i→i+a for a=1,2,4. Put one copy C_ij on every bottom edge with nonzero η. The product along two successive edges of the same step a maps isomorphically onto that copy for step 2a. For each directed triangle add one top copy on the arrow *opposite* its selected bottom edge, and map the product of the other two triangle edges to this new copy. Different triangles always receive distinct copies. All remaining products vanish.

In the following table list the three vertices in increasing order, followed by the ordered endpoints of the new C-copy. Within each listed triangle the cyclic orientation is uniquely determined by the bottom offsets.

    013 : 10     015 : 51     023 : 03     026 : 06
    045 : 54     046 : 06     124 : 14     126 : 62
    134 : 31     156 : 16     235 : 53     245 : 42
    346 : 43     356 : 53

These are all triangles: the three cyclic increments must be a permutation of (1,2,4), giving 7·6/3=14 necklaces. After the same-direction C copies cancel A numerically, I−M is

    [ 1  0  0 −1  0  0 −2 ]
    [−1  1  0  0 −1  0 −1 ]
    [ 0  0  1  0  0  0  0 ]
    [ 0 −1  0  1  0  0  0 ]
    [ 0  0 −1 −1  1  0  0 ]
    [ 0 −1  0 −2 −1  1  0 ]
    [ 0  0 −1  0  0  0  1 ].

The directed graph of the negative entries has one nontrivial strongly connected component, {0,1,3,4}. Its ordered block is [[1,0,−1,0],[−1,1,0,−1],[0,−1,1,0],[0,0,−1,1]]. The two directed cycles 0→3→1→0 and 1→4→3→1 intersect. Its determinant is therefore 1−1−1=−1. The singleton components all have unit diagonal.

There are no cyclic words of two bottom letters. The shortest all-bottom necklaces are the fourteen triangles. Their first cyclic products into one A and one reversed C give the fourteen distinct marked necklaces indexed by the table, with a nonzero coefficient on the unique chosen face. Thus the map on these scalar trace spaces is an isomorphism, including in characteristic zero's cyclic-bar test. Higher classes survive in every characteristic: on each repeated triangle, mark its one active junction by Tor₁ and apply the cycle criterion. This uses all choices of η.

For the absence of a positive grading make the same inner correction on the seven trees. Let w_i(a) be the scalar bottom weight on i→i+a. The proportionality forced by η on its top copy and the repeated-step products give w_i(2a)=w_i(a)+w_{i+a}(a). Put W_a=Σ_i w_i(a). Thus W₂=2W₁, W₄=2W₂ and W₁=2W₄, so W₁=0. The inner corrections cancel around the step-one cycle by choosing the same primitive leaf label in each component. The original grading would give W₁>0. All weight identities are integral independent of the characteristic.

These are finite-dimensional proper ungradable dg algebras with the desired sign and nonzero product and extension, but neither is smooth. The arguments are agent proofs.
