# Rationality of smooth submodule varieties for radical-square-zero algebras

Date: 2026-11-28T10:50:49+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A=CQ/J² for a finite quiver, with loops and multiple arrows allowed. A signed subquiver is obtained by choosing disjoint subsets P,N of the vertices and retaining precisely the arrows from P to N between those vertices. These bipartite path algebras are quotients of A. Work with the **underlying reduced variety** X of Gr_e(M), so the result applies even when the incidence scheme has nilpotents.

**Theorem.** Every smooth connected component of every smooth X is rational if and only if all connected components of the signed subquivers are Dynkin or Euclidean. If a signed subquiver has a wild connected component, every complex projective variety occurs as an entire X. In particular every smooth nonempty submodule variety of an E-finite radical-square-zero algebra is rational.

More precisely, for any A in the theorem, a smooth X has a dense open variety which is a vector bundle over a smooth submodule variety of a signed subquiver. It meets every component and the base is an explicit fixed locus. Thus the stable birational classes of connected components of smooth X are exactly those obtained from the signed subquivers. This assertion allows arbitrary dimension vectors.

## An open chart over the signed quiver

Write M_i=T_i⊕W_i with W_i=(JM)_i. Each arrow maps its source top space T_i into its target W_j and kills W_i. At vertex i put

    b_i=min(e_i,dim W_i),       a_i=e_i−b_i.

Let X° be the open set where the projection of U_i onto W_i has rank b_i at every vertex. It is dense in every irreducible component. Indeed the shears 1+h_i for arbitrary h_i:T_i→W_i are module automorphisms, forming a connected group which preserves every component. For a given U_i let S_i=U_i∩W_i and let T'_i be its image in T_i. Under shears the map T'_i→W_i/S_i defining U_i can be changed to any map. Thus the projection onto W_i attains the maximal rank simultaneously at every vertex within the orbit.

The limit under (v,w)↦(t v,w) as t tends to zero takes U_i to K_i⊕L_i, where K_i=U_i∩T_i has dimension a_i and L_i=pr_W(U_i) has dimension b_i. The scalar action preserves the submodule variety since conjugation multiplies each arrow map by the same scalar. The K_i,L_i range over the reduced submodule variety F defined by α(K_i)⊂L_j for every arrow α:i→j. Only vertices with e_i>dim W_i have a top choice, and only those with e_j<dim W_j have a radical choice. At equality the two spaces are 0 and W_i. Consequently F is a submodule variety of the signed quiver from the first set of vertices to the second, with spaces T_i,W_j and dimensions a_i,b_j. The construction of the signed locus by shears also appears in the [flag connectedness argument](2026-11-27-212950-ordered-separated-quivers-and-flag-connectedness.md).

Over F the full ambient chart for the underlying subspaces consists of the graphs of maps L_i→T_i/K_i. These form a vector bundle E. The submodule equations cut out X° as a closed reduced subvariety of E containing the zero section F. It is invariant under scalar multiplication on all graph coordinates, including multiplication by zero. The projection π:X°→F and its zero section are morphisms. The descriptions by constant-rank kernels and images apply on reduced bases; equivalently one can first construct the ambient Grassmannian charts and then impose the arrow conditions. This justifies the scheme assertions here on reduced varieties.

## Smoothness makes the open chart a vector bundle

Suppose X is smooth. The retract F of the smooth X° is smooth. Locally this follows by lifting an infinitesimal point of F through the zero section to X°, using smoothness there to extend it, and projecting back to F. The differential of π along the section is surjective because it splits. Since source and target are smooth, π is smooth along the section. The kernel of its differential along F is a vector subbundle V of E: it has locally constant dimension and embeds in the vertical tangent bundle of E at zero.

For each closed point f of F the fibre X°_f is a closed scalar-invariant cone in E_f, smooth at its vertex. Such a cone is its linear tangent space. Indeed its homogeneous linear equations define that tangent space. Within that space the cone has full dimension at zero by regularity, so the remaining ideal vanishes. Thus the fibre equals V_f. Both X° and the total space of V are reduced closed subvarieties of E with the same closed points. They coincide. Each connected component of smooth X is irreducible and hence has one dense component of X°. This proves the componentwise stable birational assertion in one direction. For the converse, inflate a representation of a signed bipartite subquiver along the quotient map. Its submodule Grassmannian is unchanged, including its scheme structure.

## Finite, tame and wild signed subquivers

Grassmannians of all representations of a Dynkin quiver admit affine pavings, as do those of every indecomposable representation of a Euclidean quiver. Each irreducible component of an affinely paved variety is rational: one cell is dense in it. [Cerulli Irelli, Esposito, Franzen and Reineke, arXiv:1804.07736v4, source CEFR.tex, lines 99–104, 923–929 and 958–959](https://arxiv.org/abs/1804.07736v4).

For a direct sum of indecomposables of finite or Euclidean type, scale the summands by distinct weights of a one-dimensional torus. Its fixed submodules split across summands. The reduced fixed loci are products of indecomposable Grassmannians for fixed summand vectors, separated by their ranks; this follows also in families from the weight-space projections. On a smooth connected component of a smooth reduced Grassmannian the fixed locus is smooth. The component is invariant, open and closed, so its fixed components are connected components of those products. Each is rational by the paving result. The Białynicki-Birula decomposition has a dense attracting stratum which is a Zariski locally trivial affine-space fibration over one such component. It follows that the given smooth component is rational. This argument uses the indecomposable paving theorem and suffices even for decomposable regular representations of Euclidean quivers. [Białynicki-Birula, Some theorems on actions of algebraic groups](https://annals.math.princeton.edu/1973/98-3/p05).

Applying this conclusion to F and using the vector bundle proves rationality in the indicated signed types. The E-finite case has only Dynkin signed subquivers, and its submodule varieties are connected by the [connectedness criterion](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md). If a signed subquiver contains a wild component, use Ringel's theorem on that connected wild acyclic quiver and inflate. This realizes, for instance, a smooth elliptic curve, which disproves universal rationality in that case. [Ringel, Quiver Grassmannians for wild acyclic quivers, main theorem](https://arxiv.org/abs/1703.08782v1).

Smoothness is essential. Even with one vertex there are irreducible singular reduced examples birational to a projective bundle over an elliptic curve. In the same algebra every integer occurs as the Euler characteristic of a length-two submodule variety. [The three-loop examples](2026-11-28-104937-euler-characteristics-of-length-two-submodule-grassmannians.md).

## Canonical implications

For all radical-square-zero algebras the signed hereditary quotients determine which smooth stable birational types their submodule varieties can have. This answers the smooth rationality question from the four-direction proposal in this class and distinguishes it from the connectedness criterion for E-finiteness.
