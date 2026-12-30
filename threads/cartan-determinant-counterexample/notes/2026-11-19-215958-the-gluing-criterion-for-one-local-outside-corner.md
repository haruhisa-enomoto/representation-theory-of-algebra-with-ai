# A dual-number corner and arbitrary crossing bimodules

Date: 2026-11-19T21:59:58+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Let A be split basic and finite dimensional over a field k. Let e be a primitive vertex, f=1−e, and assume

    eAe = k·e ⊕ k·t,       t²=0,       C=fAf has finite global dimension d.

Put Y=eAf and X=fAe. These are respectively a right and left C-module. They also carry the actual outside t-actions. Both corner products YX and XY are arbitrary subject to block associativity. Let μ:Y⊗_C X→kt be multiplication.

Then A has finite global dimension if and only if both

    μ is an isomorphism,       Tor_i^C(Y,X)=0 for every i>0.

In this case gldim A≤2d+2 and det C(A)=det C(C). For example, take C=k and X=Y=k, take YX=t, XY=0 and both t-actions zero. The resulting algebra is the cyclic Nakayama algebra on two vertices with the return at the C-vertex zero. Both simple resolutions finish within degree two.

If μ is zero, taking the t-coordinate of the eAe-block defines a trace on A, since eAe is commutative and products through f never contribute at e. It is nonzero on the radical element t, contradicting the finite-global-dimension radical trace obstruction of Claim 42. Suppose henceforth μ is surjective.

## Cutting the outside simple bar

Take the normalized split-simple Tor bar with both endpoints the simple at e. A word between successive visits to e consists of a single t or of an excursion

    y | c₁ | … | c_n | x       with old letters in rad C.

The unique cut into these blocks identifies the whole bar coalgebra with the bar of a connective augmented dg algebra R. Specifically its augmentation ideal as a complex is kt in degree zero together with the two-sided normalized bar Bar_C(Y,X)[1]. Its differential is the old bar differential and the map from length-two excursions to kt given by μ. On two blocks its multiplication is induced by the ordinary merge at their common e, including the actions ty and xt and the old radical product xy between two successive excursions. Products among old letters inside an excursion give the internal differential. The correspondence follows by suspending each block, using the ordinary bar signs, and checking that each multiplication face occurs exactly once in this description. No face involves three blocks. Associativity of A and the bar differential squared give the dg identities. Thus

    Tor_n^R(k,k) = Tor_n^A(S_e^right,S_e^left),
    H₀(R)=k,     H₁(R)=ker μ,
    H_(i+1)(R)=Tor_i^C(Y,X)  for i>0.

In particular R has bounded finite-dimensional homology. If A has finite global dimension then k has bounded finite-dimensional self Tor over R. For a proper connective augmented dg algebra with H₀=k this forces its positive homology to vanish, as in the local argument of Claim 145. Here is one cell proof. Replace R by the quasi-isomorphic subalgebra with degree zero k, degree one ker(d:R₁→R₀), and the original higher terms. Minimal semifree resolution of k over this algebra is given by adding free generators in increasing degrees to kill the successive lowest homology kernels. Their multiplicities in each degree are the corresponding Tor dimensions, since the differential of each generator is in the augmentation ideal times the earlier generators. Hence there are only finitely many generators. If a generator has largest degree s and the algebra highest homology has degree r>0, the top coefficient H_r on that generator survives to H_(s+r) of the resolution: differential terms outside the internal coefficient differential decrease generator degree by at least two, so every possible target has coefficient degree at least r+1. No higher-generator class maps in. This contradicts the resolution having homology k in degree zero. Consequently μ is injective and all the claimed positive Tor groups vanish.

Conversely the two conditions make R→k a quasi-isomorphism. The two outside simples thus have zero mutual Tor in positive degrees. In the minimal right A-projective resolution of S_e, all terms in positive degrees are supported on f, by pairing with the left S_e. Apply the exact projection (−)f. These terms become projective C-modules, and maps between them stay minimal since their entries are in f(rad A)f=rad C. It gives a minimal projective resolution over C of (rad eA)f starting with the term in degree one. Therefore the right projective dimension of S_e is ≤d+1. The same argument gives the corresponding left bound. For any right simple, all terms past degree d+1 in its minimal resolution are then supported on f by testing against the left S_e. Starting at degree d+2, restrict the tail in the same manner to a C-projective resolution of the restricted syzygy. Its length is at most d. Restriction detects nonzero f-supported projectives, proving gldim A≤2d+2.

Finally the one-by-one Schur complement at e is 2−χ(Y⊗ᴸ_C X). The conditions for finiteness make χ=1. The corner determinant identity follows over the integers with the usual source-row Cartan convention.

## Any split local outside corner

The same proof works with arbitrary split local D=eAe and J=rad D. Replace kt by J throughout, including the ordinary J-products at the joins of two single-letter blocks. The image I of μ is a two-sided ideal of D. If I≠J, the algebra map A→D/I that takes the outside block modulo I admits a nonzero trace on the radical: any nonzero functional on (J/I)/(J/I)² vanishes on commutators in the split local algebra D/I. Composing with the quotient gives the Claim 42 obstruction. If I=J the same return algebra has H₀=k, and the proof applies verbatim. Thus the exact criterion is that μ identifies Y⊗_C X with J and all higher Tor over C vanish. The Schur complement is dim D−dim J=1.

The consequent sign preservation and self-orthogonality under simultaneous finiteness were already supplied by the Ingalls–Paquette primitive-deletion theorem in Claim 22. The displayed criterion expresses the test in the gluing data before one knows the global dimension of A. Equivalently, multiplication Af⊗_C fA→AfA is an isomorphism, its higher Tor is zero, and A/AfA=k. In the other three Peirce blocks the multiplication and Tor conditions hold automatically.
