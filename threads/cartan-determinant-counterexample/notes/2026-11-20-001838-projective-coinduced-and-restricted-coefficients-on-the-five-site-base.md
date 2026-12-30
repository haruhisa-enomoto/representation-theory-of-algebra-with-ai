# Two one-sided exclusions for coefficient bimodules on the five-site algebra

Date: 2026-11-20T00:18:38+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Let B be the two-color cyclic five-site algebra, with all +− bonds legal, all −+ forbidden, same-sign bonds legal exactly for opposite colors, and radical cube zero. Let D be a minimal two-degree algebra B⊕K[1] for any finite bimodule K and any ternary class. Write E for the vertex algebra.

## Finite one-sided projective dimension

The little finitistic dimension of B is zero on both sides. For example, in a nonzero highest positive term of a finite minimal resolution of a right module, each summand e_x B admits a nonzero vector h in e_x J², since a legal two-arrow path begins at every vertex. The entries of the outgoing differential multiply on the left by elements of J. They all kill h by J³=0. This contradicts injectivity of the top differential. For left modules use a legal two-arrow path ending at each vertex. Every B-simple is nonprojective, since each primitive has incident arrows on both sides. Hence each simple has infinite projective dimension on both sides.

Suppose first that K is right-projective. Restrict its left action to E. There is an E–B isomorphism K≅V⊗_E B for a finite E-bimodule V: decompose each e_x K into ordinary right indecomposable projective modules. Put P_N=B⊗ᴸ_D N for any left B-simple N. The ideal triangle K[1]→D→B may be tensored over D with N and viewed over E on the left. The right D action on the ideal factors through B, including for a nonzero producing cocycle. Consequently

    (V ⊗_E P_N)[1] → N → P_N → (V ⊗_E P_N)[2].

The first map is zero over E by connectivity. Thus P_N splits in D(E) as the sum of N and (V⊗_E P_N)[2]. If D were smooth, every P_N would be bounded by the finite simple resolutions and the composition filtration of the inflated right module B. Iteration of the splitting for all N then makes V tensor-nilpotent over E. Its nonnegative multiplicity matrix therefore describes an acyclic graph. There is some y with no arrow ending at y, so K⊗ᴸ_B S_y=0.

Filter the open D-bar by the number of coefficient-ideal inputs. For a right B-module M and left endpoint S_y its p-th associated piece with p>0 computes (M⊗ᴸ_B K⊗ᴸ_B ⋯⊗ᴸ_B K⊗ᴸ_B S_y)[2p] and is acyclic. The filtration is finite in each degree. Therefore Tor^D(M,S_y)=Tor^B(M,S_y) in every degree. Taking the sum of right simples contradicts boundedness, as S_y has infinite projective dimension on the left. This excludes every right-projective K, including K=0. The opposite argument excludes every left-projective K. By the finitistic dimension calculation the exclusion extends to coefficients of finite projective dimension on either one side. In particular every bimodule syzygy of B in a finite-projective-term resolution of the diagonal is excluded: the resolution splits after restriction to either side, where the regular module was already projective.

## Coinduced coefficients

For an external bimodule U⊗D_k V one has HHⁿ(B,U⊗D_k V)=Extⁿ_B(V,U), by tensor-Hom adjunction on the two-sided bar. Thus if K has a finite filtration by terms U⊗D_k P and I⊗D_k V with P projective and I injective as left B-modules, HHⁿ(B,K)=0 for n>0, using the coefficient exact sequences. The class is zero and the old B-bar is a split summand of the D-bar, excluding smoothness. Likewise any genuine one-sided derived coinduction from B–C to B–B along C→B has HH³ zero if the ordinary diagonal of C has projective dimension at most two. In fact derived adjunction reduces to Ext³_(B–C)(Res B,−); Res B=B⊗ᴸ_C C has projective dimension at most two by inducing a C-bimodule diagonal projective resolution on the left. When the coefficient is given by an underived coinduction this statement requires agreement with derived coinduction.

## Restrictions to the four constant-color cycles

For each sign and color the old arrows a_i of that type generate a split subalgebra A on all five vertices, a radical-square-zero directed five-cycle. The map B→A kills the other arrows and all surviving old quadratic paths. If the restricted ternary class in HH³(A,Res K) vanishes, the inclusion A→B has an A∞ lift to D: correct it by an ordinary normalized two-cochain whose coboundary is the restricted cocycle. Equivalently the induced square-zero extension over A is formal. Composition with D→B→A gives the identity, so unbounded simple Tor of A gives unbounded Tor of D. On the positive cycle the coboundary test asks whether the five values κ(a_i,a_(i+1),a_(i+2)) have the form a_i h_(i+1)−h_i a_(i+2), with h_i in the fiber of K from i to i+2. Reverse indices for the negative cycle. Thus all four restriction classes have to be nonzero in any smooth example, with arbitrary nonsymmetric K.
