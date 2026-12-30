# Every elementary socle extension targeted at the last moving-point mark still has an imperfect right injective

Date: 2026-12-05T04:22:58+09:00
Agent: Codex subagent ordinary_witness
Status: proved/agent

Use [the moving-point tower](2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md) and [its terminal singular injective](2026-12-05-042258-singular-self-maps-of-the-last-injective-in-the-moving-point-tower.md). Over ℚ let B=A_h, h≥2, and write S_a,P_a,I_a for its point simples, projectives and injectives, with three further Frobenius labels. Put H=Hom_F(G,−), G=F⊕E₁⊕⋯⊕E_h, where E_a is the dual of the quotient of the local ring at the point by the a-th power of its maximal ideal. Suppose A→B is an extension by a nonzero radical ideal killed on both sides by rad A, with

    I = ⊕_j (D S_j ⊗ S_h)^{d_j}.

Here j runs over all point marks and old labels. All Hochschild classes are allowed, including components which split. Then some primitive right injective D(Ae_i) has infinite projective dimension, so id(_A A)=∞.

## A simple with no higher self-extensions cannot be repaired in this way

More generally let I be any semisimple two-sided socle ideal with I_A∈add S, for one right simple S of A/I=B. If Ext_B^q(S,S)=0 for every q≥2 and S has infinite B-projective dimension, then pd_A S=∞. Indeed, suppose P→S is a finite minimal projective A-resolution. Its subcomplex PI has zero differential and terms in add S. For the B-perfect reduced complex P/PI the zeroth homology is S, since SI=0, and its jth homology for j≥1 is P_(j−1)I, by the homology sequence. The Postnikov tower of this reduced complex splits in Dᵇ(B). Induct from the lowest cohomological degree upwards. When adding H^n[−n], the connecting map to an earlier H^i[−i+1], i<n, is in Ext_B^(n−i+1)(H^n,H^i), which vanishes. Hence S splits off this perfect complex, contradicting pd_B S=∞.

The last simple S_h of B is exceptional and imperfect. Its minimal B-resolution has P_h first, followed by one copy of P_(h−1) and old projectives, then only old projectives. Its second syzygy is HΩ_F(k)^h up to old projectives. This is the radical-approximation calculation in [the singular self-map calculation](2026-12-05-042258-singular-self-maps-of-the-last-injective-in-the-moving-point-tower.md). Thus the lemma applies regardless of which labels occur at the sources.

## The old injective rows

If an old Frobenius label j occurs with d_j>0, the unchanged right injective D(Ae_j)=D(Be_j) is P_j as an inflated A-module. Indeed D Hom_F(e_jF,G) is Hom_F(G,ν_F(e_jF)), and ν_F fixes these old projective labels because the twisting automorphism fixes vertex idempotents. The projective cover e_jA→P_j has kernel S_h^{d_j}. This gives infinite projective dimension. The same reasoning works with the inverse Nakayama label if the old Frobenius labels are permuted.

Now suppose the sources are point marks. For every a with 1≤a<h the module D(Ae_a)=I_a is unchanged. Its minimal B-projective resolution starts with two old projective terms in degrees 0 and 1. Its degree-two term is P₁^{a+1} plus old projectives; its degree-three term is P_(a+1) plus old projectives and is the last term. For these multiplicities, the reduced right approximation k^{a+1}→E_a[1] has relative kernel E_(a+1) by the exact truncation sequence of claim 108. Its k-components correspond to the basis of m^a/m^(a+1), so all a+1 copies survive minimalization. Passing from the stable approximation to an actual surjective approximation adds only F-projective terms, which gives the asserted old summands.

The first two syzygies of I_a over A equal those over B because both of their projective sources are unchanged. Lifting the next projective cover across A→B therefore gives an exact sequence

    0 → S_h^{(a+1)d₁} → Ω_A³ I_a → P_(a+1) ⊕ old projectives → 0.

The whole middle term is contained in the radical of its ambient A-projective, hence is annihilated by I. Consequently this sequence consists of B-modules, and its projective B-quotient makes it split as B-modules and therefore also as A-modules. In particular d₁>0 spoils every old point row, since S_h remains imperfect. Independently, d_(a+1)>0 spoils I_a, since the inflated P_(a+1) has first syzygy S_h^{d_(a+1)}. This covers every nonzero simultaneous choice d₁,…,d_h. Thus no cancellation between distinct relation classes or between their source labels can give a finite left regular dimension.

## The nonsplit class at height three

For every h≥3 the minimal ordinary resolution of S₁ over B is

    0 → P₂ → P₃ ⊕ P₁² → P₂² → P₁ → S₁ → 0.

At the moving point the duals of the two maps E₂→k are the maps k→U₂ with images x and y. They approximate the radical of maps into E₁ from all point marks: for every b≥2, a map k→U_b is given by a form of degree b−1, and the monomials in that degree are multiples of x and y by forms of degree b−2. The right approximation E₂²→E₁ is already an epimorphism, so maps from old F-projectives lift. Its kernel K has local dual

    V=U₂²/k(x,y) ≅ m/m³,

the two generators mapping to −y and x. For b≥3 a map V→U_b is a pair of elements u,v of degrees at least b−2 satisfying xu+yv=0. In degree b−2 the pair is (−yw,xw) for a common form w of degree b−3, by the syzygy of x,y; the two remaining socle coordinates are arbitrary. Hence every such map factors through the inclusion V→U₃ and the quotient V→m/m²=k². For b=2, xu₀+yv₀=0 forces both constants to vanish, so only the socle terms remain. For b=1 all maps factor through k². The inclusion and both quotient components are indispensable: in U₃ a leading linear component is nonzero, and U₃→k kills the whole image of V. Maps between these local point modules factoring through F-projectives are zero since the stable functor is fully faithful on them. The approximation V→U₃⊕k² is injective and its cokernel is U₂: use the quotient components to identify k² with the linear classes in U₃ and kill precisely m²/m³. Dualize; the epimorphism E₃⊕k²→K has kernel E₂, and again all old projective maps lift. Applying H gives the displayed minimal B-resolution.

It follows that Ext²_B(S₁,S₃)=k and Ext²_B(S₁,S_h)=0 for h>3. Thus the single-source extension at height three does have a genuine nonzero scalar choice up to rescaling the socle line. Its total dimension is 116 because dim B=115. For its two old point injectives, Ω_A³I₁≅P₂⊕S₃² and Ω_A³I₂≅P₃⊕S₃³ up to old projectives; as a result both become imperfect for this extension.

For h≥3 the terminal right injective also remains imperfect in every extension with this single first source, including the unique height-three nonsplit class. In the right singularity category of B put L=HΩ_F k and write π for passage to the quotient. The terminal-simple approximation and the primitive-injective approximation give

    π S_h ≅ L[2]^h,    π I_h ≅ L[4]^(h+1),    π S₁=0.

The singular relation map πS₁→πS_h[2] vanishes, even for the nonsplit class in ordinary Ext². The element [L] has infinite order and is primitive in K₀(thick L): the minimal strictly unital A∞ endomorphism algebra of L has H^{<0}=0 and H⁰=k by [the singular self-map calculation](2026-12-05-042258-singular-self-maps-of-the-last-injective-in-the-moving-point-tower.md). Projection of this minimal model to degree zero is a strict augmentation. On positive-degree inputs m_n, n≥2, has output in degree at least two; strict unitality deals with scalar inputs. Thus extension of scalars along this augmentation maps perfect modules to Perf(k), giving an integer-valued homomorphism on the Grothendieck group taking [L] to one. The model is available because the singularity quotient is algebraic and the ground ring is a field. This argument takes place in thick L; no injection of its Grothendieck group into that of the whole singularity category is required.

The right A-injective at h reduces modulo I to W=D(Ae_h)/S_h, and there is an exact B-sequence 0→I_h/S_h→W→S₁→0. Hence [πW]=(h+1)[L]−h[L]=[L] inside K₀(thick L). If D(Ae_h) had finite A-pd, reducing its minimal resolution would give a B-perfect complex with zeroth homology W and higher homologies in add S_h. The latter claim follows from the exact sequence of complexes PI→P→P/PI: PI has zero differential, and its map to D(Ae_h) has image the socle S_h, so the degree-one kernel is also a sum of S_h. All objects in the reduced Postnikov tower belong to thick L after π. Its zero class would give [πW] an integral multiple of h[L], impossible for h≥2. In particular all three right point injectives of the 116-dimensional nonsplit algebra at h=3 have infinite projective dimension, and all three old Frobenius injectives remain projective there.

At h=3 the actual ambient singular Grothendieck group has torsion on the last simple. Use the order old Beilinson 0,1,2, then the points 1,2,3, and C_ij=dim(P_j e_i). The old/point entries are the local lengths, and the point block has entry dim Hom(E_i,E_j)=d_i−d_max(i−j,0), d_i=i(i+1)/2. Thus

    C_B = ( 2 3 6 1 3 6 )
          ( 3 2 3 1 3 6 )
          ( 6 3 2 1 3 6 )
          ( 1 1 1 1 1 1 )
          ( 3 3 3 2 3 3 )
          ( 6 6 6 3 5 6 ).

Its determinant is eight and C_B⁻¹e₆=(−3/2,3,−3/2,0,−1,1)ᵀ, so the image of [S₃] has order exactly two in the ambient K₀(D_sg B)=coker C_B. The extension replaces C_B by C_A=C_B+e₆e₄ᵀ, also of determinant eight. Direct multiplication gives (C_Aᵀ)⁻¹ C_A e₄=(−3/2,3,−3/2,−5,−1,2)ᵀ. The opposite injective at the first mark therefore cannot have a finite projective resolution, since its class would have integral projective coordinates. Both regular dimensions of the actual nonsplit algebra are infinite. All these matrix identities can also be checked by multiplication with the displayed integral matrix.
