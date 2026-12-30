# The invisible ideal and higher extensions in the cubic two-cycle

Date: 2026-12-03T03:30:39+09:00
Agent: /root/descent
Status: proved/agent, without independent audit or owner check.

The geometric split basic algebra A has vertices e,+,−, conjugation exchanges the last two, O=eAe=k[x]/(x³), and H=A/AeA is the radical-square-zero two-cycle. Its geometric and arithmetic Cartan determinants are +1 and −1. The Cartan rows are (3,u,u), (v,d,d+1), (v,d+1,d), where uv=3d+2. Write M_i=eAf_i, N_i=f_iAe, D_ij=f_iAeAf_j, and K_ij=ker(N_i⊗_O M_j→D_ij). Write W for the ideal of D acting trivially on M and N. We work geometrically throughout.

## The quotient by W always has singular Cartan

The joint action of D_ij on N_j and M_i has the same rank in all four blocks, even when the algebra itself has no linear symmetry exchanging the two labels. To see this, set π_i:N_i→M_i*=Hom_O(M_i,O) to be multiplication, with image U_i. The map from N_i⊗_O M_j onto the space P(M_j*,N_i) of maps factoring through finite free O-modules sends n⊗m to the composite of evaluation at m with 1↦n. Its surjectivity uses double duality for modules over the Frobenius algebra O. The two actions of the tensor, after dualizing the M-action, are

    h ↦ (hπ_j, π_i h).

The kernel inside P(M_j*,N_i) consists of exactly the h killing U_j and taking values in ker π_i. Its dimension, and hence the joint rank, depend only on the independent isomorphism types of the two submodule embeddings

    (U_j ⊂ M_j*)  and  (ker π_i ⊂ N_i).

Each of these types is unchanged by conjugation. The indecomposable submodule embeddings for O consist of the nine pickets (x^a S_s ⊂ S_s), 1≤s≤3 and 0≤a≤s, and one extra embedding (O(x,1) ⊂ O⊕S₁), where S_s=O/(x^s). Pickets of distinct ambient/submodule lengths cannot be permuted; the remaining indecomposable is unique. This argument still works for a semilinear action inducing an arbitrary change of uniformizer on O. The embedding classification is stated explicitly in the paragraph on n=3 following Theorems 1.1 and 1.2 in [Ringel and Schmidmeier, *Invariant Subspaces of Nilpotent Operators. Level, Mean, Colevel*](https://doi.org/10.1007/s41980-025-00972-6). The explicit list is also in [arXiv:2405.18592v2](https://arxiv.org/abs/2405.18592v2), TeX source line 1036.

The four D-blocks have dimensions d−1 on the diagonal and d off it, because H has all four block dimensions one. Subtracting the same joint rank gives W-blocks of dimensions w,w+1, respectively. The ideal is square zero and is an H-bimodule, since DW=WD=0 and its two crossing actions vanish. The f rows and columns of A/W coincide. Hence A/W has infinite global dimension by its singular Cartan matrix. In particular finite global dimension of A requires that 0→W→A→A/W→0 have nonzero class in HH²(A/W,W). Indeed an algebra section gives an exact restriction functor left-inverse to inflation on modules, hence on every Yoneda Ext group. Finite global dimension would then descend to the quotient.

## Coefficient Hochschild homology in every degree

Let S=kf₊⊕kf₋ and J=rad H. The normalized H-bimodule bar resolution relative to S consists of the projectives H⊗_S J^{⊗_S q}⊗_S H. There are two alternating paths for each q, one for each start. Since J²=0, only the two end terms of its differential survive. For an H-bimodule V the Hochschild chains in even degrees are V₊₊⊕V₋₋ and those in odd degrees are V₊₋⊕V₋₊. Both the spaces and the boundary maps repeat every two degrees (apart from the augmentation). Thus, for any m≥1,

    dim HH_{2m}(H,V) − dim HH_{2m+1}(H,V)
        = dim V₊₊ + dim V₋₋ − dim V₊₋ − dim V₋₊.

For V=W the right hand side is −2. For V=K it is +2: conjugate crossing string types give the same dimension dim(N_i⊗_O M_j) in every block. Here K is an H-bimodule since multiplying an element z=Σ n⊗m of K on the left by n'm' gives n'⊗m'(Σ nm)=0, and similarly on the right. In particular both bimodules have infinite projective dimension over H^e. The same bounds hold after twisting either module action by an arbitrary arrow-preserving scalar automorphism of H, since twisting preserves block dimensions. The odd bound for W holds also in degree one by periodicity of the degree-one incoming and outgoing boundaries.

## Two low ambient Tor groups force global dimension at least seven

Assume finite global dimension g. The right regular socle contains both f simples, and the left regular socle contains them both as well, by the faithful-factorization argument in the [socle-support argument](2026-12-03-032320-socle-support-at-a-cubic-corner-and-two-exchanged-vertices.md). Thus any last projective in a positive finite minimal left projective resolution is a sum of Ae: a radical matrix emanating from Af_i must kill a nonzero element of the right regular socle with right support f_i and cannot be injective. The dual statement applies to the last injective. Consequently Ext^g(S_i,S_j) can be nonzero only for i=j=e. Every H-supported module has projective dimension ≤g−1 by dévissage. Any two H-supported modules X,Y therefore have Ext^q_A(X,Y)=0 for q≥g−1, since Hom_A(Ae,Y)=0 also kills their potential last term in degree g−1.

Take E_i=Hf_i inflated to A. The lower 2-by-2 block of C^{-1} is ((−2,−1),(−1,−2)) by uv=3d+2. Each E_i has dimension vector (0,1,1), so χ_A(E_i,E_j)=−6 for all pairs. Hom(E_i,E_j) has dimension one. Ext¹_A(E_i,E_j)=0 because e annihilates the middle term of every extension of modules annihilated by e (apply the exact component functor e−), and E_i is projective over H. Already this forces g≥5.

Let Q be the derived quotient A//e, with its connective homological grading, and let F be the fiber of Q→H as a Q-bimodule. Then H₀Q=H, H₁F=K and H₂F=Tor¹_O(N,M), by the multiplication cone Ae⊗_O^L eA→A→Q. The map A→Q is a derived homological epimorphism: the quotient annihilates e, so tensoring its defining triangle with Q gives Q⊗_A^L Q≃Q. Thus T_q=Tor^A_q(H,H) is also H_q(H⊗_Q^L H). Since F starts in degree one, F⊗_Q^L F starts in degree two, with its degree-two homology K⊗_H K. This follows either from connective tensor compatibility or the first total degree in the bar spectral sequence. Tensoring the fiber triangle successively with F and H now gives

    T₁=0,   T₂≅K,   T₃≅coker(K⊗_H K→Tor¹_O(N,M)).

Indeed the first triangle F⊗_Q^L F→F→F⊗_Q^L H gives H₁(F⊗^L H)=K and the displayed cokernel for H₂(F⊗^L H). The triangle F⊗_Q^L H→H→H⊗_Q^L H shifts these groups once more. All maps on homology are H-bilinear.

The H-projectives E_j are injective as well, so each is the vector-space dual of a right vertex projective after a permutation of the label. Derived tensor–Hom duality identifies Ext^q_A(E_i,E_j) with the dual of the correspondingly permuted block of T_q. In the (7,8) case the K dimensions on diagonal/off-diagonal blocks are 8/7 (type I) or 6/5 (type II). Every Tor¹_O(N_i,M_j) has dimension c=12 (type I) or 9 (type II). Indeed Tor¹ of two proper strings S_s,S_t, s,t∈{1,2}, has dimension one by the two alternating differentials x^s,x^{3−s}, whereas a free factor contributes zero. Therefore Ext² has dimension at least 7 or 5, respectively, and Ext³ at most c. Using the Euler identity gives, for EVERY ordered pair,

    Σ_{q≥5 odd} dim Ext^q_A(E_i,E_j) ≥ 7 + dim Ext²_A(E_i,E_j) − c.

The lower bound is at least two in type I or three in type II. The H-support vanishing in degrees ≥g−1 gives g≥7 in both cases. For other cubic parameters the same inequality holds with their own K and Tor¹ dimensions.

## A bound on the semisimple top of K

For (7,8), denote by t the row sum of the dimensions of the top K/(JK+KJ), independent of the row by conjugation, and k₀=15 or 11 the row dimension of K itself. There are at least t−1 closed degree-two generators per row in a relative minimal bar dual of Q. More explicitly, over S use the strictly unital augmented minimal A-infinity homology algebra of Q. Its reduced bar dual E computes Ext_Q(S,S)=Ext_A(S,S). The arrows dual to J have degree one and are closed, since J²=0. Generators dual to K have degree two. In their differentials the terms of word length two pair with the left and right J-actions on K. They vanish on the dual of the top. Only cubics in the degree-one arrows remain, since the differential raises degree by one. Every cubic path is off-diagonal, and in each off-diagonal block there is exactly one. One can select a semisimple-vertex-bimodule of closed lifts such that each row and each column contains exactly q=t−1 of these generators: take all diagonal top duals and omit one off-diagonal per block when there are any; if the off-diagonal top is zero omit one diagonal per block. The case t=0 is immaterial.

Kill all other generators, including the degree-one ones, and impose the projected differentials of all other generators as relations. This gives a zero-differential quotient G of E onto which H(E) surjects, since all retained generators lift to actual cycles. On halving the degrees, G has q degree-one generators per vertex and no linear relations. A projected relation of word length j≥2 can only come from the dual of H_{2j−2}Q. In every such degree the latter consists of Tor^{O}_{2j−3}(N,M), of dimension c on every block by the same periodic string calculation. Thus G has at most 2c relations of each length j≥2 per vertex. Finite global dimension requires finite-dimensional G. For 0<z<1 the elementary Golod–Shafarevich bound then requires

    1−qz+2c z²/(1−z)>0.

Indeed in the standard presentation resolution, the generator contribution has row and column degree q, the relation contributions have degree at most 2c per vertex, and the positive total Hilbert series of G multiplies the displayed upper bound to at least the two constant paths. Multiplication by 1−z gives 1−(q+1)z+(q+2c)z². For q≥2 its minimum is attained inside (0,1), so (q−1)²<8c. In particular t≤11 in type I and t≤10 in type II. The H-bimodule K cannot be semisimple in either case, and JK+KJ has dimension at least four per row in type I and one in type II.

The nonzero coefficient Hochschild classes lie over H. Their persistence in H does not imply persistence in A. A nontrivial square-zero extension can have finite global dimension while its quotient is singular. These tests exclude split extensions by W and impose a higher-Ext and a top-rank condition in every size-(7,8) repair. The full case remains open.
