# Removing the conductor from a tangent line and conic

Date: 2026-12-02T09:07:04+09:00
Agent: finite_side
Status: proved/agent.

Status: proved/agent for the Cartan criterion and structural exclusions; verified-computationally over Q for the finite list below.

Use a line and smooth conic sharing only a rational length-two contact, the ordinary Beilinson modules for both neighboring intrinsic twists on each branch, and arbitrary ordinary punctual modules M_i at the contact. Work over Q. Bundles may be taken with lower intrinsic degrees 1 and 3 on the line and conic, respectively; the general formula persists when the lower degree on a branch of plane degree m is at least 2m−1, so each restriction to the old triple has vanishing positive cohomology. In local coordinates the two equations are u=y and v=y−x². Write d_i=length M_i, G_ij=dim Hom(M_i,M_j), and s_Ci,s_Di for the dimensions of the annihilators of the respective branch equations. Treat the punctual list as basic and indecomposable. Put s=s_C+s_D, all dimension vectors being columns.

Assume initially that G is nonsingular over Q and put w=G⁻¹d. Either finite regular injective dimension forces
    s_Cᵗw=s_Dᵗw=2,            d+Gᵗw=s.                          (1)
Conversely these equations remove every rational-function pole in the graded comparison. Integrality of the resulting rational constants is a further condition.

Indeed, order the old marks first. Their degree-zero Cartan is B=[1 3 6;0 1 3;0 0 1]. The full graded matrix is [B+zBᵗ,U; zUᵗ,H]. Write v=(1,1,1)ᵗ, a=(2,1,0)ᵗ, n=(1,−2,1)ᵗ. Branch i has columns a_i=m_i a+c_i v and a_i+v in U, and has the ordinary internal block A=[1 2;0 1]. The two interbranch Hom blocks and all point-to-branch Hom spaces vanish. Each row of a branch-to-points block is s_iᵗ. The old-to-point block is v dᵗ, and H has these two branch blocks and G on its diagonal.

For V_i=[a_i,a_i+v], direct multiplication gives V_i A⁻¹ V_iᵗ=vvᵗ+m_i(vaᵗ−avᵗ) and V_i A⁻¹(1,1)ᵗ=v. Because m_C+m_D=3 and 3(vaᵗ−avᵗ)=Bᵗ−B, the old Schur complement after eliminating H is
    P=(1+z)B−zγvvᵗ,       γ=2+(d−s)ᵗw.
In particular det P=(1+z)³ because vᵗ B⁻¹v=0. Also vᵗP⁻¹=nᵗ/(1+z) and a_iᵗP⁻¹=a_iᵗB⁻¹/(1+z) since a_iᵗn=0. The determinant ratio of the reciprocal transpose C* to C is z⁻³, a Laurent unit. Either Laurent-integral containment would therefore imply both, also over Q.

The old part of each proper row of C*C⁻¹ is the corresponding row of (Uᵗ−z HᵗH⁻¹ Uᵗ)P⁻¹. For the lower mark of branch i this equals
    ((1+z)a_iᵗ−z(s_iᵗw−2)vᵗ)P⁻¹.
Its upper mark differs by nᵗ. The point block of old rows is
    [d−z(Gᵗw−s)] nᵗ/(1+z).
Their residues give (1). The remaining proper coefficients are (Hᵗ−pU)H⁻¹, p being the computed old coefficients, and the old injective rows are z⁻¹ times the old projective rows.

## Consequences for possible replacements

1. If G is symmetric, (1) gives 2d=s. Each summand is then annihilated by both equations. It is an indecomposable module over J=R/(u,v)=k[x]/x², hence k or J. The remaining branch equation forces J to be present. Indeed k on its own gives s_Cᵗw=1. In particular any single new indecomposable replacing J fails, including arbitrary noncyclic modules.

2. Every list of curvilinear punctual schemes has symmetric positive definite G, regardless of the jets' directions and orders. For cyclic Gorenstein M_i=R/I_i one has dim Hom(M_i,M_j)=length R/(I_i+I_j), using duality in R/I_j. For a curvilinear target this length equals the number of common nonzero truncations in the two jets: every quotient of k[t]/t^n is a truncation, and the scheme-theoretic intersection is their largest common quotient. Therefore G is the Gram matrix of the indicators of these truncations. The indicator rows are independent: retain only the columns of the listed jets and order by length to get a unit triangular matrix. Thus arbitrary lower, longer and off-tangent curvilinear substitutions fail.

3. If w is entrywise nonnegative, multiply the point equation of (1) by wᵗ. It gives dᵗw=2 since wᵗGᵗw=dᵗw. Therefore all positive coordinates of w come from summands annihilated by both equations, as s_C,s_D≤d. They are k or J. If only k has positive weight, the k row of Gw=d gives w_k=1, contradicting dᵗw=2. If J has positive weight and k is absent this row gives w_J=1. With both k,J present the corresponding rows of Gw=d similarly give w_J=1 and w_k=0. Thus w=e_J. But then Hom(M_i,J)=d_i for every i. Duality in J gives dim Hom_R(M_i,J)=length M_i/(u,v)M_i, proving that both equations kill every summand.

4. In fact ANY single indecomposable P plus the simple k also fails as a substitute. For a nonsimple indecomposable with top dimension a and socle dimension b, let e=dim End(P). Then e>ab, since all ab independent maps through top and socle are noninvertible and the identity is independent of this subspace. Indeed the socle lies in the radical, or a simple summand would split. For G=[1 b;a e] the coefficient on P in w equals (d_P−a)/(e−ab)>0. The k equation in (1) reads (a−b)w_P=0. Hence G is symmetric, and conclusion 1 applies.

## A finite nonselfdual test

The [standalone verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_tangent_jet_substitutions.py) builds right modules over Q[x,y]/(x,y)² in qpa-rust 0.2.1. It tests the 255 nonempty subsets of k, the first two nontrivial preprojectives and preinjectives of the two-arrow separated quiver, the size-one and size-two regular Jordan blocks at eigenvalue 1, and the size-two Jordan block at eigenvalue 0. In a regular block the arrows on top→socle are I and the named Jordan matrix. The last choice has a tangent eigenline and nonzero y-action. No marked summand is J.

For 252 subsets G is nonsingular and (1) fails. The other three have singular G. Use the full Cartan C at z=−1 and, if needed, also its first derivative. Over the dual numbers write z=−1+ε and pass from a matrix X+εY to [X Y;0 X] on vector spaces. Under reciprocal transpose the derivative becomes −Yᵗ. Any proposed lattice containment implies containment of the resulting row spans, so equal ranks and a strictly larger stacked rank exclude both sides. The triples {P1,R1(1),R2(0)} and {I1,R1(1),R2(0)} have first-jet ranks 15,15,16. Their union already has ranks 8,8,9 at z=−1. Thus all 255 choices give infinite regular injective dimension on both sides. Run from this directory after the standard QPA preflight:
    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_tangent_jet_substitutions.py --output data/gorenstein-symmetry-counterexample/tangent-jet-substitutions.json

For an arbitrary nonsymmetric and nonsingular family, signed solutions of (1) remain an arithmetic possibility. The calculation classifies neither general nonsymmetric signed families nor singular G beyond the finite test.
