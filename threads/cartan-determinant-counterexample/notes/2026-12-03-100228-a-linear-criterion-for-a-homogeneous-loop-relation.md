# A linear criterion for making the loop relation homogeneous

Date: 2026-12-03T10:02:28+09:00
Agent: /root

Status: proved/agent, unaudited. Let A be split basic of finite global dimension, let f be one vertex and suppose R=(1−f)A(1−f) has square-zero radical J and exactly one loop in its ordinary quiver. Write S for its vertex algebra, U=fA(1−f), W=(1−f)Af, P=U/UJ and B=W/JW. Then F=U⊗_R W surjects onto rad(fAf) by multiplication, with kernel a line K. Let h∈P⊗_S B be the top projection of a generator of K. For each old vertex i write Pᵒ_i⊂P_i and Bᵒ_i⊂B_i for the two coefficient spaces of the tensor h_i, namely the images of its slice maps B_i*→P_i and P_i*→B_i. If for every arrow i→j of J in tensor order either Pᵒ_i=P_i or Bᵒ_j=B_j, then A has a positive grading over its vertex algebra, and det C(A)=1. This permits additional cycles of any length. More generally the exact obstruction to the endpoint lifts used in this grading is one explicit class in a quotient of a tensor product.

The [cyclic trace of the loop](2026-12-03-100228-the-first-additional-cycle-in-a-one-loop-corner.md) gives the kernel assertion and h≠0. For arbitrary endpoint splittings P→U and B→W, the balanced tensor F splits into a top copy of P⊗_S B and a middle subspace M. Let V⊂P⊗_S J and L⊂J⊗_S B be the projective-cover kernels of U,W. There is a canonical identification

    M=(P⊗_S J⊗_S B)/(V⊗_S B+P⊗_S L).

Indeed the two apparent middle layers UJ⊗B and P⊗JW are identified by balancing, whereas UJ⊗_R JW=0 since J²=0. Write the generator of K as the chosen lift of h plus r∈M. Changing the two splittings by S-linear maps a:P→UJ and b:B→JW changes the chosen lift by (a⊗1)h+(1⊗b)h. The term involving both changes is zero by the same balancing identity. The set of such changes is the image in M of

    P⊗_S J⊗_S Bᵒ + Pᵒ⊗_S J⊗_S B.

For the first summand, at each vertex i put h_i in rank normal form; the images under a of its independent first factors may be chosen arbitrarily in (UJ)_i, yielding all of (UJ)_i⊗Bᵒ_i. All choices lift to a on P_i. The second summand follows by the corresponding argument at each second factor. In particular these two summands may be varied independently. Thus the residue class of r in M modulo the displayed image is independent of the splittings, up to rescaling the chosen generator of K. Its vanishing is equivalent to the existence of endpoint lifts making the kernel relation a pure top tensor. The arrow condition in the statement makes the displayed image all of M.

With those lifts, assign the old radical degree two, both lifted arm tops degree one, their radical layers degree three, and all vertices degree zero. The balanced tensor F then has degrees two and four. Its kernel K is concentrated in degree two, and its quotient supplies a grading of rad(fAf). The reverse multiplication W⊗U→J kills any radical endpoint and hence is homogeneous; every other product is given by the two module structures or by associativity of these two pairings. This gives the grading asserted, with (rad A)⁵=0. The [graded Cartan argument](2026-12-03-093611-one-vertex-complement-of-a-loopless-radical-square-zero-corner.md) gives the sign, including for any ordinary form with separable semisimple quotient satisfying this sufficient hypothesis on its geometric basic algebra.

The same proof with several loops gives a simultaneous linear test. In this case K maps injectively onto a subspace H⊂P⊗_S B by the loop trace. Relative to the chosen splittings its middle component is a linear map r:H→M. Its class modulo the maps h↦(a⊗1)h+(1⊗b)h is independent of the splittings. When this class vanishes all the relations can be placed in degree two at once; the same grading and conclusions follow.
